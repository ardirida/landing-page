#!/usr/bin/env python3
"""suggerimenti.py: raccoglie i suggerimenti di ricerca di Google e di Bing.

Perché esiste: i completamenti automatici sono la fonte gratuita più vicina a
ciò che le persone digitano; raccoglierli a mano costa ore e lascia buchi,
questo script li raccoglie tutti con le stesse regole e ne tiene il registro.

Uso: python3 suggerimenti.py [opzioni] --uscita CARTELLA FILE_SEMI

  --uscita CARTELLA  cartella in cui scrivere suggerimenti.tsv e registro.tsv
                     (creata se manca; i due file si sostituiscono per intero
                     solo a raccolta finita)
  --motori ELENCO    google, bing o google,bing (predefinito google,bing)
  --varianti ELENCO  fra seme, domande e alfabeto (predefinito tutte e tre):
                     seme è il seme da solo, domande lo fa precedere da come,
                     quanto, cosa, quale e chi, alfabeto gli fa seguire le
                     lettere dalla a alla z
  --pausa SECONDI    pausa fra due richieste, almeno 1 (predefinito 1.2)
  --massimo N        tetto delle richieste in tutto (predefinito 400): se il
                     piano lo supera lo script non parte e dice quante ne
                     servirebbero
  --prova            stampa il piano delle richieste ed esce senza rete
  -h, --help         stampa questo testo ed esce con 0

FILE_SEMI: un seme per riga, in UTF-8; righe vuote e righe che iniziano con #
si ignorano. Una riga GRUPPO<TAB>SEME assegna il seme a un gruppo, che il
registro riporta; senza tabulazione il gruppo è "senza gruppo".

Che cosa fa: per ogni seme, variante e motore chiede i suggerimenti in lingua
italiana e per l'Italia, una richiesta alla volta con la pausa fra l'una e
l'altra, e li scrive alla lettera, come li restituisce il motore, con la
posizione. Un rifiuto (403, 429), un errore o una risposta illeggibile si
registra come misura senza dato e non si ripete; dopo tre fallimenti di
seguito dello stesso motore quel motore si ferma per il resto della raccolta.
Che cosa resta fuori: i volumi di ricerca (la presenza fra i suggerimenti
non dice quante volte una query è cercata), ogni altra lingua o paese, ogni
nuovo tentativo dopo un rifiuto.
Legge: FILE_SEMI. Scrive: solo i due file nella CARTELLA; se interrotto, i
dati raccolti fin lì in suggerimenti.parziale.tsv e registro.parziale.tsv.
Output: a fine raccolta, richieste e fallimenti per motore, suggerimenti
distinti e quanti compaiono in entrambi i motori.
Codici d'uscita: 0 ogni richiesta ha avuto risposta; 1 almeno una richiesta
fallita (scritta nel registro); 2 uso scorretto o piano oltre il tetto, e
niente è stato scritto; 130 se interrotto.
Requisiti: Python 3.8 o successivo, senza librerie esterne; la rete.
Esempio: python3 suggerimenti.py --uscita studio/suggerimenti semi.txt
"""

import argparse
import datetime
import json
import os
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request

SCRIPT_NAME = "suggerimenti.py"
# Indirizzi pubblici dei completamenti; le variabili d'ambiente servono solo
# alle prove del repository, che li sostituiscono con un server locale.
DEFAULT_URLS = {
    "google": "https://suggestqueries.google.com/complete/search",
    "bing": "https://api.bing.com/qsonhs.aspx",
}
URL_ENV = {"google": "SUGGERIMENTI_URL_GOOGLE", "bing": "SUGGERIMENTI_URL_BING"}
QUESTION_WORDS = ("come", "quanto", "cosa", "quale", "chi")
ALPHABET = "abcdefghijklmnopqrstuvwxyz"
VARIANTS = ("seme", "domande", "alfabeto")
# Regola dello studio: fra 1 e 1,5 secondi fra una richiesta e l'altra.
MIN_PAUSE = 1.0
DEFAULT_PAUSE = 1.2
DEFAULT_MAX_REQUESTS = 400
# Un completamento risponde in meno di un secondo: dieci secondi bastano a
# distinguere una rete lenta da una risposta che non arriverà.
TIMEOUT_SECONDS = 10
# Tre fallimenti di seguito vogliono dire un rifiuto, non un incidente.
MAX_CONSECUTIVE_FAILURES = 3
USER_AGENT = "Mozilla/5.0 (compatible; suggerimenti.py)"
NO_GROUP = "senza gruppo"


class UsageError(Exception):
    """Uso scorretto: si esce con 2 senza scrivere niente."""


def parse_list(value, allowed, option):
    items = [item.strip() for item in value.split(",") if item.strip()]
    if not items:
        raise UsageError(f"{option} vuoto")
    unknown = [item for item in items if item not in allowed]
    if unknown:
        raise UsageError(f"{option}: valori non ammessi {', '.join(unknown)}; ammessi: {', '.join(allowed)}")
    return list(dict.fromkeys(items))


def read_seeds(path):
    try:
        with open(path, encoding="utf-8") as handle:
            lines = handle.read().splitlines()
    except FileNotFoundError:
        raise UsageError(f"file dei semi non trovato: {path}")
    except UnicodeDecodeError:
        raise UsageError(f"il file dei semi non è in UTF-8: {path}")
    seeds = []
    for line in lines:
        text = line.strip()
        if not text or text.startswith("#"):
            continue
        group, _, seed = line.partition("\t")
        if not seed:
            group, seed = NO_GROUP, group
        group, seed = group.strip() or NO_GROUP, " ".join(seed.split())
        if seed and (group, seed) not in seeds:
            seeds.append((group, seed))
    if not seeds:
        raise UsageError(f"nessun seme in {path}")
    return seeds


def expand(seed, variants):
    queries = []
    if "seme" in variants:
        queries.append(seed)
    if "domande" in variants:
        queries.extend(f"{word} {seed}" for word in QUESTION_WORDS)
    if "alfabeto" in variants:
        queries.extend(f"{seed} {letter}" for letter in ALPHABET)
    return queries


def build_plan(seeds, variants, engines):
    return [
        (engine, group, seed, query)
        for group, seed in seeds
        for query in expand(seed, variants)
        for engine in engines
    ]


def request_url(engine, query):
    base = os.environ.get(URL_ENV[engine]) or DEFAULT_URLS[engine]
    if engine == "google":
        params = {"client": "firefox", "hl": "it", "gl": "it", "ie": "utf-8", "oe": "utf-8", "q": query}
    else:
        params = {"type": "cb", "mkt": "it-IT", "q": query}
    return f"{base}?{urllib.parse.urlencode(params)}"


def parse_google(payload):
    if not (isinstance(payload, list) and len(payload) > 1 and isinstance(payload[1], list)):
        raise ValueError("forma inattesa")
    return [item for item in payload[1] if isinstance(item, str)]


def parse_bing(payload):
    block = payload.get("AS") if isinstance(payload, dict) else None
    if not isinstance(block, dict):
        raise ValueError("forma inattesa")
    found = []
    for result in block.get("Results") or []:
        for suggestion in result.get("Suggests") or []:
            text = suggestion.get("Txt")
            if isinstance(text, str):
                found.append(text)
    return found


PARSERS = {"google": parse_google, "bing": parse_bing}


def fetch(engine, query):
    """Restituisce (esito, suggerimenti); l'esito è ok oppure la causa."""
    request = urllib.request.Request(
        request_url(engine, query),
        headers={"User-Agent": USER_AGENT, "Accept-Language": "it-IT,it;q=0.9"},
    )
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            status = response.status
            charset = response.headers.get_content_charset() or "utf-8"
            body = response.read()
    except urllib.error.HTTPError as error:
        return f"HTTP {error.code}", []
    except (urllib.error.URLError, OSError) as error:
        reason = getattr(error, "reason", error)
        return f"errore di rete: {reason}", []
    if status == 204 or not body.strip():
        return "ok", []
    try:
        payload = json.loads(body.decode(charset, errors="strict"))
        return "ok", PARSERS[engine](payload)
    except (ValueError, LookupError) as error:
        return f"risposta illeggibile: {error}", []


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def clean(text):
    """Un campo TSV non contiene tabulazioni né a capo."""
    return " ".join(str(text).split())


def write_atomic(directory, name, header, rows):
    handle, temporary = tempfile.mkstemp(dir=directory, prefix=f".{name}.", suffix=".tmp")
    try:
        with os.fdopen(handle, "w", encoding="utf-8", newline="\n") as output:
            output.write("\t".join(header) + "\n")
            for row in rows:
                output.write("\t".join(clean(field) for field in row) + "\n")
        os.replace(temporary, os.path.join(directory, name))
    except BaseException:
        if os.path.exists(temporary):
            os.unlink(temporary)
        raise


SUGGESTION_HEADER = ("motore", "gruppo", "seme", "richiesta", "posizione", "suggerimento")
LOG_HEADER = ("data_ora", "motore", "gruppo", "seme", "richiesta", "esito", "suggerimenti")


def collect(plan, pause, suggestions, log):
    """Riempie suggestions e log man mano, così un'interruzione non perde i dati."""
    failures_in_a_row = {engine: 0 for engine, _, _, _ in plan}
    stopped = set()
    first = True
    for engine, group, seed, query in plan:
        if engine in stopped:
            log.append((now(), engine, group, seed, query, "non richiesta: motore fermato dopo i rifiuti", 0))
            continue
        if not first:
            time.sleep(pause)
        first = False
        outcome, found = fetch(engine, query)
        log.append((now(), engine, group, seed, query, outcome, len(found)))
        if outcome != "ok":
            failures_in_a_row[engine] += 1
            if failures_in_a_row[engine] >= MAX_CONSECUTIVE_FAILURES:
                stopped.add(engine)
                print(f"{SCRIPT_NAME}: {engine} fermato dopo {MAX_CONSECUTIVE_FAILURES} fallimenti di seguito", file=sys.stderr)
            continue
        failures_in_a_row[engine] = 0
        for position, text in enumerate(found, 1):
            suggestions.append((engine, group, seed, query, position, text))


def summary(engines, suggestions, log):
    lines = []
    for engine in engines:
        rows = [row for row in log if row[1] == engine]
        failed = [row for row in rows if row[5] != "ok"]
        distinct = {row[5] for row in suggestions if row[0] == engine}
        lines.append(f"{engine}: {len(rows)} richieste, {len(failed)} senza dato, {len(distinct)} suggerimenti distinti")
    per_engine = [{row[5] for row in suggestions if row[0] == engine} for engine in engines]
    union = set().union(*per_engine) if per_engine else set()
    lines.append(f"In tutto: {len(union)} suggerimenti distinti")
    if len(per_engine) == 2:
        lines.append(f"In entrambi i motori: {len(per_engine[0] & per_engine[1])}")
    return lines


def parse_args(argv):
    parser = argparse.ArgumentParser(prog=SCRIPT_NAME, add_help=False)
    parser.add_argument("semi", nargs="?")
    parser.add_argument("--uscita")
    parser.add_argument("--motori", default="google,bing")
    parser.add_argument("--varianti", default=",".join(VARIANTS))
    parser.add_argument("--pausa", type=float, default=DEFAULT_PAUSE)
    parser.add_argument("--massimo", type=int, default=DEFAULT_MAX_REQUESTS)
    parser.add_argument("--prova", action="store_true")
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
        if not args.semi:
            raise UsageError("manca FILE_SEMI")
        if not args.uscita and not args.prova:
            raise UsageError("manca --uscita CARTELLA")
        if args.pausa < MIN_PAUSE:
            raise UsageError(f"--pausa sotto {MIN_PAUSE} secondi")
        if args.massimo < 1:
            raise UsageError("--massimo deve essere almeno 1")
        engines = parse_list(args.motori, tuple(DEFAULT_URLS), "--motori")
        variants = parse_list(args.varianti, VARIANTS, "--varianti")
        plan = build_plan(read_seeds(args.semi), variants, engines)
        if len(plan) > args.massimo:
            raise UsageError(
                f"il piano chiede {len(plan)} richieste, oltre il tetto di {args.massimo}: "
                "togli semi o varianti, oppure alza --massimo dopo averlo deciso"
            )
        minutes = len(plan) * args.pausa / 60
        duration = "meno di un minuto" if minutes < 1 else f"circa {minutes:.0f} minuti"
        print(f"Piano: {len(plan)} richieste su {', '.join(engines)}, {duration}.")
        if args.prova:
            return 0
        os.makedirs(args.uscita, exist_ok=True)
    except UsageError as error:
        print(f"{SCRIPT_NAME}: {error}", file=sys.stderr)
        return 2
    except OSError as error:
        print(f"{SCRIPT_NAME}: cartella d'uscita non utilizzabile: {error}", file=sys.stderr)
        return 2

    suggestions, log = [], []
    try:
        collect(plan, args.pausa, suggestions, log)
    except KeyboardInterrupt:
        write_atomic(args.uscita, "suggerimenti.parziale.tsv", SUGGESTION_HEADER, suggestions)
        write_atomic(args.uscita, "registro.parziale.tsv", LOG_HEADER, log)
        print(f"{SCRIPT_NAME}: interrotto dopo {len(log)} richieste; dati parziali nei file .parziale.tsv", file=sys.stderr)
        return 130
    write_atomic(args.uscita, "suggerimenti.tsv", SUGGESTION_HEADER, suggestions)
    write_atomic(args.uscita, "registro.tsv", LOG_HEADER, log)
    for line in summary(engines, suggestions, log):
        print(line)
    return 1 if any(row[5] != "ok" for row in log) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
