# Moduli ed email

Per moduli di contatto, preventivo, prenotazione e ogni punto del sito che invia email. Obiettivo: comodo per chi scrive, a prova di attacco per chi lo prende di mira, nessuna richiesta persa o duplicata. Le regole generali su ingressi, codifica e segreti sono in [sicurezza.md](sicurezza.md); errori, tempi massimi e file di stato in [robustezza-e-registri.md](robustezza-e-registri.md).

## Indice
- Principi
- Documento del modulo
- Il modulo nella pagina
- Stati, esiti e messaggi
- Messaggi d'errore dei campi
- Perimetro nel server
- Percorsi e ordine dei controlli
- Origine e Fetch Metadata
- Token e tempo minimo
- Struttura del corpo e campi
- Antispam invisibile
- Limiti di frequenza
- Invii doppi e nuovi tentativi
- Esiti e risposte
- Conteggio dei contatti
- Scelta del servizio di invio
- Invio: libreria, API e mail()
- Dominio e recapito
- L'email a chi riceve le richieste
- Se l'invio fallisce
- Chiavi, configurazione e registri
- Prove

## Principi

- Perdere un cliente vero costa più che leggere uno spam: un controllo certo (campo trappola compilato, token falso, origine sbagliata) respinge; un segnale solo sospetto marca il messaggio come "da verificare" e lo recapita.
- Uno strato che peggiora l'usabilità per le persone vere più di quanto protegga si sostituisce con un'alternativa che protegge allo stesso modo senza farsi vedere, e lo si scrive.
- Al bot preso dal campo trappola si risponde come a un invio riuscito: stessi codice, corpo, intestazioni, lunghezza e tempo, così non impara a distinguerli. Una prova lo misura.
- Il modulo funziona anche senza JavaScript. L'unico dato trovato è vecchio (GOV.UK, 21/10/2013: l'1,1% delle visite non riceveva i miglioramenti JavaScript, lo 0,2% aveva JavaScript disattivato o non supportato): basta a giustificare il percorso, non a dimensionarlo.
- Gli strati che richiedono JavaScript (token, tempo minimo, prova di lavoro) non bloccano l'invio senza JavaScript: lì valgono limiti più stretti e il messaggio arriva marcato.
- Ogni strato controlla ciò che riceve anche se lo strato prima l'ha già controllato: JavaScript della pagina, codice del modulo e conteggio dei contatti non si fidano l'uno dell'altro.
- Le soglie antispam (tempi, limiti, punteggio, difficoltà della prova di lavoro) sono scelte iniziali, da rivedere sui registri dei primi mesi.

## Documento del modulo

Si scrive prima delle prove e resta nel progetto:
- la risposta per ogni combinazione di metodo e scopo (richiesta del token, invio con JavaScript, invio senza JavaScript);
- per ogni strato di difesa la fonte, il percorso a cui si applica (con JavaScript, senza, entrambi) e la prova che lo verifica;
- quali strati proteggono il percorso senza JavaScript e quale compromesso resta;
- la tabella dei casi d'attacco, con l'esito atteso e il numero di email atteso;
- la tabella che collega ogni requisito pertinente di OWASP ASVS ([sicurezza.md](sicurezza.md), sezione "Riferimenti: OWASP ASVS e Top 10") allo strato che lo soddisfa e alla prova che lo verifica.

## Il modulo nella pagina

- `<form method="post" action="...">` con `label` visibile per ogni campo, `autocomplete` corretto, `inputmode` ed `enterkeyhint` dove servono, `required`, `maxlength` uguali ai limiti del server.
- I limiti dei campi stanno in un punto solo (per esempio un file di dati che il build porta nella pagina e il server legge), da cui derivano i `maxlength`, il testo del limite accanto al campo e i controlli del server: due copie scritte a mano divergono.
- Solo i campi necessari; il facoltativo si scrive nell'etichetta ("(facoltativo)"), non si segnala l'obbligatorio con il solo asterisco.
- Ogni campo apre la tastiera giusta e mostra il tasto d'invio adatto:
  - telefono: `type="tel"` con `autocomplete="tel"`; mai `type="number"`, che toglie lo zero iniziale dei numeri fissi e cambia il valore con la rotella del mouse;
  - email: `type="email"`, `inputmode="email"`, `autocomplete="email"`, `spellcheck="false"`, `maxlength="254"`; in un modulo per imprese l'etichetta "Email di lavoro";
  - nome `autocomplete="name"`, comune `autocomplete="address-level2"`, CAP `autocomplete="postal-code"`;
  - `enterkeyhint="next"` sui campi intermedi, `enterkeyhint="send"` sull'ultimo;
  - una data (per esempio la disponibilità per un appuntamento) con il selettore nativo `input type="date"`, senza librerie: il browser la mostra nel formato della lingua.
- Testo dei campi di almeno 16 px, così il telefono non ingrandisce la pagina quando si entra nel campo.
- Hanno un `name` solo i campi che il server legge: il pulsante d'invio non ha `name` (arriverebbe come campo in più e la richiesta si respingerebbe); le caselle hanno `value="1"`; il campo trappola è sempre presente. Il `form` non ha `rel="noreferrer"` ([intestazioni-e-csp.md](intestazioni-e-csp.md), `Referrer-Policy`).
- Caselle di consenso separate e mai già spuntate; link all'informativa privacy vicino al pulsante.
- Con JavaScript il modulo prende `noValidate` e mostra i propri messaggi; senza JavaScript restano attivi `required`, `minlength`, `maxlength` e `type`, che fermano la maggior parte degli errori prima dell'invio. Browser e server usano gli stessi codici d'errore per campo, quindi gli stessi messaggi.
- Nel browser le lunghezze si contano in caratteri Unicode (`[...text].length`), come `mb_strlen` sul server, non in unità UTF-16 (`text.length`): un'emoji vale uno, non due.
- Nessun pulsante che svuota il modulo (`type="reset"`) né altra azione distruttiva.
- I valori restano dopo un errore e anche dopo un invio riuscito: chi si accorge di un recapito sbagliato rimanda la richiesta corretta senza riscrivere tutto, come richiesta nuova con una nuova chiave di idempotenza. La ripresa avviene nel browser: il server non tiene richieste a metà.
- Lo stato che deve sopravvivere a un ricaricamento o al tasto Indietro (una sezione raggiunta, l'esito dell'invio) sta nell'indirizzo o sul server, non solo in memoria.
- Un modulo con testo non inviato avvisa prima di essere abbandonato (`beforeunload`): il gestore si aggiunge alla prima digitazione e si toglie dopo l'invio riuscito. Sempre attivo, farebbe comparire l'avviso anche a modulo vuoto o già inviato e in alcuni browser escluderebbe la pagina dalla cache avanti e indietro.
- Nessuna bozza salvata nel browser senza una scelta del visitatore. Se il cliente chiede le bozze: salvate solo dopo una scelta esplicita, in `sessionStorage` della scheda, senza identificatori, cancellate dopo l'invio riuscito.
- Tempi massimi con `AbortController`: circa 10 secondi per la richiesta del token; per l'invio un valore oltre il caso peggiore del server (sezione "Invii doppi e nuovi tentativi"). `fetch` con `credentials: "same-origin"`.

## Stati, esiti e messaggi

- Il modulo ha cinque stati, curati quanto quello pieno: pronto, invio in corso, inviato, errore, esito ignoto. Ogni stato diverso da "inviato" propone l'azione successiva: compilare, correggere, riprovare, telefonare. Il lavoro sul modulo è finito solo con i cinque stati, il doppio invio bloccato e gli errori accanto alla loro causa.
- Ogni cambio di stato si annuncia con una regione live ([accessibilita.md](accessibilita.md), sezione "Componenti").
- I testi vengono dai testi approvati, nel registro scelto per il sito (gli esempi qui usano il tu); il dettaglio tecnico va solo nel registro. EMAIL negli esempi è l'indirizzo dell'impresa.
- **Invio in corso:** un solo invio alla volta: il codice ignora Invio e nuovi clic finché non arriva l'esito. Il pulsante resta focalizzabile, con `aria-disabled="true"` e lo stile dello stato in corso, mai con l'attributo `disabled`, che toglierebbe il focus a chi ha appena premuto Invio e lo riporterebbe all'inizio della pagina; il suo testo diventa "Invio in corso" e lo stesso stato si annuncia dalla regione live; accanto al pulsante un indicatore con un testo che nomina l'operazione e dice che cosa fare ("Invio della richiesta in corso. Non chiudere la pagina finché non compare l'esito."). Nessuna attesa muta né senza fine.
- **Inviato:** "Richiesta inviata." più che cosa succede dopo e in quanto tempo, solo con impegni veri.
- **Errore da correggere:** quale campo e come (sezione "Messaggi d'errore dei campi").
- **Esito ignoto** (rete caduta, tempo scaduto): si dice che non si sa se la richiesta è arrivata, si offre il nuovo tentativo sicuro e un contatto alternativo ("Non sappiamo se la richiesta è arrivata: la connessione non risponde. Riprova, non arriverà due volte, oppure scrivici a EMAIL.").
- **Senza rete:** il modulo lo dice e invita a riprovare quando la connessione torna o a telefonare; il ritorno della connessione si segnala. `navigator.onLine` e gli eventi `online` e `offline` sono solo un indizio: lo stato vero lo dà l'esito della richiesta.
- **Troppi invii** (429 con `Retry-After`): il messaggio dice fra quanto si può riprovare, aggiorna il tempo che resta e lascia l'alternativa ("Troppi invii in poco tempo. Puoi riprovare fra 5 minuti, oppure scriverci a EMAIL.").
- **Richiesta salvata ma non recapitata** (`saved`): "Richiesta salvata, ma il recapito è in ritardo. Per sicurezza scrivici anche a EMAIL."; nessun nuovo tentativo.
- **Ogni altro rifiuto:** un messaggio uniforme che non dice quale controllo è fallito.
- L'esito resta visibile finché il visitatore non agisce: non blocca la pagina e non sparisce da solo. Un errore di un campo sta accanto al campo; un errore che non riguarda un campo (rete, server, limite) sta accanto al pulsante d'invio.
- Senza JavaScript: Post/Redirect/Get, cioè 303 senza parametri verso due ancore della pagina mostrate con `:target`, una di conferma (solo per `sent`) e una d'errore (tutto il resto), con gli stessi componenti dell'invio con JavaScript. Ricaricare o tornare indietro non rispedisce l'email: senza JavaScript lo garantisce il Post/Redirect/Get, con JavaScript la chiave di idempotenza.
- Dopo il redirect una pagina statica non può riproporre i valori: l'ancora d'errore dice quali regole devono rispettare i campi e invita a tornare indietro ("Invio non riuscito. Torna indietro con il browser: di solito i campi restano compilati. Poi riprova, oppure scrivici a EMAIL.").
- Senza JavaScript una richiesta salvata e non ancora recuperata porta all'ancora d'errore, non a quella di conferma: la conferma promette un tempo di risposta che una richiesta in attesa di recupero non garantisce.

## Messaggi d'errore dei campi

Secondo le regole del design system di GOV.UK (pagine "Error message", con l'ultima modifica di gennaio 2024, ed "Error summary"), in italiano:
- accanto al campo (`aria-describedby`, `aria-invalid`) e, all'invio, in un riepilogo in cima al modulo con lo stesso testo, presente anche con un solo errore, che riceve il focus e ha un link a ogni campo sbagliato;
- tutti gli errori insieme: la validazione prova tutti i campi, così la persona corregge tutto in un passaggio;
- che cosa è successo e come rimediare, in linguaggio semplice e positivo; mai la colpa di chi scrive ("hai dimenticato"): chi sbaglia attribuisce a sé anche l'errore del sistema, si vergogna e abbandona senza dirlo;
- niente "per favore", "spiacenti", "ops", niente "non valido" o "errore" da soli, niente umorismo né gergo tecnico; il prefisso "Errore:" ([accessibilita.md](accessibilita.md), sezione "Moduli") precede l'istruzione;
- campo vuoto: un'istruzione ("Scrivi il tuo nome e cognome", "Scrivi il tuo indirizzo email", "Scrivi il messaggio");
- formato sbagliato: il formato con un esempio ("Scrivi l'indirizzo email nel formato nome@dominio.it");
- limite superato: il limite e l'alternativa ("Il messaggio può avere al massimo 2.000 caratteri. Per i dettagli puoi telefonare."), con il numero uguale al `maxlength` e al limite del server;
- casella obbligatoria non spuntata, se ce n'è una: che cosa fare, con la formulazione dell'informativa;
- i valori scritti si conservano sempre; stesso registro del resto della pagina.

## Perimetro nel server

- Solo HTTPS. La pagina si reindirizza da `http://` a `https://`, l'endpoint del modulo no: una richiesta in chiaro riceve 403 senza `Location`, così un client che manda dati in chiaro se ne accorge invece di essere ripreso in silenzio (ASVS 4.1.2). La pagina resta protetta da redirect e HSTS.
- Sull'endpoint solo i metodi previsti.
- Limite del corpo nel server e nel codice, con lo stesso valore. PHP analizza un corpo urlencoded in `$_POST` prima che lo script parta, e alcuni hosting non permettono `post_max_size` sotto valori alti: si impostano `LimitRequestBody` (Apache) o `client_max_body_size` (nginx) uguale al limite del codice, `enable_post_data_reading = Off` dove `.user.ini` o `php_value` lo permettono (il corpo resta intatto in `php://input`) e `post_max_size` basso (per esempio `64K`).
- Il limite si calcola dal modulo più lungo ammesso dalla pagina nel caso peggiore, senza JavaScript: ogni carattere UTF-8 di tre byte diventa nove caratteri (`%E2%80%99`), quindi circa 2.600 caratteri di `maxlength` valgono circa 22 KB; 32 KB coprono il caso con margine, 16 KB lo respingerebbero. Una prova invia proprio il modulo più lungo senza JavaScript.
- Pubblico solo il punto d'ingresso; codice, librerie, configurazione, chiavi, registri e dati stanno in una cartella privata, che il punto d'ingresso cerca in un ordine fisso:
  1. una variabile d'ambiente (impostabile con `SetEnv` o dal pannello);
  2. una cartella accanto alla radice web (caso raccomandato);
  3. una cartella dentro la radice web protetta da un suo `.htaccess` con `Require all denied` e dalla regola del server che nega quel percorso.
- La consegna prevede tutti e tre i casi, con le istruzioni per ciascuno.
- I file del codice e della configurazione contengono solo dichiarazioni o `return` di array: eseguiti da soli non stampano nulla. I file di dati non sono PHP e contengono solo impronte HMAC, codici e testo cifrato. Fa eccezione il file con le chiavi che pseudonimizzano gli IP dei registri: servito per errore permetterebbe di collegare i registri a un IP noto, quindi la protezione del perimetro resta necessaria.
- Se la cartella privata non si trova, il punto d'ingresso risponde 500 con lo stesso corpo generico e le stesse intestazioni, scritte a mano perché le classi non ci sono.
- Strati esterni, da attivare con chi gestisce il dominio: CDN o firewall applicativo, ModSecurity con OWASP Core Rule Set se l'hosting lo offre (versione e livello di paranoia si chiedono all'hosting).
- I piani gratuiti dei CDN fanno poco per un modulo: quello di Cloudflare (documentazione del 25/08/2026) offre 5 regole WAF personalizzate senza espressioni regolari e una sola regola di limitazione, con periodo di conteggio e di blocco fisso a 10 secondi. I limiti restano nell'endpoint.
- La modalità anti bot non personalizzabile di Cloudflare (Bot Fight Mode) inietta script che richiedono una CSP aperta a `/cdn-cgi/challenge-platform/` e può sfidare anche le chiamate dell'endpoint: si lascia spenta. I crawler verificati non si limitano: limitarli può danneggiare la presenza nei motori.

## Percorsi e ordine dei controlli

- Il percorso si decide prima del corpo: `GET` è la richiesta del token; `POST` con `application/json` è l'invio con JavaScript; `POST` con `application/x-www-form-urlencoded` è l'invio senza JavaScript. Ogni altro metodo riceve 405 con `Allow: GET, POST`, ogni altro tipo 415; queste risposte sono in JSON anche per un modulo HTML.
- `text/plain` e `multipart/form-data` si respingono anche se il modulo potrebbe usarli: con `application/x-www-form-urlencoded` sono i tipi "semplici" che non provocano il preflight CORS, quindi un sito terzo li può far inviare dal browser della vittima (OWASP CSRF Prevention Cheat Sheet; ASVS 3.5.2). Un POST JSON verso un'altra origine provoca il preflight e, senza intestazioni CORS, il browser non lo invia.
- Nel tipo di contenuto l'unico parametro ammesso è `charset=utf-8`, anche fra virgolette: un altro charset o un parametro estraneo rendono il tipo non ammesso.

Ordine dei controlli, dal più economico (OWASP Denial of Service Cheat Sheet). Nessun file (limiti, chiavi, registri) si legge o si scrive prima che metodo, dimensione e origine siano passati:
1. metodo e tipo di contenuto (405 o 415);
2. `Content-Length` dichiarato (413);
3. `Host` e origine con Fetch Metadata (403);
4. limite di frequenza per IP o prefisso `/64`, prima di leggere il corpo (429);
5. lettura del corpo fino al limite più un byte (413);
6. struttura esatta del JSON o del modulo (422 con l'elenco dei campi vuoto);
7. campo trappola: se è pieno, risposta di successo subito, prima del token, così il bot non impara nulla;
8. token, cookie, tempo minimo, prova di lavoro (solo con JavaScript);
9. validazione dei campi (422 con i codici);
10. esistenza del dominio dell'email, a tempo limitato ([sicurezza.md](sicurezza.md), sezione "Testo, email e telefono");
11. limiti per email e globale;
12. punteggio dei segnali deboli;
13. sezione critica sotto blocco: doppioni, invio, registrazione, salvataggio cifrato se l'invio fallisce.

- Le richieste respinte non si contano nei limiti: chi rispetta l'attesa indicata passa.
- `Content-Length`, se presente, è fatto solo di cifre (al massimo 10) e non supera il limite, altrimenti 413 prima di leggere; un valore come `-1` è un rifiuto.
- Il corpo si legge comunque al massimo per il limite più un byte, perché può arrivare senza `Content-Length` (trasferimento a pezzi): il byte in più rivela un corpo oltre il limite. Mai `file_get_contents('php://input')` senza tetto.

## Origine e Fetch Metadata

- I valori attesi di `Host` e origine stanno nella configurazione privata, così le prove usano i propri senza toccare il codice. `Host` è l'host della configurazione, ricavato dall'origine (una sola fonte, nessuna porta diversa).
- Ogni intestazione presente dice "stessa origine" e non contraddice le altre:
  - `Origin`, se c'è, è l'origine esatta (schema, host, porta): `null`, `http://` o un sottodominio sono rifiuti;
  - `Sec-Fetch-Site` solo `same-origin`: rifiutati `cross-site`, `same-site` e `none`;
  - invio con JavaScript: `Sec-Fetch-Mode` `cors` (o `same-origin` se il codice imposta quella modalità) e `Sec-Fetch-Dest` `empty`;
  - invio senza JavaScript: `Sec-Fetch-Mode` `navigate` e `Sec-Fetch-Dest` `document`; un `iframe` come destinazione è un rifiuto.
- Se mancano le `Sec-Fetch-*` vale `Origin`; se manca anche `Origin`, `Referer` deve iniziare con l'origine seguita da `/` (un confronto sul solo prefisso accetterebbe `https://dominio.it.esempio.invalid/`). Se mancano tutte e tre, l'invio si respinge con la risposta generica e un'alternativa di contatto.
- Solo la richiesta del token può ammettere intestazioni assenti (browser vecchi): il token senza il cookie della pagina non serve a nulla.
- Una libreria diffusa (Go 1.25, `CrossOriginProtection`) accetta le richieste senza `Sec-Fetch-Site` né `Origin`: per un modulo pubblico la scelta prudente resta respingerle.
- Supporto nei browser: `Sec-Fetch-Site` e `Sec-Fetch-Mode` da Chrome 76, Firefox 90, Safari 16.4; `Sec-Fetch-Dest` da Chrome 80, Firefox 90, Safari 16.4; `Sec-Fetch-User` assente in Safari, quindi non si usa come requisito; `Origin` nelle POST di Firefox solo dalla versione 70. Per OWASP le `Sec-Fetch-*` sono supportate da tutti i browser principali da marzo 2023, e il ripiego sull'origine resta obbligatorio.
- Intermediari (proxy aziendali, estensioni) possono togliere `Origin` e le `Sec-*`: è uno dei motivi del ripiego su `Referer` e della risposta con un'alternativa di contatto.
- Le risposte portano `Vary: Origin, Sec-Fetch-Site`. Un controllo nuovo sull'origine si introduce prima in sola registrazione, si leggono i rifiuti che avrebbe prodotto, poi si impone.

## Token e tempo minimo

- Forma `id.issuedAt.difficulty.signature`: id di 16 byte casuali, istante di emissione in millisecondi, difficoltà della prova di lavoro, HMAC-SHA-256 che copre i tre valori e il valore del cookie, preceduti da una stringa di contesto, così la firma non vale in un altro uso.
- La firma si calcola sempre sul server: una firma calcolata nel browser richiede la chiave nel browser, e chiunque la legge.
- Il server non conserva i token emessi: verifica la firma con un confronto a tempo costante (`hash_equals`). Li registra solo quando vengono consumati, insieme alla chiave di idempotenza: lo stesso token con la stessa chiave è un nuovo tentativo e riceve l'esito originale; lo stesso token con un'altra chiave è un replay e riceve `renew`.
- Cookie `__Host-` (`Secure`, `HttpOnly`, `SameSite=Strict`, `Path=/`, senza `Domain`) con 32 byte casuali. Se la richiesta porta già un cookie valido lo si riusa (più schede aperte); uno di forma sbagliata si sostituisce.
- Il cookie si legge dall'intestazione `Cookie` grezza e se ne controlla la forma con un'espressione regolare prima di usarlo: `$_COOKIE` di PHP altera i nomi (punti e spazi) e una versione vecchia permetteva di imitare il prefisso `__Host-`.
- Un token con l'istante nel futuro o più vecchio della durata è scaduto. Per OWASP la scadenza di un token CSRF non è una difesa: qui serve al tempo minimo e all'anti abuso. Il CAPTCHA non è una difesa CSRF.
- La scadenza è un limite di tempo per chi scrive (WCAG 2.2.1): il token dura più di 20 ore (per esempio 24), oppure la pagina lo rinnova senza far perdere nulla.
- In una pagina statica il browser chiede il token alla prima digitazione (evento `input`, anche da compilazione automatica), una volta sola: non al caricamento, così visite e bot non chiamano il server, e non al focus, così un passaggio con il tasto Tab non lo chiede. Nello stesso momento parte il calcolo della prova di lavoro.
- Tempo minimo, contato dal rilascio del token (cioè dalla prima interazione): sotto i 2 secondi rifiuto, perché nessuno compila nome, email, messaggio e consenso così in fretta; fra 2 e 5 secondi recapito marcato, perché la compilazione automatica rende veloci anche le persone vere; un token troppo vecchio si respinge.
- La pagina non invia prima del tempo minimo dalla risposta del token (per esempio 2,1 secondi se il server respinge sotto i 2) e aspetta con il pulsante in `aria-disabled="true"`.
- Soglie di riferimento, senza misure d'efficacia pubblicate: Drupal Honeypot 5 secondi, Ruby `invisible_captcha` 4 secondi, `spatie/laravel-honeypot` 1 secondo; l'ASVS (2.4.2, livello 3) chiede tempi umani realistici.
- All'esito `renew` la pagina chiede un token nuovo, rifà la prova di lavoro e riprova una sola volta con la stessa chiave di idempotenza: `renew` arriva prima di qualunque invio, quindi il nuovo tentativo non duplica nulla. Al secondo `renew` mostra l'errore generico; all'esito `rejected` nessun nuovo tentativo. Una prova fa scadere il token prima dell'invio.

## Struttura del corpo e campi

- JSON con profondità 2 per un oggetto piatto (ogni annidamento fallisce già nel decodificatore) e `JSON_THROW_ON_ERROR`; deve essere un oggetto e non un elenco, con le chiavi esattamente previste e i tipi esatti:
  - un consenso è solo il booleano `true` (`"true"` o `1` sono errori di struttura);
  - un testo è sempre stringa, anche vuota;
  - un intero non ha decimali e resta entro `Number.MAX_SAFE_INTEGER`;
  - la chiave di idempotenza è un UUID v4 minuscolo, verificato con un'espressione regolare ancorata;
  - un token ha una lunghezza massima.
- In JSON una chiave ripetuta vale l'ultima, perché `json_decode` non segnala i doppioni: è accettabile solo con un unico analizzatore lato server.
- Modulo senza JavaScript: un analizzatore proprio invece di `parse_str`, che respinge chiavi ripetute (inquinamento dei parametri, ASVS 15.3.7), chiavi con parentesi (array), chiavi con caratteri fuori da quelli dei nomi dei campi o codificate, sequenze percentuali malformate, coppie senza `=`, separatore finale, campi che appartengono solo al percorso con JavaScript. Le caselle compaiono solo se spuntate e valgono solo `1`.
- I due percorsi producono lo stesso contenuto, e una prova lo verifica.
- Ogni errore di struttura dà lo stesso esito, 422 con l'elenco dei campi vuoto, e la pagina mostra l'errore generico: campi in più o mancanti arrivano solo da fuori della pagina.
- Regole per testo, email e telefono: [sicurezza.md](sicurezza.md), sezione "Testo, email e telefono".
- Gli errori dei campi tornano come codici stabili che la pagina traduce: `empty`, `short`, `long`, `chars`, `format`, `domain`, `missing`. Né la risposta né il messaggio di un'eccezione contengono il valore ricevuto (si prova).

## Antispam invisibile

- **Campo trappola:** fuori dalla vista e fuori dall'albero di accessibilità (contenitore `inert`, oppure `aria-hidden="true"` e `tabindex="-1"` sul campo); escluso dai gestori di password con gli attributi dei produttori, `data-1p-ignore` (documentato da 1Password), `data-lpignore="true"`, `data-bwignore`, `data-form-type="other"`, `data-protonpass-ignore` (questi da fonte secondaria), più `autocomplete="off"`, che MDN descrive come un suggerimento spesso ignorato.
- Il nome del campo trappola è plausibile ma non riconosciuto dalla compilazione automatica (non `email2` o `phone`; il modulo Honeypot di Drupal usa `url`): un campo riempito da solo scarta persone vere. Il rischio documentato è il falso positivo, non il bot che passa; misure pubblicate dell'efficacia non ce ne sono.
- `inert` è supportato da Chrome 102, Firefox 112, Safari 15.5. Una prova controlla che il campo trappola non compaia nell'albero di accessibilità.
- **Prova di lavoro**, facoltativa:
  - la sfida è l'id casuale del token, quindi sale, scadenza e difficoltà sono firmati con il token: il client non può scegliersi una sfida più facile né abbassare la difficoltà (si prova con una sfida diversa risolta davvero);
  - il browser cerca il primo intero n tale che SHA-256 di `sfida:n` in UTF-8 inizi con almeno D bit a zero; il server verifica con un solo hash;
  - il calcolo gira in un Web Worker servito come file della stessa origine ([intestazioni-e-csp.md](intestazioni-e-csp.md), sezione "Trusted Types e worker"), avviato alla prima interazione; contratto in entrata `{challenge, difficulty}` con difficoltà intera da 1 a 32, in uscita `{solution}` o `{error}`; solo `crypto.subtle.digest`, niente `eval` né `importScripts`;
  - taratura con Playwright e Chromium, CPU rallentata 6 volte (`Emulation.setCPUThrottlingRate`), 40 sfide casuali per livello, lotti di 64 impronte: si sceglie la difficoltà più alta con mediana sotto 1 secondo sia nel thread principale rallentato sia nel worker a CPU normale moltiplicato per 6 (il rallentamento di Chromium colpisce il worker solo in parte); si misura su più dispositivi, non su uno solo;
  - misura di riferimento (16/10/2026, Chromium 156 in beta, portatile recente), da ripetere con la versione in uso: D=15, in media 32.768 impronte, dà mediana 126 ms e 90° percentile 452 ms nel worker, 849 ms e 2.563 ms nel thread principale rallentato; D=16 supera il secondo. La distribuzione ha una coda lunga, per questo il calcolo parte presto;
  - per un server che invia spam 32.768 impronte costano circa 30 ms di PHP: la prova rallenta gli invii in massa ma non li ferma, e non difende il server da un attacco di negazione del servizio;
  - riferimento d'algoritmo: ALTCHA (licenza MIT, v3.9.0 dell'11/12/2026) usa di norma PBKDF2/SHA-256 (costo 5.000 nell'esempio della sua libreria lato server) e offre anche Argon2id e scrypt, che legano il calcolo alla memoria e resistono meglio all'accelerazione con GPU; sfide monouso con scadenza; il suo widget non serve se il sito non usa librerie JavaScript.
- **Punteggio dei segnali deboli**, un punto ciascuno: più di 2 link; accorciatori di URL (elenco chiuso dei più usati); markup HTML, BBCode o `href=`; nessuna lettera dell'alfabeto latino (`\p{Latin}`); caratteri invisibili o bidirezionali nel messaggio; user agent assente; controllo del dominio dell'email non concluso in tempo; invio fra 2 e 5 secondi; invio senza JavaScript. Da 3 punti l'oggetto dell'email inizia con "[Da verificare]", ma l'email parte; il corpo elenca sempre i segnali trovati e la soglia.
- **CAPTCHA esterni** solo se queste difese non bastano: sono script di terze parti (informativa, CSP, valutazione del consenso), ostacolano anziani e persone con disabilità e, se usati, si verificano sul server con un'alternativa per chi non riesce. Che cosa comportano, dai documenti dei fornitori letti il 15/10/2026:
  - Turnstile raccoglie IP, impronta TLS, user agent, sitekey e origine, richiede `script-src` e `frame-src` aperti al suo dominio, esegue anche prove di lavoro e sondaggi delle API del browser, e si dichiara conforme a WCAG 2.2 AA;
  - hCaptcha (società statunitense) dichiara il cookie `hmt_id` di 30 giorni e trasferimenti verso gli USA;
  - Friendly Captcha (Germania) dichiara di non usare cookie, ma il browser trasmette dati di connessione, ambiente e interazione;
  - per reCAPTCHA un tribunale amministrativo austriaco ha ritenuto necessario il consenso (BVwG, W298 2274626-1/8E, 13/9/2024, testo su ris.bka.gv.at); dal 2/4/2026 Google tratta i dati di reCAPTCHA come responsabile per conto del sito, che ne è titolare, e il badge non rimanda più a informativa e termini di Google: informativa e consenso li cura il sito; per gli altri non sono state trovate decisioni;
  - in Lighthouse 13.8.0 la categoria Best practice pesa in tutto 27, di cui 5 per i cookie di terze parti (fino al 18,5% della categoria) e 3 per i campi che impediscono di incollare: il modulo lascia sempre incollare.
- Gli strati locali (trappola, tempo, prova di lavoro, limiti) non trasmettono nulla a terzi, non usano cookie oltre quello tecnico del modulo e non toccano Lighthouse.

## Limiti di frequenza

- Limiti anche sulla richiesta del token: per IP, per prefisso IPv6 `/64`, per indirizzo email o telefono, e un tetto globale; finestre scorrevoli; con più limiti insieme vale il più severo; oltre il limite 429 con `Retry-After`.
- Valori di partenza per un modulo con meno di una richiesta vera al giorno, da rivedere sui registri. Nessuna fonte autorevole ne dà per i moduli di contatto: l'esempio più vicino è il login nella documentazione di Cloudflare (4 richieste al minuto, 10 ogni 10 minuti, 20 all'ora per IP), e la RFC 6585 lascia al server come identificare e contare.

  | Richiesta | Limite |
  |---|---|
  | Richiesta del token | 20 all'ora per IP o `/64` |
  | Invio con JavaScript | 5 all'ora e 10 al giorno per IP o `/64` |
  | Invio senza JavaScript | 3 all'ora per IP o `/64` |
  | Per indirizzo email | 3 al giorno |
  | Tetto globale | 100 al giorno, e comunque sotto il limite giornaliero del piano del servizio di invio |

- Limiti larghi per IPv4: molti telefoni escono dallo stesso indirizzo (CGNAT degli operatori mobili).
- Il `/64` è l'aggregazione minima e non basta da solo: gli identificatori d'interfaccia IPv6 sono di 64 bit (RFC 4291) e la BCP 157 (RFC 6177) indica per i siti finali almeno un /64 e nella maggior parte dei casi molto di più, senza fissare una misura; nella pratica degli operatori si assegnano spesso /56 o /48. Chi ha un /56 dispone di 256 prefissi /64: per questo servono anche i limiti per email e globale.
- Un IPv4 mappato in IPv6 (`::ffff:a.b.c.d`) si tratta come IPv4: il suo `/64` conterrebbe tutto Internet IPv4.
- L'IP inoltrato da un proxy o da un CDN si usa solo se la connessione arriva da reti fidate scritte in configurazione (per un CDN, i suoi intervalli IP pubblicati) e se è un IP valido; altrimenti i limiti colpiscono il CDN, o chi falsifica l'intestazione li aggira (ASVS 4.1.3).
- Rifiuto progressivo: con limiti a più finestre (ora e giorno) chi insiste passa da attese di minuti ad attese di ore. `Retry-After` è il tempo in cui la richiesta più vecchia esce dalla finestra più severa, in secondi interi, minimo 1.
- Nei file dei limiti IP, email e telefono stanno solo come HMAC, mai in chiaro; le voci più vecchie della finestra massima si cancellano a ogni scrittura.
- Oltre il tetto globale il messaggio invita a telefonare; per non perdere clienti durante un attacco si può salvare la richiesta cifrata invece di inviarla.

## Invii doppi e nuovi tentativi

- Chiave di idempotenza generata dal browser a ogni compilazione del modulo (`crypto.randomUUID()`), che viaggia con la richiesta. `crypto.randomUUID()` esiste solo in contesto sicuro (HTTPS) e da Chrome 92, Firefox 95, Safari 15.4: serve un ripiego con `crypto.getRandomValues()` che imposta i bit di versione (4) e di variante.
- Una chiave per ogni richiesta distinta; la stessa nei nuovi tentativi (rete caduta, `renew`); nuova dopo `sent` o `saved`, o se la persona cambia i dati.
- Un UUID non è un segreto (ASVS 11.5.1): non si usa mai come token.
- A una chiave già vista il server risponde con l'esito originale senza inviare di nuovo. Riferimento di progetto, non una RFC: la bozza IETF "Idempotency-Key" (versione 09 del 21/11/2026, valida fino al 25/05/2027) raccomanda chiavi UUID, l'esito originale a un tentativo dopo la conclusione, 409 a un tentativo concorrente, 422 alla stessa chiave con un corpo diverso. Con il blocco esclusivo il secondo di due invii paralleli aspetta e riceve l'esito originale invece di un 409.
- Dopo un esito ignoto il browser non ripete mai da solo: il nuovo tentativo lo decide la persona, con la stessa chiave. L'idempotenza sul server conta più del pulsante disattivato, che si aggira: contro la rete instabile che fa partire due volte la stessa richiesta la prima difesa è il server che riconosce l'invio ripetuto.
- In più, la stessa richiesta non parte due volte entro una finestra di tempo. L'impronta del contenuto è un HMAC con chiave segreta (un hash semplice di testi brevi si indovinerebbe) sui campi normalizzati più la scelta del consenso, identica con e senza JavaScript, con finestra e conservazione di 30 minuti. Chiavi di idempotenza e token consumati si conservano 48 ore. Nel file stanno solo HMAC.
- Controllo dei doppioni, invio e registrazione stanno nella stessa sezione critica, sotto un blocco (`flock` sullo stesso file, o una transazione con vincolo di unicità): altrimenti due richieste identiche in parallelo passano entrambe e partono due email.
- Il blocco serializza gli invii per al massimo il tempo massimo di rete (per esempio 10 secondi), accettabile per il volume di un modulo di contatto. Ne segue il budget della pagina: risposta tipica entro circa 12 secondi (controllo del dominio 2, invio 10), fino a circa 22 se un altro invio tiene il blocco. L'`AbortController` della pagina scade dopo il caso peggiore del server, e il nuovo tentativo con la stessa chiave non duplica nulla.
- Il tempo massimo di risposta del codice è dichiarato, e le prove lo misurano contro il server di prova.
- Gli effetti esterni partono solo a stato interno confermato, in quest'ordine: validazione completa, registrazione della chiave di idempotenza, invio dell'email, conteggio dell'invio (solo dopo l'invio riuscito).
- Le voci scadute (chiavi, impronte, limiti) si puliscono; la scrittura dei file è atomica (file temporaneo e `rename`).
- Alcuni servizi di invio accettano una chiave di idempotenza propria (con una durata, per esempio 30 minuti), anche via SMTP: passare la stessa chiave del modulo è un secondo strato contro i doppi invii, dopo aver letto il nome esatto dell'intestazione nella documentazione del servizio.

## Esiti e risposte

Tabella degli esiti, uguale nel server e nella pagina; i codici sono in inglese come gli altri identificatori del codice:

| Esito | Stato HTTP | Quando | Pagina |
|---|---|---|---|
| `token` | 200 | richiesta del token riuscita | avvia la prova di lavoro |
| `sent` | 200 | email presa in carico, invio ripetuto, oppure campo trappola pieno | conferma; chiave nuova per la richiesta successiva |
| `saved` | 202 | servizio di invio non disponibile, richiesta salvata cifrata | messaggio con l'alternativa per email |
| `fields` con codici | 422 | validazione fallita | messaggi accanto ai campi, focus sul primo |
| `fields` vuoto | 422 | struttura sbagliata | errore generico |
| `renew` | 403 | token vuoto, falso, scaduto, cookie assente o diverso, token riusato | token nuovo e un solo nuovo tentativo |
| `rejected` | 403 | host, origine o Fetch Metadata, invio troppo rapido, prova di lavoro | errore generico |
| `rate_limited` | 429 con `Retry-After` | limite superato | messaggio con l'attesa |
| `method`, `type`, `too_large`, `error` | 405 con `Allow`, 415, 413, 500 | metodo, tipo o dimensione non ammessi, errore di sistema | errore generico |
| nessuno | nessuna risposta | rete assente o tempo scaduto | esito ignoto, nuovo tentativo con la stessa chiave |

- Con JavaScript la risposta è JSON con il codice d'esito, che la pagina traduce in messaggi; senza JavaScript ogni esito diventa un 303 (sezione "Stati, esiti e messaggi"). Il motivo preciso, cioè quale controllo è fallito, va solo nel registro, con un codice da un elenco chiuso.
- Campo da correggere: 422 con l'elenco dei campi non validi, senza riflettere i valori e senza righe di registro. Rifiuto di un controllo di sicurezza (403, 429): risposta generica e una riga di registro aggregata. Errore di sistema: 500 generico con l'identificatore di correlazione in forma breve, da citare al telefono, e una riga di registro completa. Un errore di validazione (4xx) non è un guasto (5xx).
- Codici secondo la RFC 9110 e la RFC 6585: 405 deve avere `Allow`; 413 dovrebbe avere `Retry-After` se la condizione è temporanea; 415 può indicare `Accept`; 429 può avere `Retry-After` e dovrebbe spiegare, e una spiegazione generica ("troppi invii, riprova fra N minuti") basta senza dire quale limite è scattato; 303 è il codice del Post/Redirect/Get. `Retry-After` in secondi interi.
- Su ogni risposta del punto d'ingresso, compresi il 303 (corpo vuoto, `text/plain; charset=utf-8`) e il 500 scritto a mano quando la configurazione manca: `Content-Type` con charset, `Cache-Control: no-store`, `X-Content-Type-Options: nosniff`, CSP `default-src 'none'; frame-ancestors 'none'`, `Referrer-Policy: same-origin`, `Cross-Origin-Resource-Policy: same-origin`, `Vary: Origin, Sec-Fetch-Site`; nessuna intestazione CORS se il modulo è sulla stessa origine.
- `X-Powered-By` si toglie nel codice con `header_remove('X-Powered-By')` all'inizio del punto d'ingresso. Una prova d'integrazione controlla le intestazioni su tutte le risposte raccolte durante le prove, distinguendo quelle date dal server web prima di PHP.
- Errori mai mostrati al visitatore.

## Conteggio dei contatti

Che cosa contare e come leggere i numeri: [conversione-e-usabilita.md](conversione-e-usabilita.md), sezione "Misurare senza cookie". Quando non c'è uno strumento di statistica senza cookie, il conteggio aggregato sul server è la misura consigliata: niente cookie, niente terze parti. Queste sono le regole del suo punto d'ingresso.

- È un secondo punto d'ingresso pubblico, con le stesse difese del modulo: solo `POST`, tipo di contenuto ammesso, corpo piccolo letto con un limite di byte, `Host` e origine con Fetch Metadata, limiti di frequenza per IP e globali. Nessun file si legge o si scrive prima che metodo, dimensione e origine siano passati.
- La pagina invia con `navigator.sendBeacon`, mai con un'immagine o un link in GET, un evento per ogni clic su telefono e WhatsApp: il tipo di evento da un elenco chiuso, la sezione da cui parte e la provenienza ricavata dal parametro UTM dei link dei canali (scheda Google, profili). I dati partono come `Blob` di tipo `application/json`: una stringa partirebbe come `text/plain`, che l'endpoint respinge. Gli eventi fuori elenco si respingono.
- L'invio del modulo lo conta il punto d'ingresso del modulo, dopo la presa in carico dell'email e una volta sola per chiave di idempotenza: un nuovo tentativo che riceve l'esito originale non conta di nuovo.
- Nessun dato personale: niente IP, identificativi o dati del dispositivo nei conteggi, niente salvato nel browser. I limiti di frequenza usano l'HMAC dell'IP come il modulo, cancellato alla scadenza della finestra.
- Si conservano solo conteggi aggregati per giorno (nel fuso dell'attività), tipo e provenienza, in un file della cartella privata scritto sotto `flock` e in modo atomico, con una dimensione massima.
- Se il conteggio non si scrive, l'invio del messaggio procede: una funzione non essenziale che cade non fa cadere il resto.
- Uno script mostra i conteggi per giorno, evento e provenienza, con le righe scartate perché non valide contate accanto al totale; una prova automatica verifica che gli eventi si registrino senza dati personali.

## Scelta del servizio di invio

- Prima si stima il volume: richieste dal modulo al mese (dai dati del cliente o dalla stima dei canali) per il numero di destinatari, perché molti servizi contano ogni destinatario come un invio. Il caso peggiore si confronta con i limiti giornalieri e mensili del piano; un solo indirizzo di gruppo invece di più persone divide il consumo. Per un'attività locale tipica il volume è di poche richieste al giorno: i piani gratuiti dei servizi transazionali bastano con margini ampi, uno da 100 email al mese no.
- Le opzioni, compresa la casella SMTP inclusa nell'hosting e il relay del fornitore di posta dell'impresa, si confrontano in una tabella: costo e limiti del piano gratuito (giornalieri, mensili, orari finché il dominio non è verificato), carta di credito richiesta, scadenza del piano, società e sede, dove stanno i dati (compresi i sub-responsabili), accordo sul trattamento (art. 28 GDPR) e base dei trasferimenti, modo di collegarsi (API HTTPS sulla 443 o SMTP sulla 465 o 587), recapito (SPF, DKIM, DMARC), configurazione necessaria, rischi (approvazione dell'account prima di inviare, chiusura per inattività, sospensione su reclamo, logo del servizio nei messaggi gratuiti).
- Si scartano: servizi con dati fuori dall'UE quando ne esiste uno equivalente nell'UE; servizi senza un accordo sul trattamento pubblicato; piani con limiti vicini al fabbisogno; piani che chiedono la carta anche a costo zero, se il cliente non vuole.
- Cambiare servizio resta una modifica di configurazione: il servizio sta dietro un'interfaccia nel codice e il suo nome in un solo punto dei dati.
- Esempio di confronto dei piani gratuiti, dalle pagine dei fornitori lette il 15/10/2026, da riverificare alla data:

  | Servizio | Piano gratuito | Carta | Dati | Accordo e trasferimenti | Note |
  |---|---|---|---|---|---|
  | Brevo | 300 email al giorno (9.000 al mese), "Free forever" | no | società a Parigi; server nell'UE (Francia e Germania) | accordo nell'Appendice 3 dei termini (versione del 1/10/2025); alcuni sub-responsabili negli USA con DPF e clausole tipo | invio solo dopo l'approvazione dell'account; chiusura possibile dopo 6 mesi senza accessi; idempotenza con UUID e durata di 30 minuti |
  | Mailjet | 200 al giorno, 6.000 al mese | no | la pagina del prodotto dice data center solo nell'UE, l'informativa dice USA o Europa secondo la scelta del cliente | accordo con clausole tipo | logo tolto solo nei piani a pagamento; sede dei dati da verificare nel contratto |
  | SMTP2GO | 1.000 al mese, 200 al giorno, 25 all'ora finché il dominio non è verificato | no | Nuova Zelanda (adeguatezza UE) | accordo non trovato | iscrizione con email aziendale e SMS |
  | Resend | 3.000 al mese, 100 al giorno | non determinato | dati dell'account, metadati e registri negli USA | DPF e clausole tipo | invio anche da una regione UE, ma dati negli USA |
  | Postmark | 100 al mese, senza eccedenze | no | Stati Uniti, nessun piano per server nell'UE | clausole tipo | limite troppo basso per molti moduli |
  | MailerSend | 500 al mese dopo approvazione | sì | non determinato | non determinato | carta richiesta anche a costo zero |
  | Relay SMTP di Google Workspace | fino a 10.000 messaggi in 24 ore per utente | compreso nell'abbonamento | Google | contratto Workspace | vedi il punto sul relay |

- Relay SMTP del fornitore di posta dell'impresa: inviare dai server che già firmano il dominio evita un nuovo responsabile del trattamento. Su un hosting condiviso però l'autenticazione del relay per indirizzo IP lascerebbe usare il relay a chiunque condivida lo stesso IP in uscita: resta solo l'autenticazione SMTP con TLS, con il mittente limitato agli indirizzi del dominio. Google Workspace dichiara di non supportare più le "less secure apps" con nome utente e password: se il relay accetti una password per app lo prova l'amministratore.
- Dopo l'iscrizione si disattivano anteprime o archivio dei contenuti delle email transazionali, se il servizio lo permette, così il testo delle richieste non resta nei registri del fornitore. Se i termini prevedono la chiusura per inattività, le istruzioni per il cliente dicono di entrare nel pannello con la cadenza richiesta (per esempio almeno ogni sei mesi): nei mesi senza richieste l'account può risultare inattivo.
- Il servizio, con la sua sede, va nell'informativa come responsabile del trattamento ([privacy-e-obblighi.md](privacy-e-obblighi.md)).
- Le credenziali SMTP sono di una casella dedicata all'invio, con il minimo dei permessi, e si cambiano a intervalli dichiarati, scritti fra le scadenze consegnate al cliente.

## Invio: libreria, API e mail()

- `mail()` di PHP non è un canale affidabile e si scarta come canale principale: consegna il messaggio al programma di `sendmail_path` e restituisce `true` solo se il messaggio è stato accettato per la consegna, che non vuol dire che arriverà (manuale PHP). Gli hosting la limitano più dell'SMTP autenticato (esempi letti: 10 email al minuto e 100 al giorno; quote orarie da 20 a 200 secondo il piano, oltre le quali i messaggi restano in coda), perché questi invii spesso saltano SPF, DKIM e DMARC; la firma DKIM dipende dall'hosting.
- Se `mail()` resta, nessun dato esterno nelle intestazioni aggiuntive né nel quinto parametro (`additional_params`, opzioni passate a sendmail come `-f`): da lì un mittente manipolato ha portato all'esecuzione di comandi (CVE-2016-10033).
- Porte in uscita: su hosting condiviso possono essere limitate a quelle standard (80 e 443, SMTP 465 e 587, DNS su TCP 53), senza possibilità di aprirne altre; un servizio che consiglia la porta 2525 lì non funziona. L'API HTTPS sulla 443 funziona ovunque e non richiede librerie (bastano `curl` e `json`); l'SMTP autenticato richiede TLS implicito sulla 465 o STARTTLS sulla 587 e una libreria. Le porte aperte si verificano sull'hosting prima di scegliere il servizio.
- Libreria SMTP mantenuta (PHPMailer, Symfony Mailer), all'ultima versione stabile, con le note di sicurezza lette. Configurazione di PHPMailer:
  - `isSMTP()`; `SMTPSecure` sempre impostato (`smtps` per la 465, `starttls` per la 587);
  - `SMTPOptions` con `verify_peer` e `verify_peer_name` veri e `allow_self_signed` falso; nelle prove si passa il certificato di prova con `cafile`, non si disattiva la verifica;
  - `Timeout` e `Timelimit` dell'istanza SMTP a 10 secondi; `CharSet` UTF-8; `isHTML(false)` e corpo in testo semplice;
  - mittente fisso con `setFrom`, indirizzo della persona solo con `addReplyTo`, nessun `Cc` o `Bcc`;
  - `XMailer = ' '` per togliere l'intestazione `X-Mailer` con nome e versione della libreria.
- PHPMailer si installa anche senza Composer copiando `src/Exception.php`, `src/PHPMailer.php` e `src/SMTP.php`, con licenza e impronte ([codice-e-struttura.md](codice-e-struttura.md), sezione "Dipendenze"). Stato al 16/12/2026: v7.5.0 del 07/12/2026, licenza LGPL-2.1-only. La v7.4.0 del 04/12/2026 è un rilascio di sicurezza con otto avvisi: a capo accettati in `Priority`, nei parametri DKIM e nel tipo MIME di `addAttachment()`, risposte iniettate prima di STARTTLS, domini IDN convertiti con il charset sbagliato e altri; la versione minima è la 7.4.0 (la v7.0.0 del 15/10/2025 rompe la compatibilità delle classi figlie), `DSNConfigurator` non riceve mai dati esterni, e quei casi entrano nelle prove anche se il modulo non usa quelle proprietà. I CVE del 2026 riguardano anche prodotti che la usano male, e sono i casi da provare: testo dell'utente senza escape in un modello HTML inviato con `msgHTML()`; messaggio d'errore della libreria, che contiene dati dell'utente, mostrato nella pagina.
- API di un servizio transazionale con cURL: solo HTTPS (`CURLOPT_PROTOCOLS => CURLPROTO_HTTPS`), nessun reindirizzamento seguito (`CURLOPT_FOLLOWLOCATION => false`), verifica del certificato e del nome (`CURLOPT_SSL_VERIFYPEER => true`, `CURLOPT_SSL_VERIFYHOST => 2`), TLS 1.2 o successivo, 5 secondi per connettersi e 10 in tutto (ASVS 12.3.1, 12.3.2, 13.1.3, 15.3.2). Il corpo porta solo mittente, destinatari, `replyTo` con il solo indirizzo, oggetto e testo.
- Il servizio ha preso in carico l'email solo con la sua risposta di accettazione (il codice SMTP, o uno stato 2xx dell'API), trattata come input non fidato. Ogni altro caso diventa un invio fallito con un codice tecnico fisso per il registro (per esempio `curl_7`, `http_401`), mai con dati di chi scrive.
- Il server ritenta la connessione al servizio solo prima che il servizio abbia accettato il messaggio: dopo l'accettazione un nuovo tentativo produrrebbe un doppione.

## Dominio e recapito

- Mittente fisso su un indirizzo del dominio del sito, allineato a SPF, DKIM e DMARC (per un servizio transazionale: DKIM sul proprio dominio). Il dominio pubblica SPF, DKIM e DMARC, all'inizio con `p=none` e i rapporti, poi `quarantine`.
- DMARC: la RFC 9989 (maggio 2026) sostituisce la RFC 7489. Il risultato è "pass" se il dominio del `From:` è allineato a SPF o a DKIM; l'allineamento "relaxed" (stesso dominio organizzativo) basta quasi sempre; chi pubblica `p=reject` non può affidarsi al solo SPF e deve firmare con un DKIM valido. La RFC rende storico `pct` (al suo posto il segnale di prova `t=y`), aggiunge i tag `np` e `psd`, trova il dominio organizzativo risalendo il DNS, e dice che i domini di posta d'uso generale "SHOULD NOT" pubblicare `p=reject`: per il dominio di un'impresa che riceve posta il traguardo resta `quarantine`.
- Gmail dal 1° febbraio 2024 chiede a tutti i mittenti SPF o DKIM, DNS diretto e inverso validi, TLS, tasso di spam sotto lo 0,3% e messaggi conformi alla RFC 5322; oltre 5.000 messaggi al giorno SPF, DKIM e DMARC con `From:` allineato.
- SPF ammette al massimo 10 termini che fanno richieste DNS (`include`, `a`, `mx`, `ptr`, `exists`, `redirect`), oltre i quali il risultato è "permerror": aggiungere il servizio di invio al record esistente va contato.
- Con un servizio transazionale si pubblicano i record che indica (codice di verifica, DKIM come TXT o CNAME, DMARC); dietro un CDN che appiattisce i CNAME, l'appiattimento si disattiva per i CNAME DKIM.
- Con il dominio si consegnano anche un record CAA (RFC 8659) per l'autorità che emette il certificato dell'hosting e DNSSEC, se il registrar lo offre.

## L'email a chi riceve le richieste

- Chi riceve le richieste le legge spesso dal telefono: l'email si capisce senza istruzioni, ed è anche lei un'interfaccia da curare.
- L'indirizzo del visitatore solo in `Reply-To`, dopo la validazione e la rimozione di ogni a capo; nessun dato del visitatore in altre intestazioni; nessuna copia a chi scrive.
- Oggetto da un modello fisso con l'host del sito, senza dati di chi scrive, con "[Da verificare] " davanti se il punteggio dei segnali deboli raggiunge la soglia.
- Corpo in testo semplice, in quest'ordine:
  1. una riga che spiega che l'indirizzo di chi scrive è in `Reply-To` e basta "Rispondi";
  2. data e ora di ricezione nel fuso dell'attività, in formato italiano (per esempio "16/12/2026 alle 9:30, ora italiana"); nei registri resta l'istante in UTC;
  3. i campi, con "non indicato" per i facoltativi vuoti: zero, vuoto e ignoto si scrivono in tre modi diversi;
  4. il messaggio, con i caratteri invisibili resi visibili ([sicurezza.md](sicurezza.md), sezione "Testo, email e telefono");
  5. i consensi, con versione e data dell'informativa;
  6. i controlli antispam: percorso con o senza JavaScript, esito del controllo del dominio, segnali trovati con la soglia;
  7. l'avviso delle richieste salvate da recuperare, solo con il loro numero.
- Il telefono come link `tel:` per richiamare. I link nell'email puntano solo al dominio del sito; l'unica eccezione è il `tel:`.
- Se c'è anche una parte HTML, ogni valore ha l'escape.
- Tutto Unicode si conserva dal modulo all'email: UTF-8 nel modulo, funzioni multibyte sul server (`mb_*` in PHP), email con `charset=UTF-8` e intestazioni con caratteri non ASCII codificate secondo la RFC 2047 (per esempio con `mb_encode_mimeheader`), così un nome come "Niccolò D'Angelo" arriva intatto.
- Un identificatore di correlazione generato per ogni richiesta sta nel registro e viaggia nell'email in un'intestazione dedicata (per esempio `X-Request-Id`) che non porta dati dell'utente: un messaggio ricevuto si ritrova nel registro.
- Nessuna email automatica all'indirizzo scritto nel modulo: chiunque lo userebbe per mandare messaggi a terzi. Se serve una conferma al visitatore, solo dopo una verifica dell'indirizzo e senza riportare il testo inviato.

## Se l'invio fallisce

- La richiesta non si perde: si salva fuori dalla radice web, cifrata con una chiave pubblica (`sodium_crypto_box_seal`), così nemmeno un server compromesso la rende leggibile.
- Ogni richiesta salvata è un file a sé, con il nome dall'istante UTC più una parte casuale, scritto con `tempnam` nella stessa cartella (permessi 0600) e poi `rename`, così appare solo completo. Contiene data, oggetto, indirizzo per la risposta e corpo, cifrati con la sola chiave pubblica.
- Qualunque errore del servizio di invio, anche un `Error` di PHP, porta al salvataggio. L'esito `saved` si registra come ogni altro: un nuovo tentativo con la stessa chiave riceve `saved` e non crea un secondo file.
- Se fallisce anche il salvataggio, per quella chiave non si registra nulla, così un nuovo tentativo può inviare, e la risposta è il 500 generico con una riga nel registro.
- A ogni invio i file più vecchi della conservazione dichiarata (per esempio 30 giorni) si cancellano.
- La persona riceve un messaggio vero con un contatto alternativo.
- Al primo invio riuscito successivo l'email avvisa che ci sono richieste da recuperare, solo con il loro numero.
- Recupero: chi gestisce scarica i file e lancia sul proprio computer lo script di recupero consegnato con la pagina. Lo script chiede la chiave privata da terminale (o la legge da una variabile d'ambiente, mai da un argomento), decifra e stampa le richieste, conta quelle non decifrate ed esce con errore se ce ne sono; poi i file si cancellano dal server.
- La chiave privata non resta mai sul server (sezione "Chiavi, configurazione e registri").

## Chiavi, configurazione e registri

- Lo script d'installazione genera una sola chiave madre di 32 byte da un generatore crittografico e una coppia di chiavi X25519 per il salvataggio cifrato. Dalla madre si ricava con HKDF una chiave per ogni scopo (token, limiti, idempotenza, impronte, registri), così una firma non vale mai in un altro contesto.
- Il file dei segreti contiene solo chiave madre, chiave pubblica e credenziali del servizio; si scrive in modo atomico, con permessi 0600 fin dalla creazione e senza file temporanei rimasti; virgolette e barre nelle password non lo rompono (in PHP si genera con `var_export`). Regole generali in [sicurezza.md](sicurezza.md), sezione "Segreti".
- La chiave privata la mostra una volta sola lo script d'installazione, con le istruzioni: conservarla in un gestore di password aziendale; mai sul server, nel repository o per email; senza di essa le richieste salvate sono perse.
- Lo script d'installazione non sostituisce chiavi esistenti senza un'opzione esplicita, e avverte di recuperare prima le richieste salvate, che con la chiave nuova non si leggerebbero più. Le credenziali le chiede a terminale o le legge da variabili d'ambiente.
- Gli script di servizio (installazione, recupero) girano solo da riga di comando: chiamati dal web rispondono 404.
- La configurazione non segreta (origine, mittente, destinatari, versione e data dell'informativa, servizio, SMTP, proxy fidati, risolutore DNS) si valida per intero a ogni richiesta. Danno l'errore 500 generico e una riga chiara nel registro: una chiave sconosciuta o mancante, un'origine che non è `https://host` senza barra finale, una data non ISO, un servizio sconosciuto, un SMTP senza cifratura (ammessi solo `smtps` e `starttls`) o una porta non intera, un valore destinato alle intestazioni dell'email con caratteri di controllo.
- All'avvio si controllano con lo stesso esito anche le estensioni PHP necessarie: `json`, `mbstring`, `intl`, `sodium`, più `curl` o `openssl` secondo il servizio.
- Registri minimi: IP sostituito da un HMAC con una chiave che ruota, motivo del rifiuto come codice, nessun contenuto dei messaggi, a capo neutralizzati, conservazione limitata e dichiarata nell'informativa ([robustezza-e-registri.md](robustezza-e-registri.md), sezione "Registri").
- `flock` e la scrittura atomica si verificano sul file system reale dell'hosting.

## Prove

- Ogni caso ha scritti prima della prova l'esito atteso e il numero esatto di email, contato nella casella di prova (per esempio Mailpit), compresi invii paralleli, nuovo tentativo con la stessa chiave e servizio irraggiungibile.
- Prove unitarie per ogni comportamento e ogni strato, compresi i casi d'attacco; analisi statica al livello massimo e analisi di taint senza problemi; `php -l` e prove unitarie sulla versione minima supportata (quella dell'hosting) e sull'ultima.
- Prove d'integrazione su un ambiente che riproduce l'hosting: stesse regole del server, HTTPS con certificato autofirmato, casella di prova; anche con file non ammessi, se il modulo accetta allegati. Ambiente e comandi in [prove-e-verifica.md](prove-e-verifica.md). Gli strumenti di sviluppo PHP restano fuori dalla consegna.
- Le prove d'attacco sono solo difensive, solo sul codice del progetto e solo in locale.
- Casi di base:
  - metodi e tipi di contenuto sbagliati, corpo enorme, origine falsa;
  - token mancante, scaduto, falsificato, riusato;
  - campo trappola compilato, invio troppo rapido, limiti superati;
  - iniezioni nelle intestazioni (`%0d%0a`, `\r\nBcc:`), caratteri Unicode ingannevoli, campi in più o mancanti;
  - invii doppi in sequenza e in parallelo (una sola email), nuovo tentativo con la stessa chiave (esito originale);
  - servizio di invio irraggiungibile: richiesta salvata, decifrata con lo script di recupero e segnalata al primo invio riuscito;
  - invii legittimi con e senza JavaScript, recapitati una volta sola con intestazioni e contenuto esatti;
  - risposta al bot preso dalla trappola uguale a quella di un invio vero in codice, corpo, intestazioni, lunghezza e tempo.
- Casi che si dimenticano:
  - origine: fetch della pagina, modo `same-origin`, modulo; `Origin` vuota, `null`, in `http`, con sottodominio; `Sec-Fetch-Site` `same-site`, `cross-site` e `none`; `Sec-Fetch-Dest: iframe`; fetch con modo `navigate`; modulo con modo `no-cors`; solo `Origin`, solo Fetch Metadata, solo il `Referer` della pagina, `Referer` di un altro sito, `Referer` che imita il prefisso; nessuna intestazione, con e senza JavaScript; token chiesto da un browser senza intestazioni;
  - corpo: `Content-Length: -1`, corpo oltre il limite senza `Content-Length`, modulo più lungo ammesso senza JavaScript, chiave ripetuta, chiave con parentesi, percentuale malformata, chiave codificata, consenso `on` invece di `1`, pulsante con `name`;
  - token: difficoltà abbassata, istante anticipato, a capo finale, firma di un'altra chiave, cookie con `\r\nSet-Cookie`, cookie che imita `__Host-` (`..Host-`, minuscole);
  - limiti: ventunesima richiesta da un altro IP dello stesso `/64`, IP mappato `::ffff:`, `Retry-After` esatto, limite per email e globale;
  - servizio: guasto con un'eccezione del servizio, con un `Error` di PHP, salvataggio impossibile;
  - registri: nessun nome, email, IP o testo del messaggio nel file dopo un invio;
  - espressioni regolari: 30.000 spazi, `a\n` ripetuto, `<a` ripetuto, ognuno valutato in meno di un secondo.
- L'endpoint si prova anche dalla riga di comando sul server di prova:

  ```
  curl -k -i -X POST -H 'Content-Type: application/json' -d '{"fullName":"Prova"}' https://localhost:PORTA/PERCORSO
  ```

  PORTA è la porta del server di prova, PERCORSO il percorso dell'endpoint; `-k` accetta il certificato autofirmato. Output atteso: una riga di stato con `403` e il corpo JSON generico, perché mancano origine e token. Anche il rifiuto è una prova.
- Che pagina ed endpoint si parlino si verifica nella scheda Rete del browser o con Playwright: stato della risposta e nessun errore di CSP in console. Come si leggono gli esiti: `200` tutto a posto; `ERR_CONNECTION_REFUSED` nessuno risponde a quell'indirizzo (server fermo, porta sbagliata); `404` indirizzo dell'endpoint sbagliato; `500` endpoint raggiungibile ma in errore, si leggono i registri del server; errore CORS, una chiamata da un'altra origine che l'endpoint non autorizza; nessuna chiamata, la funzione di rete non è partita.
- Un comando o una funzione può dichiarare "inviata" senza aver spedito niente, e leggendo il codice non si vede. La prova che un'email è partita è la lettura sulla destinazione, con l'ora: in prova il messaggio letto dall'interfaccia o dalle API della casella finta; in linea l'email arrivata nella posta in arrivo dell'impresa, non nello spam, insieme al registro del servizio di invio. Il modulo si dichiara funzionante solo allora.
