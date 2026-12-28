#!/usr/bin/env python3
"""schermate.py: fotografa le pagine per la revisione visiva e per la scelta.

Perché esiste: il codice non dice com'è una pagina, e una schermata intera
rimpicciolita non si legge. Lo script guarda la pagina come la vede chi la
visita, uno schermo alla volta, e raccoglie gli schermi in fogli leggibili.
Usa il Chrome, Chromium o Edge già installato: niente da aggiungere.

Uso: python3 schermate.py [opzioni] --uscita CARTELLA PAGINA...

  --uscita CARTELLA  dove scrivere immagini e fogli (creata se manca; i file
                     con lo stesso nome si sostituiscono uno alla volta)
  --larghezze ELENCO misure LARGHEZZAxALTEZZA separate da virgole
                     (predefinito 390x844,768x1024,1440x900,1920x1080,
                     2560x1300)
  --temi ELENCO      chiaro, scuro o chiaro,scuro (predefinito tutti e due)
  --primo-schermo    solo il primo schermo di ogni pagina; con più pagine un
                     foglio le mette a confronto
  --fotogrammi       anche l'arrivo a 0, 100, 200, 400 e 800 ms e lo
                     scorrimento a passi di un terzo di schermo, a 390 e 1440
  --contrasto        misura il contrasto di ogni testo sul fondo vero, foto,
                     gradienti e vetro compresi
  --loghi CARTELLA   foglio dei loghi .svg della cartella: su chiaro, su
                     scuro, a 32 e a 16 px; si può usare senza PAGINA
  --scelta           scrive anche scelta.html, un file solo con cui la persona
                     sceglie fra le varianti e i loghi (vale --primo-schermo)
  --massimo N        schermi al massimo per pagina e misura (predefinito 14)
  -h, --help         stampa questo testo ed esce con 0

PAGINA: un indirizzo http o https, oppure il percorso di un file .html. Nome e
descrizione della variante in scelta.html vengono da title e meta description
della pagina; quelli di un logo da title e desc del file .svg.

Che cosa fa: apre ogni pagina a ogni misura e in ogni tema, porta alla fine le
animazioni a tempo, scorre di uno schermo alla volta e salva. Segnala testo
che esce dallo schermo o dal suo riquadro, scorrimento orizzontale, immagini
non caricate ed errori in console.
Che cosa resta fuori: il giudizio, che è di chi guarda; Firefox e Safari.
Legge: le pagine e i loghi; la variabile CHROME_PATH, se c'è. Scrive: solo
nella CARTELLA.
Output: una riga [ok] o [NO] per pagina, misura e tema, i fogli da guardare e
il resoconto.
Codici d'uscita: 0 nessun difetto segnalato; 1 almeno uno; 2 uso scorretto, e
niente è stato scritto; 3 browser assente o che non risponde; 130 se
interrotto.
Requisiti: Python 3.8 o successivo, senza librerie esterne; un browser.
Esempio: python3 schermate.py --uscita schermate dist/index.html
"""

import argparse
import base64
import html
import math
import os
import re
import sys
import urllib.parse
import xml.etree.ElementTree

sys.dont_write_bytecode = True  # la cartella della skill resta com'è
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cdp  # noqa: E402  (il modulo sta accanto allo script)

SCRIPT_NAME = "schermate.py"
DEFAULT_SIZES = "390x844,768x1024,1440x900,1920x1080,2560x1300"
THEMES = {"chiaro": False, "scuro": True}
ARRIVAL_MS = (0, 100, 200, 400, 800)
FRAME_WIDTHS = (390, 1440)
MAX_FRAMES = 40
# Quota di punti sotto soglia oltre la quale un testo è un difetto: sotto, sono
# bordi di una foto che nessuno nota.
LOW_CONTRAST_SHARE = 0.01
SHEET_GAP = 10
CAPTION_HEIGHT = 27
LOGO_LIGHT, LOGO_DARK = "#ffffff", "#0f1513"

SETTLE_JS = """(async () => {
  const frame = () => new Promise(done => requestAnimationFrame(() => requestAnimationFrame(done)));
  await frame();
  await new Promise(done => setTimeout(done, 120));
  for (const animation of document.getAnimations()) {
    if (animation.timeline !== document.timeline) continue;
    const timing = animation.effect && animation.effect.getComputedTiming();
    if (timing && Number.isFinite(timing.endTime)) { try { animation.finish(); } catch { animation.cancel(); } }
    else animation.pause();
  }
  const seen = [...document.images].filter(image => {
    const box = image.getBoundingClientRect();
    return box.bottom > 0 && box.top < innerHeight && image.getAttribute('src');
  });
  await Promise.race([Promise.all(seen.map(image => image.decode().catch(() => 0))), new Promise(done => setTimeout(done, 8000))]);
  await frame();
  return true;
})()"""

SCROLL_JS = "scrollTo({top: %d, behavior: 'instant'})"

INSPECT_JS = """(() => {
  const name = node => node.tagName.toLowerCase() + (node.id ? '#' + node.id : '') + [...node.classList].slice(0, 2).map(c => '.' + c).join('');
  const width = document.documentElement.clientWidth, cut = [], clipped = [];
  const frame = node => { for (let p = node.parentElement; p && p !== document.body; p = p.parentElement) { const s = getComputedStyle(p); if (/hidden|clip/.test(s.overflowX + s.overflowY)) return p; } return null; };
  const scrolls = node => { for (let p = node.parentElement; p; p = p.parentElement) { const o = getComputedStyle(p).overflowX; if (o === 'auto' || o === 'scroll') return true; } return false; };
  for (const node of document.body.querySelectorAll('*')) {
    if (![...node.childNodes].some(child => child.nodeType === 3 && child.data.trim())) continue;
    if (!node.checkVisibility({opacityProperty: true, visibilityProperty: true}) || node.closest('.visually-hidden')) continue;
    const range = document.createRange(); range.selectNodeContents(node);
    const box = range.getBoundingClientRect();
    if (box.width < 2 || box.right <= 0 || box.left >= width || scrolls(node)) continue;
    const label = name(node) + ' "' + node.textContent.trim().slice(0, 30) + '"', around = frame(node);
    if (box.right > width + 1 || box.left < -1) cut.push(label);
    else if (around && box.width > 3) { const b = around.getBoundingClientRect(); if (b.width > 3 && (box.right > b.right + 2 || box.left < b.left - 2 || (box.bottom > b.bottom + box.height * .3 && box.top < b.bottom))) clipped.push(label); }
  }
  return {
    height: document.documentElement.scrollHeight,
    sideways: document.documentElement.scrollWidth - width,
    cut: cut.slice(0, 4), clipped: clipped.slice(0, 4),
    broken: [...document.images].filter(i => i.complete && !i.naturalWidth && i.getAttribute('src')).map(i => i.getAttribute('src').slice(0, 80)),
    title: document.title,
    description: (document.querySelector('meta[name=description]') || {}).content || ''
  };
})()"""

# Testi visibili nello schermo, con colore, soglia WCAG e rettangoli.
TEXTS_JS = """(() => {
  const found = [];
  for (const node of document.body.querySelectorAll('*')) {
    const texts = [...node.childNodes].filter(child => child.nodeType === 3 && child.data.trim());
    if (!texts.length || !node.checkVisibility({opacityProperty: true, visibilityProperty: true})) continue;
    if (node.closest('[aria-hidden="true"],:disabled,[aria-disabled="true"]')) continue;
    const style = getComputedStyle(node), size = parseFloat(style.fontSize), weight = parseInt(style.fontWeight);
    if (style.webkitTextFillColor !== style.color) continue;
    const boxes = texts.flatMap(text => { const range = document.createRange(); range.selectNodeContents(text); return [...range.getClientRects()]; })
      .filter(b => b.width > 3 && b.height > 3 && b.top >= 0 && b.bottom <= innerHeight && b.left >= 0 && b.right <= innerWidth)
      .filter(b => [[.5, .5], [.02, .5], [.98, .5], [.5, .03], [.5, .97]].every(([x, y]) => { const top = document.elementFromPoint(b.left + b.width * x, b.top + b.height * y); return top && (node === top || node.contains(top) || top.contains(node)); }))
      .map(b => [b.left + 1, b.top + 2, b.width - 2, b.height - 4].map(Math.round)).filter(b => b[2] > 2 && b[3] > 2);
    if (boxes.length) found.push({text: node.textContent.trim().slice(0, 40), color: style.color, limit: size >= 24 || (size >= 18.66 && weight >= 700) ? 3 : 4.5, boxes});
  }
  return found;
})()"""
HIDE_TEXT_JS = """(() => { const style = document.createElement('style'); style.id = 'landing-senza-testo';
  style.textContent = '*,*::before,*::after{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important;text-decoration-color:transparent!important;transition:none!important;caret-color:transparent!important}';
  document.head.append(style); return true; })()"""
SHOW_TEXT_JS = "document.getElementById('landing-senza-testo').remove()"
CONTRAST_JS = """(async ({image, texts}) => {
  const picture = new Image(); picture.src = 'data:image/png;base64,' + image; await picture.decode();
  const canvas = new OffscreenCanvas(picture.width, picture.height), context = canvas.getContext('2d', {willReadFrequently: true});
  context.drawImage(picture, 0, 0);
  const linear = Array.from({length: 256}, (_, v) => (v /= 255) <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4);
  const light = (r, g, b) => 0.2126 * linear[r] + 0.7152 * linear[g] + 0.0722 * linear[b];
  const probe = new OffscreenCanvas(1, 1).getContext('2d', {willReadFrequently: true});
  const low = [];
  for (const {text, color, limit, boxes} of texts) {
    let worst = 21, under = 0, total = 0;
    for (const [x, y, width, height] of boxes) {
      const {data} = context.getImageData(x, y, width, height);
      for (let i = 0; i < data.length; i += 4) {
        probe.fillStyle = color;
        const back = light(data[i], data[i + 1], data[i + 2]);
        if (i === 0) { probe.clearRect(0, 0, 1, 1); probe.fillRect(0, 0, 1, 1); var ink = probe.getImageData(0, 0, 1, 1).data; }
        const alpha = ink[3] / 255, mix = k => Math.round(ink[k] * alpha + data[i + k] * (1 - alpha));
        const front = light(mix(0), mix(1), mix(2));
        const ratio = (Math.max(front, back) + 0.05) / (Math.min(front, back) + 0.05);
        if (ratio < worst) worst = ratio;
        if (ratio < limit) under++;
        total++;
      }
    }
    if (total && under / total > %s) low.push({text, limit, worst, share: under / total});
  }
  return low;
})(%s)"""


class UsageError(Exception):
    """Uso scorretto: si esce con 2 senza scrivere niente."""


def parse_sizes(value):
    sizes = []
    for item in filter(None, (part.strip() for part in value.split(","))):
        match = re.fullmatch(r"(\d{3,4})x(\d{3,4})", item)
        if not match:
            raise UsageError(f"--larghezze: «{item}» non ha la forma LARGHEZZAxALTEZZA, per esempio 390x844")
        sizes.append((int(match.group(1)), int(match.group(2))))
    if not sizes:
        raise UsageError("--larghezze vuoto")
    return list(dict.fromkeys(sizes))


def parse_themes(value):
    themes = [item.strip() for item in value.split(",") if item.strip()]
    unknown = [item for item in themes if item not in THEMES]
    if unknown or not themes:
        raise UsageError(f"--temi: ammessi {', '.join(THEMES)}")
    return list(dict.fromkeys(themes))


def page_name(value):
    parts = urllib.parse.urlsplit(value)
    if parts.scheme in ("http", "https"):
        raw = parts.netloc + parts.path
    else:
        path = os.path.abspath(value)
        stem = os.path.splitext(os.path.basename(path))[0]
        raw = os.path.basename(os.path.dirname(path)) if stem == "index" else stem
    return re.sub(r"[^a-z0-9]+", "-", raw.lower()).strip("-") or "pagina"


def unique_names(values):
    names, used = [], {}
    for value in values:
        name = page_name(value)
        used[name] = used.get(name, 0) + 1
        names.append(name if used[name] == 1 else f"{name}-{used[name]}")
    return names


def sheet_grid(width, height, wanted=None):
    """Larghezza delle celle, colonne e righe che stanno in un foglio leggibile."""
    cell = wanted or (300 if width < 600 else 500 if width < 1000 else 760)
    columns = max(1, (cdp.SHEET_MAX_SIDE - SHEET_GAP) // (cell + SHEET_GAP))
    tall = cell * height / width + CAPTION_HEIGHT + SHEET_GAP
    return cell, columns, max(1, int((cdp.SHEET_MAX_SIDE - SHEET_GAP) // tall))


def write_sheets(browser, items, base, size, folder, wanted=None):
    """Uno o più fogli con le immagini in ordine; restituisce i percorsi."""
    cell, columns, rows = sheet_grid(*size, wanted)
    per_sheet = columns * rows
    paths = []
    pages = math.ceil(len(items) / per_sheet)
    for number in range(pages):
        part = items[number * per_sheet:(number + 1) * per_sheet]
        suffix = f"-{number + 1}" if pages > 1 else ""
        path = os.path.join(folder, f"foglio-{base}{suffix}.png")
        cdp.contact_sheet(browser, part, path, cell, min(columns, len(part)))
        paths.append(path)
    return paths


def low_contrast(page):
    """Testi dello schermo sotto la soglia WCAG sul fondo vero."""
    texts = page.evaluate(TEXTS_JS)
    if not texts:
        return []
    page.evaluate(HIDE_TEXT_JS)
    data = page.call("Page.captureScreenshot", format="png")["data"]
    page.evaluate(SHOW_TEXT_JS)
    return page.evaluate(CONTRAST_JS % (LOW_CONTRAST_SHARE, cdp.json.dumps({"image": data, "texts": texts})))


def expected_from_disk(problem):
    """Da file:// Chrome nega i precaricamenti con crossorigin e poi disegna lo stesso il carattere."""
    return "file:///" in problem and ".woff2" in problem and ("CORS" in problem or "ERR_FAILED" in problem)


class Report:
    """Righe d'esito e conteggi."""

    def __init__(self):
        self.good = 0
        self.bad = 0

    def ok(self, text):
        self.good += 1
        print(f"[ok] {text}")

    def no(self, text):
        self.bad += 1
        print(f"[NO] {text}")


def shoot(browser, address, name, size, theme, args, report):
    """Fotografa una pagina a una misura e in un tema; restituisce le immagini."""
    width, height = size
    label = f"{width} {theme}"
    page = browser.new_page()
    page.set_view(width, height, dark=THEMES[theme], mobile=width < 600)
    page.open(address)
    page.evaluate(SETTLE_JS)
    facts = page.evaluate(INSPECT_JS)
    count = 1 if args.primo_schermo else min(args.massimo, max(1, math.ceil(facts["height"] / height)))
    shots, defects, low = [], [], {}
    for number in range(count):
        if number:
            page.evaluate(SCROLL_JS % (number * height))
            page.evaluate(SETTLE_JS)
        path = os.path.join(args.uscita, f"{name}-{width}-{theme}-{number + 1:02d}.png")
        page.screenshot(path)
        shots.append((f"{name} {label}, schermo {number + 1} di {count}", path))
        if args.contrasto:
            for item in low_contrast(page):
                known = low.get(item["text"])
                if not known or item["worst"] < known["worst"]:
                    low[item["text"]] = item
    last = page.evaluate(INSPECT_JS)
    if facts["sideways"] > 0:
        defects.append(f"scorrimento orizzontale di {facts['sideways']} px")
    defects += [f"testo fuori dallo schermo: {item}" for item in facts["cut"]]
    defects += [f"testo tagliato dal suo riquadro: {item}" for item in facts["clipped"]]
    defects += [f"immagine non caricata: {item}" for item in last["broken"]]
    defects += [item for item in page.collect_problems() if not expected_from_disk(item)]
    defects += [
        f"contrasto {item['worst']:.2f} sotto {item['limit']} nel {item['share'] * 100:.0f}% dei punti: \"{item['text']}\""
        for item in low.values()
    ]
    page.close()
    where = f"{name}, {width}x{height}, tema {theme}"
    if defects:
        report.no(f"{where}: {len(defects)} difetti")
        for defect in defects:
            print(f"     {defect}")
    else:
        hidden = math.ceil(facts["height"] / height) - count
        rest = f", altri {hidden} non fotografati (--massimo)" if hidden > 0 and not args.primo_schermo else ""
        report.ok(f"{where}: {count} schermi{rest}")
    return shots, facts


def shoot_frames(browser, address, name, size, args):
    """Fotogrammi dell'arrivo e dello scorrimento, come una striscia."""
    width, height = size
    items = []
    page = browser.new_page()
    page.set_view(width, height, mobile=width < 600)
    page.open(address)
    for moment in ARRIVAL_MS:
        page.evaluate(
            "(() => { for (const a of document.getAnimations()) if (a.timeline === document.timeline) "
            f"{{ a.pause(); a.currentTime = {moment}; }} return new Promise(r => requestAnimationFrame(() => requestAnimationFrame(() => r(true)))); }})()"
        )
        path = os.path.join(args.uscita, f"{name}-{width}-arrivo-{moment:03d}.png")
        page.screenshot(path)
        items.append((f"arrivo, {moment} ms", path))
    page.evaluate(SETTLE_JS)
    total = page.evaluate("document.documentElement.scrollHeight") - height
    step = height // 3
    for number in range(1, min(MAX_FRAMES - len(items), max(0, total) // step + 1)):
        page.evaluate(SCROLL_JS % (number * step))
        page.evaluate(SETTLE_JS)
        path = os.path.join(args.uscita, f"{name}-{width}-scorre-{number:02d}.png")
        page.screenshot(path)
        items.append((f"scorrimento, {number * step} px", path))
    page.close()
    return items


def logo_facts(path):
    """Nome e motivo di un logo, dai suoi elementi title e desc."""
    stem = os.path.splitext(os.path.basename(path))[0]
    try:
        root = xml.etree.ElementTree.parse(path).getroot()
    except xml.etree.ElementTree.ParseError as error:
        raise UsageError(f"{path} non è un SVG leggibile: {error}")
    values = {child.tag.rsplit("}", 1)[-1]: (child.text or "").strip() for child in root}
    return values.get("title") or stem, values.get("desc", "")


def fixed_color(path):
    """Un logo che non eredita il colore può sparire su uno dei due fondi."""
    with open(path, encoding="utf-8") as handle:
        return "currentColor" not in handle.read()


def logo_image(path, color):
    """Il logo come immagine, con currentColor sostituito dal colore dato."""
    with open(path, encoding="utf-8") as handle:
        text = handle.read().replace("currentColor", color)
    return "data:image/svg+xml;base64," + base64.b64encode(text.encode("utf-8")).decode("ascii")


def logo_rows(paths):
    rows = []
    for number, path in enumerate(paths, 1):
        title, reason = logo_facts(path)
        dark, light = logo_image(path, LOGO_DARK), logo_image(path, LOGO_LIGHT)
        rows.append(
            f'<section><div><img class="big" src="{dark}" alt=""></div><div class="dark"><img class="big" src="{light}" alt=""></div>'
            f'<div class="small"><img height="32" src="{dark}" alt=""><img height="16" src="{dark}" alt=""></div>'
            f"<p><b>{number}. {html.escape(title)}</b> {html.escape(reason)}</p></section>"
        )
    return "".join(rows)


LOGO_STYLE = (
    "section{display:grid;grid-template-columns:1fr 1fr 260px;gap:2px}section div{display:grid;place-items:center;height:210px;padding:0 40px;background:#fff}"
    "section .dark{background:#0f1513}section .small{align-content:center;gap:26px;padding:0 18px}.small img{max-width:100%;object-fit:contain}.big{max-height:104px;max-width:100%;height:104px;object-fit:contain}"
    "section p{grid-column:1/-1;margin:0 0 12px;padding:10px 40px;background:#fff;font-weight:400;font-size:16px}"
)


def logo_paths(folder):
    if not os.path.isdir(folder):
        raise UsageError(f"--loghi: cartella non trovata: {folder}")
    paths = sorted(os.path.join(folder, name) for name in os.listdir(folder) if name.lower().endswith(".svg"))
    if not paths:
        raise UsageError(f"--loghi: nessun file .svg in {folder}")
    return paths


# In scelta.html ogni variante si vede sul computer e sul telefono.
CHOICE_SIZES = ((1440, 900), (390, 844))
CHOICE_STYLE = """
:root{color-scheme:dark}*{box-sizing:border-box;margin:0}
body{font:400 1.0625rem/1.6 system-ui,-apple-system,"Segoe UI",sans-serif;color:#eef2f0;background:radial-gradient(70rem 40rem at 85% -10%,#27403a,transparent 70%),radial-gradient(60rem 40rem at -10% 30%,#2b2a3f,transparent 70%),#0b0f0e;min-height:100vh}
header,main,footer{max-width:1500px;margin:auto;padding:clamp(28px,5vw,72px) clamp(16px,4vw,56px)}footer{padding-top:0;color:#a9b7b1}
h1{font-weight:600;font-size:clamp(2rem,4.6vw,4.2rem);line-height:1.04;letter-spacing:-.035em;max-width:17ch;text-wrap:balance}header p{margin-top:18px;max-width:58ch;color:#bccac4}
main{padding-top:0;display:grid;gap:clamp(56px,8vw,120px)}h2{font-weight:600;font-size:clamp(1.5rem,2.4vw,2.2rem);line-height:1.15;letter-spacing:-.02em;text-wrap:balance}
.variante{display:grid;gap:22px}.testo{display:flex;flex-wrap:wrap;gap:6px 28px;align-items:baseline}.testo p{color:#bccac4;max-width:70ch;flex:1 1 34ch}
.palco{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,21.5%);gap:clamp(10px,1.6vw,26px);align-items:end}
.palco+.palco{grid-template-columns:minmax(0,21.5%) minmax(0,1fr)}.palco figcaption{grid-column:1/-1;color:#a9b7b1;font-size:.95rem}
.palco img{display:block;width:100%;height:auto;border-radius:clamp(10px,1.2vw,18px);box-shadow:0 0 0 1px #ffffff24,0 40px 90px -40px #000}
.loghi{display:grid;gap:26px;grid-template-columns:repeat(auto-fit,minmax(min(100%,30rem),1fr))}.logo{border-radius:18px;overflow:hidden;box-shadow:0 0 0 1px #ffffff24}
.logo div{display:grid;grid-template-columns:1fr 1fr}.logo span{display:grid;place-items:center;height:170px;padding:0 26px}.logo span+span{background:#0f1513}.logo span:first-child{background:#fff}
.logo img{max-width:100%;height:76px;object-fit:contain}.logo p{padding:14px 20px;background:#17201d}
@media(max-width:640px){.palco,.palco+.palco{grid-template-columns:1fr}.palco .telefono{width:62%;justify-self:center}}
"""


def write_choice(cards, logos, folder):
    """scelta.html: un file solo, che si apre con doppio clic e si può inviare."""
    body = []
    for number, card in enumerate(cards, 1):
        rows = ""
        for theme, (computer, phone) in card["shots"].items():
            images = [
                f'<img src="{computer}" alt="Variante {number} sul computer, tema {theme}">',
                f'<img class="telefono" src="{phone}" alt="Variante {number} sul telefono, tema {theme}">',
            ]
            # La seconda riga è a specchio: i due temi si distinguono e la pagina non ha vuoti.
            rows += f'<figure class="palco">{"".join(reversed(images) if rows else images)}<figcaption>Tema {theme}</figcaption></figure>'
        body.append(
            f'<section class="variante"><div class="testo"><h2>{number}. {html.escape(card["title"])}</h2><p>{html.escape(card["description"])}</p></div>'
            f"{rows}</section>"
        )
    if logos:
        cells = ""
        for number, path in enumerate(logos, 1):
            title, reason = logo_facts(path)
            cells += (
                f'<div class="logo"><div><span><img src="{logo_image(path, LOGO_DARK)}" alt="{html.escape(title)} su fondo chiaro"></span>'
                f'<span><img src="{logo_image(path, LOGO_LIGHT)}" alt="{html.escape(title)} su fondo scuro"></span></div>'
                f"<p><b>Logo {number}, {html.escape(title)}.</b> {html.escape(reason)}</p></div>"
            )
        body.append(f'<section class="variante"><div class="testo"><h2>Loghi</h2></div><div class="loghi">{cells}</div></section>')
    if cards and logos:
        ask = "Scegli una variante e un logo: basta rispondere, per esempio, «la 3 con il logo 2». Si possono anche mescolare parti di varianti diverse."
    elif cards:
        ask = "Scegli una variante: basta rispondere, per esempio, «la 3». Si possono anche mescolare parti di varianti diverse."
    else:
        ask = "Scegli un logo: basta rispondere con il suo numero."
    document = (
        '<!doctype html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
        f"<title>Scelta della grafica</title><style>{CHOICE_STYLE}</style></head><body><header><h1>Quale strada prendiamo?</h1><p>{ask}</p></header>"
        f"<main>{''.join(body)}</main><footer><p>Sono prove del primo schermo: testi, foto e colori si rifiniscono sulla variante scelta.</p></footer></body></html>\n"
    )
    path = os.path.join(folder, "scelta.html")
    cdp.write_atomic(path, document.encode("utf-8"))
    return path


def light_shot(browser, address, size, dark):
    """Il primo schermo come immagine leggera da incorporare in scelta.html."""
    page = browser.new_page()
    page.set_view(*size, dark=dark, mobile=size[0] < 600)
    page.open(address)
    page.evaluate(SETTLE_JS)
    data = page.call("Page.captureScreenshot", format="webp", quality=82)["data"]
    page.close()
    return "data:image/webp;base64," + data


def parse_args(argv):
    parser = argparse.ArgumentParser(prog=SCRIPT_NAME, add_help=False)
    parser.add_argument("pagine", nargs="*")
    parser.add_argument("--uscita")
    parser.add_argument("--larghezze", default=DEFAULT_SIZES)
    parser.add_argument("--temi", default="chiaro,scuro")
    parser.add_argument("--primo-schermo", action="store_true")
    parser.add_argument("--fotogrammi", action="store_true")
    parser.add_argument("--contrasto", action="store_true")
    parser.add_argument("--loghi")
    parser.add_argument("--scelta", action="store_true")
    parser.add_argument("--massimo", type=int, default=14)
    parser.add_argument("-h", "--help", action="store_true")
    try:
        return parser.parse_args(argv)
    except SystemExit:
        raise UsageError("opzioni non valide; --help spiega l'uso")


def check_pages(values):
    for value in values:
        scheme = urllib.parse.urlsplit(value).scheme
        if scheme in ("http", "https"):
            continue
        if not os.path.isfile(value):
            raise UsageError(f"pagina non trovata: {value}")
        if not value.lower().endswith((".html", ".htm")):
            raise UsageError(f"non è una pagina .html: {value}")


def run(args, sizes, themes, logos):
    report, sheets = Report(), []
    names = unique_names(args.pagine)
    addresses = [cdp.to_address(value) for value in args.pagine]
    with cdp.Browser() as browser:
        first, cards = {}, []
        for address, name in zip(addresses, names):
            for size in sizes:
                for theme in themes:
                    shots, facts = shoot(browser, address, name, size, theme, args, report)
                    first.setdefault((size, theme), []).append((name, shots[0][1]))
                    if not args.primo_schermo:
                        sheets += write_sheets(browser, shots, f"{name}-{size[0]}-{theme}", size, args.uscita)
            if args.fotogrammi:
                for size in (item for item in sizes if item[0] in FRAME_WIDTHS):
                    frames = shoot_frames(browser, address, name, size, args)
                    sheets += write_sheets(browser, frames, f"{name}-{size[0]}-fotogrammi", size, args.uscita, 300)
            if args.scelta:
                cards.append({
                    "title": facts["title"] or name, "description": facts["description"],
                    "shots": {theme: [light_shot(browser, address, size, theme == "scuro") for size in CHOICE_SIZES] for theme in themes},
                })
        if args.primo_schermo:
            for (size, theme), items in first.items():
                sheets += write_sheets(browser, items, f"confronto-{size[0]}-{theme}", size, args.uscita)
        if logos:
            path = os.path.join(args.uscita, "foglio-loghi.png")
            style = cdp.SHEET_STYLE + LOGO_STYLE + "main{display:block;width:1400px;padding:12px}"
            cdp.render_document(browser, f'<!doctype html><meta charset="utf-8"><style>{style}</style><main>{logo_rows(logos)}</main>', path)
            sheets.append(path)
            for logo in filter(fixed_color, logos):
                print(f"[??] {logo}: non usa currentColor; controlla nel foglio che si veda sui due fondi")
    if args.scelta:
        sheets.append(write_choice(cards, logos, args.uscita))
    print("Da guardare:")
    for path in sheets:
        print(f"  {path}")
    print(f"Pagine, misure e temi: {report.good} senza difetti, {report.bad} con difetti.")
    return 1 if report.bad else 0


def main(argv):
    try:
        args = parse_args(argv)
        if args.help:
            print(__doc__.strip())
            return 0
        if not args.pagine and not args.loghi:
            raise UsageError("manca PAGINA (oppure --loghi CARTELLA)")
        if not args.uscita:
            raise UsageError("manca --uscita CARTELLA")
        if args.massimo < 1:
            raise UsageError("--massimo deve essere almeno 1")
        args.primo_schermo = args.primo_schermo or args.scelta
        sizes, themes = parse_sizes(args.larghezze), parse_themes(args.temi)
        check_pages(args.pagine)
        logos = logo_paths(args.loghi) if args.loghi else []
        for path in logos:
            logo_facts(path)
        os.makedirs(args.uscita, exist_ok=True)
    except UsageError as error:
        print(f"{SCRIPT_NAME}: {error}", file=sys.stderr)
        return 2
    except OSError as error:
        print(f"{SCRIPT_NAME}: cartella d'uscita non utilizzabile: {error}", file=sys.stderr)
        return 2
    try:
        return run(args, sizes, themes, logos)
    except (cdp.BrowserError, ConnectionError) as error:
        print(f"{SCRIPT_NAME}: {error}", file=sys.stderr)
        return 3
    except KeyboardInterrupt:
        print(f"{SCRIPT_NAME}: interrotto; le immagini già scritte restano nella cartella", file=sys.stderr)
        return 130


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
