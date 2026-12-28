"""cdp.py: guida un browser già installato, senza librerie esterne.

Modulo condiviso dagli script visivi della skill (schermate.py, immagini.py,
logo.py, ambiente.py): non si lancia da solo.

Perché esiste: la revisione visiva non deve dipendere da un pacchetto da
installare. Chrome, Chromium, Edge o il Chromium di Playwright bastano: il
modulo li trova, avvia il primo che parte, senza interfaccia e con un profilo
temporaneo, e lo comanda con il protocollo di Chrome DevTools su una porta
locale.

Che cosa resta fuori: Firefox e Safari, che si provano con Playwright
(riferimenti/prove-e-verifica.md).
Legge: la variabile CHROME_PATH, se c'è. Scrive: solo il profilo temporaneo,
tolto alla chiusura.
Requisiti: Python 3.8 o successivo.
"""

import base64
import glob
import html
import json
import os
import pathlib
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import time
import urllib.parse

# Attese massime, in secondi: avvio del browser, singolo comando, caricamento.
START_TIMEOUT = 30
COMMAND_TIMEOUT = 60
LOAD_TIMEOUT = 45
# Ciò che il browser scrive all'avvio, dentro il suo profilo temporaneo.
ERRORS_FILE = "errori-avvio.txt"
# Lato massimo di un foglio: sotto questa misura nessun modello lo rimpicciolisce.
SHEET_MAX_SIDE = 1560
COMMANDS = (
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
    "microsoft-edge", "microsoft-edge-stable", "brave-browser", "chrome", "msedge",
)
MISSING_BROWSER = (
    "nessun browser trovato: installa Chrome o Chromium, oppure lancia "
    "\"npx playwright install chromium\", oppure indica l'eseguibile con la variabile CHROME_PATH"
)


class BrowserError(Exception):
    """Il browser manca, non parte o non risponde."""


def candidate_paths():
    """Percorsi possibili del browser, dal più esplicito al più generico."""
    explicit = os.environ.get("CHROME_PATH")
    if explicit:
        yield explicit
        return
    for command in COMMANDS:
        found = shutil.which(command)
        if found:
            yield found
    home = os.path.expanduser("~")
    fixed = [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    ]
    for variable in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        base = os.environ.get(variable)
        if base:
            fixed.append(os.path.join(base, "Google", "Chrome", "Application", "chrome.exe"))
            fixed.append(os.path.join(base, "Microsoft", "Edge", "Application", "msedge.exe"))
    yield from (path for path in fixed if os.path.isfile(path))
    caches = [
        os.environ.get("PLAYWRIGHT_BROWSERS_PATH") or "",
        os.path.join(home, ".cache", "ms-playwright"),
        os.path.join(home, "Library", "Caches", "ms-playwright"),
        os.path.join(home, "AppData", "Local", "ms-playwright"),
    ]
    names = ("chrome", "chrome.exe", "headless_shell", "headless_shell.exe", "chrome-headless-shell", "Chromium")
    for cache in filter(None, caches):
        for name in names:
            found = glob.glob(os.path.join(cache, "chromium*", "**", name), recursive=True)
            yield from sorted((path for path in found if os.path.isfile(path)), reverse=True)


def find_browsers():
    """I browser utilizzabili, dal più esplicito al più generico."""
    return list(dict.fromkeys(path for path in candidate_paths() if os.path.isfile(path) and os.access(path, os.X_OK)))


def profile_folder(path):
    """Dove creare il profilo; None è la cartella temporanea del sistema.

    Un browser installato come snap non vede /tmp, ma solo la cartella sua.
    """
    if not path.startswith("/snap/"):
        return None
    folder = os.path.join(os.path.expanduser("~"), "snap", os.path.basename(path), "common")
    os.makedirs(folder, exist_ok=True)
    return folder


class Socket:
    """Client WebSocket minimo: messaggi di testo, anche grandi e spezzati."""

    def __init__(self, port, path):
        self.connection = socket.create_connection(("127.0.0.1", port), timeout=COMMAND_TIMEOUT)
        key = base64.b64encode(os.urandom(16)).decode("ascii")
        request = (
            f"GET {path} HTTP/1.1\r\nHost: 127.0.0.1:{port}\r\nUpgrade: websocket\r\n"
            f"Connection: Upgrade\r\nSec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n"
        )
        self.connection.sendall(request.encode("ascii"))
        self.buffer = b""
        while b"\r\n\r\n" not in self.buffer:
            self.buffer += self.receive_some()
        head, self.buffer = self.buffer.split(b"\r\n\r\n", 1)
        if b" 101 " not in head.split(b"\r\n", 1)[0]:
            raise BrowserError("il browser ha rifiutato la connessione")

    def receive_some(self):
        data = self.connection.recv(1 << 20)
        if not data:
            raise BrowserError("il browser ha chiuso la connessione")
        return data

    def read(self, count):
        parts, missing = [], count
        while missing:
            if not self.buffer:
                self.buffer = self.receive_some()
            part, self.buffer = self.buffer[:missing], self.buffer[missing:]
            parts.append(part)
            missing -= len(part)
        return b"".join(parts)

    def send(self, text):
        payload = text.encode("utf-8")
        size = len(payload)
        if size < 126:
            header = struct.pack("!BB", 0x81, 0x80 | size)
        elif size < 1 << 16:
            header = struct.pack("!BBH", 0x81, 0x80 | 126, size)
        else:
            header = struct.pack("!BBQ", 0x81, 0x80 | 127, size)
        mask = os.urandom(4)
        repeated = (mask * (size // 4 + 1))[:size]
        masked = (int.from_bytes(payload, "big") ^ int.from_bytes(repeated, "big")).to_bytes(size, "big") if size else b""
        self.connection.sendall(header + mask + masked)

    def receive(self):
        """Il prossimo messaggio di testo; None se è un messaggio di servizio."""
        parts = []
        while True:
            first, second = self.read(2)
            size = second & 0x7F
            if size == 126:
                size = struct.unpack("!H", self.read(2))[0]
            elif size == 127:
                size = struct.unpack("!Q", self.read(8))[0]
            payload = self.read(size)
            opcode = first & 0x0F
            if opcode == 0x8:
                raise BrowserError("il browser ha chiuso la connessione")
            if opcode in (0x9, 0xA):
                return None
            parts.append(payload)
            if first & 0x80:
                return b"".join(parts).decode("utf-8")


class Page:
    """Una scheda del browser."""

    def __init__(self, browser, session):
        self.browser = browser
        self.session = session
        self.problems = []
        for domain in ("Page", "Runtime", "Log", "Network"):
            self.call(f"{domain}.enable")

    def call(self, method, **params):
        return self.browser.call(method, params, self.session)

    def set_view(self, width, height, scale=1, dark=False, reduced=False, mobile=False):
        self.call("Emulation.setDeviceMetricsOverride", width=width, height=height, deviceScaleFactor=scale, mobile=mobile)
        self.call("Emulation.setEmulatedMedia", features=[
            {"name": "prefers-color-scheme", "value": "dark" if dark else "light"},
            {"name": "prefers-reduced-motion", "value": "reduce" if reduced else "no-preference"},
        ])

    def open(self, address):
        """Apre l'indirizzo e aspetta pagina, caratteri e immagini."""
        self.problems = []
        self.browser.events = [event for event in self.browser.events if event.get("sessionId") != self.session]
        answer = self.call("Page.navigate", url=address)
        if answer.get("errorText"):
            raise BrowserError(f"{address} non si apre: {answer['errorText']}")
        self.wait_event("Page.loadEventFired", LOAD_TIMEOUT)
        self.evaluate("document.fonts.ready.then(() => true)")

    def wait_event(self, name, timeout):
        limit = time.monotonic() + timeout
        while time.monotonic() < limit:
            for event in list(self.browser.events):
                if event.get("sessionId") == self.session and event["method"] == name:
                    self.browser.events.remove(event)
                    return event["params"]
            self.browser.pump(limit)
        raise BrowserError(f"tempo scaduto in attesa di {name}")

    def evaluate(self, expression, timeout=COMMAND_TIMEOUT):
        """Esegue JavaScript nella pagina e ne restituisce il valore."""
        params = {"expression": expression, "awaitPromise": True, "returnByValue": True}
        answer = self.browser.call("Runtime.evaluate", params, self.session, timeout)
        if "exceptionDetails" in answer:
            details = answer["exceptionDetails"]
            raise BrowserError((details.get("exception") or {}).get("description") or details.get("text", "errore nella pagina"))
        return answer["result"].get("value")

    def screenshot(self, path, clip=None):
        params = {"format": "png"}
        if clip:
            params["clip"] = dict(zip(("x", "y", "width", "height"), clip), scale=1)
        data = base64.b64decode(self.call("Page.captureScreenshot", **params)["data"])
        write_atomic(path, data)

    def collect_problems(self):
        """Errori di console, eccezioni e risorse non caricate dall'ultima apertura."""
        self.call("Runtime.evaluate", expression="0")
        for event in self.browser.events:
            if event.get("sessionId") != self.session:
                continue
            params, method = event["params"], event["method"]
            if method == "Runtime.exceptionThrown":
                details = params["exceptionDetails"]
                text = (details.get("exception") or {}).get("description") or details.get("text", "")
                self.problems.append("eccezione: " + text.splitlines()[0])
            elif method == "Runtime.consoleAPICalled" and params["type"] == "error":
                self.problems.append("console: " + " ".join(str(arg.get("value", arg.get("description", ""))) for arg in params["args"]))
            elif method == "Log.entryAdded" and params["entry"]["level"] == "error":
                entry = params["entry"]
                self.problems.append(f"{entry['source']}: {entry['text']} {entry.get('url', '')}".strip())
        return list(dict.fromkeys(self.problems))

    def close(self):
        self.browser.call("Target.closeTarget", {"targetId": self.target})


class Browser:
    """Browser senza interfaccia, da usare con with."""

    def __init__(self, graphics=False):
        """graphics accende WebGL, sulla scheda grafica o calcolato dal processore."""
        self.graphics = graphics
        self.paths = find_browsers()
        if not self.paths:
            raise BrowserError(MISSING_BROWSER)
        self.counter = 0
        self.events = []
        self.answers = {}

    def __enter__(self):
        """Avvia il primo browser che parte: averne uno guasto non ferma il lavoro."""
        failures = []
        for self.path in self.paths:
            try:
                return self.start()
            except (OSError, BrowserError) as error:
                failures.append(f"{self.path}: {error}")
        raise BrowserError(f"nessun browser parte: {'; '.join(failures)}. Installane un altro, oppure indicalo con la variabile CHROME_PATH")

    def start(self):
        self.profile = tempfile.mkdtemp(prefix="landing-browser-", dir=profile_folder(self.path))
        command = [
            self.path, "--headless=new", "--remote-debugging-port=0", f"--user-data-dir={self.profile}",
            "--no-first-run", "--no-default-browser-check", "--disable-extensions", "--disable-background-networking",
            "--disable-component-update", "--disable-sync", "--mute-audio", "--hide-scrollbars",
            "--force-color-profile=srgb", "--disable-threaded-animation", "about:blank",
        ]
        if self.graphics:
            command[1:1] = ["--ignore-gpu-blocklist", "--enable-gpu", "--enable-unsafe-swiftshader"]
        # Come root, per esempio in un contenitore, Chrome non parte con la sandbox.
        if hasattr(os, "geteuid") and os.geteuid() == 0:
            command.insert(1, "--no-sandbox")
        try:
            with open(os.path.join(self.profile, ERRORS_FILE), "wb") as errors:
                self.process = subprocess.Popen(command, stdout=subprocess.DEVNULL, stderr=errors)
            port, path = self.wait_port()
            self.socket = Socket(port, path)
        except BaseException:
            self.__exit__(None, None, None)
            raise
        return self

    def wait_port(self):
        marker = os.path.join(self.profile, "DevToolsActivePort")
        limit = time.monotonic() + START_TIMEOUT
        while time.monotonic() < limit:
            if self.process.poll() is not None:
                raise BrowserError(f"si è chiuso subito, con codice {self.process.returncode}{self.last_words()}")
            try:
                with open(marker, encoding="ascii") as handle:
                    lines = handle.read().splitlines()
                if len(lines) >= 2:
                    return int(lines[0]), lines[1]
            except (OSError, ValueError):
                pass
            time.sleep(0.05)
        raise BrowserError(f"non risponde entro {START_TIMEOUT} secondi{self.last_words()}")

    def last_words(self):
        """L'ultima riga che il browser ha scritto prima di arrendersi."""
        with open(os.path.join(self.profile, ERRORS_FILE), encoding="utf-8", errors="replace") as handle:
            lines = [line.strip() for line in handle if line.strip()]
        return f" ({lines[-1][:300]})" if lines else ""

    def __exit__(self, kind, value, trace):
        connection = getattr(self, "socket", None)
        if connection:
            try:
                connection.send(json.dumps({"id": 0, "method": "Browser.close"}))
            except (OSError, BrowserError):
                pass
            connection.connection.close()
        process = getattr(self, "process", None)
        if process:
            try:
                process.wait(timeout=5 if connection else 0.1)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()
        # Il browser può ancora chiudere dei file del profilo: si riprova.
        for _ in range(20):
            shutil.rmtree(self.profile, ignore_errors=True)
            if not os.path.exists(self.profile):
                break
            time.sleep(0.1)

    def pump(self, limit):
        """Legge un messaggio e lo mette fra le risposte o fra gli eventi."""
        self.socket.connection.settimeout(max(0.05, limit - time.monotonic()))
        try:
            text = self.socket.receive()
        except socket.timeout:
            return
        if text is None:
            return
        message = json.loads(text)
        if "id" in message:
            self.answers[message["id"]] = message
        else:
            self.events.append(message)

    def call(self, method, params=None, session=None, timeout=COMMAND_TIMEOUT):
        self.counter += 1
        number = self.counter
        message = {"id": number, "method": method, "params": params or {}}
        if session:
            message["sessionId"] = session
        self.socket.send(json.dumps(message))
        limit = time.monotonic() + timeout
        while number not in self.answers:
            if time.monotonic() > limit:
                raise BrowserError(f"{method}: nessuna risposta entro {timeout} secondi")
            self.pump(limit)
        answer = self.answers.pop(number)
        if "error" in answer:
            raise BrowserError(f"{method}: {answer['error'].get('message', 'errore')}")
        return answer["result"]

    def new_page(self):
        target = self.call("Target.createTarget", {"url": "about:blank"})["targetId"]
        session = self.call("Target.attachToTarget", {"targetId": target, "flatten": True})["sessionId"]
        page = Page(self, session)
        page.target = target
        return page


def write_atomic(path, data):
    """Scrive in un file temporaneo accanto e lo sostituisce: mai un file a metà."""
    directory = os.path.dirname(os.path.abspath(path))
    handle, temporary = tempfile.mkstemp(dir=directory, prefix=".parziale-")
    try:
        with os.fdopen(handle, "wb") as output:
            output.write(data)
        os.chmod(temporary, 0o666 & ~current_umask())
        os.replace(temporary, path)
    except BaseException:
        if os.path.exists(temporary):
            os.unlink(temporary)
        raise


def current_umask():
    value = os.umask(0)
    os.umask(value)
    return value


def file_address(path):
    return pathlib.Path(os.path.abspath(path)).as_uri()


def to_address(value):
    """Un indirizzo resta com'è, un percorso diventa file://."""
    if urllib.parse.urlsplit(value).scheme in ("http", "https", "file"):
        return value
    return file_address(value)


SHEET_STYLE = (
    "body{margin:0;background:#8b9290;font:600 13px/1.3 system-ui,sans-serif;color:#0c100e}"
    "main{display:grid;gap:10px;padding:10px;width:max-content}"
    "figure{margin:0;background:#fff}figcaption{padding:5px 8px;overflow-wrap:anywhere}"
    "img{display:block}"
)


def contact_sheet(browser, items, path, cell_width, columns):
    """Un'immagine sola con più immagini affiancate, ciascuna con la sua didascalia.

    items: elenco di (didascalia, percorso dell'immagine).
    """
    cells = "".join(
        f'<figure style="width:{cell_width}px"><figcaption>{html.escape(label)}</figcaption>'
        f'<img width="{cell_width}" src="{html.escape(file_address(image))}" alt=""></figure>'
        for label, image in items
    )
    document = (
        f'<!doctype html><meta charset="utf-8"><style>{SHEET_STYLE}main{{grid-template-columns:repeat({columns},{cell_width}px)}}</style>'
        f"<main>{cells}</main>"
    )
    render_document(browser, document, path)


def render_document(browser, document, path):
    """Disegna un documento HTML composto qui e ne salva l'immagine intera."""
    handle, temporary = tempfile.mkstemp(suffix=".html", prefix="landing-foglio-")
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as output:
            output.write(document)
        page = browser.new_page()
        page.set_view(SHEET_MAX_SIDE, SHEET_MAX_SIDE)
        page.open(file_address(temporary))
        page.evaluate("Promise.all([...document.images].map(i => i.decode().catch(() => 0))).then(() => true)")
        width, height = page.evaluate("[document.querySelector('main').offsetWidth, document.querySelector('main').offsetHeight]")
        page.set_view(width, height)
        page.screenshot(path)
        page.close()
    finally:
        os.unlink(temporary)


if __name__ == "__main__":
    print("cdp.py è un modulo condiviso: si lanciano schermate.py, immagini.py, logo.py o ambiente.py.", file=sys.stderr)
    sys.exit(2)
