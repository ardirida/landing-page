#!/usr/bin/env python3
"""ambiente.py: dice subito che cosa la skill può fare qui per la grafica.

Perché esiste: uno strumento che manca si scopriva a metà lavoro, e la
revisione visiva saltava in silenzio. Lo script lo dice all'inizio, in pochi
secondi, con il rimedio e con l'alternativa che la skill usa intanto.

Uso: python3 ambiente.py [opzioni]

  --senza-rete  non prova i collegamenti verso l'esterno
  -h, --help    stampa questo testo ed esce con 0

Che cosa fa: cerca un browser e lo avvia, guarda se il calcolo delle scene 3D
passa dalla scheda grafica o dal processore, cerca fontTools e brotli per i
caratteri e i loghi, Node per Lighthouse e Playwright, e chiede una risposta
al registro npm e all'archivio di foto libere.
Che cosa resta fuori: il modello e l'impegno con cui lavora l'assistente, che
lo script non può vedere e che l'assistente dichiara da sé.
Legge: la variabile CHROME_PATH, se c'è. Non scrive niente.
Output: una riga per voce, [ok] presente, [??] presente con un limite, [--]
assente con il rimedio, poi una riga di sintesi da riportare a chi ha chiesto
il lavoro.
Codici d'uscita: 0 c'è tutto; 1 manca almeno una voce; 2 uso scorretto.
Requisiti: Python 3.8 o successivo, senza librerie esterne.
Esempio: python3 ambiente.py
"""

import importlib.util
import os
import shutil
import subprocess
import sys
import urllib.error
import urllib.request

sys.dont_write_bytecode = True  # la cartella della skill resta com'è
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cdp  # noqa: E402  (il modulo sta accanto allo script)

SCRIPT_NAME = "ambiente.py"
TIMEOUT_SECONDS = 8
# Indirizzi da raggiungere, con ciò che si perde senza.
SITES = (
    ("registro npm", "https://registry.npmjs.org/@fontsource-variable%2Fonest/latest", "caratteri nuovi"),
    ("foto libere", "https://wordpress.org/photos/wp-json/wp/v2/photos?per_page=1&_fields=id", "foto libere"),
)
RENDERER_JS = """(() => { const gl = document.createElement('canvas').getContext('webgl2'); if (!gl) return '';
  const info = gl.getExtension('WEBGL_debug_renderer_info'); return info ? gl.getParameter(info.UNMASKED_RENDERER_WEBGL) : 'sconosciuta'; })()"""


class Report:
    """Righe d'esito e ciò che manca alla grafica."""

    def __init__(self):
        self.lost = []

    def line(self, mark, name, text, lost=None):
        print(f"[{mark}] {name}: {text}")
        if lost:
            self.lost.append(lost)


def check_browser(report):
    try:
        with cdp.Browser(graphics=True) as browser:
            version = browser.call("Browser.getVersion")["product"]
            renderer = browser.new_page().evaluate(RENDERER_JS)
    except cdp.BrowserError as error:
        report.line("--", "browser", str(error), "schermate, loghi in tracciati e scene 3D")
        return
    report.line("ok", "browser", f"{version}, {browser.path}")
    if not renderer:
        report.line("--", "scene 3D", "il browser non ha WebGL 2; restano le foto e la grafica in SVG e CSS", "scene 3D")
    elif "swiftshader" in renderer.lower() or "llvmpipe" in renderer.lower():
        report.line("??", "scene 3D", "senza scheda grafica: si calcolano con il processore, in molti minuti invece che in uno; conviene --campioni 64")
    else:
        report.line("ok", "scene 3D", renderer[:90])


def check_fonts(report):
    missing = [name for name in ("fontTools", "brotli") if importlib.util.find_spec(name) is None]
    if missing:
        folder = os.path.join("tools", ".venv")
        python = os.path.join(folder, "Scripts" if os.name == "nt" else "bin", "python")
        report.line(
            "--", "caratteri", f"{'manca' if len(missing) == 1 else 'mancano'} {' e '.join(missing)}: python3 -m venv {folder} && {python} -m pip install fonttools brotli, poi caratteri.py e logo.py "
            f"si lanciano con {python}", "caratteri alleggeriti e loghi in tracciati",
        )
    else:
        report.line("ok", "caratteri", "fontTools e brotli")


def check_node(report):
    node, npx = shutil.which("node"), shutil.which("npx")
    if not node or not npx:
        report.line("--", "Node", "assente: servono Node e npx per Lighthouse, axe-core e Playwright (https://nodejs.org)", "Lighthouse e axe-core")
        return
    try:
        version = subprocess.run([node, "--version"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=TIMEOUT_SECONDS, check=False).stdout.decode().strip()
    except (OSError, subprocess.TimeoutExpired):
        version = "versione non letta"
    report.line("ok", "Node", version)


def check_sites(report):
    for name, address, lost in SITES:
        request = urllib.request.Request(address, headers={"User-Agent": "landing-page-skill/1.2 (ambiente.py)"})
        try:
            with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
                response.read(1)
            report.line("ok", name, "risponde")
        except (urllib.error.URLError, OSError) as error:
            report.line("--", name, f"non risponde ({getattr(error, 'reason', error)})", lost)


def main(argv):
    if argv in (["-h"], ["--help"]):
        print(__doc__.strip())
        return 0
    if argv not in ([], ["--senza-rete"]):
        print(f"{SCRIPT_NAME}: argomento non riconosciuto: «{' '.join(argv)}». Per l'elenco: python3 {SCRIPT_NAME} --help", file=sys.stderr)
        return 2
    report = Report()
    check_browser(report)
    check_fonts(report)
    check_node(report)
    if argv:
        report.line("--", "rete", "non provata")
    else:
        check_sites(report)
    if report.lost:
        print(f"Grafica ridotta, qui mancano: {'; '.join(report.lost)}.")
        return 1
    print("Grafica completa: schermate, caratteri, loghi, foto libere e scene 3D.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
