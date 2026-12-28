# Prove e verifica

## Indice
- Regole delle prove
- Come si scrive una prova
- Ambiente di prova
- Che cosa provare
- Casi limite
- Strumenti e comandi
- Resoconto dei controlli
- Criteri di superamento
- Lighthouse in modo affidabile
- Accessibilità con axe-core e controlli scritti
- Validazione HTML
- Dati strutturati in locale
- Intestazioni e Mozilla HTTP Observatory
- Strumenti online e sostituti locali
- Prestazioni prima e dopo
- Regressioni visive e grafica approvata
- Collaudo
- Sito pubblicato
- Email
- Guasti sul sito pubblicato
- Se uno strumento manca

## Regole delle prove

- Le prove si lanciano, non si immaginano: prima, durante e dopo il lavoro. Leggere il codice non basta, perché i casi che cambiano un lavoro (un valore anomalo nei dati, un difetto che in realtà non succede, un comando che dichiara un successo falso) non si vedono leggendo. Un lavoro senza l'output vero dei comandi conservato non è verificato, e si scrive che non lo è.
- Una prova per ogni comportamento nuovo e per ogni difetto corretto, vista fallire almeno una volta: una prova che non è mai fallita non prova nulla. La prova del lavoro si lancia prima sul codice di oggi: fallisce dove manca il lavoro (il rosso atteso) e passa dove il comportamento va tenuto; dopo la modifica passano tutte.
- Un errore nel giro "prima" deve avere la causa attesa: un errore diverso (un refuso nella prova, un servizio spento) è una prova rotta, non il lavoro che manca. Per una prova mai fallita si fa una modifica temporanea che la deve far fallire (per esempio si toglie il controllo dell'origine sul server di prova, senza salvarlo), si vede il rosso, si rimette a posto e si scrive quale modifica è stata usata.
- PHPUnit esce con 1 se ci sono solo fallimenti e con 2 se almeno un caso finisce in errore, cioè con un'eccezione (verificato sulla versione 9): uno script che verifica il rosso atteso si aspetta 2 quando il rosso comprende errori (per esempio una classe non ancora scritta) e controlla che ogni errore abbia proprio quella causa. Nella versione installata il punto in cui si calcola l'uscita si trova con `grep -rn 'EXIT' vendor/phpunit/phpunit/src/TextUI`.
- Prove deterministiche: niente orologio reale (si inietta), niente casualità non fissata, niente rete verso servizi veri, niente dipendenza dall'ordine di esecuzione, nessuna attesa a tempo fisso.
- Una prova si risolve correggendo il codice o la pagina, mai allargando la soglia.
- Il nome di ogni prova è una frase che descrive il comportamento (`closes the menu with Escape and returns focus to the toggle`); una prova per comportamento, con lo schema prepara, esegui, verifica. Le cartelle delle prove rispecchiano quelle del codice; i dati di prova stanno in `tests/fixtures/`.
- Le prove usano selettori indipendenti dai testi (classi, ruoli), così un cambio di parole non rompe la suite.
- Le prove girano sul risultato del build di produzione, servito con le stesse regole del server vero (redirect, intestazioni, compressione). La pagina non è finita quando funziona sulla macchina di chi l'ha scritta: è finita quando funziona sul build servito come in linea, in Chromium, Firefox e WebKit con Playwright.
- Zero regressioni: dopo ogni modifica si rilanciano le prove complete, non solo quelle nuove, e si prova ogni voce dell'elenco di chi usa il pezzo cambiato, anche fuori dal perimetro.
- Una misura (Lighthouse, schermate, esiti delle prove) vale solo per la versione del codice su cui è stata presa: il file degli esiti la dichiara, e dopo una modifica che tocca ciò che misura si rilancia.
- Gli esiti di build, prove, axe-core, Lighthouse, audit e pubblicazione si salvano in una cartella degli esiti con la data nel nome (`AAAA-MM-GG-NN-descrizione.txt`): fra sei mesi è l'unico posto dove si ritrova com'era "prima". Ogni file comincia con data e ora, ambiente (computer, ambiente di prova o hosting) e comando lanciato, quotato in modo da rilanciarlo identico (`printf '%q'`), e registra le versioni degli strumenti che contano (Node, npm, PHP, Composer, Playwright, Lighthouse).
- Le letture che servono a confrontare "prima" e "dopo" stanno in uno script che si rilancia uguale. Gli esiti che possono contenere dati personali restano fuori dal repository.
- Se la cartella che un controllo deve misurare non c'è (per esempio il build non ancora generato), il controllo non passa in silenzio: è un fallimento che dice che la struttura è incompleta o che il comando è stato lanciato nel posto sbagliato.
- Un comando solo esegue tutto (per esempio `npm test` o `make check`) e restituisce un codice d'uscita diverso da zero al primo fallimento.
- Un controllo ignorato o saltato si scrive nel rapporto con il motivo.

## Come si scrive una prova

- I valori attesi si scrivono a mano come letterali, non si ricalcolano con la stessa logica del codice.
- Ogni dato che la prova prepara si asserisce, così la prova non prosegue su dati diversi da quelli che crede (per esempio la casella di prova vuota prima dell'invio).
- Un controllo sul contenuto di un file cerca la riga intera alla lettera (`grep -qxF -- RIGA FILE`), non un frammento. Le proprietà di un file JSON si verificano valutando un'espressione sul documento letto, non con ricerche di testo.
- Una soglia si prova al valore appena oltre: un corpo di un byte oltre il limite riceve 413, un campo di un carattere oltre il `maxlength` viene respinto.
- Un controllo su un formato si prova con due elenchi: input ostili da rifiutare e input legittimi al limite da accettare. Il caso minimo contiene un esempio di ogni caso da includere e da escludere, e la prova verifica sia che i problemi vengano trovati sia che le esclusioni restino fuori (per il controllo dei trattini: un trattino in un testo del sito, una citazione alla lettera del cliente, un file in `node_modules/`, uno nella cartella generata).
- La prova che registri e output non contengono segreti né dati personali mette nei dati valori riconoscibili (per esempio `valoresegretissimo`, `tokensegreto123` dentro un indirizzo) e controlla che nessuno compaia nel registro del modulo, nell'output degli script e nei file generati.
- Dati inventati e realistici: dati dell'impresa con i segnaposto e con valori di lunghezza realistica, nomi con accenti e apostrofi (per esempio "Niccolò D'Angelo"); mai i dati di una persona reale, nemmeno del cliente. Schermate ed esiti delle prove con dati reali non entrano nel repository.
- Indirizzi e domini delle prove sono riservati e non raggiungono niente di vero: il dominio `.invalid` (`esempio.invalid`, `posta.esempio.invalid`) per indirizzi web ed email, perché non si risolve mai (RFC 6761); `example.com` ed `example.org` sono riservati agli esempi; gli indirizzi `192.0.2.x` per IPv4 (RFC 5737) e il prefisso `2001:db8::/32` per IPv6 (RFC 3849), anche per i limiti per prefisso `/64`, e il più ampio `3fff::/20` (RFC 9637) per provare i limiti su `/56` e `/48`.
- Un controllo del dominio dell'email non risolve mai un dominio `.invalid`, e l'invio di prova arriva marcato come sospetto: le prove che vogliono un invio senza marcatura usano un risolutore DNS finto passato al codice; una prova a parte verifica la marcatura quando il dominio non risolve.
- Schemi di prova per il codice del modulo:
  - orologio finto che si sposta a mano (scadenze, finestre, tempi minimi, cancellazioni dopo 30 e 90 giorni);
  - generatore casuale con seme fisso (`Random\Engine\Xoshiro256StarStar`) e chiavi derivate da valori fissi;
  - risolutore DNS finto che risponde come gli si dice e ricorda le domande; servizio di invio finto che conserva le email o simula un guasto, anche con un `Error`;
  - doppi invii in parallelo: due processi PHP veri che partono insieme quando compare un file "via" (barriera) e scrivono ogni consegna in un file con `LOCK_EX`; esiti attesi "nuovo" e "ripetuto", una sola consegna;
  - tempo massimo del risolutore: un socket che accetta la connessione e non risponde mai, misurando che la verifica finisca entro il tempo più un margine; risposta DNS: un piccolo server di prova che risponde NXDOMAIN con lo stesso id;
  - punto d'ingresso: il server integrato di PHP (`php -S`) con la cartella privata accanto a quella pubblica come nella consegna, una porta SMTP chiusa (gli invii finiscono salvati), e due prove d'errore (cartella privata spostata, file dei segreti spostato) con risposta generica e riga nel registro;
  - worker della prova di lavoro eseguito in Node con un `self` finto: deve dare la stessa prima soluzione calcolata dal server;
  - ogni prova che coinvolge dati personali controlla che registri e risposte non li contengano.
- Per simulare un file di configurazione illeggibile non bastano i permessi 000: OPcache serve la copia già compilata senza rileggere il file. Si sposta il file per la durata del caso e lo si rimette in un `finally`.

## Ambiente di prova

- L'ambiente di prova riproduce l'hosting per quanto possibile: stessa versione minore di PHP, stesse estensioni, stessa configurazione del server web. Il codice del server si prova con quella versione, non con quella installata sul computer se è diversa. Gli strumenti dell'ambiente hanno una versione esatta, mai `latest`; le differenze note con l'hosting si scrivono nel `README.md`.
- Lo sviluppo è isolato da tutto ciò che sta fuori dal computer: dove la configurazione versionata punterebbe a servizi esterni lo si accerta e lo si scrive nel `README.md`.
- I server di prova locali (anteprima del build, server di posta finto e sua interfaccia web) ascoltano solo su `127.0.0.1`: su tutte le interfacce sarebbero raggiungibili da chiunque sia sulla stessa rete o sullo stesso wifi.
- Le prove partono solo quando i servizi di prova (server web, server di posta finto) rispondono a un controllo di salute fatto con una richiesta HTTP: un servizio appena avviato non è pronto e produce errori intermittenti che sembrano casuali. Un processo che legge la configurazione solo all'avvio si riavvia dopo averla cambiata.
- Le email delle prove vanno a una casella finta (per esempio Mailpit), mai a indirizzi reali. Prima di ogni prova del modulo si controlla, guardando la sola riga dell'host della configurazione, che il codice d'invio punti al server di posta finto e non al servizio vero. Dove non serve nemmeno quello si usa un trasporto nullo, che accetta i messaggi e li butta via: l'invio riesce, nessuna email parte, non si consuma quota.
- I dati non passano da una prova all'altra: la casella finta si svuota prima di ogni prova (con Mailpit `DELETE /api/v1/messages`); i file di stato del codice del modulo stanno in una cartella temporanea propria di ogni prova, che alla fine resta vuota, e la prova lo controlla.
- I servizi esterni si sostituiscono con doppi realistici: la casella finta copre il percorso riuscito; un trasporto di prova o un finto server SMTP simula lentezza, tempo scaduto, risposte 4xx e 5xx e risposte malformate. Le prove controllano anche ciò che non deve succedere: nessuna seconda email, nessun tentativo di uscire in rete, nessuna richiesta verso altri domini.
- Ambiente d'integrazione del modulo:
  - un server web con la versione minima di PHP e le stesse estensioni dell'hosting, che legge lo stesso `.htaccess` della consegna, in HTTPS con un certificato autofirmato generato per le prove;
  - una casella SMTP finta che accetta solo STARTTLS con un certificato di prova (CN e SAN uguali al nome dell'host) e qualunque credenziale, e che il codice verifica davvero: si passa il certificato di prova, non si spegne la verifica;
  - il risultato del build usato da una copia, così resta pulito;
  - configurazione di prova senza cambiare il codice: origine, destinatari, SMTP verso la casella finta, proxy fidati con la rete locale delle prove, risolutore DNS su un indirizzo dove nessuno risponde (il dominio risulta "non concluso", tranne i domini riservati);
  - ogni richiesta porta un IP casuale in `100.64.0.0/10` come intestazione di un proxy fidato, così i limiti per IP scattano solo nei casi che li provano;
  - per ogni caso: casella svuotata prima, esito atteso scritto prima, numero esatto di email contate dopo un'attesa breve, intestazioni controllate (mittente, destinatario, nessun `Cc`, `Bcc` o `X-Mailer`, `Reply-To`, oggetto, nessun dato di chi scrive fuori da `Reply-To`) e corpo confrontato riga per riga;
  - servizio fermo: si ferma la casella finta, si inviano richieste, si copiano i file salvati e si decifrano con lo script di recupero e la chiave di prova; il primo invio riuscito dopo deve riportare il numero di richieste salvate senza il loro contenuto;
  - infine due invii veri dal modulo della pagina con un browser, con e senza JavaScript, con il nome del dominio risolto verso l'ambiente di prova (`--host-resolver-rules` di Chromium) e zero errori in console.
- Con `HOME` puntata a una cartella isolata per le prove, Playwright non trova i browser, che stanno in `~/.cache/ms-playwright`: Playwright e Lighthouse si lanciano fuori dalla cartella isolata oppure con `PLAYWRIGHT_BROWSERS_PATH` puntato alla cartella vera.
- Un comando lungo (la verifica completa, Playwright, Lighthouse) si lancia con il tempo massimo del comando alzato ad almeno 300 secondi.

## Che cosa provare

- **Logica:** prove unitarie (Vitest, Jest, PHPUnit, Pest, pytest) delle funzioni pure: validazione, codifica, calcoli, stati. Ogni funzione di calcolo e ogni regola (validazione dei campi, finestre dei limiti di frequenza, scadenza dei token, punteggio dei segnali sospetti) ha i suoi casi con i valori attesi scritti a mano.
- **Percorsi:** prove end-to-end con Playwright sui percorsi principali (arrivo, navigazione, contatto, cambio di tema, menu, barra di contatto fissa), su telefono e computer, tema chiaro e scuro, con e senza JavaScript (`test.use({ javaScriptEnabled: false })`), con movimento ridotto (`page.emulateMedia({ reducedMotion: 'reduce', colorScheme: 'dark' })`). Anche l'arrivo da un'altra pagina e il ritorno con il tasto Indietro: la cache avanti e indietro può ripresentare la pagina con lo stato di prima (il modulo già inviato, il menu aperto).
- **Comportamenti da provare sempre:** tema salvato applicato prima della prima resa e scadenza della scelta; tema che segue il sistema quando cambia; menu da tastiera (Invio apre, focus dentro, Maiusc+Tab gira, Esc chiude e riporta il focus); domande con `details` apribili da tastiera; corpo esatto della richiesta del modulo (campi ripuliti, consensi, campo trappola vuoto, chiave di idempotenza); tooltip mai al tocco; movimento ridotto senza animazioni; ogni effetto previsto dalla scheda visiva (scene ferme, strati, schede che si impilano, luce) parte, arriva alla fine e lascia tutto il contenuto leggibile, e senza supporto o senza JavaScript la pagina si vede finita.
- **Console e CSP:** le prove end-to-end ascoltano gli eventi `console` (livello errore) e `pageerror` e falliscono se ne trovano, nei due temi e negli stati principali: zero errori, nessuna violazione della CSP, nessuna risorsa mancante. `errors-in-console` è anche un audit di Best practice.
- **Link:** nessun link, ancora o risorsa rotta, compresi gli URL dentro JSON-LD, `robots.txt`, `sitemap.xml`, `llms.txt` e `security.txt`.
- **Modulo sul server:** ogni caso di [moduli-ed-email.md](moduli-ed-email.md), sezione "Prove", con l'esito atteso scritto prima; richieste parallele per i doppi invii.
- **Contratto fra endpoint e pagina:** la forma della risposta JSON (codice d'esito, campi non validi, identificatore di correlazione) è dichiarata in un punto solo, e una prova la confronta con la risposta reale del server di prova.
- **Matrice degli indirizzi:** per ogni percorso servito (la pagina, le pagine di servizio, le risorse, `robots.txt` e `sitemap.xml`, l'endpoint del modulo, le varianti da reindirizzare con un solo salto, un indirizzo inesistente anche annidato (`/a/b/c` e `/a/b/c/`), un errore 500 dell'endpoint, i file che non devono uscire come `.env`, `.git`, sorgenti, dipendenze, cartelle delle prove) si scrivono metodo ed esito atteso (200, 303, 403, 404, 405, 413, 415, 422, 429), con una prova automatica contro un server con Apache e l'`.htaccess` della consegna: stato, destinazione, un solo salto. Un indirizzo nuovo entra nella matrice, con la sua prova, prima di essere servito; ogni eccezione alle regole del server ha la sua ragione scritta accanto, nella fonte unica da cui si generano.
- La prova degli indirizzi decodifica il corpo delle risposte, così scopre una doppia compressione. Per le richieste `HEAD` con curl si usa `-I`, non `-X HEAD`, che aspetta un corpo che non arriva.
- **Proprietà invisibili:** una proprietà di sicurezza o di privacy che, se tolta, non darebbe nessun errore visibile ha un controllo automatico esplicito: CSP senza `unsafe-inline`, errori del server non mostrati, `X-Powered-By` assente, percorsi protetti a 403, campo trappola fuori dall'albero di accessibilità, nessun cookie e nessuna richiesta verso terzi.
- **Build e CSP:** se il build scrive la CSP con gli hash, una prova confronta gli hash della CSP con quelli degli script e degli stili in linea della pagina servita. Il build si prova su un sito finto minimo in una cartella temporanea (uscita 0, file attesi, nessun segnaposto rimasto, hash uguali) e su ogni forma d'ingresso prevista: una pagina senza script in linea, nomi di file con lettere accentate, due sorgenti che produrrebbero lo stesso file, che devono fermare il build.
- **Contenuti:**
  - nessun segnaposto `[DA COMPLETARE` nel risultato di pubblicazione, e build di pubblicazione bloccato se ne resta uno;
  - ogni testo pubblicato (pagina, attributi, meta, JSON-LD, `llms.txt`, messaggi del modulo) sta nel documento dei testi con la sua fonte; nessuna frase leggibile resta nei modelli fuori dal catalogo dei testi; ogni numero pubblicato coincide con la sua fonte dichiarata; ogni frase dei metadati e del JSON-LD si ritrova nel testo visibile;
  - ogni query compare dove lo studio la assegna; l'indice Gulpease dei testi visibili, senza segnaposto, raggiunge la soglia;
  - nome, zone, telefono e orari identici in pagina, JSON-LD, piè di pagina e `llms.txt`;
  - struttura: un solo `h1`, titoli senza salti anche nei dialoghi, sezioni con titolo collegato, landmark, `lang`, ogni `button` con `type`, immagini con `alt` e dimensioni, ancore valide;
  - modulo: etichette visibili, `autocomplete`, limiti uguali al server, `fieldset` e `legend`, consensi, campo trappola invisibile e fuori dall'albero, regione live;
  - senza JavaScript: stessi testi visibili, informative ed esiti raggiungibili dalle ancore, menu apribile;
  - `head`: ordine, canonical, robots, Open Graph, colori della barra, icone raster e SVG, un solo grafo JSON-LD con `@id` collegati e logo raster quadrato;
  - file di protocollo: `robots.txt`, `sitemap.xml` con `lastmod` dal commit, `llms.txt` con link Markdown, `security.txt`, `favicon.ico`;
  - nessun trattino lungo o medio in tutti i file scritti o modificati, esclusi i file di terzi copiati identici e verificati con le impronte.
- Il controllo dei trattini cerca le sequenze di byte UTF-8 (`E2 80 94` e `E2 80 93`), così l'esito è lo stesso in ogni locale e in ogni shell; in locale `C` una ricerca per carattere può fallire in silenzio e sembrare passata:

  ```
  LONG=$'\xe2\x80\x94'; MEDIUM=$'\xe2\x80\x93'; LC_ALL=C grep -rnIF --exclude-dir=node_modules --exclude-dir=vendor --exclude-dir=dist --exclude-dir=.git -e "$LONG" -e "$MEDIUM" CARTELLA
  ```

  CARTELLA è la cartella da controllare; materiali del cliente e citazioni alla lettera si escludono con altri `--exclude-dir` o `--exclude`. Output atteso: nessuna riga (uscita 1 di `grep`, che qui è il caso buono); ogni riga stampata è un file e una riga da riscrivere. Le prove di un controllo come questo lo lanciano in `C` e in `C.UTF-8` e confrontano l'output.
- **Terze parti:** nessuna richiesta verso altri domini, nessun cookie (salvo quello tecnico ammesso) e nessun dato salvato nel browser prima di una scelta del visitatore: Playwright registra richieste, cookie e storage della pagina e la prova fallisce se ne trova.
- **Trabocchi:** da 320 a 2560 px (18 larghezze), in 5 stati (pagina, menu aperto, informativa aperta, modulo con errori, modulo inviato), in Chromium, Firefox e WebKit, con i segnaposto e con i valori di lunghezza realistica: nessun elemento con testo diretto più largo della sua scatola (`scrollWidth > clientWidth + 1`), nessun elemento fuori dalla finestra, nessuno scorrimento orizzontale della pagina; esclusi gli elementi nascosti alla vista, il campo trappola e il link "Salta al contenuto". In più l'`h1` per intero nel primo schermo a 360×640 e a 1366×768. Sulle pagine d'errore servite a indirizzi annidati Playwright controlla che foglio di stile e caratteri si carichino e che la console non abbia errori. A bassa altezza, a 640×360 e a 320×256: nessun contenuto coperto da più di una barra fissa, nessun elemento con il focus coperto, azione principale raggiungibile.
- **Pagina aperta con doppio clic:** `python3 SKILL_DIR/script/schermate.py --primo-schermo dist/index.html` la apre da `file://` e segnala immagini, fogli e script che non si caricano; Playwright controlla da lì menu che si apre, tema che cambia, nessuna violazione della CSP in console; gli errori CORS dei precaricamenti dei caratteri si annotano come attesi.
- **Regressioni visive:** sezione "Regressioni visive e grafica approvata".

## Casi limite

I casi limite non sono facoltativi: sono la differenza fra una cosa che funziona e una che funziona finché nessuno la usa male. Per modulo, endpoint e build si provano:
- il valore mancante (un campo assente dalla richiesta);
- il valore vuoto (messaggio accanto al campo, nessuna email);
- il valore anomalo: testo lunghissimo, caratteri non UTF-8, apostrofi e accenti, a capo nei campi di una riga, telefono con lettere;
- il doppio invio o il doppio clic (un solo messaggio);
- la collezione vuota: se la fonte di un elenco generato dal build (servizi, zone) è vuota, il build si ferma o la pagina mostra il messaggio previsto, mai una sezione bianca;
- il servizio esterno che non risponde (errore previsto entro il tempo massimo, alternativa al visitatore);
- il file di dati corrotto o nel formato sbagliato;
- la chiamata diretta all'endpoint senza passare dal modulo;
- la pagina ricaricata dopo l'invio: non rimanda il messaggio e niente si perde senza avviso.

Una riga che non si applica non sparisce: si barra, e sotto la tabella si dice perché.

## Strumenti e comandi

| Controllo | Strumento | Comando di esempio |
|---|---|---|
| Rischi nel codice | script della skill | `bash SKILL_DIR/script/cerca-rischi.sh src` |
| Prestazioni, accessibilità, SEO | Lighthouse | `npx lighthouse https://localhost:8443/ --output=json --output-path=reports/lh-1.json --chrome-flags="--headless=new"` |
| Resa visiva | script della skill | `python3 SKILL_DIR/script/schermate.py --contrasto --fotogrammi --uscita reports/schermate https://localhost:8443/` |
| Accessibilità | axe-core in Playwright | `npx playwright test tests/a11y` |
| HTML | Nu Html Checker | `java -Dnu.validator.servlet.allow-forbidden-hosts=true -jar node_modules/vnu-jar/build/dist/vnu.jar --Werror https://localhost:8443/` (pagina servita; `--Werror` fa fallire anche sugli avvisi) |
| Link | lychee o linkinator | `npx linkinator dist --recurse` |
| JSON-LD | Rich Results Test di Google, validatore di Schema.org, o prova locale | verifica sugli URL pubblici, sul codice incollato o con la prova della sezione "Dati strutturati in locale" |
| Dipendenze | npm, Composer | `npm audit --omit=dev --audit-level=high`, `composer audit` |
| Analisi statica | ESLint, tsc, Stylelint, PHPStan, Psalm, shellcheck | `npm run check`, `vendor/bin/phpstan analyse` |
| Sito pubblicato | script della skill | `bash SKILL_DIR/script/controlla-intestazioni.sh https://www.dominio.it` |

SKILL_DIR è la cartella della skill, quella di SKILL.md. Le versioni e le opzioni si leggono nella documentazione della versione installata: i comandi qui sono esempi.

- Analisi statica e prove del codice PHP:
  - PHPStan al livello massimo con le regole severe (`phpstan-strict-rules`) e quelle per PHPUnit, con `phpVersion` dalla minima alla massima supportata;
  - Psalm al livello 1 con `--taint-analysis`; i valori già validati si dichiarano ripuliti con `@psalm-taint-escape` sul punto di validazione (per esempio il valore del cookie dopo il controllo di forma);
  - `php -l` su tutti i file con la versione minima e con la massima: deve stampare `No syntax errors detected`, e qualunque altra cosa è un errore da correggere prima di consegnare;
  - PHPUnit con `failOnWarning`, `failOnNotice`, `failOnDeprecation`, `failOnRisky`, `beStrictAboutOutputDuringTests` ed `error_reporting=-1`, eseguito anche sulla versione minima senza accesso alla rete. Quando passa stampa una riga di punti e in coda `OK (N tests, M assertions)`; con `FAILURES!` sotto ci sono il nome della prova caduta e il confronto fra atteso e ottenuto;
  - stile con PHP-CS-Fixer `@PER-CS`, `declare_strict_types`, import ordinati, librerie copiate escluse;
  - un solo comando esegue tutto, scrive l'esito in un file JSON ed esce con 1 al primo controllo fallito.
- Se il browser mostra file vecchi, nell'ordine: nuovo build, ricarica forzata (`Ctrl+Shift+R`), poi nella scheda Rete si guarda se il file arriva dalla cache e con quali intestazioni di cache.

## Resoconto dei controlli

- Il comando che lancia tutti i controlli stampa sempre una riga per blocco, anche quando il problema sta in un altro blocco, con le etichette degli script ([codice-e-struttura.md](codice-e-struttura.md), sezione "Script e automazioni"): `[ok]`, `[NO]`, `[??]`, `[--]`.
- Ogni controllo ha una descrizione per il successo e una per il fallimento, e la seconda dice che cosa si è trovato al posto dell'atteso.
- Un controllo non verificabile (strumento assente, rete assente in un ambiente isolato) non è un fallimento ma non vale nemmeno come riuscito: non conta fra gli ok. Un controllo che non ha potuto fare la ricerca (per esempio `grep -P` non supportato, uscita maggiore di 1) è un fallimento con il motivo, mai un ok.
- In fondo i conteggi, "Controlli: N riusciti, A da guardare, M falliti, K non verificabili.", e una sola riga d'esito, la prima che si applica: "Almeno un controllo fallito."; "Nessun controllo fallito; A da guardare, segnati [??]."; "Tutti i controlli eseguiti sono passati; K non verificabili, segnati [--]."; "Tutti i controlli passati.". Gli script della skill usano questa forma.
- Un controllo si toglie solo insieme a ciò che controlla, e si sostituisce solo con uno più severo.
- Quando un controllo fallisce già prima del lavoro per un difetto preesistente (avvisi accettati di un analizzatore, difetti noti e documentati di axe-core o di Lighthouse), il codice d'uscita da solo non dice niente: si confrontano le righe dell'esito con quelle di prima, e una riga in più è una regressione. Anche le deprecazioni si confrontano prima e dopo, e il lavoro non ne aggiunge.
- I passi preparatori che stampano avvisi propri (il build, l'avvio del server di prova) girano prima, in un processo a parte, così l'output del giro contiene solo le prove e i giri "prima" e "dopo" restano confrontabili.

## Criteri di superamento

| Controllo | Superato quando |
|---|---|
| Resa visiva | ogni voce della griglia di [direzione-artistica.md](direzione-artistica.md) almeno 4 e media almeno 4,5, dopo almeno due giri e con il voto di un revisore indipendente; `schermate.py` senza `[NO]`, o ogni `[NO]` spiegato; schermate e rapporto salvati fra gli esiti. Senza schermate l'esito è "non verificato" e il lavoro non è finito |
| Lighthouse Prestazioni, Accessibilità, Best practice, SEO | 100 in ognuno di 5 giri con il profilo mobile e di 5 con quello desktop, ognuno in un Chrome nuovo, sul build servito con le regole del server della consegna; dove 100 non è raggiungibile, ogni punto perso spiegato con la sua causa misurata |
| Lighthouse Agentic Browsing | tutti i controlli superati, se la versione installata ha la categoria |
| Core Web Vitals reali | LCP ≤ 1,5 s, INP ≤ 100 ms, CLS ≤ 0,05 al 75° percentile (le soglie "buone" di Google sono 2,5 s, 200 ms e 0,1) |
| Conversione | primo schermo completo a 360×640 e 1366×768 px, azione principale e contatti funzionanti, prova dei cinque secondi superata |
| axe-core | zero violazioni con i tag `wcag2a`, `wcag2aa`, `wcag21a`, `wcag21aa`, `wcag22aa`, a due larghezze, in ogni tema e stato principale |
| Nu Html Checker | zero errori e zero avvisi, sulla pagina servita |
| Console del browser | zero errori in tutte le interazioni |
| JSON-LD | zero errori nel validatore di Schema.org e nel Rich Results Test, e ogni avviso per una proprietà consigliata assente motivato per scritto (fatto che manca, o che la skill non pubblica); o la prova locale, con la voce fra le verifiche non eseguite |
| `cerca-rischi.sh` | ogni riga risolta o motivata per scritto |
| Prove automatiche | tutte verdi |
| Dipendenze | nessuna vulnerabilità alta o critica senza un motivo scritto |
| Sito pubblicato | `controlla-intestazioni.sh` senza `[NO]`, o ogni `[NO]` spiegato |
| Email | arrivata nella posta in arrivo, intestazioni SPF, DKIM e DMARC con esito `pass` |
| Prova a mano | tastiera, zoom, 320 px, lettore di schermo, telefono reale: nessun blocco |

Gli esiti si registrano in un file dei criteri (per esempio `criteri.json`): data, commit verificato e, per ogni criterio, esito ("superato", "fallito", "non verificato"), file di esito che lo prova e una nota, obbligatoria se l'esito non è "superato".

## Lighthouse in modo affidabile

- Sul build di produzione servito come in linea, con le regole del server della consegna, non sul server di sviluppo.
- 5 giri per profilo, ciascuno con un nuovo avvio di Chrome (un comando per giro), in sequenza e con la macchina scarica; un solo processo di misura alla volta sulla macchina. Con lo stesso Chrome la navigazione dopo il giro precedente apre a volte con un'attività del browser di circa 150 ms senza eventi della pagina, che Lighthouse 13.5.0 conta nel TBT come "Unattributable" e che porta il punteggio mobile a 88-90 (misurato il 16/10/2026).
- Profilo mobile predefinito; `--preset=desktop` per il computer.
- Le estensioni del browser falsano le misure: si usa un profilo pulito (quello creato da Lighthouse lo è).
- Su `localhost` Lighthouse rilassa i requisiti di `redirects-http` e `is-on-https`: un 100 in Best practice misurato in locale non prova redirect e HTTPS. Si verificano a parte, su un server con certificato e le stesse regole di produzione, con `curl` su ogni variante dell'indirizzo: un solo salto 301 verso il canonico in HTTPS.
- Gli audit della versione installata si leggono anche nel codice sorgente di Lighthouse, non solo nella documentazione: che cosa misura ciascuno e come si supera.
- Pesi in Lighthouse 13.8.0 (`core/config/default-config.js`, invariati dalla 13.5.0), per capire da dove viene un punto perso (quelli di Prestazioni sono in [prestazioni.md](prestazioni.md)):
  - Best practice, totale 27: `is-on-https` 5, `deprecations` 5, `third-party-cookies` 5, `paste-preventing-inputs` 3, gli altri 1 (`redirects-http`, `geolocation-on-start`, `notification-on-start`, `image-aspect-ratio`, `image-size-responsive`, `doctype`, `charset`, `errors-in-console`, `inspector-issues`);
  - SEO: `is-crawlable` 4,04 e 1 ciascuno per `document-title`, `meta-description`, `http-status-code`, `link-text`, `crawlable-anchors`, `robots-txt`, `image-alt`, `hreflang`, `canonical`; `structured-data` ha peso 0 e si verifica a mano;
  - Accessibilità: 77 audit, 58 con peso (totale 416): 10 per i controlli ARIA strutturali, `button-name`, `image-alt`, `label`, `meta-viewport`, `input-button-name`, `meta-refresh`, `video-caption`; 7 per `color-contrast`, `target-size`, `link-name`, `list`, `listitem`, `document-title`, `html-has-lang`, `bypass` e altri; 3 per `heading-order`, `skip-link`, `landmark-one-main`, `form-field-multiple-labels`, `html-xml-lang-mismatch`; 1 per `autocomplete-valid`, `svg-img-alt`, `aria-deprecated-role`, `presentation-role-conflict`;
  - Agentic Browsing: 7 audit a peso 1 (`agent-accessibility-tree`, `webmcp-form-coverage`, `webmcp-registered-tools`, `webmcp-schema-validity`, `cumulative-layout-shift`, `llms-txt`, `ard-schema`); la categoria mostra quanti controlli sono superati, non un punteggio da 0 a 100, e gli audit non applicabili non entrano nella frazione.
- Gli audit a peso 0 non tolgono punti ma si leggono e si risolvono: `csp-xss`, `has-hsts`, `origin-isolation`, `clickjacking-mitigation`, `trusted-types-xss`, `baseline`, `js-libraries`, `valid-source-maps`; fra quelli di accessibilità, gli audit manuali `logical-tab-order`, `focus-traps`, `visual-order-follows-dom`, `offscreen-content-hidden`, `managed-focus`.
- L'audit `link-text` confronta il testo dei link con formule generiche in inglese, giapponese, spagnolo, portoghese, coreano, svedese, tedesco, tamil e persiano, senza italiano, e con `lang="it"` non confronta nessun elenco: "Scopri di più", "Clicca qui", "Leggi tutto", "Qui" passano l'audit ma restano un errore. Il controllo si fa sul build con una lista italiana, confrontando il testo di ogni `a` e `button` senza distinguere maiuscole.
- Un punteggio alto in laboratorio non garantisce i dati reali: si controllano anche CrUX o le misure raccolte con `web-vitals`.

## Accessibilità con axe-core e controlli scritti

Dentro Playwright, senza dipendere da un ChromeDriver allineato alla versione di Chrome (problema frequente di `@axe-core/cli`):

```ts
import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

for (const colorScheme of ['light', 'dark'] as const) {
  test(`home senza violazioni (${colorScheme})`, async ({ page }) => {
    await page.emulateMedia({ colorScheme });
    await page.goto('/');
    const results = await new AxeBuilder({ page })
      .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'])
      .analyze();
    expect(results.violations).toEqual([]);
  });
}
```

- Si ripete a due larghezze (per esempio 360 e 1440 px), nei due temi e negli stati: menu aperto, dialogo e informative aperti, barra di contatto, tema scelto a mano, modulo con errori, inviato, invio fallito, esiti senza JavaScript.
- axe non gira a JavaScript spento: per gli esiti senza JavaScript (componenti mostrati con `:target`) si analizza la pagina aperta sull'ancora dell'esito, dove gli stessi componenti compaiono anche con JavaScript acceso.
- Controlli WCAG 2.2 AA che axe-core e Lighthouse non coprono, o coprono in parte, ciascuno con una prova scritta:
  - ordine di lettura e del focus (1.3.2, 2.4.3), focus visibile e non coperto (2.4.7, 2.4.11): Playwright percorre la pagina con Tab e per ogni elemento controlla che lo stile di focus sia visibile, con un contorno di almeno 2 px, e che il suo rettangolo non stia sotto una barra fissa, un banner o una chat. Il giro si ferma quando il focus torna su un elemento già visto; un elemento è coperto se `elementFromPoint` al centro del suo riquadro non restituisce lui, un suo discendente o la sua etichetta;
  - dimensione dei bersagli (2.5.8 e regola della skill): uno script misura i rettangoli di tutti gli elementi interattivi; ogni comando a sé misura almeno 44×44 px CSS ([accessibilita.md](accessibilita.md), sezione "Moduli"), ogni altro bersaglio almeno 24×24 px o la spaziatura equivalente del criterio; una casella dentro la sua etichetta conta con tutta l'etichetta, i link dentro una frase sono esclusi;
  - contrasto negli stati (1.4.3, 1.4.11): si catturano passaggio del puntatore, focus, errore e disattivato in entrambi i temi e si calcola il contrasto di testo, bordi e indicatori di focus;
  - riflusso e ridimensionamento (1.4.10, 1.4.4): nessun trabocco orizzontale né testo fuori dal contenitore da 320 a 2560 px e con zoom al 200%;
  - spaziatura del testo (1.4.12): i valori del criterio si applicano con un foglio costruito (`new CSSStyleSheet()` e `adoptedStyleSheets`), perché la CSP della pagina blocca gli stili aggiunti da fuori, e si conta il testo tagliato (`scrollWidth > clientWidth` con `overflow` diverso da `visible`), non lo scorrimento;
  - contenuto al passaggio o al focus (1.4.13): si chiude con Esc, ci si può passare sopra, resta finché serve;
  - tastiera e trappole (2.1.1, 2.1.2): menu e dialoghi con la trappola voluta e l'uscita con Esc;
  - etichetta nel nome (2.5.3): il nome accessibile contiene il testo visibile;
  - errori del modulo (3.3.1, 3.3.2, 3.3.3) e messaggi di stato (4.1.3): errori identificati con istruzioni, esito annunciato da una regione live;
  - regolazione dei tempi (2.2.1): la scadenza del token del modulo ([moduli-ed-email.md](moduli-ed-email.md), sezione "Token e tempo minimo");
  - lampeggi e movimento (2.3.1) con `prefers-reduced-motion`;
  - albero di accessibilità di Playwright (`ariaSnapshot()`) confrontato con un elenco atteso: landmark con nome, `h1`, campi e pulsanti con nome, campo trappola assente; e, se disponibile, un lettore di schermo vero (NVDA, VoiceOver, o Orca su Linux).
- axe-core trova solo una parte dei problemi: la prova a mano di [accessibilita.md](accessibilita.md) resta obbligatoria.

## Validazione HTML

- `java -Dnu.validator.servlet.allow-forbidden-hosts=true -jar node_modules/vnu-jar/build/dist/vnu.jar --Werror INDIRIZZO`, dove INDIRIZZO è una pagina del build servita dal server delle prove. Il pacchetto `vnu-jar` contiene `vnu.jar` e, se Java manca, ne scarica un runtime locale; il comando `npx vnu` non può passare la proprietà a Java, e senza di essa il validatore rifiuta `localhost` con "Forbidden host". Mai `--errors-only`, che nasconde gli avvisi contati dal criterio di superamento; `--Werror` fa uscire con un codice diverso da zero anche per un solo avviso. Output atteso: nessuna riga e uscita 0; ogni riga stampata è un errore o un avviso con riga e colonna. In alternativa l'immagine ufficiale del validatore o il servizio web su validator.w3.org/nu per le pagine pubbliche.
- Si valida la pagina servita dal server delle prove, non il file locale: sul file i controlli della CSP su `'self'` danno avvisi falsi.
- Si validano i file del build, non i modelli.
- Il validatore (vnu 26.12.12) accetta gli pseudo-elementi `::view-transition-*` in uno `<style>` ma segnala come errore la regola `@view-transition` e la pseudo-classe `:active-view-transition-type()`, e non accetta `aria-expanded` insieme all'attributo `command`: quelle regole si applicano da un foglio costruito dal JavaScript o da un file CSS esterno, e `aria-expanded` lo imposta il JavaScript (comportamento osservato a dicembre 2026).

## Dati strutturati in locale

Prova ripetibile, utile quando i validatori online non sono usabili:
- si estrae ogni blocco JSON-LD dal build;
- ogni `@type` e ogni proprietà esistono nel vocabolario di schema.org (file `schemaorg-current-https.jsonld` pubblicato da schema.org, con la versione annotata), e i valori hanno il tipo atteso;
- ogni `@id` richiamato esiste nel grafo;
- nome, telefono, indirizzo, orari, prezzi e, se c'è `FAQPage`, le domande coincidono con il testo visibile;
- i requisiti di Google per i tipi usati sono rispettati (per esempio logo di almeno 112×112 px in un formato supportato, `WebSite` con `name` e `url`).

Lo Schema Markup Validator accetta anche il codice della pagina incollato o inviato con una richiesta automatica. La prova locale non sostituisce il Rich Results Test: si rifà sull'indirizzo pubblico dopo la pubblicazione.

## Intestazioni e Mozilla HTTP Observatory

- Obiettivo A+. Punteggio di partenza 100; si sottraggono le penalità e, solo se il risultato è almeno 90, si aggiungono i bonus (massimo 145); A+ da 100, A da 90, A- da 85.
- Modificatori principali: CSP assente o non valida -25, CSP senza `unsafe` +5; HSTS assente -20, `max-age` sotto sei mesi -10, dominio precaricato +5; redirect da HTTP mancante -20; certificato non valido -20; `X-Frame-Options` assente -20, protezione con `frame-ancestors` +5; `X-Content-Type-Options` assente o non valida -5; `Referrer-Policy` non valida -5; CORP, COEP, COOP non validi -5 ciascuno (assenti 0); cookie senza `Secure` -20, cookie anti CSRF senza `SameSite` -20, cookie di sessione senza `HttpOnly` -30; Subresource Integrity 0 se non si caricano script esterni. Bonus, solo da 90 in su: CSP senza `unsafe` e con `default-src 'none'` +10; CORP `same-origin` o `same-site` +10; COEP `require-corp` o `credentialless` +10; COOP `same-origin` +10; `X-Frame-Options` `DENY` o `SAMEORIGIN` +5; `Referrer-Policy` restrittiva +5; cookie `Secure`, `HttpOnly` e `SameSite` +5.
- L'Observatory valuta la CSP dell'intestazione HTTP insieme a quella del `<meta http-equiv>`, ma `frame-ancestors` conta solo nell'intestazione: con la sola CSP nel meta la protezione dall'incorniciamento risulta assente.
- Senza un indirizzo pubblico si leggono le intestazioni con `curl -I` sulla copia servita come in produzione e si applicano questi modificatori.

## Strumenti online e sostituti locali

Gli strumenti online vogliono un indirizzo pubblico. Prima della pubblicazione si usano i sostituti locali; ogni voce sostituita va fra le verifiche non eseguite, da rifare sull'indirizzo pubblico dopo la pubblicazione.

| Strumento | Sostituto locale |
|---|---|
| PageSpeed Insights | Lighthouse locale, 5 giri mobile e 5 desktop sulla copia servita con le regole del server |
| CrUX (sito nuovo, nessun dato di campo) | INP misurato con interazioni reali scriptate e con `web-vitals` |
| Mozilla HTTP Observatory, securityheaders.com | `curl -I` sulla copia servita e confronto con i modificatori di Observatory |
| SSL Labs | nessuno: si fa dopo la pubblicazione |
| Rich Results Test | prova locale del JSON-LD |
| Schema Markup Validator, Nu Html Checker online | accettano il codice incollato; in locale `vnu` |
| WAVE | axe-core più i controlli scritti per i criteri non automatici |
| Audit SEO di terzi (Ahrefs, Semrush, Screaming Frog, Seobility) | prova locale delle loro soglie |

- Molti clienti fanno girare audit SEO automatici: le loro soglie, che Google non usa, si soddisfano quando non costano nulla. Valori documentati a ottobre 2026, da ricontrollare sul manuale della versione installata:
  - Screaming Frog (soglie predefinite, che dalla 25.0 si possono cambiare per ogni scansione): `title` oltre 60 caratteri o 561 px e sotto 30 caratteri o 200 px; description oltre 155 caratteri o 985 px e sotto 70 caratteri o 400 px; `h1` mancante, multiplo o oltre 70 caratteri; meno di 200 parole; pagina senza link interni in uscita;
  - Semrush: `title` oltre 70 caratteri o di 10 o meno; `h1` uguale al `title`; rapporto testo/HTML al 10% o meno; meno di 200 parole; sitemap non indicata in `robots.txt`; `lang` mancante; pagina non compressa; HTML oltre 2 MB; dati strutturati non validi per Google; `llms.txt` assente o malformato;
  - Ahrefs: pagine orfane (senza link interni in ingresso, anche se in sitemap), pagine senza link in uscita, catene di redirect;
  - Seobility (opinione di settore): `title` circa 580 px, description circa 1.000 px e 160 caratteri, un solo `h1` di al massimo 80 caratteri.
- Prova locale di quelle soglie: larghezza del `title` misurata in Playwright con Arial 20 px e della description con Arial 14 px; lunghezze; numero e lunghezza degli `h1`; parole; rapporto testo/HTML (CSS e JavaScript in linea lo abbassano); link interni ed esterni; `lang`; compressione. La landing collega almeno l'informativa e le pagine di servizio collegano la home, così nessuna pagina risulta orfana o senza link.

## Prestazioni prima e dopo

- Prima di ogni modifica si salvano in un file le misure di partenza: Lighthouse in 5 giri mobile e 5 desktop (punteggi per categoria, LCP, FCP, CLS, TBT, Speed Index), INP con interazioni reali, byte trasferiti per tipo e in totale al caricamento e dopo lo scorrimento completo, richieste, dimensione Brotli dell'HTML. Metodo in [prestazioni.md](prestazioni.md), sezione "Come si misura".
- A fine lavoro la stessa misura nelle stesse condizioni: LCP, CLS, TBT, INP e byte uguali o migliori, oppure il peggioramento motivato con il guadagno che lo giustifica.
- Il confronto fra due versioni è equo solo se entrambe sono servite allo stesso modo (compressione, cache): una versione servita senza compressione si misura dietro un proxy che comprime.

## Regressioni visive e grafica approvata

- Schermate di riferimento alle larghezze 360×800, 390×844, 768×1024, 1024×768, 1280×800, 1440×900, 1920×1080, 2560×1300, nei due temi, confrontate a ogni modifica, in Chromium, Firefox e WebKit: pagina intera e ogni sezione in cima, barra prima e dopo lo scorrimento, barra di contatto, menu aperto, una domanda aperta, modulo con errori e inviato, stati al passaggio del puntatore.
- Fotogrammi delle animazioni a 0, 100, 200, 400, 800 e 1600 ms da ogni avvio, con il tempo controllato da un orologio finto (`page.clock`).
- Confronto con pixelmatch con soglia 0,1 per pixel e al massimo lo 0,1% di pixel diversi per schermata; i controlli sezione per sezione usano ritagli con fattore di scala 2.
- Schermate stabili: Chromium avviato con `--disable-threaded-animation` (altrimenti il compositore fotografa a volte uno stato vecchio di un'animazione in pausa); le schermate a pagina intera allungano la finestra all'altezza del documento invece di usare `fullPage` di Playwright, che fa ripartire le animazioni CSS.
- Un elemento che compare dopo un ritardo (un tooltip a 300 ms) si esclude dagli stati in cui la cattura lo prende o no a seconda dei tempi e si confronta in uno stato dedicato.
- Quando la grafica è approvata e non deve cambiare: prima di toccare qualcosa si cattura dalla versione di partenza l'impronta degli stili calcolati di ogni elemento per ogni larghezza, tema e stato (focus, puntatore, menu, dialoghi, modulo con errori e inviato, tema scelto a mano, senza JavaScript, preferenze), con chiavi basate su classi e ordine e non sui testi, più le animazioni (durate, ritardi, curve, fotogrammi chiave). Una prova confronta la pagina nuova con quell'impronta; le uniche differenze ammesse sono la dimensione che dipende dalla lunghezza dei testi e quelle elencate per scritto.

## Collaudo

- Prima del collaudo si controlla che il codice provato sia quello che si consegnerà: build rigenerato dalle sorgenti attuali e, se c'è una storia delle versioni, solo i file del lavoro fra le modifiche; se compaiono altri file si sta provando qualcosa di diverso e il collaudo non vale.
- Si consegna solo se l'ultimo esito delle prove esiste, non è vuoto ed è più recente di ogni file modificato: un file più recente vuol dire che il codice è cambiato dopo, e il collaudo si rifà. Dopo una correzione si rifà il collaudo. Niente si pubblica se non è stato visto funzionare in locale.
- Il collaudo ha tre parti obbligatorie:
  1. prove automatiche, con il comando esatto e che cosa stampano quando passano;
  2. le letture fatte prima rilanciate dopo, in una tabella "prima | dopo | atteso" (per esempio `curl -i` sul server di prova), con il valore "prima" preso dal documento delle letture e non dalla memoria;
  3. non regressione su ogni voce dell'elenco di chi usa il pezzo cambiato.
- Una risposta che non deve cambiare (la risposta dell'endpoint, le pagine generate dal build) si confronta prima e dopo con lo stato, il numero di righe, la forma delle chiavi e l'impronta del corpo; negli esiti entrano questi valori, mai i dati.
- La tabella dell'esito ha una riga per passo e le colonne Passo | Atteso | Cosa è successo | Esito | Note, una tabella per ambiente; si compila mentre si prova, dagli output salvati e non a memoria. Nessuna riga resta vuota, perché una riga vuota è un dubbio: una prova saltata si scrive "saltata, perché"; una non fatta "non provato"; una fallita dice che cosa è fallito e con quale output.
- Un giro rifatto non sovrascrive l'esito di quello prima: il file di un giro fallito si conserva con l'ora nel nome.
- Ciò che non è stato provato è la sezione più importante del collaudo: ogni riga dice che cosa, perché e che cosa servirebbe per provarlo. Se è vuota si scrive "niente: tutto quello che era in perimetro è stato provato", ed è una dichiarazione che si può contestare. Dove la prova automatica non è possibile si scrive perché non è tecnicamente possibile.
- Il verdetto è uno di tre, uno per ambiente (server di prova e, dopo la pubblicazione, sito in linea): "provato" (tutte le righe compilate e passate, niente di non provato), "provato in parte" (con che cosa manca), "non provato" (con il motivo).

## Sito pubblicato

- L'hosting non è il server di prova: configurazione del server e del runtime, invio della posta, percorsi e permessi sono suoi. Come funziona l'invio della posta sull'hosting si accerta prima della prima prova del modulo in linea.
- Prima di ogni altra verifica si accerta che l'hosting serva davvero i file nuovi: si cerca con `curl` sul sito pubblico l'identificativo della build o una stringa appena aggiunta; dal browser si ricarica senza cache (`Ctrl+Shift+R`) prima di concludere. Se non c'è, la pubblicazione non è arrivata o una cache serve i file vecchi, e le prove si rimandano. Lo stesso controllo si fa nell'ambiente di prova dopo ogni build.
- La verifica negativa è quella che si salta sempre. Prima di pubblicare si scrivono la risposta attesa in caso di successo e quella in caso di fallimento (versione nuova servita, intestazione CSP nuova, email di prova arrivata) e ciò che non deve succedere, ciascuno con il comando che lo dimostra (nessuna configurazione privata sovrascritta, nessuna richiesta verso domini terzi, nessuna email doppia): gli effetti collaterali si escludono, non si sperano.
- Controlli dopo una pubblicazione, in quest'ordine, con il browser per ultimo:
  1. identificativo della build in ogni pagina caricata;
  2. indirizzi e intestazioni sul server vero con `bash SKILL_DIR/script/controlla-intestazioni.sh` sull'indirizzo canonico (un solo salto di reindirizzamento, 404 e 403 dove previsti, CSP, cache);
  3. configurazione privata non sovrascritta (dimensione e data uguali a prima, senza aprirla);
  4. strumenti esterni sull'URL pubblico: PageSpeed Insights, Mozilla HTTP Observatory, SSL Labs, Rich Results Test, Search Console (controllo URL);
  5. invio reale del modulo, con e senza JavaScript;
  6. conteggio dei contatti che sale di quanto atteso dopo un clic su telefono, uno su WhatsApp e un invio;
  7. il percorso toccato, dal browser, con il copione della prova a mano ripercorso sul sito vero e la console senza errori.
- Le prove principali e il copione della prova a mano si rifanno sul sito in linea, con indirizzi e valori ricontrollati uno per uno, e le misure si riprendono lì: i numeri presi in un ambiente non valgono per l'altro. La prova prova il percorso toccato (l'invio del modulo, la sezione appena aggiunta), non solo la pagina principale, che funziona anche quando la pubblicazione è andata male.
- Se una prova fallisce si torna alla versione precedente invece di correggere in linea.
- Il certificato si controlla anche nella scadenza: scaduto è un guasto, sotto i 15 giorni un avviso.

  ```
  timeout 8 openssl s_client -servername HOST -connect HOST:443 < /dev/null | openssl x509 -noout -enddate
  ```

  HOST è il nome del sito (per esempio `www.dominio.it`). Output atteso: una riga `notAfter=` con la data di scadenza.
- `curl` restituisce il codice HTTP 000 sia quando nessuno risponde sia quando rifiuta il certificato (uscite 35, 51, 58, 60, 77, 83, 90, 91): nel secondo caso il server è vivo e il problema è il certificato, e la verifica distingue i due casi dall'uscita di `curl`.
- Prova del modulo: la prova è il messaggio arrivato nella casella, con il registro del servizio d'invio, non la risposta della pagina. I dati di prova (nome e telefono inventati) si preparano prima; l'indirizzo email vero usato per la prova non si salva nei file. Dopo l'invio si verifica che i registri non contengano dati personali.
- Gli invii e i clic di prova entrano nei conteggi dei contatti: si fanno solo quelli previsti e se ne annotano data, ora e numero, così il cliente li toglie dalla lettura.

## Email

- Un invio reale per ciascun percorso (con e senza JavaScript) verso una casella di prova su un fornitore diffuso (Gmail, Outlook).
- Si leggono le intestazioni del messaggio arrivato: `spf=pass`, `dkim=pass`, `dmarc=pass`, mittente e `Reply-To` corretti.
- Si controlla anche, contro i requisiti di Gmail per tutti i mittenti dal 1° febbraio 2024: dominio del `From:` allineato a SPF o DKIM, server d'invio con DNS diretto e inverso validi, connessione in TLS; e che il record SPF non superi 10 richieste DNS ([moduli-ed-email.md](moduli-ed-email.md), sezione "Dominio e recapito").
- Un servizio come mail-tester dà un punteggio della consegnabilità.

## Guasti sul sito pubblicato

- È un guasto quando il sito pubblicato non risponde o il modulo non recapita le richieste; un difetto trovato mentre il sito funziona non lo è. Si sospende il lavoro in corso, scrivendo dove era arrivato, e si procede nell'ordine: diagnosi, ipotesi, azioni, solo dopo averle scritte. Si annota l'ora e si scrive ogni cosa lanciata, nell'ordine, mentre la si lancia.
- Durante la diagnosi non si lancia niente che modifichi lo stato. Sull'hosting ogni azione che scrive la lancia o la approva il cliente, anche quando la causa sembra ovvia, e i divieti restano divieti anche in emergenza.
- La diagnosi parte da tre domande che escludono metà dei casi: la connessione di chi prova è attiva? È davvero giù o è il nome del dominio (`dig +short` sul dominio, sulla variante con `www` e sui record della posta)? È giù per tutti o per uno (cache del browser, rete di chi segnala)? Un certificato che non copre un nome dà un errore nel browser e sembra un guasto. Poi si leggono i registri: errori PHP del pannello, registro del modulo. Se il sintomo è "l'email non arriva", prima si guardano la configurazione dell'invio in quell'ambiente e la cartella dello spam.
- Lettura dei codici HTTP: 200, 301, 302, 401, 403 e 404 vogliono dire servizio vivo; 000 senza errore di certificato vuol dire nome risolto e nessuno che risponde; 502, 503 e 504 vogliono dire che qualcosa davanti all'applicazione risponde e l'applicazione no; gli altri 5xx vogliono dire applicazione che risponde ma va in errore (si guardano i suoi registri). Un 503 sull'endpoint del modulo può essere la sua manutenzione.
- Non si riavvia né si ripubblica "per vedere se si sistema": un riavvio o una nuova pubblicazione possono applicare cambiamenti pendenti, trasformare un guasto in due e cancellare le tracce. Se il guasto è cominciato con l'ultima pubblicazione, si torna alla versione precedente; se viene da hosting, certificato, dominio o servizio d'invio, si apre una richiesta al supporto del fornitore con i dati della diagnosi. Registri e file dei conteggi non si svuotano prima di averli letti e salvati.
- Un'ipotesi si dichiara come ipotesi, con il comando che la conferma o la smentisce.
- Un guasto si chiude con la causa dichiarata e la prova che la sostiene, l'elenco ordinato di tutto ciò che è stato lanciato, i controlli di pubblicazione rifatti sulla parte guasta e la trappola scritta (sintomo, causa, rimedio) nel documento consegnato al cliente se riguarda l'ambiente. Se la causa non è stata trovata, lo si scrive con ciò che è stato escluso.

## Se uno strumento manca

- Non si inventa l'esito: nel rapporto si scrive "non eseguito", perché (strumento assente, rete, permessi) e il comando esatto per eseguirlo.
- Uno strumento facoltativo che manca, o la rete assente in un ambiente isolato, rende il controllo "non verificabile", non un guasto: si conta a parte dai falliti, e la riga dice che cosa manca e, se serve, il pacchetto da installare. Un controllo basato su un'euristica lo dichiara nell'intestazione e nell'output.
- Prima di installare qualcosa si controlla se c'è già (`command -v`, `npx --no-install`) e si preferisce un'installazione locale al progetto.
