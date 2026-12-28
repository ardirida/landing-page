#!/usr/bin/env python3
"""immagini.py: trova e prepara le foto della pagina, da solo.

Perché esiste: una landing senza immagini sembra vuota, e chi la chiede spesso
non ha foto. Lo script cerca fotografie che si possono usare in un sito
commerciale, le mette in un foglio da guardare, scarica quella scelta con
autore e licenza e la taglia per telefono e computer entro un peso massimo.
Prepara allo stesso modo anche le foto date dal cliente.

Uso: python3 immagini.py [opzioni] --uscita CARTELLA RICERCA...
     python3 immagini.py [opzioni] --uscita CARTELLA --prendi ID --nome NOME
     python3 immagini.py [opzioni] --uscita CARTELLA --foto FILE --nome NOME

  --uscita CARTELLA  dove scrivere (creata se manca)
  --taglio FORMA     largo, alto o tutti: forma delle foto cercate
                     (predefinito largo)
  --quante N         candidate per ricerca, da 1 a 20 (predefinito 12)
  --prendi ID        scarica la foto con quell'identificativo, scritto nel
                     foglio e in candidate.tsv, e la prepara
  --foto FILE        prepara una foto già sul computer (JPEG, PNG, WebP, AVIF)
  --nome NOME        nome dei file da scrivere: lettere minuscole, cifre e
                     trattini (con --prendi e --foto)
  --fuoco X,Y        punto da tenere nei tagli, da 0 a 1 da sinistra e
                     dall'alto (predefinito 0.5,0.5)
  --peso T,C         chilobyte al massimo per telefono e computer
                     (predefinito 100,200)
  -h, --help         stampa questo testo ed esce con 0

RICERCA: una o due parole in inglese fra virgolette, per esempio "faucet" o
"copper pipe": gli archivi descrivono le foto in inglese, e più parole danno
meno foto. Più ricerche si fanno una dopo l'altra.

Che cosa fa: cerca nella WordPress Photo Directory, dove ogni foto è CC0 e a
piena risoluzione; se non basta aggiunge Openverse, che senza registrazione
concede dieci ricerche al giorno. Non serve nessuna chiave. Ammette solo CC0,
pubblico dominio e CC BY, che permettono uso commerciale e modifiche, e
aspetta fra le richieste. Taglia a 828x1104 px per il telefono e a 1920x1080
px per il computer, in WebP alla qualità più alta che sta nel peso.
Che cosa resta fuori: la scelta, che è di chi guarda il foglio; il controllo
delle persone ritratte e dei marchi; la versione AVIF, che fa il build.
Legge: la rete, oppure FILE. Scrive nella CARTELLA: candidate.tsv,
foglio-*.png, anteprime/, originali/, i due tagli e immagini.tsv, il registro
con autore, licenza e provenienza.
Output: una riga per ricerca o per taglio, con il testo d'attribuzione quando
la licenza lo chiede.
Codici d'uscita: 0 riuscito; 1 nessuna foto trovata, scaricamento fallito o
peso non raggiunto; 2 uso scorretto, e niente è stato scritto; 3 browser
assente, che serve per il foglio e per i tagli; 130 se interrotto.
Requisiti: Python 3.8 o successivo, senza librerie esterne; un browser; la
rete, tranne che con --foto.
Esempio: python3 immagini.py --uscita foto "faucet" "copper pipe"
"""

import argparse
import base64
import datetime
import hashlib
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.dont_write_bytecode = True  # la cartella della skill resta com'è
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cdp  # noqa: E402  (il modulo sta accanto allo script)

SCRIPT_NAME = "immagini.py"
# Le variabili servono solo alle prove del repository, con un server locale.
WORDPRESS_URL = os.environ.get("IMMAGINI_URL_WORDPRESS") or "https://wordpress.org/photos/wp-json/wp/v2/"
OPENVERSE_URL = os.environ.get("IMMAGINI_URL_OPENVERSE") or "https://api.openverse.org/v1/images/"
USER_AGENT = "landing-page-skill/1.2 (immagini.py)"
CREDIT_LICENSE = "by"
LICENSE_NAMES = {"cc0": "CC0", "pdm": "pubblico dominio", "by": "CC BY"}
LICENSE_LINKS = {"cc0": "https://creativecommons.org/publicdomain/zero/1.0/"}
# Forma della foto: nome in Openverse e classe nella WordPress Photo Directory.
SHAPES = {"largo": ("wide", "landscape"), "alto": ("tall", "portrait"), "tutti": (None, None)}
# Fonti di Openverse che consegnano copie di circa mille pixel, non l'originale.
REDUCED_SOURCES = ("rawpixel", "stocksnap")
MIN_SIDE = 1600
PAGE_SIZE = 20
PAUSE_SECONDS = 1.1
RETRY_WAIT_MAX = 60
TIMEOUT_SECONDS = 40
MAX_BYTES = 60 * 1024 * 1024
CROPS = (("telefono", 828, 1104), ("computer", 1920, 1080))
MIN_QUALITY, MAX_QUALITY = 0.30, 0.92
SIGNATURES = (
    (b"\xff\xd8\xff", "jpg", "image/jpeg"),
    (b"\x89PNG\r\n\x1a\n", "png", "image/png"),
    (b"RIFF", "webp", "image/webp"),
)
CANDIDATE_HEADER = ("ricerca", "numero", "id", "titolo", "autore", "licenza", "misura", "pagina")
REGISTER_HEADER = ("nome", "id", "titolo", "autore", "licenza", "testo_licenza", "pagina", "data", "sha256", "attribuzione")

CROP_JS = """(async ({data, type, width, height, x, y, limit, low, high}) => {
  const bytes = Uint8Array.from(atob(data), c => c.charCodeAt(0));
  const picture = await createImageBitmap(new Blob([bytes], {type}));
  const scale = Math.max(width / picture.width, height / picture.height);
  if (scale > 1) { width = Math.floor(width / scale); height = Math.floor(height / scale); }
  const ratio = width / height, wide = picture.width / picture.height > ratio;
  const cutW = wide ? picture.height * ratio : picture.width, cutH = wide ? picture.height : picture.width / ratio;
  const left = Math.min(Math.max(picture.width * x - cutW / 2, 0), picture.width - cutW);
  const top = Math.min(Math.max(picture.height * y - cutH / 2, 0), picture.height - cutH);
  let source = picture, sx = left, sy = top, sw = cutW, sh = cutH;
  while (sw / 2 > width) {
    const half = new OffscreenCanvas(Math.round(sw / 2), Math.round(sh / 2)), pen = half.getContext('2d');
    pen.imageSmoothingQuality = 'high'; pen.drawImage(source, sx, sy, sw, sh, 0, 0, half.width, half.height);
    source = half; sx = sy = 0; sw = half.width; sh = half.height;
  }
  const canvas = new OffscreenCanvas(width, height), pen = canvas.getContext('2d');
  pen.imageSmoothingQuality = 'high'; pen.drawImage(source, sx, sy, sw, sh, 0, 0, width, height);
  const encode = quality => canvas.convertToBlob({type: 'image/webp', quality});
  let best = await encode(high), quality = high;
  if (best.size > limit) {
    let from = low, to = high; best = await encode(low); quality = low;
    if (best.size <= limit) for (let i = 0; i < 7; i++) {
      const middle = (from + to) / 2, blob = await encode(middle);
      if (blob.size <= limit) { best = blob; quality = middle; from = middle; } else to = middle;
    }
  }
  const out = new Uint8Array(await best.arrayBuffer()); let text = '';
  for (let i = 0; i < out.length; i += 32768) text += String.fromCharCode(...out.subarray(i, i + 32768));
  return {image: btoa(text), size: best.size, quality, width, height, enlarged: scale > 1};
})(%s)"""


class UsageError(Exception):
    """Uso scorretto: si esce con 2 senza scrivere niente."""


class FetchError(Exception):
    """La rete o l'archivio non hanno dato ciò che serviva."""


class Client:
    """Richieste distanziate, con un solo nuovo tentativo dopo un rifiuto."""

    def __init__(self):
        self.last = 0.0

    def get(self, address, limit=MAX_BYTES):
        for attempt in (1, 2):
            time.sleep(max(0.0, self.last + PAUSE_SECONDS - time.monotonic()))
            request = urllib.request.Request(address, headers={"User-Agent": USER_AGENT, "Accept": "*/*"})
            try:
                with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
                    data = response.read(limit + 1)
                if len(data) > limit:
                    raise FetchError(f"file oltre {limit // 1024 // 1024} MB")
                return data
            except urllib.error.HTTPError as error:
                wait = error.headers.get("Retry-After", "")
                wait = int(wait) if wait.isdigit() else 30
                if error.code != 429 or attempt == 2 or wait > RETRY_WAIT_MAX:
                    raise FetchError(f"HTTP {error.code}" + (": troppe richieste, riprova fra qualche minuto" if error.code == 429 else ""))
                print(f"{SCRIPT_NAME}: l'archivio chiede di aspettare {wait} secondi", file=sys.stderr)
                time.sleep(wait)
            except (urllib.error.URLError, OSError) as error:
                raise FetchError(f"rete: {getattr(error, 'reason', error)}")
            finally:
                self.last = time.monotonic()
        raise FetchError("nessuna risposta")

    def get_json(self, address):
        try:
            return json.loads(self.get(address).decode("utf-8"))
        except ValueError:
            raise FetchError("risposta illeggibile")


def clean(value):
    """Un campo TSV non contiene tabulazioni né a capo."""
    return " ".join(str(value if value is not None else "").split())


def read_rows(path, header):
    """Righe di un registro TSV scritto da questo script, senza l'intestazione."""
    if not os.path.isfile(path):
        return []
    with open(path, encoding="utf-8") as handle:
        lines = handle.read().splitlines()
    if not lines or lines[0] != "\t".join(header):
        raise UsageError(f"{path} non è un registro di {SCRIPT_NAME}: spostalo e rilancia")
    return [tuple(line.split("\t")) for line in lines[1:] if line]


def write_rows(path, header, rows):
    text = "\n".join("\t".join(clean(field) for field in row) for row in (header, *rows)) + "\n"
    cdp.write_atomic(path, text.encode("utf-8"))


def plain(text):
    """Testo di un campo HTML: senza marcatori e con le entità sciolte."""
    return clean(html.unescape(re.sub(r"<[^>]+>", " ", text or "")))


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "ricerca"


def search_wordpress(client, query, shape, wanted):
    """Foto della WordPress Photo Directory, tutte CC0."""
    params = {
        "search": query, "per_page": 2 * wanted, "orderby": "relevance",
        "_fields": "id,title,link,class_list,photo-thumbnail-url",
    }
    found = []
    for item in client.get_json(f"{WORDPRESS_URL}photos?{urllib.parse.urlencode(params)}"):
        wide = SHAPES[shape][1]
        if wide and f"photo_orientation-{wide}" not in (item.get("class_list") or []):
            continue
        found.append({
            "id": f"wp-{item['id']}", "title": plain((item.get("title") or {}).get("rendered")), "creator": "", "license": "cc0",
            "size": "", "page": item.get("link"), "thumbnail": item.get("photo-thumbnail-url"),
        })
    return found[:wanted]


def search_openverse(client, query, shape, wanted):
    """Foto di Openverse a piena risoluzione, prima quelle senza obbligo di firma."""
    params = {
        "q": query, "license": ",".join(LICENSE_NAMES), "size": "large", "page_size": PAGE_SIZE, "mature": "false",
        "excluded_source": ",".join(REDUCED_SOURCES),
    }
    if SHAPES[shape][0]:
        params["aspect_ratio"] = SHAPES[shape][0]
    found = []
    for item in client.get_json(f"{OPENVERSE_URL}?{urllib.parse.urlencode(params)}").get("results") or []:
        width, height = item.get("width") or 0, item.get("height") or 0
        if item.get("license") in LICENSE_NAMES and item.get("source") not in REDUCED_SOURCES and max(width, height) >= MIN_SIDE:
            found.append({
                "id": f"ov-{item['id']}", "title": item.get("title"), "creator": item.get("creator"), "license": item["license"],
                "size": f"{width}x{height}", "page": item.get("foreign_landing_url"), "thumbnail": item.get("thumbnail") or item.get("url"),
            })
    found.sort(key=lambda item: item["license"] == CREDIT_LICENSE)
    return found[:wanted]


def search(client, query, shape, wanted):
    """Le due fonti in ordine; una che non risponde non ferma l'altra."""
    found = []
    for name, source in (("WordPress Photo Directory", search_wordpress), ("Openverse", search_openverse)):
        if len(found) >= wanted:
            break
        try:
            found += source(client, query, shape, wanted - len(found))
        except FetchError as error:
            print(f"[??] {query}, {name}: {error}")
    return found


def candidates(args):
    """Cerca, scarica le anteprime e compone un foglio per ricerca."""
    client, rows, sheets, empty = Client(), [], [], 0
    previews = os.path.join(args.uscita, "anteprime")
    os.makedirs(previews, exist_ok=True)
    with cdp.Browser() as browser:
        for query in args.ricerche:
            items = search(client, query, args.taglio, args.quante)
            pictures = []
            for number, item in enumerate(items, 1):
                rows.append((query, number, item["id"], item["title"], item["creator"], LICENSE_NAMES[item["license"]], item["size"], item["page"]))
                path = os.path.join(previews, f"{item['id']}.img")
                if not (os.path.isfile(path) and os.path.getsize(path)):
                    try:
                        cdp.write_atomic(path, client.get(item["thumbnail"]))
                    except FetchError as error:
                        print(f"[??] anteprima {number} di «{query}» non scaricata: {error}")
                        continue
                pictures.append((f"{number}. {item['id'][:11]} {LICENSE_NAMES[item['license']]} {item['size']}".strip(), path))
            if not pictures:
                print(f"[NO] {query}: nessuna foto adatta; prova parole più semplici, o il materiale invece del luogo")
                empty += 1
                continue
            sheet = os.path.join(args.uscita, f"foglio-{slug(query)}.png")
            cdp.contact_sheet(browser, pictures, sheet, 375, 4)
            sheets.append(sheet)
            print(f"[ok] {query}: {len(pictures)} foto")
    if rows:
        path = os.path.join(args.uscita, "candidate.tsv")
        fresh = set(args.ricerche)
        kept = [row for row in read_rows(path, CANDIDATE_HEADER) if row[0] not in fresh]
        write_rows(path, CANDIDATE_HEADER, kept + rows)
    if sheets:
        print("Da guardare:")
        for path in sheets:
            print(f"  {path}")
        print(f"Poi: python3 {SCRIPT_NAME} --uscita {args.uscita} --prendi ID --nome NOME (gli ID interi sono in candidate.tsv)")
    return 1 if empty else 0


def image_type(data):
    for signature, extension, mime in SIGNATURES:
        if data.startswith(signature) and (extension != "webp" or data[8:12] == b"WEBP"):
            return extension, mime
    if data[4:12] in (b"ftypavif", b"ftypavis"):
        return "avif", "image/avif"
    return None


def crop_all(data, mime, name, focus, limits, folder):
    """I due tagli in WebP; restituisce True se tutti stanno nel peso."""
    fits = True
    encoded = base64.b64encode(data).decode("ascii")
    with cdp.Browser() as browser:
        page = browser.new_page()
        for (label, width, height), kilobytes in zip(CROPS, limits):
            result = page.evaluate(CROP_JS % json.dumps({
                "data": encoded, "type": mime, "width": width, "height": height, "x": focus[0], "y": focus[1],
                "limit": kilobytes * 1024, "low": MIN_QUALITY, "high": MAX_QUALITY,
            }))
            path = os.path.join(folder, f"{name}-{label}.webp")
            cdp.write_atomic(path, base64.b64decode(result["image"]))
            size = f"{path}, {result['width']}x{result['height']} px, {result['size'] / 1024:.0f} KB, qualità {result['quality'] * 100:.0f}"
            if result["size"] > kilobytes * 1024:
                fits = False
                print(f"[NO] {size}: oltre {kilobytes} KB anche alla qualità minima; scegli una foto con meno dettagli o alza --peso")
            elif result["enlarged"]:
                print(f"[??] {size}: la foto è più piccola del taglio, che resta alla sua misura")
            else:
                print(f"[ok] {size}")
    return fits


def store_original(data, extension, name, folder):
    originals = os.path.join(folder, "originali")
    os.makedirs(originals, exist_ok=True)
    path = os.path.join(originals, f"{name}.{extension}")
    cdp.write_atomic(path, data)
    return path


def register(folder, row):
    """Una riga per nome: rilanciato sulla stessa foto, il registro non cresce."""
    path = os.path.join(folder, "immagini.tsv")
    rows = [item for item in read_rows(path, REGISTER_HEADER) if item[0] != row[0]]
    write_rows(path, REGISTER_HEADER, sorted(rows + [tuple(clean(field) for field in row)]))


def known_original(folder, name, identifier):
    """L'originale già scaricato con lo stesso nome e identificativo, se intatto."""
    for row in read_rows(os.path.join(folder, "immagini.tsv"), REGISTER_HEADER):
        if row[0] == name and row[1] == identifier:
            for extension in ("jpg", "png", "webp", "avif"):
                path = os.path.join(folder, "originali", f"{name}.{extension}")
                if os.path.isfile(path):
                    with open(path, "rb") as handle:
                        data = handle.read()
                    if hashlib.sha256(data).hexdigest() == row[8]:
                        return data, row
    return None, None


def original_facts(client, identifier):
    """Indirizzo dell'originale e dati per il registro, dalla fonte della foto."""
    source, _, number = identifier.partition("-")
    if source == "wp":
        photo = client.get_json(f"{WORDPRESS_URL}photos/{number}?_fields=title,link,featured_media")
        media = client.get_json(f"{WORDPRESS_URL}media/{int(photo['featured_media'])}?_fields=source_url")
        return media["source_url"], {
            "title": plain((photo.get("title") or {}).get("rendered")), "creator": "", "license": "cc0", "version": "1.0",
            "link": LICENSE_LINKS["cc0"], "page": photo.get("link"),
        }
    item = client.get_json(f"{OPENVERSE_URL}{number}/")
    return item["url"], {
        "title": item.get("title"), "creator": item.get("creator"), "license": item.get("license"), "version": item.get("license_version") or "",
        "link": item.get("license_url"), "page": item.get("foreign_landing_url"),
    }


def credit(facts):
    """Il testo che una licenza CC BY obbliga a scrivere; vuoto per le altre."""
    if facts["license"] != CREDIT_LICENSE:
        return ""
    return f"Foto: {clean(facts['title']) or 'senza titolo'}, di {clean(facts['creator']) or 'autore non indicato'}, licenza CC BY {facts['version']}".strip()


def take(args):
    data, row = known_original(args.uscita, args.nome, args.prendi)
    if data:
        print(f"[--] originale già scaricato: {args.nome}")
    else:
        client = Client()
        try:
            address, facts = original_facts(client, args.prendi)
            if facts["license"] not in LICENSE_NAMES:
                print(f"[NO] licenza {facts['license']} non ammessa: vieta l'uso commerciale o le modifiche")
                return 1
            data = client.get(address)
        except (FetchError, KeyError, TypeError, ValueError) as error:
            print(f"[NO] {args.prendi}: {error}")
            return 1
        kind = image_type(data)
        if not kind:
            print(f"[NO] {args.prendi}: il file scaricato non è una foto JPEG, PNG, WebP o AVIF")
            return 1
        os.makedirs(args.uscita, exist_ok=True)
        store_original(data, kind[0], args.nome, args.uscita)
        row = tuple(clean(field) for field in (
            args.nome, args.prendi, facts["title"], facts["creator"], f"{LICENSE_NAMES[facts['license']]} {facts['version']}", facts["link"],
            facts["page"], datetime.date.today().isoformat(), hashlib.sha256(data).hexdigest(), credit(facts),
        ))
        register(args.uscita, row)
    fits = crop_all(data, image_type(data)[1], args.nome, args.fuoco, args.peso, args.uscita)
    if row[9]:
        print(f"Da scrivere nella pagina, accanto alla foto o nel piè di pagina: {row[9]} ({row[5]})")
    return 0 if fits else 1


def prepare(args):
    with open(args.foto, "rb") as handle:
        data = handle.read(MAX_BYTES + 1)
    kind = image_type(data)
    if not kind or len(data) > MAX_BYTES:
        raise UsageError(f"{args.foto} non è una foto JPEG, PNG, WebP o AVIF entro {MAX_BYTES // 1024 // 1024} MB")
    os.makedirs(args.uscita, exist_ok=True)
    register(args.uscita, (args.nome, "", "foto del cliente", "", "diritti del cliente da confermare", "", "",
                           datetime.date.today().isoformat(), hashlib.sha256(data).hexdigest(), ""))
    return 0 if crop_all(data, kind[1], args.nome, args.fuoco, args.peso, args.uscita) else 1


def pair(value, kind, option, low, high):
    parts = value.split(",")
    try:
        numbers = tuple(kind(part) for part in parts)
    except ValueError:
        numbers = ()
    if len(numbers) != 2 or not all(low <= number <= high for number in numbers):
        raise UsageError(f"{option}: due numeri fra {low} e {high} separati da una virgola")
    return numbers


def parse_args(argv):
    parser = argparse.ArgumentParser(prog=SCRIPT_NAME, add_help=False)
    parser.add_argument("ricerche", nargs="*")
    parser.add_argument("--uscita")
    parser.add_argument("--taglio", default="largo")
    parser.add_argument("--quante", type=int, default=12)
    parser.add_argument("--prendi")
    parser.add_argument("--foto")
    parser.add_argument("--nome")
    parser.add_argument("--fuoco", default="0.5,0.5")
    parser.add_argument("--peso", default="100,200")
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
        modes = [bool(args.ricerche), bool(args.prendi), bool(args.foto)]
        if sum(modes) != 1:
            raise UsageError("serve una sola fra RICERCA, --prendi e --foto")
        if not args.uscita:
            raise UsageError("manca --uscita CARTELLA")
        if args.taglio not in SHAPES:
            raise UsageError(f"--taglio: ammessi {', '.join(SHAPES)}")
        if not 1 <= args.quante <= PAGE_SIZE:
            raise UsageError(f"--quante: da 1 a {PAGE_SIZE}")
        if not args.ricerche and not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", args.nome or ""):
            raise UsageError("--nome: lettere minuscole, cifre e trattini, per esempio primo-schermo")
        if args.prendi and not re.fullmatch(r"wp-\d{1,12}|ov-[0-9a-f-]{36}", args.prendi):
            raise UsageError("--prendi: serve l'identificativo intero, da candidate.tsv")
        if args.foto and not os.path.isfile(args.foto):
            raise UsageError(f"foto non trovata: {args.foto}")
        args.fuoco = pair(args.fuoco, float, "--fuoco", 0, 1)
        args.peso = pair(args.peso, int, "--peso", 10, 2000)
        if not cdp.find_browsers():
            print(f"{SCRIPT_NAME}: {cdp.MISSING_BROWSER}", file=sys.stderr)
            return 3
        if args.ricerche:
            os.makedirs(args.uscita, exist_ok=True)
            return candidates(args)
        return take(args) if args.prendi else prepare(args)
    except UsageError as error:
        print(f"{SCRIPT_NAME}: {error}", file=sys.stderr)
        return 2
    except cdp.BrowserError as error:
        print(f"{SCRIPT_NAME}: {error}", file=sys.stderr)
        return 3
    except OSError as error:
        print(f"{SCRIPT_NAME}: file o cartella non utilizzabile: {error}", file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        print(f"{SCRIPT_NAME}: interrotto; ciò che è già scritto resta nella cartella", file=sys.stderr)
        return 130


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
