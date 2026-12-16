# Intestazioni HTTP e Content-Security-Policy

## Indice
- Dove si impostano
- Valori di partenza
- CSP: regole
- Segnalazioni delle violazioni
- Servizi esterni: aggiungere solo ciò che serve
- HSTS: introduzione graduale
- COOP e CORP: eccezioni
- Trusted Types e worker
- Tipi, cache e compressione
- Apache: trappole
- nginx: trappole
- Limiti dell'endpoint nel server
- PHP sull'hosting condiviso
- security.txt

## Dove si impostano

- Intestazioni HTTP: nella configurazione del server (`.htaccess` su Apache e LiteSpeed, `nginx.conf`) o del CDN. Una sola fonte nel repository genera le configurazioni e il server delle prove applica le stesse regole.
- Nel file del server vanno solo le direttive che quell'hosting supporta, verificate sulla sua documentazione.
- Se l'hosting non permette intestazioni, la CSP si può mettere in `<meta http-equiv="Content-Security-Policy">`, prima di ogni script, ma il meta ignora `frame-ancestors`, `report-uri` e `sandbox`, e non esiste per le altre intestazioni: di' a chi commissiona quali mancano.
- Il build genera la CSP del meta e quella dell'intestazione dalla stessa fonte. Se ci sono tutte e due, il browser le applica entrambe: devono coincidere, altrimenti uno script in linea autorizzato con l'hash in una sola delle due si blocca. Dopo ogni pubblicazione si controlla che la console del browser non mostri errori di CSP.

## Valori di partenza

```
Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'self'; frame-src 'none'; object-src 'none'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'; upgrade-insecure-requests
Strict-Transport-Security: max-age=300
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: accelerometer=(), camera=(), display-capture=(), geolocation=(), gyroscope=(), hid=(), magnetometer=(), microphone=(), midi=(), payment=(), publickey-credentials-get=(), serial=(), usb=(), xr-spatial-tracking=()
Cross-Origin-Opener-Policy: same-origin
Cross-Origin-Resource-Policy: same-origin
```

- Variante più severa per una landing statica con build, verificata con voto A+ secondo le regole di Mozilla HTTP Observatory (punteggio 110 in una prova locale del 16/10/2026; nel codice dell'analizzatore, letto il 16/12/2026, `'self'` non toglie punti: contano `default-src 'none'` e l'assenza di `unsafe`, `data:` e schemi larghi in `script-src` e `style-src`):

  ```
  default-src 'none'; script-src 'self' 'sha256-HASH'; style-src 'self' 'sha256-HASH'; img-src 'self'; font-src 'self'; connect-src 'self'; worker-src 'self'; form-action 'self'; base-uri 'none'; object-src 'none'; require-trusted-types-for 'script'; trusted-types NOME_POLITICA
  ```

  HASH sono gli hash di ogni script e stile in linea, calcolati dal build; NOME_POLITICA è la politica Trusted Types del worker (sezione "Trusted Types e worker"). `'self'` serve appena la pagina carica un suo file di script o di stile (il foglio completo e lo script `defer` di [prestazioni.md](prestazioni.md), sezione "CSS", i moduli, `import()`): un hash ammette il codice in linea e, fra i file esterni, solo uno script con `integrity` uguale, mai un foglio di stile né un `import()`. `'self'` si toglie solo se tutto il codice sta in linea, e una prova lo verifica sulla pagina servita. Con `default-src 'none'` ogni risorsa usata ha la sua direttiva: nell'intestazione `frame-ancestors 'none'`; `manifest-src 'self'` con un manifest; `media-src 'self'` con un video servito dal sito; `img-src 'self' data:` se il CSS usa immagini `data:` (per esempio una grana in SVG), altrimenti quelle immagini diventano file. Il punteggio si riverifica con la prova locale di [prove-e-verifica.md](prove-e-verifica.md), sezione "Intestazioni e Mozilla HTTP Observatory".
- `max-age=300` è il primo passo di HSTS, non il valore finale: si sale come descritto sotto.
- `frame-ancestors 'self'` se il sito incornicia sé stesso; `X-Frame-Options` serve solo ai browser che non conoscono `frame-ancestors`.
- `base-uri 'none'` come chiede OWASP ASVS 5.0.0 (3.4.3); `'self'` solo se la pagina usa un elemento `<base>`.
- `Permissions-Policy` contiene solo funzioni che il browser riconosce: un nome sconosciuto produce un avviso in console, che Lighthouse conta in Best practice.
- `Referrer-Policy`: mai `no-referrer`, né `rel="noreferrer"` o `referrerpolicy="no-referrer"` sul `form`. Per l'invio di un modulo (metodo diverso da GET e HEAD, modalità diversa da "cors") il browser imposterebbe `Origin: null` e il controllo dell'origine respingerebbe le persone vere senza JavaScript (WHATWG Fetch); un `fetch()` sulla stessa origine porta sempre l'origine vera.

## CSP: regole

- Niente `'unsafe-inline'` né `'unsafe-eval'`: script e stili in linea solo con hash calcolati dal build o con nonce generati a ogni risposta.
- Gli attributi `style` e i gestori di eventi inline (`onclick`) sono bloccati da una CSP senza `'unsafe-inline'`: vanno nei file CSS e JavaScript.
- Un hash cambia se cambia un solo carattere dello script o dello stile: il build ricalcola gli hash e li scrive nella CSP.
- Si introduce prima con `Content-Security-Policy-Report-Only`, si correggono le violazioni, poi si impone.
- I worker sono coperti da `worker-src`; in sua assenza valgono, nell'ordine, `child-src`, `script-src` e `default-src`.
- `default-src` non si allenta mai per un servizio: si aggiunge la direttiva specifica.

## Segnalazioni delle violazioni

- Le violazioni della CSP si segnalano a un indirizzo del sito, così una rottura o un attacco si vedono subito: `report-to` con `Reporting-Endpoints`, più `report-uri` per i browser che non conoscono `report-to`. Funziona solo nell'intestazione.

  ```
  Reporting-Endpoints: csp="https://www.dominio.it/api/csp-report"
  Content-Security-Policy: ...; report-to csp; report-uri https://www.dominio.it/api/csp-report
  ```

- L'endpoint è un punto d'ingresso pubblico come il modulo: accetta solo POST con `application/reports+json` o `application/csp-report`, un corpo piccolo letto con un limite di byte, limiti di frequenza per IP e globali, e registra in forma aggregata (direttiva e risorsa bloccata) senza IP in chiaro né altri dati personali.

## Servizi esterni: aggiungere solo ciò che serve

| Servizio | Direttive da aggiungere |
|---|---|
| Video YouTube caricati al clic | `frame-src https://www.youtube-nocookie.com` |
| Google Maps caricata al clic | `frame-src https://www.google.com` |
| Cloudflare Turnstile | `script-src https://challenges.cloudflare.com`; `frame-src https://challenges.cloudflare.com` |
| Analytics ospitato altrove | `connect-src https://ENDPOINT` e `script-src` se lo script non è servito dal sito |
| Invio dei moduli a un servizio esterno | `form-action https://ENDPOINT` e `connect-src` |
| Popup di pagamento o di accesso | vedi COOP sotto |

ENDPOINT è l'host del servizio, come indicato nella sua documentazione. Le anteprime di mappe e video si salvano sul dominio del sito, così `img-src 'self'` basta e nessun indirizzo IP parte verso terzi prima del clic.

## HSTS: introduzione graduale

1. Primo rilascio: `Strict-Transport-Security: max-age=300`.
2. Si sale senza lasciarlo per dopo, con i passi consigliati dalla lista di precaricamento: una settimana (`604800`), poi un mese (`2592000`); ogni passo dura per intero il suo `max-age` e parte solo dopo che le prove sul sito pubblicato sono superate. Poi si passa ad almeno un anno (`31536000`, il minimo per il precaricamento; l'esempio di hstspreload.org usa due anni, `63072000`). Il valore finale non resta sotto sei mesi (`15768000`): Mozilla HTTP Observatory toglie 10 punti sotto quella soglia e 20 senza HSTS. `max-age=0` cancella la politica nei browser.
3. `includeSubDomains` solo dopo aver verificato che ogni sottodominio esistente risponda in HTTPS, compresi quelli gestiti da terzi (posta, pannelli, gestionali, prenotazioni, negozi su CNAME): rende irraggiungibile in HTTP ogni sottodominio per tutta la durata di `max-age`.
4. `preload` solo con il consenso di chi possiede il dominio, dopo mesi di HTTPS stabile e con `includeSubDomains` verificato: toglierlo dalla lista dei browser richiede mesi. L'ASVS chiede almeno un anno su tutte le risposte (3.4.1, livello 1), dal livello 2 anche su tutti i sottodomini, e mette il precaricamento solo al livello 3 (3.7.4).

Requisiti di iscrizione su hstspreload.org:
- redirect da HTTP a HTTPS sullo stesso host, se il sito ascolta sulla porta 80;
- HTTPS su tutti i sottodomini, compreso `www` se esiste il suo record DNS;
- intestazione con `max-age` di almeno `31536000`, `includeSubDomains` e `preload`;
- ogni redirect servito in HTTPS porta anch'esso l'intestazione HSTS (per esempio il 301 da `https://dominio.it` a `https://www.dominio.it`);
- il verificatore parte da `http://dominio.it` e dà errore se il primo salto non va a `https://dominio.it`: se il dominio canonico è `www`, servono due passaggi (`https://dominio.it`, poi `https://www.dominio.it`).

HSTS sta su ogni risposta HTTPS, compresi i 301 e i 403, e mai sulle risposte in HTTP; in Apache:

```
Header always set Strict-Transport-Security "max-age=31536000" "expr=%{HTTPS} == 'on'"
```

## COOP e CORP: eccezioni

- Popup di pagamento o di accesso (PayPal, Stripe, Google, Apple): `Cross-Origin-Opener-Policy: same-origin-allow-popups`.
- Immagini fatte per essere caricate da altri siti (logo nella firma o nelle email HTML, immagini date ai partner): `Cross-Origin-Resource-Policy: cross-origin` su quei percorsi soltanto.
- `og:image` non è toccata da CORP (le piattaforme la scaricano dal server), ma conviene tenerla su un percorso senza restrizioni.

## Trusted Types e worker

- Prima `Content-Security-Policy-Report-Only: require-trusted-types-for 'script'`, poi la regola nella CSP vera.
- Tag manager, mappe e molti widget li violano: si valuta caso per caso.
- La politica `default` serve solo come transizione da codice esistente; nel codice nuovo nessuna politica crea HTML da stringhe.
- Con `require-trusted-types-for 'script'; trusted-types 'none'` il costruttore `Worker` lancia "TypeError: Failed to construct 'Worker': This document requires 'TrustedScriptURL' assignment." (misurato il 16/10/2026 in Chromium 156.0.8078.4; Firefox dalla 148 e Safari dalla 26 supportano Trusted Types, quindi la stessa prova si ripete in Firefox e WebKit). Se la pagina usa un worker (per esempio la prova di lavoro del modulo), la CSP dichiara una politica con nome (`trusted-types NOME_POLITICA`), la pagina crea quella politica con un `createScriptURL` che ammette solo l'URL esatto del worker e crea il worker con `new Worker(policy.createScriptURL(url))`; servono anche `worker-src 'self'` e `connect-src 'self'`.
- Il worker è un file della stessa origine (per esempio `assets/NOME-HASH.js`, con l'impronta del contenuto nel nome): un worker creato da un `blob:` obbligherebbe ad aprire la CSP a `blob:`. Si carica alla prima interazione, quindi non entra nella navigazione che Lighthouse misura.

## Tipi, cache e compressione

- `Content-Type` con `charset=utf-8` per HTML, CSS, JavaScript, testo e XML (Apache: `AddType` e `AddDefaultCharset utf-8`; nginx: `charset utf-8`); `/.well-known/security.txt` come `text/plain; charset=utf-8`.
- Risorse con l'impronta del contenuto nel nome: `Cache-Control: public, max-age=31536000, immutable`.
- HTML, `robots.txt`, `sitemap.xml`, `security.txt`: sempre rivalidati (`Cache-Control: no-cache`), con `ETag` o `Last-Modified` perché le richieste condizionali funzionino. Bing indica ETag e un `lastmod` accurato nella sitemap fra i segnali con cui scopre e pianifica gli aggiornamenti (Bing Webmaster Guidelines).
- `favicon.ico`, che non ha l'impronta nel nome: `Cache-Control: public, max-age=86400`.
- Risposte del backend: `Cache-Control: no-store`.
- Brotli e gzip: precompressi dal build o compressi dal server, mai due volte; i file precompressi hanno il tipo dell'originale, `Content-Encoding` esplicito e `Vary: Accept-Encoding`.

## Apache: trappole

- `Header always set` per mettere le intestazioni anche sulle risposte d'errore.
- Doppia compressione: escludere i file precompressi con `[E=no-gzip:1]` nelle regole di riscrittura non basta, perché in `.htaccess` la riscrittura interna rinomina la variabile in `REDIRECT_no-gzip` e `mod_deflate` ricomprime. Con `Accept-Encoding: gzip` la pagina arriva compressa due volte; con `br, gzip` (tutti i browser) arriva in gzip ma dichiarata `br`, e il browser mostra `net::ERR_CONTENT_DECODING_FAILED`. Correzione:

  ```
  <FilesMatch "\.(br|gz)$">
    SetEnv no-gzip 1
  </FilesMatch>
  ```

  Una prova che controlla solo l'intestazione `Content-Encoding` non se ne accorge: la prova decodifica il corpo, o carica la pagina in un browser vero.
- La riscrittura interna verso `.br` o `.gz` usa il flag `[END]`, altrimenti ripassa dalle regole dei percorsi protetti e diventa 403; i file precompressi hanno `ForceType` con il tipo dell'originale e `Content-Encoding` esplicito.
- `Options -Indexes -MultiViews`: MultiViews serve file con nomi simili, per esempio le versioni precompresse.
- `ServerSignature Off`; `ErrorDocument 403 " "` per un 403 senza contenuto.
- `Header always unset X-Powered-By` e anche `Header unset X-Powered-By`.
- L'intestazione `Server` non si toglie da `.htaccess`: va chiesto all'hosting.
- Un 405 generato da mod_rewrite porta un'intestazione `Allow` vuota: i metodi si controllano nel punto d'ingresso.
- Le risposte del backend ricevono dal server solo HSTS: le altre intestazioni (`no-store`, CSP `default-src 'none'`) le manda il codice. Se le aggiunge anche il server risultano doppie, e `no-store` diventa `no-cache`.

## nginx: trappole

- Un `add_header` dentro un blocco `location` annulla tutti quelli del livello superiore: si ripetono le intestazioni nel blocco o si usa un file incluso. `always` per averle anche sugli errori.
- `gzip_static on` è incluso; `brotli_static` richiede il modulo ngx_brotli.
- 403 senza contenuto: `error_page 403 = @empty; location @empty { return 403 ""; }`.
- `server_tokens off`, `autoindex off`, `client_max_body_size` uguale al limite del modulo.
- PHP-FPM: `fastcgi_hide_header X-Powered-By` e `fastcgi_param PHP_VALUE "display_errors=0"`; il percorso della cartella privata passato con `fastcgi_param`.
- La sintassi si prova con `nginx -t` prima di ricaricare.

## Limiti dell'endpoint nel server

- Apache 2.4: `LimitRequestBody` è ammessa in `.htaccess`, con valore predefinito 1073741824 byte (fino alla 2.4.53 era 0, cioè illimitato): si imposta al limite del modulo.
- `<LimitExcept>` si usa al posto di `<Limit>` per ammettere solo GET e POST. `TRACE` non si limita con `<Limit>` o `<LimitExcept>`: si spegne con `TraceEnable`, che vale solo nella configurazione del server (va chiesto all'hosting).
- `<Files>`, `<FilesMatch>`, `SetHandler` e `Options` sono ammessi in `.htaccess`.
- nginx: `client_max_body_size` (predefinito 1m) risponde 413; `limit_except GET` ammette anche HEAD.
- Su LiteSpeed l'effetto di `LimitRequestBody` in `.htaccess` non è confermato dalla documentazione ufficiale: il limite nel codice resta comunque attivo.

## PHP sull'hosting condiviso

Direttive consigliate dall'OWASP PHP Configuration Cheat Sheet:

```
expose_php = Off
display_errors = Off
display_startup_errors = Off
log_errors = On
error_log = PERCORSO_DEL_REGISTRO
html_errors = Off
zend.exception_ignore_args = On
allow_url_fopen = Off
allow_url_include = Off
file_uploads = Off
enable_dl = Off
```

PERCORSO_DEL_REGISTRO è un file fuori dalla radice web, in una cartella in cui PHP può scrivere. `file_uploads = Off` solo se il modulo non ha allegati.

- L'elenco `disable_functions` del cheat sheet comprende anche `rename`, `mkdir` e `chmod`, che un modulo con scritture atomiche usa: si adatta, e sull'hosting si controlla che `rename` non sia disabilitata.
- `php_value` e `php_flag` funzionano solo con PHP come modulo di Apache e solo per direttive `INI_ALL` e `INI_PERDIR`; `php_admin_*` non si può usare in `.htaccess`.
- Dove PHP gira come CGI, un `php_flag` fuori da un blocco `<IfModule>` del modulo PHP fa fallire l'intero `.htaccess` con un errore 500. LiteSpeed accetta `php_value` e `php_flag` senza errore.
- I file `.user.ini` li leggono solo CGI e FastCGI, ogni 300 secondi (`user_ini.cache_ttl`).
- `expose_php` si imposta solo nel `php.ini` o nel pannello dell'hosting.
- `display_errors`, `log_errors` ed `error_log` sono `INI_ALL`: si impostano anche con `ini_set` all'inizio del punto d'ingresso, che vale ovunque.
- Schema che regge su ogni hosting: `ini_set` nel punto d'ingresso, `.user.ini` per CGI e FastCGI, `php_flag` solo dentro `<IfModule mod_php.c>` e `<IfModule lsapi_module>`.

## security.txt

File `/.well-known/security.txt` (RFC 9116), obbligatoriamente sotto `/.well-known/`, servito in HTTPS come `text/plain; charset=utf-8`:

```
Contact: mailto:sicurezza@dominio.it
Expires: SCADENZA
Preferred-Languages: it, en
Canonical: https://www.dominio.it/.well-known/security.txt
```

SCADENZA è un istante in UTC nel formato dell'RFC 3339, per esempio `2027-06-30T22:00:00.000Z`, meno di un anno dopo la pubblicazione.

- `Contact` ed `Expires` sono i campi obbligatori; entrambi vengono dalla fonte unica dei dati dell'impresa.
- `Expires` sta a meno di un anno nel futuro e si rinnova prima della scadenza: il build di pubblicazione si ferma se è già passato o cade oltre un anno.
