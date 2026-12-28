# Codice e struttura

Valgono per un progetto nuovo e per il codice nuovo in un progetto esistente, compresi gli script del progetto (build, controlli, installazione, recupero).

## Indice
- Convenzioni
- Lingua, nomi e glossario
- Struttura delle cartelle
- Consegna
- HTML
- Testi e numeri
- CSS
- JavaScript e TypeScript nel browser
- Codice sul server
- Dati, configurazione e segreti
- Formattazione, linter e un solo comando
- Dipendenze
- Build
- Determinismo, atomicità e idempotenza
- Elementi muti ma funzionali
- Qualità del codice
- Script e automazioni
- Messaggi degli script
- Git e cartella del progetto

## Convenzioni

- Conta che la convenzione sia una sola, non quale sia la migliore in astratto: un file scritto in uno stile diverso dal resto costa a chi legge più di quanto renda a chi scrive.
- Prima di scrivere si legge per intero il file esistente più simile a quello da scrivere e lo si imita: nomi, struttura, gestione degli errori, lingua dei commenti. Dove il progetto non decide, si imita il codice intorno al punto che si tocca; dove nemmeno quello decide, decide la regola di questo file, e la scelta si scrive come convenzione nuova accanto alla regola che l'ha decisa.
- In un progetto esistente vincono le sue convenzioni, misurate sul codice. Una forma soltanto diversa da quella che si preferirebbe non è un difetto: si segue. Una convenzione insicura, fragile o lenta invece non si copia, nemmeno nel file che si tocca. Il codice di terzi ha la sua forma, che non è un difetto da registrare.
- Sicurezza, robustezza, difetti di prestazione e accessibilità WCAG 2.2 AA vincono sulle convenzioni del progetto. Tre difetti di prestazione vincono sempre: una collezione o un file senza un tetto, un lavoro pesante dentro la richiesta del modulo, un'attesa verso il servizio di invio senza un tempo massimo.
- Il criterio: chi apre il codice fra un anno lo capisce, lo cambia e lo prova senza paura. Corretto prima di tutto (contratti espliciti, casi limite gestiti, errori che emergono invece di sparire); progressivo: tutta la pagina funziona senza JavaScript (menu, domande frequenti, tema iniziale dal sistema, modulo), e il JavaScript migliora.

## Lingua, nomi e glossario

- Identificatori, nomi di file e cartelle del codice, chiavi dei file di dati, nomi dei campi dei moduli, codici d'esito, commenti e messaggi di commit: in inglese. Testi pubblicati, indirizzi delle pagine e ancore visibili: nella lingua del sito.
- Nomi che dicono l'intenzione, ognuno in una sola lingua; abbreviazioni solo se sono termini standard del web o del linguaggio (`id`, `url`, `api`, `html`, `css`, `json`, `ip`).
- I nomi del dominio stanno in un glossario (per esempio nel `README.md` del progetto): una cosa, un nome. Per ogni concetto (richiesta di contatto, esito dell'invio, chiave di idempotenza, segnale sospetto) il glossario dà il termine italiano dei testi e il nome inglese del codice, uguale nel codice del server e del browser, nei `name` dei campi, nelle chiavi JSON e nei codici d'esito.
- Un nome non si deduce, si legge nel glossario; un concetto nuovo entra nel glossario prima di entrare nel codice.

## Struttura delle cartelle

Esempio per una landing statica con build e un modulo di contatto gestito sul server; adattalo al framework o al CMS:

```
site/
  README.md            installazione, comandi, struttura, glossario
  package.json         script npm, versioni esatte, engines, packageManager
  package-lock.json    sempre nel repository
  .editorconfig  .gitattributes  .gitignore  .nvmrc
  src/
    pages/             la landing (index) e le pagine di servizio: privacy, conferma d'invio, 404
    sections/          una parte per sezione della landing, nell'ordine della pagina
    partials/          header, footer, barra di contatto
    styles/            main.css (ordine dei livelli), un file per componente e per sezione
    scripts/           un modulo per comportamento, main.ts come ingresso
    data/              dati dell'impresa, catalogo dei testi e fonti dei numeri, con schema
    assets/            fonts/, images/, icons/
    api/               soli punti d'ingresso pubblici del server (per esempio l'invio del modulo)
  server/              codice del modulo, fuori dalla radice web, con le sue prove
  tests/               e2e/, unit/, fixtures/
  tools/               strumenti di sviluppo (misure, immagini, caratteri)
  dist/                generata dal build, mai modificata a mano, fuori da git
```

- Una cartella, una responsabilità: niente `misc/`, `utils/` o `common/` generici.
- Il codice di produzione non importa mai da `tests/` o `tools/`.
- File in minuscolo, ASCII, parole separate da trattino (`contact-bar.ts`); eccezioni imposte dagli standard: classi PHP in PascalCase (PSR-4), file convenzionali (`README.md`, `package.json`). Suffissi che dicono il ruolo: `.test.ts`, `.spec.ts`, `.worker.ts`, `.config.js`, `Test.php`.
- Immagini e risorse con nomi descrittivi in inglese e la variante nel nome (`dental-clinic-hero-960.avif`); l'impronta del contenuto la aggiunge il build.
- Il `README.md` del sito, oltre a installazione e comandi, dice:
  - l'ambiente, con le versioni in una tabella Componente | Versione | Fonte e il comando che legge ciascuna;
  - com'è fatto il sito: le pagine e i file prodotti dal build, con i numeri contati dal percorso reale e la data della misura;
  - la catena del modulo da un capo all'altro (pulsante, script, endpoint, codice che compone l'email, servizio di invio, casella) e dove si vede che un'email è partita;
  - che cosa fa ogni script, passo per passo e nello stesso ordine del codice, con le opzioni in una tabella Opzione | Cosa fa | Default, i codici d'uscita e ciò che lo script non fa;
  - i primi file di ogni tipo usati come stampo (sezione "Qualità del codice") e le differenze note fra ambiente di prova e hosting.
- Nel `README.md` nessun segreto: dove serve si scrive la procedura per ottenerlo.

## Consegna

- La consegna è separata dal sorgente:
  - `dist/public/`, la radice web: `index.html` e pagine di servizio, `assets/` con l'impronta nel nome, `api/` con il solo punto d'ingresso, `.htaccess`, file di protocollo (`robots.txt`, `sitemap.xml`, `llms.txt`, `/.well-known/security.txt`);
  - `dist/private/`: codice del modulo, librerie, configurazione d'esempio, cartelle dei dati, da mettere fuori dalla radice web;
  - `dist/server/nginx.conf`, generata dalla stessa fonte delle regole dell'`.htaccess`;
  - un `README.md` della consegna che dice dove va ogni cartella, anche per un hosting che non permette file fuori dalla radice web (cartella protetta con un suo `.htaccess` con `Require all denied`), che il percorso della cartella privata si imposta con una variabile d'ambiente, e che i file nascosti (`.htaccess`, `.well-known/`) fanno parte della consegna.
- File del modulo nella consegna:

  ```
  public/api/contact.php          unico punto d'ingresso PHP
  public/api/.user.ini            errori e limiti per PHP in CGI o FastCGI
  public/assets/worker-HASH.js    worker della prova di lavoro, se c'è
  private/.htaccess               Require all denied, per il caso della cartella dentro la radice web
  private/src/                    classi e autoload, solo dichiarazioni
  private/lib/                    librerie copiate, con licenza e impronte
  private/config/site.php         configurazione non segreta, generata dal build dai dati dell'impresa
  private/config/secrets.php      chiavi e credenziali, dallo script d'installazione, 0600, mai nel repository
  private/data/                   limiti, idempotenza, registri, richieste salvate, chiavi dei registri
  private/tools/                  installazione delle chiavi e recupero delle richieste salvate, solo da riga di comando
  ```

  HASH è l'impronta del contenuto calcolata dal build. Un file d'esempio della configurazione non segreta, commentato e con valori di prova, sta nel repository e lo caricano le prove.
- La pubblicazione è atomica per chi visita. Dove l'hosting lo permette si carica la versione in una cartella nuova e si sposta il collegamento della radice web; altrimenti si caricano prima i file con l'impronta e i file nuovi, poi le pagine HTML e le regole del server insieme, per ultimo si tolgono i file non più citati. Se la CSP con gli hash sta nell'intestazione, durante il passaggio ammette gli hash della versione vecchia e della nuova, e quelli vecchi escono con la pubblicazione successiva. La versione precedente resta, in un archivio con il commit nel nome, finché i controlli dopo la pubblicazione non sono passati: è quella a cui si torna.
- Tutti i riferimenti interni della pagina sono relativi (`assets/...`, `api/contact.php`, `#ancora`); gli URL assoluti restano solo dove una specifica li chiede (`canonical`, Open Graph, JSON-LD, sitemap, `llms.txt`, `security.txt`). Così la pagina funziona anche da una sottocartella su un altro server, senza le regole dell'`.htaccess`, che valgono alla radice del dominio. Le pagine d'errore che il server serve a qualunque indirizzo (404 e 500) usano invece percorsi dalla radice (`/assets/...`), scritti dal build solo in quelle pagine: un percorso relativo si risolve rispetto all'indirizzo chiesto, e su `/servizi/impianti` il foglio `assets/...` diventerebbe `/servizi/assets/...`. `<base>` non si usa, perché `base-uri 'none'` lo blocca.
- La cartella pubblicata si apre con doppio clic su `index.html`, anche copiata altrove (modulo e conteggi esclusi, che richiedono il server): chi riceve il lavoro la prova per prima così, e una pagina senza stile sembra un lavoro sbagliato. Per questo i percorsi sono relativi anche per fogli e script, e il comportamento sta in uno script in linea o in un file classico con `defer`: da `file://` Chromium blocca i file caricati con `type="module"` e un percorso dalla radice perde il foglio di stile, mentre caratteri, immagini, menu e tema funzionano anche con la CSP nel `<meta>` (prova del 28/12/2026). Gli errori CORS in console sui precaricamenti con `crossorigin` sono attesi. Firefox e WebKit si misurano a parte.
- Risorse che devono avere un URL proprio e non si incorporano mai: immagine Open Graph (la specifica definisce `og:image` come l'URL di un'immagine; un `data:` non è raggiungibile dai crawler dei social); favicon raster (Google: BMP, GIF, ICO, PNG, JPEG, PPM o TIFF, URL stabile e scansionabile, quadrata, meglio più di 48×48 px); `apple-touch-icon` PNG (dichiarata con `link rel="apple-touch-icon"`, altrimenti cercata alla radice come `/apple-touch-icon.png`); logo del JSON-LD raster di almeno 112×112 px; `robots.txt` (RFC 9309); `sitemap.xml`; `llms.txt`; `/.well-known/security.txt`; il file della chiave IndexNow alla radice; il worker della prova di lavoro.

## HTML

- Elementi e attributi in minuscolo, virgolette doppie. Nessun attributo `style` e nessun gestore di eventi inline (`onclick`): una CSP senza `'unsafe-inline'` li blocca.
- Elemento giusto prima di ARIA: `button` per le azioni, `a href` per la navigazione, `dialog`, `details`, `fieldset`, `figure`, `address`, `time`. Ogni `button` ha un `type` esplicito.
- Classi per lo stile, attributi `data-` per il comportamento JavaScript: mai lo stesso nome per i due scopi.
- `id` solo per ancore, etichette e relazioni ARIA, mai per lo stile.
- Il `name` di ogni campo è uguale alla chiave che il server legge, in camelCase inglese (`fullName`, `phone`, `message`, `privacyConsent`).

## Testi e numeri

- Nessuna frase che una persona legge sta dentro i modelli HTML: i testi stanno in un catalogo (chiave in inglese, valore nella lingua del sito) e i modelli li nominano per chiave. Un controllo fallisce se una frase resta scritta nel markup: una pagina si riscrive molte volte prima di essere giusta, e una frase scritta dove capita non si ritrova più.
- Nessun numero scritto a mano nei testi: un numero è un segnaposto con un nome, e un file dichiara per ogni nome la fonte che lo produce (un dato dell'impresa, un comando, un documento). Il build riempie il segnaposto dalla fonte e la verifica la rilegge: un numero pubblicato che diverge dalla sua fonte fa fallire il controllo.
- Landing, pagine di servizio e 404 nascono da modelli che condividono la stessa testa (meta, Open Graph, icone, `theme-color`, script del tema, CSS critico) e lo stesso catalogo dei testi, generati da un solo comando. Canonical, dati strutturati e sitemap si compongono dal nome del dominio, dichiarato una volta sola nella configurazione.

## CSS

- Nomi BEM (`block__element--modifier`), un blocco per componente, un file per blocco.
- Stati con attributi ARIA o nativi (`[aria-expanded="true"]`, `:disabled`, `[aria-invalid="true"]`); classi `is-*` solo se non esiste un attributo.
- Livelli in cascata dichiarati una volta: `@layer reset, tokens, base, layout, components, sections, utilities;`. Nessuna regola fuori da un livello.
- Token come proprietà personalizzate con prefisso di categoria (`--color-surface`, `--space-4`, `--font-heading`, `--duration-fast`); nessun valore di colore, spazio, durata o carattere fuori dai token. Le proprietà locali di un componente portano il nome del blocco (`--contact-bar-height`).
- Specificità bassa: selettori di una classe, al massimo classe più stato; niente selettori per `id`; `!important` solo nelle utilità, con un commento.
- Annidamento nativo solo per stati e media query del blocco stesso, al massimo un livello. Nessun prefisso di produttore scritto a mano: li aggiunge il build se servono ai browser supportati.
- Proprietà logiche (`margin-inline`, `padding-block`), `rem` per i testi, `clamp()` per la scala fluida, `dvh` o `svh` per l'altezza reale dello schermo.
- Colori dei pulsanti e dei testi definiti nei token per ogni tema (chiaro, scuro di sistema, scuro scelto a mano), con il contrasto calcolato da uno script sulle soglie di [accessibilita.md](accessibilita.md) (sezione "Colore e contrasto"): il bianco su un colore vivo spesso resta sotto 4,5:1, e un tema scuro scelto a mano mostra pulsanti diversi da quello di sistema se i token non coprono entrambi.
- `transition` elenca le proprietà che cambiano, mai `all`: con `all` si anima anche ciò che ricalcola l'impaginazione.
- Media query di preferenza (`prefers-reduced-motion`, `prefers-reduced-transparency`, `prefers-color-scheme`, `prefers-contrast`, `forced-colors`) accanto alla regola che modificano.

## JavaScript e TypeScript nel browser

- TypeScript con `strict`, `noUncheckedIndexedAccess` ed `exactOptionalPropertyTypes` quando il progetto ha un build; altrimenti JavaScript con tipi JSDoc controllati da `tsc --noEmit`.
- Nessuna asserzione di tipo senza un controllo prima; nessun `any` (si usa `unknown` e si restringe); commenti TSDoc sulle funzioni esportate.
- Moduli ES, uno per comportamento, con una funzione d'avvio esportata e nessun effetto all'importazione.
- Variabili e funzioni in camelCase, tipi e classi in PascalCase, costanti di modulo in UPPER_SNAKE_CASE; booleani con `is`, `has`, `can`, `should`; funzioni che iniziano con un verbo; gestori di eventi `handleX`.
- `const` per default, mai `var`, uguaglianza stretta.
- Effetti (DOM, rete, storage) ai bordi, logica in funzioni pure; ritorni anticipati invece di annidamenti.
- Le richieste della pagina passano da un punto solo: un modulo di rete fa le chiamate all'endpoint (con `fetch` e un tempo massimo) e traduce errori di rete e risposte in un esito che il modulo del form mostra. Nessun altro modulo apre connessioni per conto suo; i moduli di comportamento usano il modulo di rete, mai il contrario.
- Listener `passive` quando il gestore non chiama `preventDefault()`, delega degli eventi per gli elenchi, `AbortController` per rimuovere listener e interrompere richieste con un tempo massimo.
- Nessun DOM da stringhe: `createElement`, `textContent`, `<template>`.
- Ogni `catch` gestisce, registra o rilancia; nessuna promessa senza gestione.
- Nel sito pubblicato nessuna libreria che non serva a una funzione richiesta.

## Codice sul server

Per le parti sul server che una landing usa: l'invio del modulo e il conteggio dei contatti.

- Ogni ramo di PHP ha due anni di supporto attivo e altri due di sole correzioni di sicurezza critiche. Stato a dicembre 2026: 8.1 fuori supporto dal 31/12/2025; 8.2 solo sicurezza fino al 31/12/2026, poi fuori supporto; 8.3 sicurezza fino al 31/12/2027; 8.4 supporto attivo fino al 31/12/2026, sicurezza fino al 31/12/2028; 8.5 (uscita il 20/11/2025) fino al 31/12/2029; 8.6 (uscita il 19/11/2026) attivo fino al 31/12/2028, sicurezza fino al 31/12/2030.
- Versione minima: il ramo coperto per almeno un anno dopo la pubblicazione e disponibile sull'hosting (molti hosting condivisi offrono come più recente una versione inferiore all'ultima: la si legge nella loro documentazione), con il passaggio al ramo successivo pianificato. Il codice si controlla con `php -l` e le prove sulla minima e sulla massima, ed evita ciò che esiste solo nei rami più nuovi: dalla 8.4 `mb_trim`, `request_parse_body()`, property hooks, visibilità asimmetrica, nuove funzioni `array_*`; dalla 8.5 `FILTER_THROW_ON_FAILURE`; dalla 8.6 ciò che elencano le note di rilascio della versione (php.net/releases/8.6). Dalla 8.2 ci sono classi `readonly`, l'estensione `Random` e `#[\SensitiveParameter]`; dalla 8.3 costanti di classe tipizzate, `#[\Override]` e `json_validate()`.
- Le estensioni `sodium`, `mbstring`, `intl`, `curl`, `openssl` non sono attive per costruzione: si controllano in `phpinfo` prima di scegliere il piano. Se mancano `intl` o `sodium` esistono riserve in PHP puro con licenza permissiva (`symfony/polyfill-intl-normalizer`, MIT; `paragonie/sodium_compat`, ISC, che implementa anche `crypto_box_seal`). `hash_equals` e `random_bytes` sono nel nucleo.
- Per PHP conta la versione dell'hosting, non quella del computer: `composer install` gira con quella versione, oppure `composer.json` fissa `config.platform.php` alla versione dell'hosting, perché Composer risolve le dipendenze in base al PHP con cui gira e installerebbe pacchetti che sull'hosting non funzionano.
- La versione di Node la dichiarano `.nvmrc` e il campo `engines`, non il README; il file di versione dice che cosa il progetto richiede e non si modifica per farlo coincidere con quella installata. Si installa con `fnm install` (senza argomenti legge il file) e si attiva con `fnm use` o `nvm use`.
- PHP: `declare(strict_types=1);` in ogni file; spazio dei nomi PSR-4; stile PER Coding Style; classi `final` e proprietà `readonly` per default; PHPStan al livello massimo. Un limite che deve prendere tutto intercetta `\Throwable` (il motivo è in [robustezza-e-registri.md](robustezza-e-registri.md), sezione "Errori").
- Architettura del modulo: un'unica fabbrica costruisce le dipendenze reali (orologio di sistema, generatore casuale, risolutore DNS, servizio di invio, archivi su file) dalla cartella privata; tutto il resto le riceve nel costruttore attraverso interfacce piccole (`Clock`, `DnsResolver`, `MailTransport`), così le prove usano orologio, risolutore e servizio finti.
- L'interfaccia porta il nome del ruolo (`MailTransport`), ogni implementazione quello della tecnologia (`SmtpMailTransport`); un'implementazione nulla, che accetta i messaggi e li butta via, serve alle prove che non devono far partire niente. Cambiare servizio di invio è configurazione.
- Tre enum separano esiti (con lo stato HTTP e l'ancora del percorso senza JavaScript), motivi di rifiuto (solo per il registro) e codici d'errore dei campi. Un'eccezione di rifiuto porta insieme l'esito per la pagina e il motivo per il registro; le altre eccezioni sono specifiche del dominio.
- Oggetti valore per ogni campo, che esistono solo se validi, e un oggetto della richiesta di contatto che esiste solo se tutti lo sono.
- Senza Composer sul server, un autoload con `spl_autoload_register` che mappa ogni prefisso di spazio dei nomi a una cartella. I file di configurazione restituiscono array, e la configurazione si valida in un oggetto prima dell'uso.
- Node e Python: TypeScript strict o type hints controllati, linter, nessuna eccezione ingoiata.
- Un solo punto d'ingresso pubblico per funzione. Nessuno stato globale né funzione globale, nessun `@` per zittire errori, nessun `eval`, nessuna inclusione di file con percorsi costruiti da dati esterni.

## Dati, configurazione e segreti

- Dati in JSON con chiavi in camelCase e uno schema che il build verifica prima di usarli. Un file JSON riscritto da uno strumento ha rientro di 2 spazi, lettere accentate conservate (`ensure_ascii=False` in Python; `JSON.stringify(value, null, 2)` in Node le conserva già) e a capo finale.
- Dati dell'impresa in una fonte unica: nome, denominazioni e partite IVA, sede o zona, email, telefono, WhatsApp, orari, zone servite, profili, scheda Google, indirizzo che riceve le richieste del modulo, scadenza di `security.txt`, versione dell'informativa. Il build li porta nella pagina, nel JSON-LD, in `llms.txt`, in `security.txt` e nella configurazione del modulo.
- Un valore mancante diventa un segnaposto visibile (`[DA COMPLETARE: ...]`) nella pagina, in `llms.txt` e in `security.txt`, si omette nel JSON-LD e non genera link `mailto:`, `tel:` o WhatsApp vuoti. Il build ha tre uscite dalla stessa fonte: quella normale, con i segnaposto in vista e il loro elenco; l'**anteprima**, per giudicare la grafica, in cui al loro posto c'è un testo neutro della lunghezza giusta e senza fatti ("indirizzo dello studio", "numero di telefono"), una riga discreta in fondo dice che è un'anteprima, un `noindex` la tiene fuori dai motori e l'elenco dei segnaposto esce a parte; quella di pubblicazione, che si ferma finché resta un segnaposto, e anche se la scadenza di `security.txt` è passata o cade oltre un anno.
- I segnaposto non entrano nel calcolo dell'indice Gulpease. Un secondo file di dati con valori di lunghezza realistica serve solo alle prove dei trabocchi, che girano sia con i segnaposto sia con quei valori: completare i dati non deve rompere l'impaginazione.
- Prima di un lavoro su un file di dati (JSON letti dal build, conteggi) si contano gli elementi e i valori vuoti, mancanti o anomali.
- Configurazione fuori dal codice e separata per ambiente, con file distinti e le stesse chiavi (hosting, server di prova): indirizzi e server di posta, casella di prova e ogni valore che cambia fra gli ambienti stanno lì. Il codice legge prima una configurazione generica versionata, poi una locale non versionata che ne cambia solo alcuni valori (credenziali, chiavi).
- Ogni chiave di configurazione del server compare sia nella configurazione delle prove sia in quella di produzione, anche con lo stesso valore: una chiave scritta in un solo file vale ovunque senza che nessuno se ne accorga, finché non serve cambiarla in un posto solo. Prima della consegna si confrontano i soli nomi delle chiavi, ordinati, fra il file d'esempio e quello reale.
- Nel repository c'è solo un file d'esempio della configurazione, con i nomi delle impostazioni e valori finti uguali per tutti: punta al server di posta finto e all'ambiente di prova, mai all'host SMTP vero né al sito in linea, così una copia non compilata non spedisce mai a indirizzi veri. Il file vero non è versionato; se il formato è `.env`, l'esempio ha un nome che il `.gitignore` non esclude oppure è riammesso con una riga `!`.
- Nessun valore di ripiego nel codice per un'impostazione obbligatoria (`process.env.BASE_URL || 'http://localhost:8080'`): quasi mai è quello giusto e, quando la configurazione manca, produce errori lontani dalla causa (`ERR_CONNECTION_REFUSED` su tutte le chiamate). Build, strumenti e codice del modulo, se manca un'impostazione obbligatoria, si fermano con un errore che la nomina.
- Variabili d'ambiente e chiavi di configurazione in UPPER_SNAKE_CASE.
- Segreti: generazione, posizione, permessi e controlli in [sicurezza.md](sicurezza.md), sezione "Segreti".

## Formattazione, linter e un solo comando

- EditorConfig: UTF-8, LF, a capo finale, niente spazi a fine riga, rientro di 2 spazi (4 per PHP e Python).
- Prettier per HTML, CSS, TypeScript, JSON; ESLint con le regole per TypeScript; Stylelint con l'ordine delle proprietà; PHP-CS-Fixer o PHP_CodeSniffer; Ruff o Black per Python; shellcheck per gli script.
- I controlli di forma segnalano anche righe con CRLF, tabulazioni nel rientro, rientro incoerente e spazi invisibili non standard (U+00A0, U+200B, U+200C, U+200D, U+FEFF, U+2028, U+2029). Uno spazio non separabile voluto si scrive in forma visibile (`&nbsp;` nell'HTML, la sequenza di escape nel JSON e nelle stringhe del codice), così il controllo non lo confonde con uno arrivato per sbaglio.
- Un file nuovo nasce nella forma del formattatore; un file esistente fuori forma non si riformatta dentro un lavoro che fa altro; il materiale di terzi copiato così com'è (per esempio un set di icone) resta fuori dal formattatore. Una modifica non aumenta le segnalazioni di forma: si contano prima e dopo.
- Gli strumenti statici girano alle loro soglie, senza abbassarle: una prova che fallisce si risolve correggendo il codice, mai allargando la soglia. Nel codice nuovo la soglia degli avvisi accettati è zero; un avviso accettato si conta e si scrive (per esempio nella baseline di PHPStan), e ogni lavoro non ne aggiunge.
- Un falso positivo si spegne sulla riga, con una direttiva puntuale seguita dal motivo (`# shellcheck disable=SC2016  # è un programma perl: i suoi $ li legge perl`), mai con una regola spenta per tutto il progetto nella configurazione. Vale per ESLint, Stylelint, PHPStan, Psalm e shellcheck, e la ragione scritta vale anche per le eccezioni nei file di configurazione degli analizzatori.
- Ogni script shell del progetto passa `bash -n` e `shellcheck -x` (`-x` segue i file inclusi); un fine riga CRLF in uno script è un fallimento.
- La validità dei file JSON si controlla con un parser (`JSON.parse` in Node, `jq empty`, `python3 -I -c 'import json, sys; json.load(open(sys.argv[1]))' FILE`); senza nessuno di questi il controllo è non verificabile, non riuscito.
- Per verificare che una riformattazione o un aggiornamento degli strumenti non abbia cambiato il codice si confrontano i token, non il testo: PHP con `PhpToken::tokenize` escludendo spazi e commenti; TypeScript e JavaScript con il compilatore del progetto escludendo i commenti JSDoc; gli altri file parola per parola. Poi si confrontano a parte gli elementi muti.
- Un comando controlla tutto (per esempio `npm run check`: formattazione, linter, tipi, codice sul server, script) ed esce con un codice diverso da zero se un controllo segnala qualcosa; un secondo comando corregge ciò che si corregge da solo. Forma del resoconto in [prove-e-verifica.md](prove-e-verifica.md), sezione "Resoconto dei controlli".

## Dipendenze

- Una dipendenza nuova si giustifica: che cosa fa, perché non bastano poche righe proprie, licenza, manutenzione, peso. Una dipendenza da aggiungere, togliere o aggiornare si propone al cliente o a chi mantiene il sito con nome, versione esatta, licenza e motivo.
- Versioni esatte (`save-exact`), lockfile nel repository, installazione con `npm ci` o `composer install` dal lockfile.
- Un solo gestore di pacchetti, dichiarato con la versione nel campo `packageManager` di `package.json`, e un solo file di lock: un `yarn.lock` o `pnpm-lock.yaml` accanto a `package-lock.json` vuol dire un'installazione fatta con un altro strumento, ed è un errore da togliere.
- I file di lock non si correggono mai a mano: un lock rovinato si rigenera con lo strumento. I manifesti si modificano a mano e poi si rigenera il lock limitato ai pacchetti coinvolti (`npm update NOME`, `composer update NOME`, dove NOME è il pacchetto), mai `composer update` senza argomenti.
- Dopo ogni cambio del lock si rilancia `npm ci` (o `composer install`) prima di build e prove, anche dopo un ritorno a una versione precedente: le cartelle delle dipendenze non seguono il lock da sole. Dopo un aggiornamento si rileggono le firme da cui dipende il codice e si rilanciano tutte le prove.
- Controllo delle vulnerabilità note a ogni aggiornamento, con una soglia che fa fallire le prove: `npm audit --audit-level=high`, `composer audit`, OSV.
- Gli script d'installazione dei pacchetti non girano: il `.npmrc` del progetto ha `ignore-scripts=true`, perché uno script d'installazione gira con i permessi di chi installa e legge configurazioni e chiavi del computer di lavoro. Un pacchetto che ha davvero bisogno del suo script si scrive nel README con il motivo e si prepara con un comando esplicito (`npm rebuild NOME`, `npx playwright install`).
- Le versioni appena pubblicate non entrano: lo stesso `.npmrc` ha `min-release-age=7`, così una versione compromessa e ritirata nei primi giorni non arriva nel lockfile. Una correzione di sicurezza urgente si installa togliendo l'attesa per quel solo comando, scritto nel rapporto.
- Dopo `npm ci`, `npm audit signatures` verifica firme e attestazioni dei pacchetti del registro. In Composer `config.allow-plugins` elenca uno per uno i plugin ammessi.
- Trappole:
  - `npm error code ERESOLVE` nasce da un conflitto fra peer dependency e reinstallare non lo risolve: prima `npm ci` se il lock c'è, poi versioni compatibili dei pacchetti; `--legacy-peer-deps` solo come decisione scritta, `--force` mai, perché installerebbe dipendenze diverse da quelle dichiarate;
  - `npm error code E401 Incorrect or missing password` vuol dire che npm ha contattato un registro che chiede credenziali: si controlla `npm config get registry` invece di inserire credenziali;
  - un plugin di Composer registrato a metà aggiornamento ferma `composer install` con una funzione non definita: prima `composer install --no-plugins --no-scripts`, poi `composer install`.
- Uno strumento globale (un programma di sistema, un linter installato per l'utente) non si copia nel progetto: la copia diverge da quella distribuita. Gli strumenti del progetto stanno nelle sue dipendenze di sviluppo, a versione fissata.
- Una libreria copiata nel progetto (per esempio per un hosting senza Composer) resta identica byte per byte al rilascio, anche dove viola lo stile del progetto (eccezione scritta), e resta un componente separato e sostituibile (requisito della licenza LGPL), caricato da un autoload con prefisso di spazio dei nomi. In un file accanto si documentano:
  - versione, data, commit del tag, URL e SHA-256 dell'archivio del rilascio;
  - file copiati (solo quelli necessari, più licenza e file della versione) e confronto con il pacchetto Composer della stessa versione;
  - comando di verifica (`sha256sum -c IMPRONTE.sha256`, dove IMPRONTE.sha256 è il file delle impronte accanto alla libreria);
  - esito di `composer audit` e di una ricerca OSV per quella versione, con la data, da ripetere a ogni aggiornamento e almeno ogni sei mesi.
- Licenza OFL dei caratteri: un sottoinsieme rifatto è una versione modificata, che non può usare i nomi riservati senza permesso scritto. Il nome della famiglia nei file si cambia solo se la licenza dichiara un nome riservato (lo si legge nell'intestazione della licenza; alcune famiglie non ne dichiarano); in quel caso si cambia nei record 1, 4, 6 e 16 dei metadati del file e nel CSS. Avviso di copyright e licenza restano in ogni copia, anche nei record 0, 13 e 14.
- Il commento con la licenza delle icone riporta anche la versione del set usato (per esempio "NOME_DEL_SET 1.2.3 | ISC License"), così chi aggiorna sa da dove riparte.

## Build

- Il build scrive solo nella propria cartella di uscita e non tocca mai i file di configurazione locali: un passo che deve generare un file di configurazione lo scrive nella cartella di uscita. Uno script di build ereditato può sovrascrivere un file d'ambiente locale non versionato (per esempio copiando un file sopra `.env.local`): prima di adottarlo si cercano le righe che toccano i file `.env*` (`grep -nF '.env' build.mjs`).
- Il build non scrive sopra una cartella che non ha creato lui.
- Prima di dichiarare pronta l'uscita la controlla: HTML valido, nessun segnaposto, CSP coerente con gli script in linea, file JSON validi, script generati che passano `bash -n`. Se un controllo fallisce si ferma, dice dove e non lascia il parziale. Se il build fallisce si controllano per prime la versione di Node dichiarata e la memoria disponibile.
- Una cartella creata con `mktemp -d` nasce con i permessi 700: se diventa la cartella del build e si pubblica così, il server web non la legge. Le si danno i permessi che avrebbe con `mkdir`, calcolati dall'umask (`printf '%o' "$((8#777 & ~8#$(umask)))"`); la copia di un modello si fa con `cp -a`, che conserva permessi e date.
- Il build scrive la versione e il commit abbreviato in un punto verificabile del sito (per esempio un commento in testa all'HTML che la minimizzazione conserva) e in un manifesto con l'impronta di ogni file: dopo la pubblicazione è la prova più veloce che l'hosting serve i file nuovi.
- I segnaposto dei modelli del build (per esempio `{{KEY}}` per testata, piede, hash della CSP, data dell'ultimo aggiornamento) sono un'altra cosa dai segnaposto dei dati (`[DA COMPLETARE: ...]`) e non arrivano mai nella cartella pubblicata:
  - una chiave sconosciuta o un segnaposto rimasto fermano il build; una chiave definita e mai usata è una nota;
  - si sostituiscono tutti in un passaggio solo, così un valore che contiene `{{...}}` non viene sostituito una seconda volta;
  - i valori arrivano al programma come dati, mai scritti nel suo testo; il materiale di terzi resta escluso;
  - un elenco che non può essere vuoto (servizi, zone) ferma il build quando la sua fonte è vuota; un elenco che può esserlo (voci di menu) fa sparire la riga;
  - uno script che genera file da un modello legge le regole dal modello e non ne ripete nessuna.
- Il build compila CSS e JavaScript per un elenco dichiarato di browser bersaglio, gli stessi usati per approvare la grafica e per le prove; minimizza anche gli script e gli stili in linea secondari (per esempio quelli dentro `<noscript>`) e ne calcola l'hash per la CSP.

## Determinismo, atomicità e idempotenza

- **Determinismo:** lo stesso sorgente produce gli stessi byte. Date, `lastmod`, `dateModified` e l'anno del piè di pagina vengono dall'ultimo commit dei contenuti (`git log -1 --format=%cI -- FILE_DEI_CONTENUTI`, dove FILE_DEI_CONTENUTI è il file dei dati o dei testi), non dall'orologio del build. Senza git la data viene da un campo `updated` nel file dei dati, scritto a mano a ogni cambiamento dei contenuti, mai dall'orologio. Si verifica costruendo due volte lo stesso commit e confrontando i due risultati con `diff -r`: nessuna differenza; le immagini generate si confrontano a parte, con la soglia di pixelmatch di [prove-e-verifica.md](prove-e-verifica.md), perché un codificatore può cambiare qualche byte fra macchine.
- La logica e i calcoli non leggono l'ora, il caso o uno stato globale: li ricevono come argomenti (nel codice del server orologio e generatore casuale passati nel costruttore). La data di oggi si calcola in un punto solo, con il fuso esplicito, e si passa a chi ne ha bisogno.
- Ogni ordinamento del build e degli strumenti è totale: usa una chiave univoca (per esempio il percorso completo) e un confronto che non dipende dalla lingua del sistema (`LC_ALL=C sort` in shell, un confronto binario delle stringhe invece di `localeCompare` in Node).
- **Idempotenza:** ogni comando del progetto (build, controlli, script di installazione, generazione delle chiavi e delle immagini) si può lanciare di nuovo senza danni e senza effetti in più: la seconda esecuzione trova lo stato già giusto e non cambia nulla. Un comando che crea qualcosa controlla prima se esiste già (per esempio una chiave già generata non si rigenera, salvo un'opzione esplicita).
- **Atomicità:** un'operazione riesce per intero o non lascia traccia. Il build scrive in una cartella temporanea e la sostituisce a `dist/` solo se è andato tutto bene, in due spostamenti nello stesso file system (`dist` in `dist.prima`, la nuova in `dist`), togliendo `dist.prima` solo dopo il secondo; un file si scrive in un file temporaneo nella stessa cartella e poi con `rename`; un errore a metà lascia intatto lo stato precedente.
- **Una sola fonte, file generati mai toccati a mano:** ciò che si genera (`dist/`, CSP con gli hash, sitemap, intestazioni del server, immagini ridimensionate) si rigenera dalla sua fonte; una correzione si fa nella fonte o nel generatore.
- `dist/` si rigenera da zero prima delle prove della Fase 3 e prima di ogni pubblicazione.

## Elementi muti ma funzionali

Dettagli che cambiano il comportamento senza cambiare l'aspetto. Ogni modifica dichiara nel rapporto quelli che tocca, che cosa fanno e che cosa succede se spariscono, oppure "nessuno"; dopo averne cambiato uno si rilanciano le prove e i controlli che lo riguardano:
- un solo spazio cambiato in uno script o stile inline invalida il suo hash nella CSP. Un formattatore, un minimizzatore o una modifica a mano che cambia uno script dopo il calcolo dell'hash lo fa bloccare dalla CSP senza che il build segnali niente: gli hash si calcolano sul testo finale, dopo l'ultima trasformazione, e una prova li confronta con la pagina servita;
- `rel`, `autocomplete`, `inputmode`, `enterkeyhint`, `type` dei pulsanti, `hidden`, `inert`, `aria-*`, `data-*`, `integrity`, `crossorigin`;
- l'ordine degli elementi nel `<head>` (precaricamenti, CSP nel meta prima degli script);
- spazi fra elementi in linea: tolti dalla minimizzazione, due parole diventano una per il lettore di schermo;
- lo spazio dopo la virgola nel `content` del meta viewport, che un minimizzatore HTML può togliere (il build ripristina il valore originale);
- i commenti con le licenze di icone e caratteri (ISC, MIT), che si conservano nel minimizzato con un'eccezione esplicita;
- nei percorsi delle risorse sostituiti dal build si sostituisce prima il più lungo, così nessun nome è prefisso di un altro;
- gli attributi PHP `#[...]` (per esempio `#[\SensitiveParameter]`, che toglie il valore dalle tracce degli errori), le annotazioni PHPDoc lette dagli analizzatori e i commenti che li comandano (`@phpstan-ignore`, `@psalm-suppress`, `// eslint-disable-next-line REGOLA -- motivo`, `// @ts-expect-error`, `# shellcheck disable=`): un confronto fra versioni che ignora i commenti non li vede, quindi si confrontano a parte, alla lettera;
- le direttive della fonte delle regole del server.

## Qualità del codice

- Funzioni brevi con una sola responsabilità (se per descriverla serve una "e", sono due funzioni); file con confini chiari; niente codice morto; nessuna duplicazione che farebbe divergere due punti.
- Soglie di dimensione: una funzione entro 50 righe, una classe entro 300, un modulo di comportamento della pagina entro 200; al massimo cinque parametri per funzione e tre livelli di annidamento. Oltre una soglia si divide per responsabilità.
- I punti d'ingresso sul server sono sottili: raccolgono la richiesta, chiamano i servizi e scrivono la risposta. Validazione dei campi e composizione del messaggio sono funzioni pure, separate dalla lettura della richiesta, dall'invio e dai file di stato. I modelli (email, pagine di risposta, pagine del build) ricevono i dati già pronti, senza calcoli.
- Dipendenze fra moduli senza cicli e in un verso solo; gli adattatori (invio della posta, file di stato, orologio, generatore casuale, risolutore DNS) realizzano interfacce dichiarate dalla logica, che non conosce le loro tecnologie.
- Ogni funzione ha il tipo di ritorno dichiarato (in TypeScript la regola ESLint `@typescript-eslint/explicit-function-return-type`, in JavaScript il tag JSDoc `@returns`).
- Nessun valore scritto nel codice senza un nome: ogni soglia, durata, percentuale o limite è una costante con un nome che dice che cosa è (`TOKEN_MAX_AGE_SECONDS`, `RATE_LIMIT_WINDOW_SECONDS`), con un commento breve sulla provenienza del valore.
- Gli elenchi chiusi di valori sono enum: in PHP un `enum` (esiti dell'invio, motivi di rifiuto), in TypeScript un oggetto congelato con i valori ammessi (`Object.freeze({ sent: 'sent', invalid: 'invalid' } as const)`), da cui si ricava il tipo.
- Immutabile dove possibile, effetti collaterali ai bordi. Misura prima di ottimizzare.
- Commenti brevi che spiegano il perché, mai il cosa; obbligatori su formule, scelte controintuitive e aggiramenti (per esempio sopra una regola del server: `# mod_deflate would compress .br files a second time: mark them no-gzip`). Quando una riga esiste perché un altro pezzo si comporta in un certo modo, il commento nomina quel pezzo (classe e metodo, funzione o modulo), mai un numero di riga. Due o tre righe al massimo; una spiegazione più lunga va nel README, e nel commento resta il perché in una riga.
- Nei commenti e nei metadati del codice non entrano cornici decorative, note di generazione, cronologia delle modifiche, numeri di fase o di lavoro, nomi di documenti di lavoro, sigle di sessione, citazioni dello strumento con cui il codice è scritto: fuori dalla cartella di lavoro non dicono niente.
- Niente `TODO` nel codice consegnato: il lavoro aperto va nei documenti di stato. Nessun interruttore dimenticato (un controllo spento per una prova e lasciato così).
- Nessuna ellissi come segnaposto, nei file scritti e negli estratti di codice dei rapporti: mai `...` al posto di codice omesso, mai `// resto invariato`, `/* ... */` o `// come sopra`. Chi legge non deve ricostruire niente a memoria. L'operatore `...` di JavaScript e di PHP è codice, non un segnaposto.
- I primi file di ogni tipo (una pagina, un componente, una prova), rivisti prima di proseguire, diventano lo stampo da copiare e si elencano nel `README.md`.

## Script e automazioni

Valgono per ogni script del progetto: build, controlli, installazione, recupero, misure.

- Ogni automazione è visibile (chi la usa capisce che è partita), ripetibile (se fallisce si rilancia) e idempotente (rilanciarla non duplica niente); una modifica risponde per iscritto alle tre domande. Il `README.md` dice che cosa fa ogni automazione, se è idempotente e visibile, quando gira. Un'automazione invisibile, che fallisce in silenzio e non è idempotente, è il difetto più costoso, perché produce dati sbagliati che nessuno collega alla causa; trovata già esistente, è un difetto di robustezza.
- **Intestazione:** lo script si apre con l'interprete (`#!/usr/bin/env bash`, `#!/usr/bin/env python3`) e un commento che dice, nell'ordine: nome e scopo in una riga; perché esiste; `Uso:` con la sintassi completa; una riga per opzione, `-h, --help` compresa; che cosa fa e che cosa resta fuori; che cosa legge (file, variabili d'ambiente) e scrive; forma dell'output; codici d'uscita; requisiti; un esempio di lancio. `-h` e `--help` stampano lo stesso testo, preso dall'intestazione, ed escono con 0 senza lanciare niente.
- **Forma:** le funzioni stanno sopra, ciascuna con un commento `# nome ARGOMENTI: che cosa fa e restituisce`; il corpo sta in `main`, chiamata solo se il file è eseguito (`if [[ ${BASH_SOURCE[0]} == "$0" ]]; then main "$@"; fi`). I valori fissi (soglie, attese, espressioni regolari, cartelle escluse, programmi richiesti) stanno in testa come costanti `readonly` commentate; i valori che cambiano da un uso all'altro stanno in un solo blocco in cima, validati prima di agire.
- **Avvio:** lo script controlla di girare in bash con un test POSIX (`if [ -z "${BASH_VERSION:-}" ]; then ...; exit 2; fi`) e nella versione minima, poi la presenza di ogni comando esterno (`command -v`) e delle versioni che servono. Tutto ciò che manca si elenca in un solo messaggio, con il rimedio e "Niente è stato scritto.", prima di toccare qualunque file, con l'uscita 2. Una dipendenza si chiede solo per i file che la richiedono; gli script non provati su macOS o BusyBox lo dichiarano.
- **Posizione:** lo script ricava la radice del progetto dalla propria posizione (`CDPATH='' cd -P -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P`) e funziona lanciato da qualunque cartella. Una variabile necessaria che manca produce un messaggio che dice come rimediare, mai "unbound variable". I programmi Python si lanciano con `python3 -I`.
- **Codici d'uscita** fissi, dichiarati nell'intestazione: 0 riuscito; 1 almeno un controllo o passo fallito, o un errore inatteso; 2 uso scorretto, configurazione, ingressi o strumenti non pronti, e non è partito niente; 129, 130 o 143 per un'interruzione (HUP, Ctrl-C, TERM). Un altro codice si aggiunge solo per un esito che chi lancia deve distinguere, dichiarato nell'intestazione (per esempio 3: il sito da controllare non risponde). Errori e avvisi su stderr con il nome dello script davanti, esiti dei controlli su stdout, una funzione `die MESSAGGIO [CODICE]`.
- Gli script di controllo usano `set -uo pipefail` senza `errexit`: un controllo fallito si conta e gli altri proseguono fino al resoconto. Gli strumenti che creano o modificano file usano `set -Eeuo pipefail` con una trap su `ERR` che stampa riga, codice e comando.
- Trappole dei codici d'uscita:
  - `grep` esce con 0 se trova, 1 se non trova (il caso buono in un controllo d'assenza) e 2 se non ha potuto leggere: i tre casi si distinguono (`|| status=$?`); un `grep -c` che conta zero esce con 1;
  - con `pipefail` un `grep -q` dentro una pipe esce appena trova, chi scrive nella pipe riceve SIGPIPE e un controllo vero sembra falso: si salva l'output o si usa `grep -c`;
  - bash spegne `set -e` dentro una funzione chiamata come condizione di `if`, `while`, `||` o `&&`: la funzione principale non si chiama dentro una condizione.
- **Argomenti:** uno script rifiuta gli argomenti che non conosce, così un errore di battitura non lo fa partire, con un messaggio su stderr nella forma `NOME: argomento non riconosciuto: «X». Per l'elenco: bash PERCORSO --help` e l'uscita 2. Un'opzione che vuole un valore non lo prende dall'opzione successiva e non lo accetta vuoto; due opzioni che si escludono si rifiutano dicendo che cosa succede senza nessuna delle due; un'opzione dismessa produce un errore che nomina la sostituta.
- **Ingressi:** si validano con espressioni regolari a lista bianca: un nome che diventa parte di un percorso con `^[A-Za-z0-9][A-Za-z0-9._-]*$` (un valore come `../altro` si rifiuta), un percorso senza `..`, `./` o `//`; un testo con caratteri di controllo si rifiuta e si mostra con `printf '%q'`; i valori letti dalla configurazione si passano ai comandi senza espansione dei glob (array letti con `read -r -a` ed espansi fra virgolette). Un file di configurazione incluso come codice (`source`) accetta solo righe vuote, commenti e assegnazioni `NOME='valore'` fra apici singoli, controllate riga per riga, e si rifiuta se non appartiene all'utente o è scrivibile da tutti; meglio un file JSON letto come dati. Valori esterni in programmi incorporati: [sicurezza.md](sicurezza.md), sezione "Codifica in uscita e iniezioni".
- **Idempotenza:** rilanciato su un lavoro già a posto, lo script non cambia niente e lo dice ("già a posto"), e riparte dal primo passo non fatto; un file si riscrive solo se contenuto o permessi sono diversi. Controlla le condizioni prima di scrivere, non tocca ciò che non ha creato, verifica ogni scrittura dopo averla fatta. Lo stato su cui decide si legge dalla fonte vera e si fissa una volta all'inizio, come data e ora. Un file conta come prodotto solo se non è vuoto (`[[ -s FILE ]]`).
- Una riga di configurazione si aggiunge in modo idempotente (`grep -qxF 'RIGA' FILE || printf '%s\n' 'RIGA' >> FILE`); una modifica con `sed -i` si verifica nello stesso comando con un conteggio confrontato con il valore atteso scritto.
- **Esecuzioni insieme e uscita pulita:** ogni script che scrive ha un blocco contro due esecuzioni insieme (file di blocco e `flock -n`). All'uscita, per qualunque motivo e anche con Ctrl-C, niente resta a metà: la cartella temporanea è privata (`mktemp -d`) e si toglie con una funzione registrata con `trap cleanup EXIT`, che cancella con `rm -rf -- "${TMP:?}"` (`:?` impedisce di cancellare con una variabile vuota).
- Uno strumento che crea non sovrascrive mai una destinazione esistente: si ferma con l'uscita 2 e dice che cosa fare. Quando cancella qualcosa stampa il comando che lo ricrea; prima di riscrivere un file non versionato ne tiene una copia accanto (`FILE.prima-VERSIONE`), scritta una volta sola.
- Uno script che crea file nella cartella di un utente non si lancia come root (`((EUID != 0))`), perché il risultato nascerebbe di root. Un file messo in sola lettura è una scelta di qualcuno: lo script non lo scavalca, lo salta con una riga `[NO]` che dice perché e come riaprirlo.
- Trappole della shell:
  - un `while read` perde in silenzio l'ultima riga di un file senza a capo finale: si scrive `while IFS= read -r line || [[ -n $line ]]; do`, e il ritorno a capo dei file CRLF si toglie con `line=${line%$'\r'}`;
  - gli elenchi di file si costruiscono con `find ... -print0 | LC_ALL=C sort -z` letti con `mapfile -d '' -t`, così un nome con spazi non si spezza;
  - un array che può essere vuoto si espande con `${files[@]+"${files[@]}"}`;
  - ordinamenti e intervalli si fanno con `LC_COLLATE=C`, uguali su ogni macchina;
  - la dimensione di un file si misura con `stat -c '%s'`.
- **Output:** uno script non fallisce mai in silenzio. Ogni passo stampa un'etichetta fissa: `[ok]` riuscito, `[NO]` fallito con motivo e rimedio, `[??]` avviso da guardare, `[--]` saltato, già fatto o non verificabile su questa macchina; i gruppi hanno un titolo `== titolo`. Una riga di fallimento dice dove (file e riga) e che cosa fare, non solo che cosa non va. Un elemento rotto non ferma gli altri: diventa una riga `[NO]` e l'uscita finale è 1. In fondo il resoconto con i numeri esatti ([prove-e-verifica.md](prove-e-verifica.md), sezione "Resoconto dei controlli"). Un rapporto distingue i casi vuoti ("la cartella è vuota" non è "nessun file riconosciuto"); una ricerca che scarta elementi li dichiara.
- **Controlli in sola lettura:** uno script di controllo o di diagnosi legge soltanto, e due lanci di fila lasciano la cartella identica. Un documento d'ingresso non in UTF-8 produce un messaggio con il byte in cui la decodifica fallisce, mai una traccia dello stack; gli errori si attribuiscono al lato giusto (riferimento sbagliato o file controllato sbagliato); un valore che non ha la forma attesa (una data che non si converte, una percentuale non numerica) si dichiara "non leggibile" invece di entrare in un calcolo; un valore di configurazione non ancora noto (per esempio il dominio prima della scelta) produce un avviso che dice dove va accertato, non un guasto. Ogni comando che usa la rete ha un tempo massimo.
- **Prima del lancio** gli script passano `bash -n` e `shellcheck`, e si provano su copie locali e dati finti. Uno script che scrive fuori dal computer (hosting, DNS, chiavi sul server) non si prova lanciandolo: passa `bash -n`, `shellcheck` e una prova su dati finti con l'azione remota sostituita da `echo`. Ogni elaborazione di un output (`sed`, `grep`, `awk`) si prova su un output vero salvato fra i dati di prova.

## Messaggi degli script

- Un messaggio d'errore di uno script o del build che dipende da un passo mancante dà il comando esatto per rimediare (per esempio `npm ci` se mancano le dipendenze, `mkdir -p` della cartella degli esiti).
- Su un fallimento la pulizia dice che cosa è rimasto ("non è stato creato: la cartella parziale è stata rimossa, e niente altro è cambiato").
- La fine di uno script che ha creato qualcosa riassume il risultato (cartella, numero di file, file sostituiti) e dice i prossimi passi con i comandi esatti.
- Un messaggio non dà per certo un fatto ancora da accertare: "può applicare", non "applica".

## Git e cartella del progetto

- Mai nel repository: segreti, configurazioni private, `node_modules/`, `vendor/` installato, `dist/`, rapporti generati, dati personali, materiali grezzi del cliente, esiti delle prove che possono contenere dati reali.
- Il `.gitignore` esclude anche `.env` e `.env.*` (con l'esempio riammesso), `*.key`, `*.pem`, `*.p12`, `id_rsa*`, `id_ed25519*`.
- Sul file delle credenziali: `git ls-files FILE` non stampa niente; `git check-ignore -v FILE` stampa la regola che lo esclude; `git log --oneline -- FILE` non stampa commit, e se ne stampa le credenziali sono esposte e si cambiano. FILE è il percorso del file delle credenziali.
- Un file di segreti già tracciato si toglie con `git rm --cached FILE`, si aggiunge al `.gitignore` e le credenziali si cambiano.
- `.gitattributes` con fine riga LF e i file binari marcati; lockfile sempre incluso.
- Il progetto non sta in una cartella sincronizzata con un servizio cloud: la sincronizzazione entra in conflitto con git e con `node_modules` e produce corruzioni difficili da diagnosticare.
- Sui file del progetto non si usa `sudo`, che crea file di root che poi né l'utente né il server possono toccare; un errore di permessi di npm indica un'installazione di Node sbagliata e non si risolve con `sudo npm install`.
