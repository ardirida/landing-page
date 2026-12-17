#!/usr/bin/env python3
"""campiona-ai.py: pone le stesse domande più volte agli assistenti AI via API.

Perché esiste: una risposta di un assistente cambia a ogni esecuzione, e una
sola risposta non dice niente; ripetendo ogni domanda e sommando gli esiti
si vede quali ricerche l'assistente fa per rispondere, quali fonti cita e
quali marchi nomina, con la frequenza di ciascuno.

Uso: python3 campiona-ai.py --motori MOTORE=MODELLO[,...] [opzioni] FILE_DOMANDE

  --motori ELENCO     openai=MODELLO, claude=MODELLO o entrambi, separati da
                      virgola; il nome del modello si legge alla data sulla
                      documentazione del fornitore, perché cambia spesso
  --ripetizioni N     volte in cui si pone ogni domanda a ogni motore, da 1 a
                      10 (predefinito 3)
  --marchi FILE       un marchio per riga, oppure MARCHIO<TAB>DOMINIO: si
                      contano le risposte che nominano il marchio e quelle
                      che citano il dominio
  --paese CODICE      paese da cui si simula la ricerca (predefinito IT)
  --citta NOME        città da cui si simula la ricerca (facoltativa)
  --fuso ZONA         fuso orario (predefinito Europe/Rome)
  --ricerche-max N    tetto delle ricerche per risposta, da 1 a 10
                      (predefinito 5)
  --pausa SECONDI     pausa fra due chiamate, almeno 1 (predefinito 2)
  --uscita CARTELLA   cartella dei risultati (obbligatoria con --esegui)
  --esegui            chiama davvero le API, a pagamento; senza, stampa solo
                      il piano e non usa la rete
  -h, --help          stampa questo testo ed esce con 0

FILE_DOMANDE: una domanda per riga, in UTF-8; righe vuote e righe che
iniziano con # si ignorano. Una riga CODICE<TAB>DOMANDA dà il codice alla
domanda; altrimenti le domande si numerano D01, D02 e così via.
Le chiavi si leggono solo dalle variabili d'ambiente OPENAI_API_KEY e
ANTHROPIC_API_KEY, che la persona imposta da sé: mai dagli argomenti, mai
stampate.

Che cosa fa: senza --esegui stampa domande, motori, chiamate e ricerche
massime da pagare. Con --esegui pone ogni domanda a ogni motore con la
ricerca web attiva e il luogo indicato, una chiamata alla volta, e il motore
decide da sé se e quanto cercare, come nelle app. Da ogni risposta ricava le
ricerche fatte, le fonti consultate, le fonti citate nel testo e i marchi
nominati; poi somma per domanda e per motore. Un rifiuto o un errore si
registra come misura senza dato e non si ripete; dopo tre fallimenti di
seguito lo stesso motore si ferma.
Che cosa resta fuori: le risposte delle app (ChatGPT, Gemini, AI Mode,
Copilot, Perplexity), che hanno altre istruzioni, personalizzazione e
condizioni d'uso; Gemini via API, le cui condizioni sulla ricerca con Google
vietano di raccogliere e analizzare le risposte; le ricerche intermedie che
un motore non restituisce; ogni giudizio sul contenuto delle risposte.
Legge: FILE_DOMANDE, FILE dei marchi, le due variabili d'ambiente.
Scrive: solo nella CARTELLA, a raccolta finita: risposte.jsonl (ogni
risposta per intero), ricerche.tsv, fonti.tsv, marchi.tsv e registro.tsv; se
interrotto, gli stessi file con .parziale prima dell'estensione.
Output: il piano; a fine raccolta, per motore, risposte riuscite e fallite,
ricerche eseguite e le cinque fonti più citate.
Codici d'uscita: 0 ogni chiamata ha avuto risposta; 1 almeno una chiamata
fallita (scritta nel registro); 2 uso scorretto o chiave mancante, e niente
è stato scritto né chiamato; 130 se interrotto.
Requisiti: Python 3.8 o successivo, senza librerie esterne; la rete e le
chiavi dei fornitori scelti.
Esempio: python3 campiona-ai.py --motori openai=MODELLO,claude=MODELLO
         --marchi marchi.txt --citta Bergamo --uscita studio/ai --esegui
         domande.txt
"""

import argparse
import collections
import datetime
import json
import os
import re
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request

SCRIPT_NAME = "campiona-ai.py"
ENGINES = ("openai", "claude")
KEY_ENV = {"openai": "OPENAI_API_KEY", "claude": "ANTHROPIC_API_KEY"}
# Indirizzi delle API; le variabili d'ambiente servono solo alle prove del
# repository, che li sostituiscono con un server locale.
DEFAULT_BASES = {"openai": "https://api.openai.com", "claude": "https://api.anthropic.com"}
BASE_ENV = {"openai": "CAMPIONA_AI_URL_OPENAI", "claude": "CAMPIONA_AI_URL_CLAUDE"}
# Versione dell'API di Claude documentata a dicembre 2026.
CLAUDE_API_VERSION = "2026-10-21"
# Strumento di ricerca base di Claude: chiamato direttamente, senza il filtro
# dinamico che passa dall'esecuzione di codice, così ogni ricerca è un blocco
# server_tool_use leggibile nella risposta.
CLAUDE_SEARCH_TOOL = "web_search_20250305"
CLAUDE_MAX_TOKENS = 4096
# Una risposta lunga in pausa si riprende al massimo cinque volte.
CLAUDE_MAX_CONTINUATIONS = 5
# Una risposta con più ricerche e il ragionamento può richiedere minuti.
TIMEOUT_SECONDS = 300
MAX_CONSECUTIVE_FAILURES = 3
PRICE_PAGES = {
    "openai": "https://developers.openai.com/api/docs/pricing",
    "claude": "https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool",
}


class UsageError(Exception):
    """Uso scorretto: si esce con 2 senza chiamare né scrivere."""


def read_lines(path, what):
    try:
        with open(path, encoding="utf-8") as handle:
            lines = handle.read().splitlines()
    except FileNotFoundError:
        raise UsageError(f"file {what} non trovato: {path}")
    except UnicodeDecodeError:
        raise UsageError(f"il file {what} non è in UTF-8: {path}")
    return [line for line in lines if line.strip() and not line.strip().startswith("#")]


def read_questions(path):
    questions, seen = [], set()
    for index, line in enumerate(read_lines(path, "delle domande"), 1):
        code, _, text = line.partition("\t")
        if not text:
            code, text = f"D{index:02d}", code
        code, text = code.strip(), " ".join(text.split())
        if code in seen:
            raise UsageError(f"codice di domanda ripetuto: {code}")
        seen.add(code)
        questions.append((code, text))
    if not questions:
        raise UsageError(f"nessuna domanda in {path}")
    return questions


def read_brands(path):
    brands = []
    for line in read_lines(path, "dei marchi"):
        name, _, domain = line.partition("\t")
        name, domain = " ".join(name.split()), domain.strip().lower()
        if domain.startswith("www."):
            domain = domain[4:]
        brands.append((name, domain))
    return brands


def parse_engines(value):
    engines = {}
    for item in value.split(","):
        engine, _, model = item.strip().partition("=")
        engine, model = engine.strip(), model.strip()
        if engine not in ENGINES or not model:
            raise UsageError(f"--motori: «{item.strip()}» non è MOTORE=MODELLO con MOTORE fra {', '.join(ENGINES)}")
        if engine in engines:
            raise UsageError(f"--motori: {engine} ripetuto")
        engines[engine] = model
    return engines


def location(args):
    place = {"type": "approximate", "country": args.paese, "timezone": args.fuso}
    if args.citta:
        place["city"] = args.citta
    return place


def post_json(url, headers, body):
    """Restituisce (esito, json): l'esito è ok oppure la causa del fallimento."""
    data = json.dumps(body).encode("utf-8")
    request = urllib.request.Request(url, data=data, method="POST", headers=dict(headers, **{"Content-Type": "application/json"}))
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            payload = response.read()
    except urllib.error.HTTPError as error:
        return f"HTTP {error.code}", None
    except (urllib.error.URLError, OSError) as error:
        return f"errore di rete: {getattr(error, 'reason', error)}", None
    try:
        return "ok", json.loads(payload.decode("utf-8"))
    except ValueError as error:
        return f"risposta illeggibile: {error}", None


def ask_openai(model, question, args, key):
    body = {
        "model": model,
        "input": question,
        "tools": [{"type": "web_search", "user_location": location(args)}],
        "include": ["web_search_call.action.sources"],
        "max_tool_calls": args.ricerche_max,
    }
    base = os.environ.get(BASE_ENV["openai"]) or DEFAULT_BASES["openai"]
    outcome, payload = post_json(f"{base}/v1/responses", {"Authorization": f"Bearer {key}"}, body)
    result = {"ricerche": [], "fonti": [], "citazioni": [], "testo": "", "ricerche_pagate": 0}
    if outcome != "ok":
        return outcome, result
    if not isinstance(payload, dict) or not isinstance(payload.get("output"), list):
        return "risposta illeggibile: manca output", result
    texts = []
    for item in payload["output"]:
        if not isinstance(item, dict):
            continue
        if item.get("type") == "web_search_call":
            action = item.get("action") or {}
            if action.get("type") == "search":
                result["ricerche_pagate"] += 1
                queries = action.get("queries") or []
                if isinstance(action.get("query"), str):
                    queries = [action["query"]] + list(queries)
                result["ricerche"].extend(query for query in queries if isinstance(query, str))
            for source in action.get("sources") or []:
                if isinstance(source, dict) and isinstance(source.get("url"), str):
                    result["fonti"].append(source["url"])
        elif item.get("type") == "message":
            for part in item.get("content") or []:
                if isinstance(part, dict) and part.get("type") == "output_text":
                    texts.append(part.get("text") or "")
                    for note in part.get("annotations") or []:
                        if isinstance(note, dict) and note.get("type") == "url_citation" and isinstance(note.get("url"), str):
                            result["citazioni"].append(note["url"])
    result["testo"] = "\n".join(texts)
    if payload.get("status") not in (None, "completed"):
        return f"risposta incompleta: {payload.get('status')}", result
    return "ok", result


def ask_claude(model, question, args, key):
    tool = {"type": CLAUDE_SEARCH_TOOL, "name": "web_search", "max_uses": args.ricerche_max, "user_location": location(args)}
    messages = [{"role": "user", "content": question}]
    base = os.environ.get(BASE_ENV["claude"]) or DEFAULT_BASES["claude"]
    headers = {"x-api-key": key, "anthropic-version": CLAUDE_API_VERSION}
    result = {"ricerche": [], "fonti": [], "citazioni": [], "testo": "", "ricerche_pagate": 0}
    texts, assistant_blocks = [], []
    for _ in range(CLAUDE_MAX_CONTINUATIONS + 1):
        body = {"model": model, "max_tokens": CLAUDE_MAX_TOKENS, "messages": messages, "tools": [tool]}
        outcome, payload = post_json(f"{base}/v1/messages", headers, body)
        if outcome != "ok":
            return outcome, result
        if not isinstance(payload, dict) or not isinstance(payload.get("content"), list):
            return "risposta illeggibile: manca content", result
        usage = (payload.get("usage") or {}).get("server_tool_use") or {}
        result["ricerche_pagate"] += int(usage.get("web_search_requests") or 0)
        for block in payload["content"]:
            if not isinstance(block, dict):
                continue
            kind = block.get("type")
            if kind == "server_tool_use" and block.get("name") == "web_search":
                query = (block.get("input") or {}).get("query")
                if isinstance(query, str):
                    result["ricerche"].append(query)
            elif kind == "web_search_tool_result" and isinstance(block.get("content"), list):
                for found in block["content"]:
                    if isinstance(found, dict) and isinstance(found.get("url"), str):
                        result["fonti"].append(found["url"])
            elif kind == "text":
                texts.append(block.get("text") or "")
                for citation in block.get("citations") or []:
                    if isinstance(citation, dict) and isinstance(citation.get("url"), str):
                        result["citazioni"].append(citation["url"])
        if payload.get("stop_reason") != "pause_turn":
            result["testo"] = "".join(texts)
            if payload.get("stop_reason") == "max_tokens":
                return "risposta troncata: max_tokens", result
            return "ok", result
        # Una risposta in pausa si riprende rimandando così com'è tutto ciò che
        # l'assistente ha scritto fin lì.
        assistant_blocks.extend(payload["content"])
        messages = messages[:1] + [{"role": "assistant", "content": assistant_blocks}]
    result["testo"] = "".join(texts)
    return f"risposta ancora in pausa dopo {CLAUDE_MAX_CONTINUATIONS} riprese", result


ASK = {"openai": ask_openai, "claude": ask_claude}


def host(url):
    name = (urllib.parse.urlsplit(url).hostname or "").lower()
    return name[4:] if name.startswith("www.") else name


def domain_matches(url_host, domain):
    return bool(domain) and (url_host == domain or url_host.endswith("." + domain))


def brands_named(text, brands):
    """Marchi nominati nel testo, nell'ordine della prima comparsa."""
    folded = text.casefold()
    found = []
    for name, _ in brands:
        match = re.search(r"(?<!\w)" + re.escape(name.casefold()) + r"(?!\w)", folded)
        if match:
            found.append((match.start(), name))
    return [name for _, name in sorted(found)]


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def collect(plan, args, keys, brands, records, log):
    """Riempie records e log man mano, così un'interruzione non perde i dati."""
    failures_in_a_row = collections.Counter()
    stopped = set()
    first = True
    for engine, model, code, question, repetition in plan:
        if engine in stopped:
            log.append((now(), engine, model, code, repetition, "non chiamata: motore fermato dopo i fallimenti", 0, 0, 0))
            continue
        if not first:
            time.sleep(args.pausa)
        first = False
        started = time.monotonic()
        outcome, result = ASK[engine](model, question, args, keys[engine])
        seconds = round(time.monotonic() - started, 1)
        record = {
            "data_ora": now(), "motore": engine, "modello": model, "domanda_codice": code, "domanda": question,
            "ripetizione": repetition, "esito": outcome, "luogo": location(args),
            "ricerche": result["ricerche"], "fonti_consultate": result["fonti"], "fonti_citate": result["citazioni"],
            "marchi_nominati": brands_named(result["testo"], brands), "ricerche_pagate": result["ricerche_pagate"],
            "testo": result["testo"],
        }
        records.append(record)
        log.append((record["data_ora"], engine, model, code, repetition, outcome, len(result["ricerche"]), len(result["citazioni"]), seconds))
        if outcome == "ok":
            failures_in_a_row[engine] = 0
            continue
        failures_in_a_row[engine] += 1
        if failures_in_a_row[engine] >= MAX_CONSECUTIVE_FAILURES:
            stopped.add(engine)
            print(f"{SCRIPT_NAME}: {engine} fermato dopo {MAX_CONSECUTIVE_FAILURES} fallimenti di seguito", file=sys.stderr)


def normalise(text):
    return " ".join(text.casefold().split())


def aggregate(records, brands):
    """Somme per motore e domanda: ogni voce conta una volta per risposta."""
    ok = [record for record in records if record["esito"] == "ok"]
    answers = collections.Counter((r["motore"], r["domanda_codice"]) for r in ok)
    answers_by_engine = collections.Counter(r["motore"] for r in ok)
    questions = {r["domanda_codice"]: r["domanda"] for r in records}

    query_count, query_form = collections.Counter(), {}
    for record in ok:
        first_forms = {}
        for query in record["ricerche"]:
            first_forms.setdefault(normalise(query), query)
        for norm, form in first_forms.items():
            key = (record["motore"], record["domanda_codice"], norm)
            query_count[key] += 1
            query_form.setdefault(key, form)
    query_rows = sorted(
        ((engine, code, questions[code], query_form[(engine, code, norm)], count, answers[(engine, code)])
         for (engine, code, norm), count in query_count.items()),
        key=lambda row: (row[0], row[1], -row[4], row[3]),
    )

    cited, consulted = collections.Counter(), collections.Counter()
    for record in ok:
        for name in {host(url) for url in record["fonti_citate"]} - {""}:
            cited[(record["motore"], name)] += 1
        for name in {host(url) for url in record["fonti_consultate"]} - {""}:
            consulted[(record["motore"], name)] += 1
    source_rows = sorted(
        ((engine, name, cited[(engine, name)], consulted[(engine, name)], answers_by_engine[engine])
         for engine, name in set(cited) | set(consulted)),
        key=lambda row: (row[0], -row[2], -row[3], row[1]),
    )

    brand_rows = []
    groups = [(engine, code) for engine, code in sorted(answers)] + [(engine, "tutte") for engine in sorted(answers_by_engine)]
    for engine, code in groups:
        pool = [r for r in ok if r["motore"] == engine and code in ("tutte", r["domanda_codice"])]
        for name, domain in brands:
            named = sum(1 for r in pool if name in r["marchi_nominati"])
            linked = sum(1 for r in pool if any(domain_matches(host(url), domain) for url in r["fonti_citate"]))
            share = f"{100 * named / len(pool):.1f}" if pool else "0.0"
            brand_rows.append((engine, code, name, domain or "-", named, linked, len(pool), share))
    return query_rows, source_rows, brand_rows


def clean(field):
    return " ".join(str(field).split())


def write_atomic(directory, name, text):
    handle, temporary = tempfile.mkstemp(dir=directory, prefix=f".{name}.", suffix=".tmp")
    try:
        with os.fdopen(handle, "w", encoding="utf-8", newline="\n") as output:
            output.write(text)
        os.replace(temporary, os.path.join(directory, name))
    except BaseException:
        if os.path.exists(temporary):
            os.unlink(temporary)
        raise


def tsv(header, rows):
    return "".join("\t".join(clean(field) for field in row) + "\n" for row in [header] + list(rows))


def write_results(directory, records, log, brands, suffix=""):
    query_rows, source_rows, brand_rows = aggregate(records, brands)

    def name(base, extension):
        return f"{base}{suffix}.{extension}"

    write_atomic(directory, name("risposte", "jsonl"), "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records))
    write_atomic(directory, name("ricerche", "tsv"), tsv(("motore", "domanda_codice", "domanda", "ricerca", "risposte_con_la_ricerca", "risposte"), query_rows))
    write_atomic(directory, name("fonti", "tsv"), tsv(("motore", "dominio", "risposte_che_lo_citano", "risposte_che_lo_consultano", "risposte"), source_rows))
    write_atomic(directory, name("marchi", "tsv"), tsv(("motore", "domanda_codice", "marchio", "dominio", "risposte_che_lo_nominano", "risposte_che_citano_il_dominio", "risposte", "quota_nominato_percento"), brand_rows))
    write_atomic(directory, name("registro", "tsv"), tsv(("data_ora", "motore", "modello", "domanda_codice", "ripetizione", "esito", "ricerche", "citazioni", "secondi"), log))
    return source_rows


def parse_args(argv):
    parser = argparse.ArgumentParser(prog=SCRIPT_NAME, add_help=False)
    parser.add_argument("domande", nargs="?")
    parser.add_argument("--motori")
    parser.add_argument("--ripetizioni", type=int, default=3)
    parser.add_argument("--marchi")
    parser.add_argument("--paese", default="IT")
    parser.add_argument("--citta")
    parser.add_argument("--fuso", default="Europe/Rome")
    parser.add_argument("--ricerche-max", dest="ricerche_max", type=int, default=5)
    parser.add_argument("--pausa", type=float, default=2.0)
    parser.add_argument("--uscita")
    parser.add_argument("--esegui", action="store_true")
    parser.add_argument("-h", "--help", action="store_true")
    try:
        return parser.parse_args(argv)
    except SystemExit:
        raise UsageError("opzioni non valide; --help spiega l'uso")


def prepare(args):
    if not args.domande:
        raise UsageError("manca FILE_DOMANDE")
    if not args.motori:
        raise UsageError("manca --motori, per esempio openai=MODELLO,claude=MODELLO")
    if not 1 <= args.ripetizioni <= 10:
        raise UsageError("--ripetizioni fra 1 e 10")
    if not 1 <= args.ricerche_max <= 10:
        raise UsageError("--ricerche-max fra 1 e 10")
    if args.pausa < 1:
        raise UsageError("--pausa sotto 1 secondo")
    if not re.fullmatch(r"[A-Z]{2}", args.paese):
        raise UsageError("--paese è un codice di due lettere maiuscole, per esempio IT")
    engines = parse_engines(args.motori)
    questions = read_questions(args.domande)
    brands = read_brands(args.marchi) if args.marchi else []
    plan = [
        (engine, model, code, question, repetition)
        for repetition in range(1, args.ripetizioni + 1)
        for code, question in questions
        for engine, model in engines.items()
    ]
    return engines, questions, brands, plan


def print_plan(engines, questions, args, plan):
    print(f"Domande: {len(questions)}. Ripetizioni: {args.ripetizioni}. Luogo: {args.citta or 'nessuna città'}, {args.paese}.")
    for engine, model in engines.items():
        calls = sum(1 for row in plan if row[0] == engine)
        print(f"{engine} ({model}): {calls} chiamate, al massimo {calls * args.ricerche_max} ricerche pagate, più i token; prezzi alla data: {PRICE_PAGES[engine]}")


def main(argv):
    try:
        args = parse_args(argv)
        if args.help:
            print(__doc__.strip())
            return 0
        engines, questions, brands, plan = prepare(args)
        print_plan(engines, questions, args, plan)
        if not args.esegui:
            print("Solo il piano: nessuna chiamata. Per chiamare davvero si aggiunge --esegui.")
            return 0
        if not args.uscita:
            raise UsageError("manca --uscita CARTELLA")
        keys = {engine: os.environ.get(KEY_ENV[engine], "").strip() for engine in engines}
        missing = [KEY_ENV[engine] for engine, key in keys.items() if not key]
        if missing:
            raise UsageError(f"chiave mancante: imposta {', '.join(missing)} nell'ambiente, senza scriverla nella chat")
        os.makedirs(args.uscita, exist_ok=True)
    except UsageError as error:
        print(f"{SCRIPT_NAME}: {error}", file=sys.stderr)
        return 2
    except OSError as error:
        print(f"{SCRIPT_NAME}: cartella d'uscita non utilizzabile: {error}", file=sys.stderr)
        return 2

    records, log = [], []
    try:
        collect(plan, args, keys, brands, records, log)
    except KeyboardInterrupt:
        write_results(args.uscita, records, log, brands, suffix=".parziale")
        print(f"{SCRIPT_NAME}: interrotto dopo {len(records)} chiamate; dati parziali nei file .parziale", file=sys.stderr)
        return 130
    source_rows = write_results(args.uscita, records, log, brands)
    for engine in engines:
        mine = [r for r in records if r["motore"] == engine]
        good = [r for r in mine if r["esito"] == "ok"]
        paid = sum(r["ricerche_pagate"] for r in mine)
        print(f"{engine}: {len(good)} risposte riuscite su {len(mine)}, {paid} ricerche eseguite")
        top = [f"{row[1]} ({row[2]})" for row in source_rows if row[0] == engine and row[2] > 0][:5]
        print(f"  fonti più citate: {', '.join(top) if top else 'nessuna'}")
    return 1 if any(r["esito"] != "ok" for r in records) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
