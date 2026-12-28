#!/usr/bin/env python3
"""caratteri.py: prende i caratteri, li alleggerisce e scrive il loro CSS.

Perché esiste: un carattere con personalità cambia una pagina, ma scaricarlo,
ridurlo e correggerne la riserva sono cinque passi che si finisce per saltare.
Lo script li fa in uno: un carattere da titolo fissato su uno stile pesa meno
di dieci chilobyte.

Uso: python3 caratteri.py [opzioni] --uscita CARTELLA CARATTERE...

  --uscita CARTELLA  dove scrivere i file .woff2, le licenze e caratteri.css
                     (creata se manca)
  --glifi TESTO      caratteri in più oltre a quelli dell'italiano
  --intero           tiene il file latino com'è, senza fissare né ridurre:
                     non serve fontTools
  -h, --help         stampa questo testo ed esce con 0

CARATTERE: RUOLO=NOME[:ASSI], per esempio titolo=archivo:wdth=70,wght=800 oppure
testo=hanken-grotesk:wght=400..700. RUOLO diventa il nome della famiglia nel
CSS. NOME è quello di Fontsource, in minuscolo con i trattini. Un asse con un
valore si fissa, con due valori separati da .. si limita; un asse non nominato
resta intero. Un carattere non variabile vuole il peso: NOME:wght=700.

Che cosa fa: legge dal registro npm il pacchetto Fontsource del carattere,
nell'ultima versione pubblicata da almeno sette giorni, ne controlla
l'impronta, prende il file latino e la licenza; fissa o limita gli assi, tiene
i glifi dell'italiano, cambia il nome interno se la licenza ne riserva uno,
misura la riserva di sistema perché il testo non salti, e scrive
caratteri.css con percorsi relativi.
Che cosa resta fuori: i caratteri fuori da Fontsource; il corsivo, che si
chiede come carattere a parte aggiungendo /corsivo al NOME.
Legge: la rete. Scrive: solo nella CARTELLA, un file alla volta.
Output: una riga per carattere con il peso, poi le righe da mettere nel head
per il precaricamento.
Codici d'uscita: 0 riuscito; 1 un carattere non si trova, non si scarica o ha
un'impronta sbagliata; 2 uso scorretto o fontTools mancante, e niente è stato
scritto; 130 se interrotto.
Requisiti: Python 3.8 o successivo e la rete; fontTools e brotli, che si
installano in un ambiente a parte con il comando che lo script stampa quando
mancano (con --intero non servono).
Esempio: python3 caratteri.py --uscita src/assets/fonts titolo=archivo:wdth=70,wght=800 testo=hanken-grotesk:wght=400..700
"""

import argparse
import base64
import datetime
import hashlib
import io
import json
import os
import re
import sys
import tarfile
import time
import urllib.error
import urllib.parse
import urllib.request

sys.dont_write_bytecode = True  # la cartella della skill resta com'è
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cdp  # noqa: E402  (il modulo sta accanto allo script)

SCRIPT_NAME = "caratteri.py"
# La variabile serve solo alle prove del repository, con un server locale.
REGISTRY_URL = (os.environ.get("CARATTERI_URL_REGISTRO") or "https://registry.npmjs.org").rstrip("/")
SCOPES = ("@fontsource-variable", "@fontsource")
MIN_AGE_DAYS = 7
TIMEOUT_SECONDS = 30
# Attese in secondi prima di riprovare dopo un guasto di rete o del registro.
RETRY_WAITS = (1, 4)
MAX_BYTES = 40 * 1024 * 1024
# Latino di base e segni dell'italiano: lo stesso intervallo di prestazioni.md.
ITALIAN_RANGE = (
    "U+0020-007E, U+00A0, U+00A9, U+00AB, U+00B7, U+00BB, U+00C0, U+00C8-00C9, U+00CC, U+00D2, U+00D9, "
    "U+00E0, U+00E8-00E9, U+00EC, U+00F2, U+00F9, U+2018-2019, U+201C-201D, U+2026, U+20AC"
)
FEATURES = ["kern", "liga", "calt", "ccmp", "locl", "mark", "mkmk", "tnum", "lnum", "case"]
# Testo italiano per confrontare le larghezze medie con quelle della riserva.
SAMPLE = "Il prezzo scritto prima di iniziare e non cambia senza il suo consenso, dal lunedì al sabato, 0123456789"
# Avanzamenti di Arial e di Times New Roman per le lettere di SAMPLE, dai loro
# file (2048 unità per em); valgono anche per Liberation, Arimo e Tinos, che
# hanno le stesse larghezze.
FALLBACKS = {"sans": ("Arial", "Liberation Sans", "Arimo"), "serif": ("Times New Roman", "Liberation Serif", "Tinos")}
ARIAL_WIDTHS = {
    " ": 569, ",": 569, "0": 1139, "a": 1139, "b": 1139, "c": 1024, "d": 1139, "e": 1139, "f": 569, "g": 1139, "h": 1139, "i": 455,
    "l": 455, "m": 1706, "n": 1139, "o": 1139, "p": 1139, "r": 682, "s": 1024, "t": 569, "u": 1139, "v": 1024, "z": 1024, "ì": 569, "I": 569,
}
TIMES_WIDTHS = {
    " ": 512, ",": 512, "0": 1024, "a": 909, "b": 1024, "c": 909, "d": 1024, "e": 909, "f": 682, "g": 1024, "h": 1024, "i": 569,
    "l": 569, "m": 1593, "n": 1024, "o": 1024, "p": 1024, "r": 682, "s": 797, "t": 569, "u": 1024, "v": 1024, "z": 909, "ì": 569, "I": 682,
}
SYSTEM_EM = 2048


class UsageError(Exception):
    """Uso scorretto o strumenti mancanti: si esce con 2 senza scrivere niente."""


class FontError(Exception):
    """Un carattere non si trova, non si scarica o non è quello atteso."""


def fetch(address, limit=MAX_BYTES):
    """Scarica con qualche nuovo tentativo: un guasto passeggero non ferma il lavoro."""
    request = urllib.request.Request(address, headers={"User-Agent": "landing-page-skill/1.2 (caratteri.py)"})
    for wait in (*RETRY_WAITS, None):
        try:
            with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
                data = response.read(limit + 1)
            break
        except urllib.error.HTTPError as error:
            if error.code < 500 or wait is None:
                raise FontError(f"HTTP {error.code} da {address}")
        except (urllib.error.URLError, OSError) as error:
            if wait is None:
                raise FontError(f"rete: {getattr(error, 'reason', error)}")
        time.sleep(wait)
    if len(data) > limit:
        raise FontError(f"{address}: file oltre {limit // 1024 // 1024} MB")
    return data


def version_key(text):
    return tuple(int(part) for part in text.split("."))


def pick_version(package):
    """L'ultima versione stabile pubblicata da almeno sette giorni."""
    limit = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=MIN_AGE_DAYS)
    ready = []
    for version, moment in (package.get("time") or {}).items():
        if not re.fullmatch(r"\d+\.\d+\.\d+", version) or version not in package.get("versions", {}):
            continue
        if datetime.datetime.fromisoformat(moment.replace("Z", "+00:00")) <= limit:
            ready.append(version)
    if not ready:
        raise FontError("nessuna versione pubblicata da almeno sette giorni")
    return max(ready, key=version_key)


def download(name):
    """Pacchetto Fontsource del carattere: (variabile, versione, file)."""
    for scope in SCOPES:
        address = f"{REGISTRY_URL}/{urllib.parse.quote(f'{scope}/{name}', safe='@')}"
        try:
            package = json.loads(fetch(address).decode("utf-8"))
        except FontError as error:
            if "HTTP 404" in str(error) or "HTTP 405" in str(error):
                continue
            raise
        version = pick_version(package)
        facts = package["versions"][version]["dist"]
        data = fetch(facts["tarball"])
        algorithm, _, expected = facts["integrity"].partition("-")
        if base64.b64encode(hashlib.new(algorithm, data).digest()).decode("ascii") != expected:
            raise FontError(f"{scope}/{name}@{version}: impronta diversa da quella del registro")
        files = {}
        with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
            for member in archive.getmembers():
                base = os.path.basename(member.name)
                if member.isfile() and (base.endswith(".woff2") or base == "LICENSE"):
                    files[base] = archive.extractfile(member).read()
        return scope == SCOPES[0], version, files
    raise FontError(f"«{name}» non è su Fontsource: controlla il nome su https://fontsource.org")


def choose_file(name, variable, files, axes, italic):
    """Il file latino che contiene gli assi chiesti."""
    style = "italic" if italic else "normal"
    if variable:
        wanted = set(axes) - {"wght", "ital"}
        order = [f"{name}-latin-{next(iter(wanted))}-{style}.woff2"] if len(wanted) == 1 else []
        order += [f"{name}-latin-{label}-{style}.woff2" for label in (("full", "standard") if wanted else ("wght", "standard", "full"))]
        for candidate in order:
            if candidate in files:
                return candidate
        raise FontError(f"{name}: nessun file latino {style} con gli assi {', '.join(sorted(axes)) or 'wght'}")
    weight = axes.get("wght")
    if not weight or weight[0] != weight[1]:
        raise FontError(f"{name} non è variabile: indica il peso, per esempio {name}:wght=700")
    candidate = f"{name}-latin-{int(weight[0])}-{style}.woff2"
    if candidate not in files:
        have = sorted({part.split("-")[-2] for part in files if part.startswith(f"{name}-latin-") and "ext" not in part})
        raise FontError(f"{name}: manca il peso {int(weight[0])}; ci sono {', '.join(have)}")
    return candidate


def reserved_name(text):
    """La licenza riserva un nome, che un file modificato non può portare?"""
    head = text.split("-----------")[0]
    return bool(re.search(r"reserved font name", head, re.IGNORECASE))


def average(widths, unknown):
    return sum(widths.get(char, widths["0"] if char.isdigit() else unknown) for char in SAMPLE) / len(SAMPLE)


def slim(data, axes, role, glyphs, rename):
    """Fissa gli assi, riduce i glifi e misura la riserva."""
    from fontTools import subset
    from fontTools.ttLib import TTFont
    from fontTools.varLib import instancer

    font = TTFont(io.BytesIO(data))
    font.flavor = None
    if "fvar" in font:
        have = {axis.axisTag: (axis.minValue, axis.maxValue) for axis in font["fvar"].axes}
        unknown = set(axes) - set(have)
        if unknown:
            raise FontError(f"{role}: assi assenti {', '.join(sorted(unknown))}; ci sono {', '.join(sorted(have))}")
        limits = {}
        for tag, (low, high) in axes.items():
            floor, ceiling = have[tag]
            if low < floor or high > ceiling:
                raise FontError(f"{role}: {tag} va da {floor:g} a {ceiling:g}")
            limits[tag] = low if low == high else (low, high)
        if limits:
            # Il sottoinsieme legge le tabelle dal file: si rilegge quello fissato.
            fixed = io.BytesIO()
            instancer.instantiateVariableFont(font, limits).save(fixed)
            font = TTFont(io.BytesIO(fixed.getvalue()))
    options = subset.Options()
    options.layout_features = FEATURES
    options.name_IDs = ["*"]
    options.notdef_outline = True
    worker = subset.Subsetter(options)
    points = set()
    for part in ITALIAN_RANGE.split(","):
        low, _, high = part.strip()[2:].partition("-")
        points.update(range(int(low, 16), int(high or low, 16) + 1))
    worker.populate(unicodes=points | {ord(char) for char in glyphs})
    worker.subset(font)
    present = set(font.getBestCmap())
    missing = "".join(chr(point) for point in sorted(points | {ord(char) for char in glyphs}) if point not in present and point != 0xA0)
    if rename:
        for record in font["name"].names:
            if record.nameID in (1, 4, 6, 16):
                record.string = role.capitalize()
    em, header = font["head"].unitsPerEm, font["hhea"]
    cmap, advances = font.getBestCmap(), font["hmtx"].metrics
    own = sum(advances[cmap[ord(char)]][0] for char in SAMPLE if ord(char) in cmap) / len(SAMPLE) / em
    serif = is_serif(font)
    system = average(TIMES_WIDTHS if serif else ARIAL_WIDTHS, 1024) / SYSTEM_EM
    adjust = own / system
    metrics = {
        "serif": serif, "size": adjust * 100, "ascent": header.ascent / em / adjust * 100,
        "descent": -header.descent / em / adjust * 100, "gap": header.lineGap / em / adjust * 100,
    }
    weight = font["OS/2"].usWeightClass
    if "fvar" in font:
        for axis in font["fvar"].axes:
            if axis.axisTag == "wght":
                weight = f"{axis.minValue:g} {axis.maxValue:g}"
    font.flavor = "woff2"
    output = io.BytesIO()
    font.save(output)
    return output.getvalue(), weight, metrics, missing


def is_serif(font):
    """Le grazie si leggono dalla classificazione Panose, quando c'è."""
    panose = font["OS/2"].panose
    if panose.bFamilyType == 2 and panose.bSerifStyle:
        return 2 <= panose.bSerifStyle <= 10
    name = (font["name"].getDebugName(1) or "").lower()
    return "serif" in name and "sans" not in name


def css_block(item):
    style = "italic" if item["italic"] else "normal"
    lines = [
        f"/* {item['source']}, licenza in {os.path.basename(item['license'])} */",
        "@font-face {", f'  font-family: "{item["family"]}";', f'  src: url("{item["file"]}") format("woff2");',
        f"  font-weight: {item['weight']};", f"  font-style: {style};", "  font-display: swap;", f"  unicode-range: {item['range']};", "}",
    ]
    metrics = item.get("metrics")
    if metrics:
        names = ", ".join(f'local("{name}")' for name in FALLBACKS["serif" if metrics["serif"] else "sans"])
        lines += [
            "@font-face {", f'  font-family: "{item["family"]} riserva";', f"  src: {names};", f"  font-style: {style};",
            f"  size-adjust: {metrics['size']:.2f}%;", f"  ascent-override: {metrics['ascent']:.2f}%;",
            f"  descent-override: {metrics['descent']:.2f}%;", f"  line-gap-override: {metrics['gap']:.2f}%;", "}",
        ]
    return "\n".join(lines)


def parse_font(value):
    match = re.fullmatch(r"([a-z][a-z0-9-]*)=([a-z0-9]+(?:-[a-z0-9]+)*)(/corsivo)?(?::(.+))?", value)
    if not match:
        raise UsageError(f"«{value}» non ha la forma RUOLO=NOME[:ASSI], per esempio titolo=archivo:wdth=70,wght=800")
    axes = {}
    for part in filter(None, (match.group(4) or "").split(",")):
        item = re.fullmatch(r"([A-Za-z]{4})=(-?\d+(?:\.\d+)?)(?:\.\.(-?\d+(?:\.\d+)?))?", part.strip())
        if not item:
            raise UsageError(f"asse non valido in «{value}»: {part}")
        low = float(item.group(2))
        axes[item.group(1)] = (low, float(item.group(3)) if item.group(3) else low)
    return match.group(1), match.group(2), bool(match.group(3)), axes


def check_tools():
    try:
        import brotli  # noqa: F401
        import fontTools  # noqa: F401
    except ImportError:
        folder = os.path.join("tools", ".venv")
        python = os.path.join(folder, "Scripts" if os.name == "nt" else "bin", "python")
        raise UsageError(
            "mancano fontTools e brotli. Prepara un ambiente a parte con:\n"
            f"  python3 -m venv {folder} && {python} -m pip install fonttools brotli\n"
            f"poi rilancia lo stesso comando con {python}, oppure aggiungi --intero"
        )


def build(role, name, italic, axes, args):
    variable, version, files = download(name)
    chosen = choose_file(name, variable, files, axes, italic)
    data, license_text = files[chosen], files.get("LICENSE", b"").decode("utf-8", errors="replace")
    if not license_text:
        raise FontError(f"{name}: licenza assente nel pacchetto")
    stem = role + ("-corsivo" if italic else "")
    item = {
        "family": role.capitalize(), "italic": italic, "file": f"{stem}.woff2", "license": f"{stem}-licenza.txt",
        "source": f"{name} {version} da Fontsource", "range": ITALIAN_RANGE,
    }
    missing = ""
    if args.intero:
        weight = axes.get("wght")
        item["weight"] = "100 900" if variable and not weight else f"{weight[0]:g}" if weight[0] == weight[1] else f"{weight[0]:g} {weight[1]:g}"
    else:
        data, item["weight"], item["metrics"], missing = slim(data, axes, role, args.glifi, reserved_name(license_text))
        extra = [f"U+{ord(char):04X}" for char in dict.fromkeys(args.glifi) if not char.isspace()]
        item["range"] = ", ".join([ITALIAN_RANGE] + extra)
    return item, data, license_text, missing


def parse_args(argv):
    parser = argparse.ArgumentParser(prog=SCRIPT_NAME, add_help=False)
    parser.add_argument("caratteri", nargs="*")
    parser.add_argument("--uscita")
    parser.add_argument("--glifi", default="")
    parser.add_argument("--intero", action="store_true")
    parser.add_argument("-h", "--help", action="store_true")
    try:
        return parser.parse_args(argv)
    except SystemExit:
        raise UsageError("opzioni non valide; --help spiega l'uso")


def main(argv):
    try:
        args = parse_args(argv)
        if args.help:
            print(__doc__.strip())
            return 0
        if not args.caratteri:
            raise UsageError("manca CARATTERE")
        if not args.uscita:
            raise UsageError("manca --uscita CARTELLA")
        wanted = [parse_font(value) for value in args.caratteri]
        keys = [(role, italic) for role, _, italic, _ in wanted]
        if len(set(keys)) != len(keys):
            raise UsageError("due caratteri con lo stesso ruolo e lo stesso stile")
        if not args.intero:
            check_tools()
    except UsageError as error:
        print(f"{SCRIPT_NAME}: {error}", file=sys.stderr)
        return 2
    try:
        built = []
        for role, name, italic, axes in wanted:
            built.append(build(role, name, italic, axes, args))
        os.makedirs(args.uscita, exist_ok=True)
        for item, data, license_text, missing in built:
            cdp.write_atomic(os.path.join(args.uscita, item["file"]), data)
            cdp.write_atomic(os.path.join(args.uscita, item["license"]), license_text.encode("utf-8"))
            print(f"[ok] {item['family']}{' corsivo' if item['italic'] else ''}: {item['source']}, {len(data) / 1024:.1f} KB, peso {item['weight']}")
            if missing:
                print(f"[??] {item['family']} non ha: {missing}")
        cdp.write_atomic(os.path.join(args.uscita, "caratteri.css"), ("\n".join(css_block(item) for item, _, _, _ in built) + "\n").encode("utf-8"))
        total = sum(len(data) for _, data, _, _ in built)
        print(f"In tutto {total / 1024:.1f} KB. Nel head, per i caratteri del primo schermo:")
        for item, _, _, _ in built:
            print(f'  <link rel="preload" href="{item["file"]}" as="font" type="font/woff2" crossorigin>')
        return 0
    except FontError as error:
        print(f"[NO] {error}")
        return 1
    except OSError as error:
        print(f"{SCRIPT_NAME}: cartella d'uscita non utilizzabile: {error}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print(f"{SCRIPT_NAME}: interrotto", file=sys.stderr)
        return 130


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
