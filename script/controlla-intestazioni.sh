#!/usr/bin/env bash
# controlla-intestazioni.sh: controlla una landing pubblicata, dall'esterno.
#
# Perché esiste: redirect, certificato, intestazioni e file di protocollo
# dipendono dall'hosting e si vedono solo sul sito vero; questo script li
# misura in un minuto, con un esito per voce.
#
# Uso: bash controlla-intestazioni.sh [--output FILE] https://www.dominio.it
#
#   --output FILE  scrive anche il rapporto in FILE, sostituito per intero
#                  solo quando il controllo è finito
#   -h, --help     stampa questo testo ed esce con 0
#
# Che cosa fa: con sole richieste GET verso l'indirizzo canonico indicato
# (in HTTPS) controlla redirect da HTTP, dalla variante con o senza www e da
# /index.html, scadenza del certificato, intestazioni di sicurezza, tipo e
# compressione, cache, noindex e canonical, robots.txt, sitemap.xml, llms.txt,
# security.txt, favicon.ico, risposta di un indirizzo inesistente e HTTP/2.
# Stampa per ogni voce [ok], [NO] se non va, [??] se va guardata, [--] se
# non è verificabile da qui.
# Che cosa resta fuori: le pagine diverse dalla home, il modulo, il contenuto
# della CSP oltre le direttive principali, ogni azione che scrive sul sito.
# Legge: le risposte del sito. Scrive: solo FILE, se indicato. Usa la rete.
# Output: un blocco per area, poi il resoconto con i conteggi.
# Codici d'uscita: 0 nessuna voce [NO]; 1 almeno una voce [NO]; 2 uso
# scorretto o strumenti mancanti, e niente è stato scritto; 3 la pagina non
# risponde (con il motivo: DNS, connessione, tempo scaduto, certificato);
# 129, 130 o 143 se interrotto.
# Requisiti: bash 3.2 o successivo, curl; openssl facoltativo, per la
# scadenza del certificato quando curl non la mostra.
# Esempio: bash controlla-intestazioni.sh --output esiti/sito.txt https://www.dominio.it
# ---

if [ -z "${BASH_VERSION:-}" ]; then
  printf '%s\n' 'controlla-intestazioni.sh: va lanciato con bash, per esempio: bash controlla-intestazioni.sh --help' >&2
  exit 2
fi

set -uo pipefail
export LC_ALL=C

readonly SCRIPT_NAME='controlla-intestazioni.sh'
# Tempo massimo di connessione e di ogni richiesta: un hosting sano risponde in
# meno di un secondo; 10 e 20 secondi lasciano margine a reti mobili e hosting
# lenti, e oltre l'esito è comunque un guasto da segnalare.
readonly CONNECT_TIMEOUT_SECONDS=10
readonly REQUEST_TIMEOUT_SECONDS=20
# Tempo massimo per leggere il certificato con openssl, che non ne ha uno suo.
readonly OPENSSL_TIMEOUT_SECONDS=10
# Sotto questa soglia la scadenza del certificato è un guasto vicino: il
# rinnovo automatico di solito parte prima.
readonly CERT_MIN_DAYS=15
# HSTS: un anno è il valore finale delle regole; sotto, solo in introduzione.
readonly HSTS_FINAL_SECONDS=31536000
# security.txt: Expires a meno di un anno nel futuro (RFC 9116).
readonly SECURITY_TXT_MAX_DAYS=366
readonly SECONDS_PER_DAY=86400
CURL_OPTS=(-sS --proto '=http,https' --connect-timeout "$CONNECT_TIMEOUT_SECONDS" --max-time "$REQUEST_TIMEOUT_SECONDS" -A 'Mozilla/5.0 (compatible; controlla-intestazioni)')
readonly CURL_OPTS

BASE=''
HOST=''
WORK_DIR=''
OUTPUT_TMP=''
count_ok=0
count_no=0
count_warn=0
count_na=0

# usage: stampa l'intestazione di questo file come aiuto.
usage() {
  sed -n '2,/^# ---$/{/^# ---$/d;s/^# \{0,1\}//;p;}' "${BASH_SOURCE[0]}"
}

# die MESSAGGIO [CODICE]: scrive l'errore su stderr ed esce (2 se non indicato).
die() {
  printf '%s: %s\n' "$SCRIPT_NAME" "$1" >&2
  exit "${2:-2}"
}

# cleanup: toglie la cartella temporanea e un file di uscita rimasto a metà.
cleanup() {
  if [ -n "$WORK_DIR" ] && [ -d "$WORK_DIR" ]; then
    rm -rf -- "${WORK_DIR:?}"
  fi
  if [ -n "$OUTPUT_TMP" ] && [ -f "$OUTPUT_TMP" ]; then
    rm -f -- "$OUTPUT_TMP"
  fi
}

ok() { printf '[ok] %s\n' "$1"; count_ok=$((count_ok + 1)); }
no() { printf '[NO] %s\n' "$1"; count_no=$((count_no + 1)); }
warn() { printf '[??] %s\n' "$1"; count_warn=$((count_warn + 1)); }
na() { printf '[--] %s\n' "$1"; count_na=$((count_na + 1)); }
lower() { printf '%s' "$1" | tr '[:upper:]' '[:lower:]'; }

# header_value NOME FILE: valore dell'intestazione NOME nell'ultima risposta
# salvata in FILE, senza distinguere maiuscole; più righe unite da ", ".
header_value() {
  awk -v n="$(lower "$1")" '
    /^HTTP\// { delete h; next }
    {
      line = $0; sub(/\r$/, "", line)
      i = index(line, ":"); if (i == 0) next
      k = tolower(substr(line, 1, i - 1)); v = substr(line, i + 1); sub(/^[ \t]+/, "", v)
      if (k in h) h[k] = h[k] ", " v; else h[k] = v
    }
    END { if (n in h) print h[n] }
  ' "$2"
}

# unreachable_reason INDIRIZZO: motivo per cui l'indirizzo non risponde, dal codice d'uscita di curl.
unreachable_reason() {
  local rc=0
  curl "${CURL_OPTS[@]}" -o /dev/null "$1" 2>/dev/null || rc=$?
  case "$rc" in
    6) printf 'nome di dominio non risolto (DNS)' ;;
    7) printf 'connessione rifiutata' ;;
    28) printf 'tempo scaduto dopo %s secondi' "$REQUEST_TIMEOUT_SECONDS" ;;
    35) printf 'negoziazione TLS fallita' ;;
    51|58|60|77|83|90|91) printf 'certificato non valido (scaduto, di un altro nome, non attendibile o revocato)' ;;
    *) printf 'errore di rete (codice di curl %s)' "$rc" ;;
  esac
}

# probe INDIRIZZO: stato e destinazione senza seguire i redirect ("000 " se nessuno risponde).
probe() {
  local out
  out="$(curl "${CURL_OPTS[@]}" -o /dev/null -w '%{http_code} %{redirect_url}' "$1" 2>/dev/null)"
  printf '%s' "${out:-000 }"
}

# fetch INDIRIZZO CORPO [INTESTAZIONI]: scarica con la compressione che curl
# sa decodificare e stampa lo stato ("000" se nessuno risponde).
fetch() {
  local code
  code="$(curl "${CURL_OPTS[@]}" --compressed -D "${3:-/dev/null}" -o "$2" -w '%{http_code}' "$1" 2>/dev/null)"
  printf '%s' "${code:-000}"
}

# days_from_civil ANNO MESE GIORNO: giorni dal 1970-01-01 nel calendario
# gregoriano (algoritmo days_from_civil di Howard Hinnant).
days_from_civil() {
  local y=$((10#$1)) m=$((10#$2)) d=$((10#$3)) era yoe doy doe
  if [ "$m" -le 2 ]; then y=$((y - 1)); fi
  era=$(( (y >= 0 ? y : y - 399) / 400 ))
  yoe=$(( y - era * 400 ))
  doy=$(( (153 * (m > 2 ? m - 3 : m + 9) + 2) / 5 + d - 1 ))
  doe=$(( yoe * 365 + yoe / 4 - yoe / 100 + doy ))
  printf '%s' "$(( era * 146097 + doe - 719468 ))"
}

# to_epoch DATA: secondi dal 1970 in UTC di una data del certificato
# ("Feb 22 23:53:08 2027 GMT") o in ISO 8601 ("2027-06-30T22:00:00.000Z",
# anche con lo scostamento "+02:00"); niente se la forma non è una di queste.
# Calcolata in bash, così il risultato non dipende dal comando date del sistema.
to_epoch() {
  local value="$1" months='JanFebMarAprMayJunJulAugSepOctNovDec' month index days offset=0 sign
  local cert_re='^([A-Z][a-z][a-z])[[:space:]]+([0-9]{1,2})[[:space:]]+([0-9]{2}):([0-9]{2}):([0-9]{2})[[:space:]]+([0-9]{4})([[:space:]]+GMT)?$'
  local iso_re='^([0-9]{4})-([0-9]{2})-([0-9]{2})[Tt ]([0-9]{2}):([0-9]{2}):([0-9]{2})(\.[0-9]+)?([Zz]|([+-])([0-9]{2}):?([0-9]{2}))$'
  if [[ "$value" =~ $cert_re ]]; then
    month="${BASH_REMATCH[1]}"
    index="${months%%"$month"*}"
    [ "${#index}" -lt "${#months}" ] || return 0
    days="$(days_from_civil "${BASH_REMATCH[6]}" $(( ${#index} / 3 + 1 )) "${BASH_REMATCH[2]}")"
    printf '%s\n' "$(( days * 86400 + 10#${BASH_REMATCH[3]} * 3600 + 10#${BASH_REMATCH[4]} * 60 + 10#${BASH_REMATCH[5]} ))"
  elif [[ "$value" =~ $iso_re ]]; then
    if [ -n "${BASH_REMATCH[9]}" ]; then
      sign="${BASH_REMATCH[9]}"
      offset=$(( 10#${BASH_REMATCH[10]} * 3600 + 10#${BASH_REMATCH[11]} * 60 ))
      if [ "$sign" = "+" ]; then offset=$(( -offset )); fi
    fi
    days="$(days_from_civil "${BASH_REMATCH[1]}" "${BASH_REMATCH[2]}" "${BASH_REMATCH[3]}")"
    printf '%s\n' "$(( days * 86400 + 10#${BASH_REMATCH[4]} * 3600 + 10#${BASH_REMATCH[5]} * 60 + 10#${BASH_REMATCH[6]} + offset ))"
  fi
}

# with_timeout SECONDI COMANDO...: lancia il comando con un tempo massimo, con
# timeout o con perl; restituisce 124 se nessuno dei due è disponibile.
with_timeout() {
  local seconds="$1"
  shift
  if command -v timeout >/dev/null 2>&1; then
    timeout "$seconds" "$@"
  elif command -v perl >/dev/null 2>&1; then
    perl -e 'alarm shift @ARGV; exec @ARGV' "$seconds" "$@"
  else
    return 124
  fi
}

# check_redirect INDIRIZZO DESCRIZIONE: un solo redirect permanente verso BASE/.
check_redirect() {
  local url="$1" first_hop target
  read -r first_hop target <<<"$(probe "$url")"
  if [ "$first_hop" = "000" ]; then
    na "$url non risponde ($2)"
  elif [ "$first_hop" = "404" ] || [ "$first_hop" = "410" ]; then
    na "$url risponde $first_hop ($2)"
  elif [ "$first_hop" = "301" ] && [ "$target" = "$BASE/" ]; then
    ok "$url porta a $BASE/ in un passaggio (301)"
  elif [ "$first_hop" = "308" ] && [ "$target" = "$BASE/" ]; then
    warn "$url porta a $BASE/ con 308: Google lo tratta come 301, le linee guida di Bing nominano solo 301"
  elif [[ "$first_hop" =~ ^30[27]$ ]] && [ "$target" = "$BASE/" ]; then
    no "$url porta a $BASE/ con $first_hop, che è temporaneo: per un cambio permanente serve 301"
  elif [[ "$first_hop" =~ ^30[1278]$ ]]; then
    no "$url porta a $target ($first_hop), non direttamente a $BASE/: due salti sono ammessi solo per l'iscrizione di HSTS a preload"
  else
    no "$url risponde $first_hop invece di un redirect permanente a $BASE/"
  fi
}

check_reachability_and_redirects() {
  local status alt_host
  printf '# Sito: %s\n\n# Raggiungibilità e redirect\n' "$BASE"
  status="$(fetch "$BASE/" "$WORK_DIR/body" "$WORK_DIR/headers")"
  if [ "$status" = "000" ]; then
    printf '[NO] %s/ non risponde: %s\n' "$BASE" "$(unreachable_reason "$BASE/")"
    count_no=$((count_no + 1))
    return 3
  fi
  if [ "$status" = "200" ]; then ok "$BASE/ risponde 200"; else no "$BASE/ risponde $status invece di 200: deve essere l'indirizzo canonico"; fi
  check_redirect "http://$HOST/" "manca la porta 80"
  if [[ "$HOST" == www.* ]]; then alt_host="${HOST#www.}"; else alt_host="www.$HOST"; fi
  check_redirect "https://$alt_host/" "normale se la variante non esiste nel DNS"
  check_redirect "http://$alt_host/" "normale se la variante non esiste nel DNS"
  check_redirect "$BASE/index.html" "la pagina non è servita da un file index.html"
  return 0
}

check_certificate() {
  local value cert_epoch days_left now
  printf '\n# Certificato HTTPS\n'
  value="$(curl "${CURL_OPTS[@]}" -v -o /dev/null "$BASE/" 2>&1 | sed -n 's/^\*[[:space:]]*expire date:[[:space:]]*//p' | head -n 1)"
  if [ -z "$value" ] && command -v openssl >/dev/null 2>&1; then
    value="$(with_timeout "$OPENSSL_TIMEOUT_SECONDS" openssl s_client -servername "${HOST%%:*}" -connect "${HOST%%:*}:443" </dev/null 2>/dev/null \
      | openssl x509 -noout -enddate 2>/dev/null | sed -n 's/^notAfter=//p')"
  fi
  if [ -z "$value" ]; then
    na "Scadenza del certificato non leggibile da curl né da openssl"
    return 0
  fi
  cert_epoch="$(to_epoch "$value")"
  if [ -z "$cert_epoch" ]; then
    na "Scadenza del certificato in una forma non prevista: $value"
    return 0
  fi
  now="$(date -u +%s)"
  days_left=$(( (cert_epoch - now) / SECONDS_PER_DAY ))
  if [ "$cert_epoch" -le "$now" ]; then
    no "Certificato scaduto ($value)"
  elif [ "$days_left" -lt "$CERT_MIN_DAYS" ]; then
    warn "Certificato in scadenza fra $days_left giorni ($value): verifica che il rinnovo automatico sia attivo"
  else
    ok "Certificato valido per altri $days_left giorni ($value)"
  fi
}

check_security_headers() {
  local value csp
  printf '\n# Intestazioni di sicurezza\n'
  value="$(header_value strict-transport-security "$WORK_DIR/headers")"
  if [ -z "$value" ]; then
    no "Strict-Transport-Security assente"
  elif [[ "$value" =~ max-age=([0-9]+) ]] && [ "${BASH_REMATCH[1]}" -lt "$HSTS_FINAL_SECONDS" ]; then
    warn "Strict-Transport-Security: $value (sotto un anno: va bene solo durante l'introduzione graduale)"
  else
    ok "Strict-Transport-Security: $value"
  fi

  csp="$(header_value content-security-policy "$WORK_DIR/headers")"
  if [ -z "$csp" ]; then
    if grep -qiE 'http-equiv=["'\'']?content-security-policy' "$WORK_DIR/body"; then
      warn "CSP solo nel <meta>: frame-ancestors, report-uri e sandbox non hanno effetto"
      csp="$(grep -oiE 'http-equiv=["'\'']?content-security-policy["'\'']?[^>]*' "$WORK_DIR/body" | head -n 1)"
    elif [ -n "$(header_value content-security-policy-report-only "$WORK_DIR/headers")" ]; then
      no "CSP solo in Report-Only: segnala ma non protegge"
    else
      no "Content-Security-Policy assente"
    fi
  fi
  if [ -n "$csp" ]; then
    ok "Content-Security-Policy presente"
    if [[ "$csp" == *"unsafe-inline"* && "$csp" != *"'nonce-"* && "$csp" != *"'sha"* ]]; then no "CSP con 'unsafe-inline' senza nonce né hash"; fi
    if [[ "$csp" == *"unsafe-eval"* ]]; then no "CSP con 'unsafe-eval'"; fi
    if ! [[ "$csp" == *"object-src 'none'"* || "$csp" == *"default-src 'none'"* ]]; then no "CSP senza object-src 'none'"; fi
    if [[ "$csp" != *"base-uri"* ]]; then no "CSP senza base-uri"; fi
    if [[ "$csp" != *"form-action"* ]]; then no "CSP senza form-action"; fi
  fi

  value="$(header_value content-security-policy "$WORK_DIR/headers")"
  if [[ "$value" == *"frame-ancestors"* ]] || [ -n "$(header_value x-frame-options "$WORK_DIR/headers")" ]; then
    ok "Protezione dall'incorniciamento (frame-ancestors o X-Frame-Options)"
  else
    no "Né frame-ancestors nell'intestazione CSP né X-Frame-Options"
  fi

  value="$(header_value x-content-type-options "$WORK_DIR/headers")"
  if [ "$(lower "$value")" = "nosniff" ]; then ok "X-Content-Type-Options: nosniff"; else no "X-Content-Type-Options: nosniff assente"; fi

  value="$(lower "$(header_value referrer-policy "$WORK_DIR/headers")")"
  if [ -z "$value" ]; then
    no "Referrer-Policy assente"
  elif [[ "$value" =~ (^|[ ,])no-referrer($|[ ,]) ]]; then
    no "Referrer-Policy: no-referrer fa arrivare Origin: null dal modulo inviato senza JavaScript"
  else
    ok "Referrer-Policy: $value"
  fi

  value="$(header_value permissions-policy "$WORK_DIR/headers")"
  if [ -n "$value" ]; then ok "Permissions-Policy presente"; else no "Permissions-Policy assente"; fi
  value="$(header_value cross-origin-opener-policy "$WORK_DIR/headers")"
  if [ -n "$value" ]; then ok "Cross-Origin-Opener-Policy: $value"; else no "Cross-Origin-Opener-Policy assente"; fi
  value="$(header_value cross-origin-resource-policy "$WORK_DIR/headers")"
  if [ -n "$value" ]; then ok "Cross-Origin-Resource-Policy: $value"; else warn "Cross-Origin-Resource-Policy assente sulla pagina (consigliata same-origin)"; fi
  value="$(header_value x-powered-by "$WORK_DIR/headers")"
  if [ -z "$value" ]; then ok "Nessun X-Powered-By"; else no "X-Powered-By rivela il software: $value"; fi
  value="$(header_value server "$WORK_DIR/headers")"
  if [[ "$value" =~ [0-9]+\.[0-9]+ ]]; then no "Server rivela la versione: $value"; else ok "Server senza versione"; fi
}

check_type_compression_cache() {
  local value http_version curl_features
  printf '\n# Tipo, compressione, cache e protocollo\n'
  value="$(lower "$(header_value content-type "$WORK_DIR/headers")")"
  if [[ "$value" == text/html* && "$value" == *"charset=utf-8"* ]]; then ok "Content-Type: $value"; else no "Content-Type dell'HTML senza text/html e charset=utf-8: ${value:-assente}"; fi
  value="$(header_value content-encoding "$WORK_DIR/headers")"
  if [[ "$value" =~ (br|gzip|zstd) ]]; then ok "HTML compresso ($value)"; else no "HTML non compresso"; fi
  value="$(lower "$(header_value vary "$WORK_DIR/headers")")"
  if [[ "$value" == *"accept-encoding"* ]]; then ok "Vary: Accept-Encoding"; else no "Vary senza Accept-Encoding: una cache può servire la versione compressa a chi non la sa leggere"; fi
  value="$(header_value cache-control "$WORK_DIR/headers")"
  if [ -z "$value" ]; then
    warn "Cache-Control assente sull'HTML (consigliato no-cache)"
  elif [[ "$value" =~ (no-cache|max-age=0|must-revalidate|no-store) ]]; then
    ok "HTML rivalidato (Cache-Control: $value)"
  else
    no "HTML in cache senza rivalidazione (Cache-Control: $value)"
  fi
  # Prima in una variabile: con pipefail un grep -q in coda a una pipe può far
  # fallire il comando che scrive e dare un falso negativo.
  curl_features="$(curl --version 2>/dev/null)"
  if [[ "$curl_features" != *HTTP2* ]]; then
    na "HTTP/2: questo curl non lo supporta"
    return 0
  fi
  http_version="$(curl "${CURL_OPTS[@]}" -o /dev/null -w '%{http_version}' "$BASE/" 2>/dev/null)"
  if [ "$http_version" = "2" ] || [ "$http_version" = "3" ]; then ok "HTTP/$http_version"; else no "HTTP/${http_version:-?}: serve HTTP/2 o HTTP/3"; fi
}

check_indexing() {
  local value canonical status directive line known
  printf '\n# Indicizzazione\n'
  value="$(header_value x-robots-tag "$WORK_DIR/headers")"
  if [[ "$(lower "$value")" == *noindex* ]]; then no "X-Robots-Tag con noindex sulla home"; else ok "Nessun X-Robots-Tag noindex sulla home"; fi
  # Un meta robots vale anche fuori dal head, quindi si cerca in tutto l'HTML.
  if grep -qiE '<meta[^>]+name=["'\'']?robots["'\'']?[^>]+noindex|<meta[^>]+content=["'\'']?[^"'\'']*noindex[^>]+name=["'\'']?robots' "$WORK_DIR/body"; then
    no "meta robots con noindex nella home"
  else
    ok "Nessun meta robots noindex nella home"
  fi
  canonical="$(grep -oiE '<link[^>]+rel=["'\'']?canonical["'\'']?[^>]*>' "$WORK_DIR/body" | head -n 1 | sed -n 's/.*href=["'\'']\{0,1\}\([^"'\'' >]*\).*/\1/p')"
  if [ -z "$canonical" ]; then
    no "link rel=canonical assente"
  elif [ "$canonical" = "$BASE/" ]; then
    ok "canonical: $canonical"
  else
    no "canonical è $canonical invece di $BASE/ (assoluto e uguale all'indirizzo canonico)"
  fi

  status="$(fetch "$BASE/robots.txt" "$WORK_DIR/robots" "$WORK_DIR/robots-headers")"
  if [ "$status" != "200" ]; then
    no "robots.txt risponde $status"
  else
    ok "robots.txt risponde 200"
    value="$(lower "$(header_value content-type "$WORK_DIR/robots-headers")")"
    if [[ "$value" == text/plain* ]]; then ok "robots.txt servito come text/plain"; else no "robots.txt servito come ${value:-tipo assente}"; fi
    if grep -qiE '^sitemap:[[:space:]]*https://' "$WORK_DIR/robots"; then
      ok "robots.txt dichiara la sitemap con un indirizzo assoluto"
    else
      no "robots.txt senza riga Sitemap con indirizzo assoluto"
    fi
    if awk '{ l = tolower($0); sub(/\r$/, "", l) } l ~ /^user-agent:[ \t]*\*/ { g = 1; next } l ~ /^user-agent:/ { g = 0 } g && l ~ /^disallow:[ \t]*\/[ \t]*$/ { f = 1 } END { exit !f }' "$WORK_DIR/robots"; then
      no "robots.txt blocca tutto il sito a User-agent: *"
    fi
    value=''
    known=''
    while IFS= read -r line || [ -n "$line" ]; do
      line="${line%$'\r'}"
      line="${line%%#*}"
      [[ "$line" =~ ^[[:space:]]*$ ]] && continue
      directive="$(lower "${line%%:*}")"
      directive="${directive//[[:space:]]/}"
      case "$directive" in
        user-agent|allow|disallow|sitemap) ;;
        # Conosciute dall'audit robots-txt di Lighthouse, ma senza effetto sui motori principali.
        crawl-delay|clean-param|host|request-rate|visit-time|noindex|content-signal|license|agentmap|schemamap) known="$known ${line%%:*}" ;;
        *) value="$value ${line%%:*}" ;;
      esac
    done <"$WORK_DIR/robots"
    if [ -n "$value" ]; then
      no "robots.txt con direttive sconosciute, che fanno fallire l'audit robots-txt di Lighthouse:$value"
    elif [ -n "$known" ]; then
      warn "robots.txt con direttive che i motori principali ignorano:$known"
    else
      ok "robots.txt con le sole direttive User-agent, Allow, Disallow e Sitemap"
    fi
  fi

  status="$(fetch "$BASE/sitemap.xml" "$WORK_DIR/sitemap")"
  if [ "$status" = "200" ] && grep -qE '<sitemapindex' "$WORK_DIR/sitemap"; then
    na "sitemap.xml è un indice di sitemap: che contenga $BASE/ si verifica nelle sitemap che elenca"
  elif [ "$status" = "200" ] && grep -qE '<urlset' "$WORK_DIR/sitemap"; then
    if grep -qF "<loc>$BASE/</loc>" "$WORK_DIR/sitemap"; then ok "sitemap.xml contiene $BASE/"; else no "sitemap.xml non contiene <loc>$BASE/</loc>: sitemap e canonical devono coincidere"; fi
  else
    no "sitemap.xml risponde $status o non è una sitemap (se ha un altro indirizzo, verificalo in robots.txt)"
  fi

  read -r status value <<<"$(probe "$BASE/pagina-che-non-esiste-$RANDOM$RANDOM")"
  if [ "$status" = "404" ] || [ "$status" = "410" ]; then
    ok "Un indirizzo inesistente risponde $status"
  elif [[ "$status" =~ ^30[1278]$ ]]; then
    no "Un indirizzo inesistente reindirizza a $value: Google lo tratta come soft 404"
  else
    no "Un indirizzo inesistente risponde $status invece di 404"
  fi
}

check_protocol_files() {
  local status value expires_epoch now max_epoch
  printf '\n# File di protocollo\n'
  status="$(fetch "$BASE/llms.txt" "$WORK_DIR/llms" "$WORK_DIR/llms-headers")"
  if [ "$status" = "404" ] || [ "$status" = "410" ]; then
    na "/llms.txt assente: facoltativo"
  elif [ "$status" = "200" ]; then
    value="$(lower "$(header_value content-type "$WORK_DIR/llms-headers")")"
    if grep -qi '<html' "$WORK_DIR/llms" || [[ "$value" == text/html* ]]; then
      no "/llms.txt risponde 200 con HTML: è un 404 mascherato"
    elif [[ "$(head -n 1 "$WORK_DIR/llms")" =~ ^#\ [^[:space:]] ]] && grep -qE '\[[^]]+\]\([^)]+\)' "$WORK_DIR/llms"; then
      ok "/llms.txt con titolo e link Markdown"
    else
      no "/llms.txt senza la riga '# Nome' in testa o senza link Markdown"
    fi
  else
    no "/llms.txt risponde $status"
  fi

  status="$(fetch "$BASE/.well-known/security.txt" "$WORK_DIR/security" "$WORK_DIR/security-headers")"
  if [ "$status" != "200" ]; then
    no "/.well-known/security.txt risponde $status"
  else
    ok "/.well-known/security.txt risponde 200"
    value="$(lower "$(header_value content-type "$WORK_DIR/security-headers")")"
    if [[ "$value" == text/plain* ]]; then ok "security.txt servito come text/plain"; else no "security.txt servito come ${value:-tipo assente}"; fi
    if grep -qi '^contact:' "$WORK_DIR/security"; then ok "security.txt con Contact"; else no "security.txt senza Contact"; fi
    value="$(sed -n 's/^[Ee]xpires:[[:space:]]*//p' "$WORK_DIR/security" | tr -d '\r' | head -n 1)"
    expires_epoch=''
    if [ -n "$value" ]; then expires_epoch="$(to_epoch "$value")"; fi
    now="$(date -u +%s)"
    max_epoch=$((now + SECURITY_TXT_MAX_DAYS * SECONDS_PER_DAY))
    if [ -z "$value" ]; then
      no "security.txt senza Expires"
    elif [ -z "$expires_epoch" ]; then
      no "Expires di security.txt non è una data ISO 8601: $value"
    elif [ "$expires_epoch" -le "$now" ]; then
      no "security.txt scaduto ($value)"
    elif [ "$expires_epoch" -gt "$max_epoch" ]; then
      no "Expires di security.txt oltre un anno ($value): l'RFC 9116 chiede meno di un anno"
    else
      ok "security.txt non scaduto ($value)"
    fi
  fi

  status="$(fetch "$BASE/favicon.ico" "$WORK_DIR/favicon")"
  if [ "$status" = "200" ]; then ok "/favicon.ico risponde 200"; else no "/favicon.ico risponde $status: browser e client lo chiedono alla radice"; fi
}

run_checks() {
  check_reachability_and_redirects || return 3
  check_certificate
  check_security_headers
  check_type_compression_cache
  check_indexing
  check_protocol_files
}

# print_summary: conteggi e riga d'esito.
print_summary() {
  printf '\nControlli: %s riusciti, %s da guardare, %s falliti, %s non verificabili.\n' "$count_ok" "$count_warn" "$count_no" "$count_na"
  if [ "$count_no" -gt 0 ]; then
    printf '%s\n' 'Almeno un controllo fallito.'
  elif [ "$count_warn" -gt 0 ]; then
    printf 'Nessun controllo fallito; %s da guardare, segnati [??].\n' "$count_warn"
  elif [ "$count_na" -gt 0 ]; then
    printf 'Tutti i controlli eseguiti sono passati; %s non verificabili, segnati [--].\n' "$count_na"
  else
    printf '%s\n' 'Tutti i controlli passati.'
  fi
}

main() {
  local output='' output_dir rc=0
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
  [ "$#" -eq 1 ] || die "serve un solo indirizzo, come https://www.dominio.it. Per l'elenco: bash ${BASH_SOURCE[0]} --help"
  [[ "$1" =~ ^https://[A-Za-z0-9.-]+(:[0-9]+)?/?$ ]] || die "serve l'indirizzo canonico in HTTPS senza percorso, come https://www.dominio.it, non: $1"
  command -v curl >/dev/null 2>&1 || die "manca curl: installalo e rilancia. Niente è stato scritto."
  if [ -n "$output" ]; then
    output_dir="$(dirname -- "$output")"
    if [ ! -d "$output_dir" ] || [ ! -w "$output_dir" ]; then
      die "la cartella del file di uscita non esiste o non è scrivibile: $output_dir. Crea la cartella con mkdir -p e rilancia. Niente è stato scritto."
    fi
    [ ! -d "$output" ] || die "il file di uscita è una cartella: $output. Niente è stato scritto."
  fi

  BASE="$(lower "${1%/}")"
  HOST="${BASE#https://}"
  readonly BASE HOST
  WORK_DIR="$(mktemp -d "${TMPDIR:-/tmp}/controlla-intestazioni.XXXXXX")" || die "impossibile creare una cartella temporanea. Niente è stato scritto."
  trap cleanup EXIT
  trap 'exit 129' HUP
  trap 'exit 130' INT
  trap 'exit 143' TERM

  run_checks >"$WORK_DIR/report"
  rc=$?
  print_summary >>"$WORK_DIR/report"
  cat -- "$WORK_DIR/report"
  if [ -n "$output" ]; then
    # Copia accanto alla destinazione e rename: il file appare solo completo.
    OUTPUT_TMP="$output.tmp.$$"
    if ! cp -- "$WORK_DIR/report" "$OUTPUT_TMP" || ! mv -f -- "$OUTPUT_TMP" "$output"; then
      die "rapporto non scritto in $output: controlla spazio e permessi." 1
    fi
  fi
  if [ "$rc" -eq 3 ]; then exit 3; fi
  if [ "$count_no" -gt 0 ]; then exit 1; fi
  exit 0
}

if [ "${BASH_SOURCE[0]}" = "$0" ]; then
  main "$@"
fi
