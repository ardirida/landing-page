# Robustezza e registri

## Indice
- Casi limite
- Errori
- Tempi massimi e nuovi tentativi
- Idempotenza e stati parziali
- Scritture atomiche e file di stato
- Limiti
- Degradazione ed esito ignoto
- Date, ore e numeri
- Registri

## Casi limite

- Il comportamento del codice del server in ogni caso limite si decide e si scrive prima di scriverlo: valore mancante, servizio di posta che non risponde, file di stato illeggibile o corrotto, tempo scaduto, doppio invio, campo oltre il limite, data non valida, divisione per zero, collezione vuota.
- Ogni fallimento ha il suo rimedio dichiarato; se non c'è, il fallimento è esplicito e visibile.
- Nessun errore non gestito, qualunque cosa arrivi: anche un payload ostile lanciato in volume riceve una risposta prevista.

## Errori

- Nessun fallimento silenzioso: ogni `catch` gestisce, registra o rilancia. Un errore inatteso ha un identificativo che compare nel registro e, in forma breve da citare al telefono, nel messaggio all'utente.
- Un solo gestore centrale degli errori per lato: sul server un gestore registrato per eccezioni ed errori (in PHP `set_exception_handler` e `set_error_handler`), nella pagina un solo punto che gestisce gli esiti delle richieste. Un `try/catch` locale serve solo ad aggiungere contesto e rilanciare, o a tradurre l'errore in un errore di dominio. In JavaScript niente `.catch(() => {})`.
- Gli errori sono tipi distinti per categoria, ciascuno con la sua risposta: errore dell'utente (validazione), con una risposta che dice cosa correggere; rifiuto (origine, frequenza, token), con una risposta generica; errore di sistema (configurazione, invio, file di stato), con una risposta generica e i dettagli solo nel registro.
- Il punto d'ingresso che cattura tutto registra l'errore e risponde con il messaggio previsto, mai con un 500 vuoto. Un `catch` vuoto già presente nel codice che il lavoro tocca è un difetto e si corregge nel lavoro.
- PHP 8: il gestore di ultima istanza intercetta `\Throwable`; `catch (Exception)` non prende `TypeError` ed `Error`, che PHP 8 lancia per esempio con un'operazione aritmetica su una stringa non numerica come `"NaN"`. Registra classe e messaggio, con `\r` e `\n` sostituiti da spazi, e risponde con l'errore generico.
- Nel punto d'ingresso un gestore degli errori trasforma ogni avviso di PHP in `ErrorException`; le deprecazioni restano solo nel registro, per non fermare un invio.
- Mai `@` per zittire un errore. Per le operazioni su file e rete un piccolo aiuto esegue l'operazione con un gestore temporaneo che lancia l'eccezione e lo ripristina in un `finally`.
- Una funzione che non può finire il suo lavoro solleva un'eccezione tipizzata (in PHP) o restituisce un tipo che non si può ignorare (in TypeScript un risultato discriminato, per esempio `{ ok: true; value: T } | { ok: false; error: E }`).
- `false`, `null` o 0 non segnalano un errore quando sono anche risultati validi: un conteggio che vale 0 non si confonde con una lettura fallita (file illeggibile), che è un'eccezione. Nessun valore sentinella (999, -1, una data finta come `1970-01-01`). Se un calcolo non è possibile il risultato è `null`, mai 0, e chi lo mostra spiega perché manca.
- La configurazione si valida prima di qualsiasi lavoro: il codice del modulo a ogni richiesta, il build all'avvio. Un valore mancante o sbagliato, o un'estensione richiesta assente sull'hosting (per esempio `intl`, `mbstring`, `sodium` in PHP), ferma subito con un errore chiaro e registrato, invece di partire con un valore vuoto o di saltare un controllo. Un servizio che parte senza password perché una variabile era vuota è un incidente silenzioso: meglio un errore rumoroso all'avvio.

## Tempi massimi e nuovi tentativi

- Ogni operazione di rete ha un tempo massimo di connessione e di risposta (posta, API, DNS, `fetch` nel browser con `AbortController` o `AbortSignal.timeout`).
- Valori di partenza per un modulo: connessione al servizio di invio 5 secondi, totale 10; DNS 2 secondi in tutto; SMTP con `Timeout` e limite di tempo della sessione a 10 secondi.
- Il tempo massimo del browser è più lungo del caso peggiore del server, compresa l'attesa di un blocco tenuto da un altro invio (circa 12 secondi tipici, circa 22 nel caso peggiore), così la pagina non dichiara un errore mentre il server sta ancora consegnando; il nuovo tentativo resta sicuro grazie alla chiave di idempotenza.
- Si ritenta solo un'operazione idempotente, con attesa crescente e un po' di casualità, e con un numero massimo di tentativi.
- Una scrittura non si ripete da sola: nel browser né l'invio del modulo né l'evento di conversione si ritentano automaticamente dopo un esito ignoto, il nuovo tentativo lo decide la persona. L'unica eccezione è il rinnovo del token, che il server chiede prima di qualunque invio ([moduli-ed-email.md](moduli-ed-email.md), sezione "Token e tempo minimo").
- Il blocco su un file si chiede in modo non bloccante (`flock` con `LOCK_NB`) con un numero massimo di tentativi, così una richiesta non resta appesa.
- Un'attesa spiegata pesa meno di un'attesa muta: chi aspetta vede che cosa succede.

## Idempotenza e stati parziali

- Un'operazione che si può ripetere (invio di un modulo, pagamento, script) è idempotente: una chiave identifica il tentativo e una seconda esecuzione restituisce l'esito della prima.
- Uno stato intermedio ("in corso") è esplicito e ha una scadenza, così un'operazione interrotta non blocca le successive; gli stati scaduti si chiudono da soli.

## Scritture atomiche e file di stato

- Scrittura atomica: file temporaneo nella stessa cartella, poi `rename` (o `mv -T` negli script); mai riscrivere il file definitivo a metà.
- In PHP: `tempnam` nella stessa cartella (crea il file con permessi 0600), scrittura, `rename`, e cancellazione del temporaneo in un `finally` se è rimasto. Prima di `tempnam` si controlla che la cartella esista: se manca, `tempnam` ripiega in silenzio sulla cartella temporanea di sistema e il `rename` non è più atomico.
- Le scritture verificano di aver fatto quello che dovevano: la scrittura di un file con i byte scritti e l'esito di `fflush` e `rename`; l'invio con la risposta di accettazione del servizio di posta.
- File di stato JSON condiviso fra richieste:
  - blocco esclusivo su un file accanto (per esempio `NOME.json.lock`, aperto in modalità `c` con `flock(LOCK_EX)`), così il file dei dati si può sostituire con `rename` senza perdere il blocco;
  - dentro il blocco: lettura, operazione che riceve i dati e restituisce i dati nuovi e il risultato, scrittura atomica; rilascio del blocco in un `finally`;
  - se l'operazione lancia un'eccezione non si scrive nulla;
  - un archivio illeggibile (JSON rotto) fa emergere l'errore, non si azzera in silenzio;
  - le voci scadute si tolgono a ogni scrittura, così il file non cresce.
- `flock` è un blocco consultivo: funziona solo fra processi che lo usano tutti; su alcuni sistemi è implementato a livello di processo e non funziona su FAT (manuale PHP); su NFS il comportamento dipende dal sistema e dal servizio di blocco. L'affidabilità di `flock`, l'atomicità di `rename` e il fatto che `rename` non sia in `disable_functions` si provano sul file system dell'hosting scelto.
- I file di stato del server stanno fuori dalla radice web, hanno una dimensione massima e una pulizia delle voci scadute.
- Le cartelle in cui il codice del server scrive (registri, limiti, chiavi di idempotenza, conteggi, richieste salvate, chiavi) si creano all'avvio con permessi 0700 se mancano, prima ancora di leggere la configurazione, così il registro degli errori esiste anche quando la configurazione manca; i file nascono 0600. Vale in ogni ambiente, prova e hosting: una cartella esclusa dal repository non esiste dopo una copia nuova, e il servizio fallisce con "does not exist" o "Permission denied". Una prova controlla i permessi dei file scritti.
- I file di stato hanno una copia, e il loro ripristino si prova insieme a quello del sito, che si ricostruisce dal sorgente con il build.
- Se cambia il formato di un file di stato (conteggi, chiavi, limiti) si procede in tre rilasci separati: si espande (il codice nuovo legge il formato vecchio e il nuovo), si migra, si contrae (solo in un rilascio successivo si abbandona il vecchio). Così anche il ritorno alla versione precedente legge i file scritti dalla nuova e non perde dati.
- Lo stesso vale per il contratto fra pagina e codice del modulo: il server nuovo accetta anche le richieste delle pagine vecchie per almeno una pubblicazione.

## Limiti

- Un limite dichiarato su ogni campo, file, collezione, coda e corpo di richiesta; il messaggio che lo segnala dice il limite e l'alternativa (per esempio telefonare per i dettagli).
- Nessuna lettura di un file o di una risposta senza tetto di dimensione.

## Degradazione ed esito ignoto

- Se una dipendenza cade (posta, API, CDN), la pagina resta utilizzabile e offre un'alternativa (telefono, email).
- Una funzione non essenziale che cade non fa cadere il resto: se il conteggio delle conversioni o il registro non si scrivono, l'invio del messaggio procede. Un registro fallito finisce in `error_log` con la sola classe dell'eccezione, e la risposta resta quella dell'operazione: un invio riuscito non diventa un errore per colpa del registro.
- "Non inviato" ed "esito ignoto" sono diversi: dopo un errore di rete l'interfaccia dice che non si sa se l'operazione è riuscita e permette di riprovare senza rischio di doppioni.
- Quando lo stato non si può accertare (blocco non ottenuto entro i tentativi, file di stato illeggibile) il server non indovina: sceglie la strada che non perde un contatto e non manda un doppione, risponde con un errore esplicito che invita a riprovare con la stessa chiave e mostra il telefono, e lo registra. Chi perde la corsa fra due scritture contemporanee non vede un errore tecnico.
- La manutenzione del modulo si vede: il server risponde 503 con `Retry-After` e un testo con il numero di telefono, la pagina mostra il telefono al posto dell'invio, e le difese restano accese.

## Date, ore e numeri

- Istanti conservati in UTC, in formato ISO 8601, e convertiti al fuso dell'attività (per esempio `Europe/Rome`) solo per mostrarli. Il giorno di calendario per conteggi e messaggi si calcola nel fuso dell'attività, attenti al cambio dell'ora legale.
- Il fuso dell'attività si fissa esplicitamente nel codice (in PHP con `date_default_timezone_set` o `date.timezone`), senza dipendere dalla configurazione dell'hosting, e si verifica nell'ambiente di prova con `php -r 'echo date_default_timezone_get();'` (output atteso: il fuso scelto, per esempio `Europe/Rome`).
- Le date di calendario restano date, senza ora né fuso: un giorno di chiusura per ferie si scrive `2026-08-10`, non come un istante a mezzanotte.
- Nel browser `toISOString()` restituisce la data in UTC, e fra mezzanotte e l'una di notte (le due con l'ora legale) il giorno risulta quello prima. La data locale si ricava con `Intl.DateTimeFormat` e `timeZone: 'Europe/Rome'` (o il fuso dell'attività), mai da `toISOString()`; vale per ogni data calcolata nel browser, per esempio lo stato "aperto ora" degli orari.
- Date mostrate nella lingua del sito con `Intl.DateTimeFormat`; numeri con `Intl.NumberFormat`.
- Importi in centesimi interi o con un tipo decimale, mai in virgola mobile.
- Un calcolo in JavaScript che parte da un campo vuoto produce `NaN`, e `(NaN).toFixed(2)` dà la stringa `"NaN"`: se il server la scrive senza guardarla, il valore rotto entra nei dati e contagia ogni somma. Nel browser ogni numero si controlla con `Number.isFinite` prima di usarlo o di spedirlo; sul server ogni numero ricevuto si valida (per esempio `filter_var(..., FILTER_VALIDATE_INT)`) e `NaN` e `Infinity` si rifiutano all'ingresso.

## Registri

- Una riga JSON per evento, con campi fissi sempre presenti: istante in UTC, livello, evento, identificatore di correlazione, esito. La codifica JSON neutralizza a capo e caratteri di controllo: un `\r\n` in un campo non crea righe finte (OWASP Logging Cheat Sheet).
- Che cosa: eventi che cambiano stato, ogni invio riuscito o fallito, rifiuti per motivo (come codice), errori con identificativo. Per un invio fallito anche un dettaglio tecnico fisso (per esempio il codice di cURL o lo stato HTTP del servizio), mai il contenuto dei campi.
- Che cosa no: contenuti dei messaggi, password, token, chiavi, dati personali in chiaro. I dati sensibili si mascherano anche nei messaggi d'errore e negli strumenti di diagnosi.
- Gli IP solo come HMAC con una chiave casuale che cambia ogni mese, conservata in un file protetto e cancellata dopo il termine dei registri: senza di essa l'IP non si ricostruisce. Lo stesso IP nello stesso mese ha lo stesso pseudonimo, quindi i rifiuti ripetuti si riconoscono.
- Rifiuti uguali contati in una riga per finestra di tempo, non uno per richiesta; gli errori invece non si aggregano, ognuno ha la sua riga.
- File giornalieri (`AAAA-MM-GG.jsonl`): con file mensili una conservazione di 90 giorni diventerebbe fino a 120. La pulizia dei file e delle chiavi scadute parte alla prima scrittura di ogni giorno.
- Scrittura in coda con `FILE_APPEND | LOCK_EX`. Il registro degli errori di PHP sta nella stessa cartella, con file mensili cancellati insieme agli altri.
- Dimensione massima, rotazione, conservazione limitata e dichiarata nell'informativa.
