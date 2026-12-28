#!/usr/bin/env python3
"""logo.py: compone un logotipo in tracciati da un carattere vero.

Perché esiste: le lettere disegnate a mano libera in SVG vengono storte, e
quelle accostate a occhio si toccano. Lo script prende i contorni e la
spaziatura dal carattere, cioè dal suo disegnatore, e lascia a chi progetta
l'unico intervento che rende il logo di quell'attività.

Uso: python3 logo.py [opzioni] --testo NOME --carattere FILE --uscita FILE.svg

  --testo NOME       il nome; una barra / lo divide su più righe
  --carattere FILE   file .woff2, .ttf o .otf con la licenza per un logo, per
                     esempio uno scritto da caratteri.py
  --uscita FILE.svg  il logo da scrivere (si sostituisce)
  --assi ELENCO      per un carattere variabile, per esempio wght=600
  --spaziatura N     spazio in più o in meno fra le lettere, in em, da -0.1 a
                     0.5 (predefinito -0.01)
  --giustifica       porta tutte le righe alla larghezza della prima
  --targa            scava il nome in un rettangolo pieno
  --titolo TESTO     nome della proposta, per il foglio e per la scelta
  --motivo TESTO     perché è il logo di questa attività, in una frase
  -h, --help         stampa questo testo ed esce con 0

Che cosa fa: chiede al browser la posizione di ogni lettera, con la crenatura
del carattere, e scrive un tracciato per lettera (attributo data-lettera), nel
colore ereditato (currentColor), così vale su fondo chiaro e scuro. L'asta e
le altezze stampate servono a disegnare un intervento dello stesso spessore.
Che cosa resta fuori: l'intervento, che si fa dopo su una lettera sola; la
ricerca di marchi simili.
Legge: il carattere. Scrive: solo il FILE.svg.
Output: misure del logo e del carattere, in millesimi del corpo.
Codici d'uscita: 0 riuscito; 1 il carattere non ha una lettera del nome; 2 uso
scorretto o strumenti mancanti, e niente è stato scritto; 3 browser assente o
che non risponde.
Requisiti: Python 3.8 o successivo; un browser; fontTools e brotli (il comando
per installarli lo stampa lo script).
Esempio: python3 logo.py --testo Mella --carattere brand/titolo.woff2 --assi wght=600 --uscita brand/proposte/1.svg
"""

import argparse
import base64
import html
import json
import os
import re
import sys

sys.dont_write_bytecode = True  # la cartella della skill resta com'è
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import caratteri  # noqa: E402  (i moduli stanno accanto allo script)
import cdp  # noqa: E402

SCRIPT_NAME = "logo.py"
BODY = 1000
# Distanza fra le righe e margine della targa, in parti dell'altezza delle maiuscole.
LINE_GAP, PLATE_MARGIN, PLATE_CORNER = 0.20, 0.30, 0.16

MEASURE_JS = """(async ({font, lines, axes, spacing}) => {
  const face = new FontFace('logo', 'url(data:font/woff2;base64,' + font + ')'); await face.load(); document.fonts.add(face);
  const style = 'position:absolute;white-space:pre;font:%dpx logo;font-kerning:normal;font-feature-settings:"liga" 0,"clig" 0,"calt" 0;letter-spacing:' + spacing + 'em;font-variation-settings:' + (axes || 'normal');
  const places = lines.map(line => { const span = document.createElement('span'); span.style.cssText = style; span.textContent = line; document.body.append(span); const start = span.getBoundingClientRect().left, text = span.firstChild;
    return [...line].map((_, i) => { const range = document.createRange(); range.setStart(text, i); range.setEnd(text, i + 1); return range.getBoundingClientRect().left - start; }); });
  const canvas = document.createElement('canvas'); canvas.width = canvas.height = %d; canvas.style.fontVariationSettings = axes || 'normal'; document.body.append(canvas);
  return places;
})(%%s)""" % (BODY, BODY)


class UsageError(Exception):
    """Uso scorretto o strumenti mancanti: si esce con 2 senza scrivere niente."""


class MissingLetter(Exception):
    """Il carattere non ha una lettera del nome."""


def parse_axes(value):
    axes = {}
    for part in filter(None, (item.strip() for item in value.split(","))):
        match = re.fullmatch(r"([A-Za-z]{4})=(-?\d+(?:\.\d+)?)", part)
        if not match:
            raise UsageError(f"--assi: «{part}» non ha la forma wght=600")
        axes[match.group(1)] = float(match.group(2))
    return axes


def crossings(glyphs, name, height):
    """Ascisse in cui il contorno del glifo attraversa una quota."""
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    pen = DecomposingRecordingPen(glyphs)
    glyphs[name].draw(pen)
    points, start, last, found = [], None, None, []

    def curve(controls, steps=16):
        for index in range(1, steps + 1):
            t, layer = index / steps, list(controls)
            while len(layer) > 1:
                layer = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for a, b in zip(layer, layer[1:])]
            yield layer[0]

    for operation, args in pen.value:
        if operation == "moveTo":
            start = last = args[0]
        elif operation == "lineTo":
            points.append((last, args[0]))
            last = args[0]
        elif operation == "curveTo":
            for point in curve([last, *args]):
                points.append((last, point))
                last = point
        elif operation == "qCurveTo":
            off, end = list(args[:-1]), args[-1]
            for index, control in enumerate(off):
                stop = end if index == len(off) - 1 else ((control[0] + off[index + 1][0]) / 2, (control[1] + off[index + 1][1]) / 2)
                for point in curve([last, control, stop]):
                    points.append((last, point))
                    last = point
        elif operation in ("closePath", "endPath") and last != start:
            points.append((last, start))
    for (x1, y1), (x2, y2) in points:
        if (y1 <= height < y2) or (y2 <= height < y1):
            found.append(x1 + (x2 - x1) * (height - y1) / (y2 - y1))
    return sorted(found)


def outline_line(font, glyphs, text, places, scale):
    """Tracciati di una riga e suo ingombro, con la base a y = 0 e y verso il basso."""
    from fontTools.pens.boundsPen import BoundsPen
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    table, bounds, letters = font.getBestCmap(), BoundsPen(glyphs), []
    for letter, place in zip(text, places):
        if letter.isspace():
            continue
        if ord(letter) not in table:
            raise MissingLetter(f"il carattere non ha «{letter}»")
        pen, matrix = SVGPathPen(glyphs, ntos=lambda value: f"{value:.1f}".rstrip("0").rstrip(".")), (scale, 0, 0, -scale, place, 0)
        glyphs[table[ord(letter)]].draw(TransformPen(pen, matrix))
        glyphs[table[ord(letter)]].draw(TransformPen(bounds, matrix))
        letters.append((letter, pen.getCommands()))
    return letters, bounds.bounds


def compose(lines, capital, justify, plate):
    """Mette in colonna le righe; restituisce il corpo dell'SVG e le sue misure."""
    width = lines[0][1][2] - lines[0][1][0]
    margin = capital * PLATE_MARGIN if plate else 0
    parts, top, right = [], margin, 0
    for letters, (left, high, end, low) in lines:
        scale = width / (end - left) if justify else 1
        shift = f"translate({margin - left * scale:.1f} {top - high * scale:.1f})" + (f" scale({scale:.4f})" if scale != 1 else "")
        paths = "".join(f'<path data-lettera="{html.escape(letter)}" d="{path}"/>' for letter, path in letters)
        parts.append(f'<g transform="{shift}">{paths}</g>')
        top += (low - high) * scale + capital * LINE_GAP
        right = max(right, (end - left) * scale)
    total_width, total_height = right + margin * 2, top - capital * LINE_GAP + margin
    body = "".join(parts)
    if plate:
        size = f'width="{total_width:.1f}" height="{total_height:.1f}"'
        body = (
            f'<mask id="nome"><rect {size} fill="#fff"/><g fill="#000">{body}</g></mask>'
            f'<rect {size} rx="{capital * PLATE_CORNER:.1f}" mask="url(#nome)"/>'
        )
    return body, total_width, total_height


def parse_args(argv):
    parser = argparse.ArgumentParser(prog=SCRIPT_NAME, add_help=False)
    parser.add_argument("--testo")
    parser.add_argument("--carattere")
    parser.add_argument("--uscita")
    parser.add_argument("--assi", default="")
    parser.add_argument("--spaziatura", type=float, default=-0.01)
    parser.add_argument("--giustifica", action="store_true")
    parser.add_argument("--targa", action="store_true")
    parser.add_argument("--titolo", default="")
    parser.add_argument("--motivo", default="")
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
        lines = [line.strip() for line in (args.testo or "").split("/") if line.strip()]
        if not lines:
            raise UsageError("manca --testo NOME")
        if not args.carattere or not os.path.isfile(args.carattere):
            raise UsageError(f"--carattere: file non trovato: {args.carattere}")
        if not (args.uscita or "").lower().endswith(".svg"):
            raise UsageError("--uscita: serve un file .svg")
        if not -0.1 <= args.spaziatura <= 0.5:
            raise UsageError("--spaziatura: da -0.1 a 0.5")
        axes = parse_axes(args.assi)
        try:
            caratteri.check_tools()
        except caratteri.UsageError as error:
            raise UsageError(str(error).replace(", oppure aggiungi --intero", ""))
        from fontTools.ttLib import TTFont
        try:
            font = TTFont(args.carattere)
        except Exception as error:  # fontTools ha un tipo d'errore per ogni formato rovinato
            raise UsageError(f"{args.carattere} non è un carattere leggibile: {error}")
        have = {axis.axisTag: (axis.minValue, axis.maxValue) for axis in font["fvar"].axes} if "fvar" in font else {}
        for tag, value in axes.items():
            if tag not in have or not have[tag][0] <= value <= have[tag][1]:
                raise UsageError(f"--assi: {tag}={value:g} non è fra quelli del carattere: " + (", ".join(f"{key} da {low:g} a {high:g}" for key, (low, high) in have.items()) or "nessuno"))
    except UsageError as error:
        print(f"{SCRIPT_NAME}: {error}", file=sys.stderr)
        return 2
    try:
        with open(args.carattere, "rb") as handle:
            data = base64.b64encode(handle.read()).decode("ascii")
        with cdp.Browser() as browser:
            places = browser.new_page().evaluate(MEASURE_JS % json.dumps({
                "font": data, "lines": lines, "axes": ", ".join(f'"{tag}" {value:g}' for tag, value in axes.items()), "spacing": args.spaziatura,
            }))
        em = font["head"].unitsPerEm
        scale, glyphs = BODY / em, font.getGlyphSet(location=axes) if axes else font.getGlyphSet()
        drawn = [outline_line(font, glyphs, text, place, scale) for text, place in zip(lines, places)]
        capital = (getattr(font["OS/2"], "sCapHeight", 0) or em * 0.7) * scale
        small = (getattr(font["OS/2"], "sxHeight", 0) or em * 0.5) * scale
        body, width, height = compose(drawn, capital, args.giustifica, args.targa)
        words = html.escape(args.titolo or " ".join(lines))
        reason = f"<desc>{html.escape(args.motivo)}</desc>" if args.motivo else ""
        document = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width:.0f} {height:.0f}" fill="currentColor"><title>{words}</title>{reason}{body}</svg>\n'
        os.makedirs(os.path.dirname(os.path.abspath(args.uscita)), exist_ok=True)
        cdp.write_atomic(args.uscita, document.encode("utf-8"))
        table = font.getBestCmap()
        stem = next((sides for letter in "lI" if ord(letter) in table for sides in [crossings(glyphs, table[ord(letter)], small / scale * 0.5)] if len(sides) >= 2), None)
        measure = f", asta {(stem[1] - stem[0]) * scale:.0f}" if stem else ""
        print(f"[ok] {args.uscita}: {width:.0f}x{height:.0f}, maiuscole {capital:.0f}, minuscole {small:.0f}{measure}")
        return 0
    except MissingLetter as error:
        print(f"[NO] {error}")
        return 1
    except cdp.BrowserError as error:
        print(f"{SCRIPT_NAME}: {error}", file=sys.stderr)
        return 3
    except OSError as error:
        print(f"{SCRIPT_NAME}: file non utilizzabile: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
