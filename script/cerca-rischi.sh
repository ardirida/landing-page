#!/usr/bin/env bash
# cerca-rischi.sh: cerca nel codice di una landing i punti rischiosi più comuni.
#
# Perché esiste: i difetti più frequenti di sicurezza, privacy, accessibilità,
# prestazioni e forma si riconoscono da una riga di codice, e trovarli prima
# degli strumenti di verifica costa pochi secondi.
#
# Uso: bash cerca-rischi.sh [--output FILE] CARTELLA
#
#   --output FILE  scrive anche il rapporto in FILE, sostituito per intero
#                  solo quando il controllo è finito
#   -h, --help     stampa questo testo ed esce con 0
#
# Che cosa fa: cerca per righe nei file sorgente di CARTELLA (HTML, PHP, JS,
# TS, componenti dei framework, CSS, configurazioni del server, JSON, testi)
# e stampa per ogni controllo [ok] se non trova niente, [??] con le righe da
# guardare (al massimo 20 per controllo) oppure [NO] se la ricerca non è
# riuscita. Le righe che possono contenere un segreto si mostrano senza il
# contenuto.
# Che cosa resta fuori: le cartelle di dipendenze e generate (node_modules,
# vendor, dist, build, .git e simili), i file .env, i tag spezzati su più
# righe, ogni giudizio: una riga trovata va guardata, non è per forza un
# errore.
# Legge: i file di CARTELLA. Scrive: solo FILE, se indicato. Non usa la rete.
# Output: un blocco per area, poi il resoconto con i conteggi.
# Codici d'uscita: 0 nessuna riga da guardare; 1 righe da guardare o una
# ricerca non riuscita; 2 uso scorretto, cartella o strumenti mancanti, e
# niente è stato scritto; 129, 130 o 143 se interrotto.
# Requisiti: bash 3.2 o successivo; grep con --include ed --exclude-dir (GNU
# grep o quello di macOS), find, sed, awk, sort, wc, tr, mktemp.
# Esempio: bash cerca-rischi.sh --output esiti/rischi.txt progetti/dentista
# ---

if [ -z "${BASH_VERSION:-}" ]; then
  printf '%s\n' 'cerca-rischi.sh: va lanciato con bash, per esempio: bash cerca-rischi.sh --help' >&2
  exit 2
fi

set -uo pipefail
# Ricerca per byte: lo stesso esito in ogni lingua del sistema, e i file non in
# UTF-8 si leggono invece di essere saltati come binari.
export LC_ALL=C

readonly SCRIPT_NAME='cerca-rischi.sh'
# Righe mostrate per controllo: bastano a capire il problema senza sommergere
# il rapporto; il totale resta contato per intero.
readonly MAX_LINES_PER_CHECK=20
# Trattino lungo (U+2014) e trattino medio (U+2013) come byte UTF-8.
readonly DASH_PATTERN=$'\xe2\x80\x94|\xe2\x80\x93'
# Cartelle di dipendenze, generate o di strumenti: il loro codice non è del progetto.
EXCLUDED_DIRS=(node_modules vendor dist build .git .next .nuxt .svelte-kit .output .astro .vercel .netlify coverage reports)
readonly EXCLUDED_DIRS
SOURCE_GLOBS=('*.html' '*.htm' '*.php' '*.phtml' '*.js' '*.mjs' '*.cjs' '*.ts' '*.tsx' '*.jsx' '*.vue' '*.svelte' '*.astro' '*.twig' '*.njk' '*.liquid' '*.hbs' '*.css' '*.scss' '.htaccess' '*.htaccess' '*.conf' '*.json' '*.yml' '*.yaml' '*.py' '*.txt' '*.xml')
readonly SOURCE_GLOBS
MARKUP_GLOBS=('*.html' '*.htm' '*.php' '*.phtml' '*.jsx' '*.tsx' '*.vue' '*.svelte' '*.astro' '*.twig' '*.njk' '*.liquid' '*.hbs')
readonly MARKUP_GLOBS
SCRIPT_GLOBS=('*.js' '*.mjs' '*.cjs' '*.ts' '*.tsx' '*.jsx' '*.vue' '*.svelte' '*.astro' '*.html' '*.php')
readonly SCRIPT_GLOBS
STYLE_GLOBS=('*.css' '*.scss' '*.html' '*.vue' '*.svelte' '*.astro')
readonly STYLE_GLOBS
SERVER_GLOBS=('.htaccess' '*.htaccess' '*.conf' '*.php' '*.js' '*.mjs' '*.ts' '*.json' '*.toml' '*.yml' '*.yaml')
readonly SERVER_GLOBS

ROOT=''
WORK_DIR=''
OUTPUT_TMP=''
search_failed=0
checks_clean=0
checks_flagged=0
checks_failed=0
lines_total=0

# usage: stampa l'intestazione di questo file come aiuto.
usage() {
  sed -n '2,/^# ---$/{/^# ---$/d;s/^# \{0,1\}//;p;}' "${BASH_SOURCE[0]}"
}

# die MESSAGGIO [CODICE]: scrive l'errore su stderr ed esce (2 se non indicato).
die() {
  printf '%s: %s\n' "$SCRIPT_NAME" "$1" >&2
  exit "${2:-2}"
}

# cleanup: toglie la cartella temporanea privata, se esiste.
cleanup() {
  if [ -n "$WORK_DIR" ] && [ -d "$WORK_DIR" ]; then
    rm -rf -- "${WORK_DIR:?}"
  fi
  if [ -n "$OUTPUT_TMP" ] && [ -f "$OUTPUT_TMP" ]; then
    rm -f -- "$OUTPUT_TMP"
  fi
}

# search PATTERN [GLOB...]: righe di ROOT che corrispondono all'espressione
# estesa PATTERN nei file dei GLOB (tutti i sorgenti se non ce ne sono), in
# WORK_DIR/matches. Segna search_failed se grep non ha potuto leggere.
search() {
  local pattern="$1" dir glob rc
  shift
  local -a args
  args=(-rnIE)
  for dir in "${EXCLUDED_DIRS[@]}"; do args+=("--exclude-dir=$dir"); done
  if [ "$#" -gt 0 ]; then
    for glob in "$@"; do args+=("--include=$glob"); done
  else
    for glob in "${SOURCE_GLOBS[@]}"; do args+=("--include=$glob"); done
  fi
  grep "${args[@]}" -e "$pattern" -- "$ROOT" >"$WORK_DIR/matches" 2>"$WORK_DIR/errors"
  rc=$?
  if [ "$rc" -gt 1 ]; then check_errors; fi
}

# check_errors: segna search_failed se in WORK_DIR/errors c'è un errore che non
# riguarda un file o una cartella illeggibile, già segnalati una volta dal primo
# controllo; lascia in WORK_DIR/errors solo quegli errori.
check_errors() {
  if [ -s "$WORK_DIR/unreadable" ]; then
    grep -v -F -f "$WORK_DIR/unreadable" -- "$WORK_DIR/errors" >"$WORK_DIR/other_errors"
  else
    cp -- "$WORK_DIR/errors" "$WORK_DIR/other_errors"
  fi
  mv -f -- "$WORK_DIR/other_errors" "$WORK_DIR/errors"
  if [ -s "$WORK_DIR/errors" ]; then search_failed=1; fi
}

# filter_lines MODO PATTERN: tiene (keep) o toglie (drop) dalle righe trovate
# quelle che contengono PATTERN, senza distinguere maiuscole e minuscole.
filter_lines() {
  local mode="$1" pattern="$2" rc
  if [ "$mode" = keep ]; then
    grep -iE -e "$pattern" -- "$WORK_DIR/matches" >"$WORK_DIR/filtered" 2>>"$WORK_DIR/errors"
  else
    grep -viE -e "$pattern" -- "$WORK_DIR/matches" >"$WORK_DIR/filtered" 2>>"$WORK_DIR/errors"
  fi
  rc=$?
  if [ "$rc" -gt 1 ]; then search_failed=1; fi
  mv -f -- "$WORK_DIR/filtered" "$WORK_DIR/matches"
}

# hide_content: nelle righe trovate lascia solo file e numero di riga, perché
# il contenuto può essere un segreto che non deve finire nel rapporto.
hide_content() {
  awk '{ if (match($0, /:[0-9]+:/)) print substr($0, 1, RSTART + RLENGTH - 2) ": [contenuto non mostrato]"; else print }' \
    "$WORK_DIR/matches" >"$WORK_DIR/filtered"
  mv -f -- "$WORK_DIR/filtered" "$WORK_DIR/matches"
}

# report ETICHETTA: stampa l'esito del controllo appena eseguito e aggiorna i conteggi.
report() {
  local label="$1" count shown line
  if [ "$search_failed" -eq 1 ]; then
    checks_failed=$((checks_failed + 1))
    printf '[NO] %s: ricerca non riuscita, %s\n' "$label" "$(head -n 1 -- "$WORK_DIR/errors")"
  elif [ ! -s "$WORK_DIR/matches" ]; then
    checks_clean=$((checks_clean + 1))
    printf '[ok] %s\n' "$label"
  else
    checks_flagged=$((checks_flagged + 1))
    # Ordine per file e numero di riga: lo stesso rapporto su ogni macchina.
    sort -t ':' -k1,1 -k2,2n -o "$WORK_DIR/matches" -- "$WORK_DIR/matches"
    count="$(wc -l <"$WORK_DIR/matches" | tr -d ' ')"
    lines_total=$((lines_total + count))
    printf '[??] %s (%s)\n' "$label" "$count"
    shown=0
    while IFS= read -r line || [ -n "$line" ]; do
      [ "$shown" -lt "$MAX_LINES_PER_CHECK" ] || break
      printf '     %s\n' "${line#"$ROOT"/}"
      shown=$((shown + 1))
    done <"$WORK_DIR/matches"
    if [ "$count" -gt "$MAX_LINES_PER_CHECK" ]; then
      printf '     altre %s righe non mostrate\n' "$((count - MAX_LINES_PER_CHECK))"
    fi
  fi
  search_failed=0
  : >"$WORK_DIR/matches"
  : >"$WORK_DIR/errors"
}

# list_files ESPRESSIONE_NOMI...: elenca separati da NUL i file di ROOT fuori
# dalle cartelle escluse, con i criteri di nome di find passati come argomenti.
list_files() {
  local dir first=1
  local -a prune
  prune=()
  for dir in "${EXCLUDED_DIRS[@]}"; do
    if [ "$first" -eq 1 ]; then prune+=(-name "$dir"); first=0; else prune+=(-o -name "$dir"); fi
  done
  find "$ROOT" \( "${prune[@]}" \) -prune -o -type f \( "$@" \) -print0 2>>"$WORK_DIR/errors"
}

# check_unreadable: file e cartelle che non si possono leggere; le ricerche li
# saltano, quindi il rapporto è incompleto finché restano illeggibili.
check_unreadable() {
  local path dir first=1
  local -a prune
  prune=()
  for dir in "${EXCLUDED_DIRS[@]}"; do
    if [ "$first" -eq 1 ]; then prune+=(-name "$dir"); first=0; else prune+=(-o -name "$dir"); fi
  done
  # Qui file e cartelle insieme: list_files elenca solo i file.
  while IFS= read -r -d '' path; do
    if [ ! -r "$path" ] || { [ -d "$path" ] && [ ! -x "$path" ]; }; then
      printf '%s\n' "$path" >>"$WORK_DIR/unreadable"
    fi
  done < <(find "$ROOT" \( "${prune[@]}" \) -prune -o \( -type f -o -type d \) -print0 2>/dev/null)
  if [ -s "$WORK_DIR/unreadable" ]; then
    cp -- "$WORK_DIR/unreadable" "$WORK_DIR/matches"
    search_failed=1
    printf '%s\n' 'file o cartelle senza permesso di lettura, elencati sotto' >"$WORK_DIR/errors"
  fi
  if [ "$search_failed" -eq 1 ]; then
    checks_failed=$((checks_failed + 1))
    printf '[NO] File leggibili: %s\n' "$(head -n 1 -- "$WORK_DIR/errors")"
    while IFS= read -r path || [ -n "$path" ]; do
      printf '     %s\n' "${path#"$ROOT"/}"
    done <"$WORK_DIR/matches"
  else
    checks_clean=$((checks_clean + 1))
    printf '%s\n' '[ok] File leggibili'
  fi
  search_failed=0
  : >"$WORK_DIR/matches"
  : >"$WORK_DIR/errors"
}

# check_multiple_h1: file di markup con più di un h1.
check_multiple_h1() {
  local file count
  while IFS= read -r -d '' file; do
    count="$(grep -oiE '<h1([[:space:]>]|$)' -- "$file" 2>>"$WORK_DIR/errors" | wc -l | tr -d ' ')"
    if [ "${count:-0}" -gt 1 ]; then
      printf '%s: %s h1\n' "$file" "$count" >>"$WORK_DIR/matches"
    fi
  done < <(list_files -name '*.html' -o -name '*.htm' -o -name '*.php' -o -name '*.vue' -o -name '*.svelte' -o -name '*.astro' -o -name '*.jsx' -o -name '*.tsx')
  check_errors
  report "File con più di un h1 (verifica che siano pagine o componenti diversi)"
}

# check_version_names: file con nomi che portano tracce di versioni o copie.
check_version_names() {
  local file
  local version_re='([-_. ])(v[0-9]+|nuov[oa]|new|final[e]?|old|vecchi[oa]|cop(y|ia)|bak|backup|orig)(\.[[:alnum:]]+)?$'
  shopt -s nocasematch
  while IFS= read -r -d '' file; do
    if [[ "${file##*/}" =~ $version_re ]]; then
      printf '%s\n' "$file" >>"$WORK_DIR/matches"
    fi
  done < <(list_files -name '*')
  shopt -u nocasematch
  check_errors
  report "Nomi di file con tracce di versioni o copie (-v2, -final, -old, copia)"
}

run_checks() {
  printf '# Rischi nel codice di %s\n\n' "$ROOT"
  check_unreadable
  printf '\n# Sicurezza\n'
  search '\.(innerHTML|outerHTML)[[:space:]]*\+?=|insertAdjacentHTML|document\.write(ln)?[[:space:]]*\(|\.srcdoc[[:space:]]*=|createContextualFragment' "${SCRIPT_GLOBS[@]}"
  report "HTML inserito da stringhe nel DOM (innerHTML, outerHTML, insertAdjacentHTML, document.write, srcdoc, createContextualFragment)"
  search 'dangerouslySetInnerHTML|v-html=|\{@html|set:html=' "${SCRIPT_GLOBS[@]}"
  report "HTML grezzo nei framework (dangerouslySetInnerHTML, v-html, {@html}, set:html)"
  search '\.(html|append|prepend|before|after|replaceWith)\([^)]|\$\([[:space:]]*["'\''`][[:space:]]*<' "${SCRIPT_GLOBS[@]}"
  filter_lines keep '\$|jQuery'
  report "jQuery con HTML (.html(, .append(, \$(\"<...)"
  search '(^|[^.[:alnum:]_])eval[[:space:]]*\(|new[[:space:]]+Function[[:space:]]*\(|set(Timeout|Interval)[[:space:]]*\([[:space:]]*["'\''`]' "${SCRIPT_GLOBS[@]}"
  report "Codice eseguito da stringhe (eval, new Function, setTimeout o setInterval con stringa)"
  search '["'\''`(=][[:space:]]*javascript:' "${MARKUP_GLOBS[@]}" "${SCRIPT_GLOBS[@]}"
  report "URL javascript: nel codice"
  search '<script[^>]+src=["'\'']?(https?:)?//' "${MARKUP_GLOBS[@]}"
  filter_lines drop 'integrity='
  report "Script esterni senza integrity"
  search '<link[^>]+rel=["'\'']?stylesheet[^>]+href=["'\'']?(https?:)?//|<link[^>]+href=["'\'']?(https?:)?//[^>]+rel=["'\'']?stylesheet' "${MARKUP_GLOBS[@]}"
  filter_lines drop 'integrity='
  report "Fogli di stile esterni senza integrity"
  search '(src|href|action|srcset)=["'\'']?http://' "${MARKUP_GLOBS[@]}"
  filter_lines drop 'http://(localhost|127\.0\.0\.1|www\.w3\.org)'
  report "Risorse caricate in http:// (contenuto misto)"
  search 'target=["'\'']?_blank' "${MARKUP_GLOBS[@]}"
  filter_lines drop 'noopener|noreferrer'
  report "target=\"_blank\" senza rel=\"noopener\""
  search '[[:space:]]on[a-z]+[[:space:]]*=[[:space:]]*["'\'']|[[:space:]]style[[:space:]]*=[[:space:]]*["'\'']' "${MARKUP_GLOBS[@]}"
  report "Gestori di eventi e attributi style in linea (bloccati da una CSP senza 'unsafe-inline')"
  search 'unsafe-inline|unsafe-eval'
  report "CSP con unsafe-inline o unsafe-eval"
  search '([Rr]eferrer-[Pp]olicy|referrerpolicy)[^;]*no-referrer([^-]|$)|<form[^>]*noreferrer' "${MARKUP_GLOBS[@]}" "${SERVER_GLOBS[@]}"
  report "no-referrer (il modulo inviato senza JavaScript arriverebbe con Origin: null)"
  search '(^|[^[:alnum:]_>:])mail[[:space:]]*\(' '*.php' '*.phtml'
  report "PHP: mail() (intestazioni e quinto parametro senza dati esterni)"
  search '(^|[^[:alnum:]_])(unserialize|shell_exec|exec|system|passthru|proc_open|popen)[[:space:]]*\(|(include|require)(_once)?[[:space:]]*\(?[[:space:]]*\$' '*.php' '*.phtml'
  report "PHP: unserialize, esecuzione di comandi, include con variabili"
  search 'catch[[:space:]]*\([[:space:]]*\\?Exception[[:space:]]+\$' '*.php'
  report "PHP: catch (Exception) dove forse serve \\Throwable"
  search "display_errors['\"]?[[:space:]]*(,|=|[[:space:]])[[:space:]]*['\"]?(1|[Oo]n|true|TRUE)|[=(,][[:space:]]*@[[:alpha:]_]+[[:space:]]*\\(" '*.php' '*.phtml' '.htaccess' '*.htaccess' '*.ini'
  report "PHP: errori mostrati o zittiti (display_errors attivo, operatore @)"
  search 'pickle\.loads?\(|yaml\.load\([^)]*\)|shell[[:space:]]*=[[:space:]]*True' '*.py'
  filter_lines drop 'SafeLoader|safe_load'
  report "Python: deserializzazione o shell insicure (pickle, yaml.load, shell=True)"
  # Valori di almeno 12 caratteri: sotto, troppi falsi positivi su parole comuni
  # assegnate a variabili come token o password nei moduli d'esempio.
  search '(sk_live_|rk_live_|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{35}|xox[baprs]-|gh[pousr]_[0-9A-Za-z]{30,}|-----BEGIN ([A-Z]+ )?PRIVATE KEY|(api[_-]?key|apiKey|API_KEY|secret|SECRET|password|PASSWORD|passwd|token|TOKEN)["'\'']?[[:space:]]*[:=][[:space:]]*["'\''][^"'\''[:space:]]{12,})'
  # shellcheck disable=SC2016 # i $ sono caratteri da cercare nel codice, non variabili della shell
  filter_lines drop 'example|esempio|placeholder|changeme|xxx|\$\{|process\.env|import\.meta\.env|getenv|\$_ENV'
  hide_content
  report "Possibili chiavi o segreti nel codice (righe mostrate senza il contenuto)"
  search '__proto__|constructor\.prototype' "${SCRIPT_GLOBS[@]}"
  report "Fusioni profonde con chiavi esterne (__proto__, constructor.prototype)"
  search 'postMessage\([^)]*,[[:space:]]*["'\'']\*["'\'']|addEventListener\([[:space:]]*["'\'']message' "${SCRIPT_GLOBS[@]}"
  report "postMessage verso * o ricezione senza controllo di origin"

  printf '\n# Privacy\n'
  search 'fonts\.googleapis\.com|fonts\.gstatic\.com|googletagmanager\.com|google-analytics\.com|connect\.facebook\.net|maps\.googleapis\.com|youtube\.com/embed|player\.vimeo\.com|cdn\.jsdelivr\.net|unpkg\.com|cdnjs\.cloudflare\.com' "${MARKUP_GLOBS[@]}" "${STYLE_GLOBS[@]}" "${SCRIPT_GLOBS[@]}"
  report "Risorse di terze parti (caratteri, statistiche, social, mappe, video, CDN)"
  search '(localStorage|sessionStorage|indexedDB)\.|document\.cookie' "${SCRIPT_GLOBS[@]}"
  report "Storage e cookie del browser (consenso se non tecnico; try/catch attorno)"

  printf '\n# Accessibilità\n'
  search '<html([[:space:]>]|$)' "${MARKUP_GLOBS[@]}"
  filter_lines drop 'lang='
  report "Elemento html senza lang"
  search 'user-scalable[[:space:]]*=[[:space:]]*(no|0)|maximum-scale[[:space:]]*=[[:space:]]*1([^.0-9]|\.0|$)' "${MARKUP_GLOBS[@]}"
  report "Zoom bloccato (user-scalable=no, maximum-scale=1)"
  search 'outline[[:space:]]*:[[:space:]]*(none|0)([[:space:]]|;|$)' "${STYLE_GLOBS[@]}"
  report "Focus nascosto (outline: none o 0 senza un sostituto vicino)"
  search '<img([[:space:]>]|$)' "${MARKUP_GLOBS[@]}"
  filter_lines drop 'alt=|alt[[:space:]]|\{\.\.\.'
  report "Immagini senza alt sulla stessa riga"
  search '<img([[:space:]>]|$)' "${MARKUP_GLOBS[@]}"
  filter_lines drop 'width=.*height=|height=.*width=|\{\.\.\.'
  report "Immagini senza width e height sulla stessa riga"
  search '<button([[:space:]>]|$)' "${MARKUP_GLOBS[@]}"
  filter_lines drop 'type='
  report "Pulsanti senza type esplicito"
  search 'tabindex=["'\'']?[1-9]' "${MARKUP_GLOBS[@]}"
  report "tabindex positivi"
  search '<(div|span|li|td|img)[^>]+(onclick|@click|on:click|onClick)=' "${MARKUP_GLOBS[@]}"
  report "Comandi su elementi non interattivi (onclick su div o span)"
  search 'autocomplete=["'\'']?off' "${MARKUP_GLOBS[@]}"
  report "autocomplete=\"off\" (su un campo trappola non basta; sui dati personali ostacola)"

  printf '\n# Struttura\n'
  check_multiple_h1

  printf '\n# Prestazioni e indicizzazione\n'
  search 'noindex' "${MARKUP_GLOBS[@]}" '.htaccess' '*.htaccess' '*.conf' '*.txt'
  report "noindex nel codice (giusto solo per pagine da escludere)"
  search 'url\([^)]*\.(ttf|otf|woff)["'\'']?\)' "${STYLE_GLOBS[@]}"
  report "Caratteri non WOFF2"

  printf '\n# Forma\n'
  search "$DASH_PATTERN" "${SOURCE_GLOBS[@]}" '*.md'
  report "Trattini lunghi o medi (si riscrivono con virgola, due punti o parentesi)"
  search '\[(DA COMPLETARE|DA ACCERTARE|DA RIVERIFICARE|IPOTESI|NON PROVATA|VERIFICATO)' "${MARKUP_GLOBS[@]}" '*.json' '*.txt' '*.xml'
  report "Segnaposto e marcatori nei file del sito (bloccano la pubblicazione)"
  search '(^|[^[:alnum:]_])(TODO|FIXME)([^[:alnum:]_]|$)'
  report "TODO e FIXME nel codice (il lavoro aperto va nei documenti di stato)"
  check_version_names

  printf '\nControlli: %s riusciti, %s da guardare, %s falliti, 0 non verificabili.\n' "$checks_clean" "$checks_flagged" "$checks_failed"
  printf 'Righe da guardare: %s\n' "$lines_total"
  if [ "$checks_failed" -gt 0 ]; then
    printf '%s\n' 'Almeno un controllo fallito: il rapporto è incompleto.'
  elif [ "$checks_flagged" -gt 0 ]; then
    printf 'Nessun controllo fallito; %s da guardare, segnati [??]: ogni riga va risolta o motivata per scritto.\n' "$checks_flagged"
  else
    printf '%s\n' 'Tutti i controlli passati.'
  fi
}

main() {
  local output='' tool missing='' output_dir
  while [ "$#" -gt 0 ]; do
    case "$1" in
      -h|--help) usage; exit 0 ;;
      --output)
        if [ "$#" -lt 2 ] || [ -z "$2" ]; then
          die "--output vuole il percorso di un file. Per l'elenco: bash ${BASH_SOURCE[0]} --help"
        fi
        output="$2"; shift 2 ;;
      --) shift; break ;;
      -*) die "argomento non riconosciuto: «$1». Per l'elenco: bash ${BASH_SOURCE[0]} --help" ;;
      *) break ;;
    esac
  done
  [ "$#" -eq 1 ] || die "serve una sola CARTELLA da controllare. Per l'elenco: bash ${BASH_SOURCE[0]} --help"
  [ -d "$1" ] || die "la cartella non esiste: $1. Niente è stato scritto."
  for tool in grep find sed awk sort wc tr mktemp dirname head cp mv; do
    command -v "$tool" >/dev/null 2>&1 || missing="$missing $tool"
  done
  [ -z "$missing" ] || die "mancano i comandi:$missing. Installali e rilancia. Niente è stato scritto."
  if [ -n "$output" ]; then
    output_dir="$(dirname -- "$output")"
    if [ ! -d "$output_dir" ] || [ ! -w "$output_dir" ]; then
      die "la cartella del file di uscita non esiste o non è scrivibile: $output_dir. Crea la cartella con mkdir -p e rilancia. Niente è stato scritto."
    fi
    [ ! -d "$output" ] || die "il file di uscita è una cartella: $output. Niente è stato scritto."
  fi

  ROOT="${1%/}"
  [ -n "$ROOT" ] || ROOT='/'
  readonly ROOT
  WORK_DIR="$(mktemp -d "${TMPDIR:-/tmp}/cerca-rischi.XXXXXX")" || die "impossibile creare una cartella temporanea. Niente è stato scritto."
  trap cleanup EXIT
  trap 'exit 129' HUP
  trap 'exit 130' INT
  trap 'exit 143' TERM
  : >"$WORK_DIR/matches"
  : >"$WORK_DIR/errors"
  : >"$WORK_DIR/unreadable"
  # Le ricerche usano --include ed --exclude-dir: un grep che non le conosce
  # (per esempio quello di BusyBox) renderebbe ogni controllo non riuscito.
  printf '%s\n' 'x' >"$WORK_DIR/probe.txt"
  if ! grep -rnIE --include='*.txt' --exclude-dir=none -e x -- "$WORK_DIR" >/dev/null 2>&1; then
    die "il grep di questo sistema non conosce --include ed --exclude-dir: installa GNU grep e rilancia. Niente è stato scritto."
  fi
  rm -f -- "$WORK_DIR/probe.txt"

  run_checks >"$WORK_DIR/report"
  cat -- "$WORK_DIR/report"
  if [ -n "$output" ]; then
    # Copia accanto alla destinazione e rename: il file appare solo completo.
    OUTPUT_TMP="$output.tmp.$$"
    if ! cp -- "$WORK_DIR/report" "$OUTPUT_TMP" || ! mv -f -- "$OUTPUT_TMP" "$output"; then
      die "rapporto non scritto in $output: controlla spazio e permessi." 1
    fi
  fi
  if [ "$checks_failed" -gt 0 ] || [ "$lines_total" -gt 0 ]; then
    exit 1
  fi
  exit 0
}

if [ "${BASH_SOURCE[0]}" = "$0" ]; then
  main "$@"
fi
