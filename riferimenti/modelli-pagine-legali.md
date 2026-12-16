# Modelli delle pagine legali

Schemi pronti da compilare per i testi legali di una landing: riga dei dati obbligatori, informativa privacy del modulo, cookie policy, avviso, testi del modulo, dichiarazione e pagina di accessibilità. Non sostituiscono un parere legale: sono bozze fondate sulle regole di [privacy-e-obblighi.md](privacy-e-obblighi.md), da far rivedere a un professionista prima di pubblicare (sezione "Revisione di un professionista" di quel file).

## Indice
- Come si usano
- Riga dei dati obbligatori
- Informativa privacy del modulo
- Trasferimenti: tre varianti
- Cookie policy con soli strumenti tecnici
- Cookie policy con strumenti non tecnici
- Avviso informativo
- Testi del modulo legati agli obblighi
- Dichiarazione di accessibilità per chi ne ha l'obbligo
- Pagina di accessibilità volontaria

## Come si usano

- I segnaposto sono parole in maiuscolo, spiegate sotto ogni schema. Ogni segnaposto si sostituisce con un fatto vero, confermato dal cliente o da un documento; un dato che manca diventa `[DA COMPLETARE: dato]` e blocca la pubblicazione.
- Una frase che non è vera per il progetto si toglie, non si adatta: ogni schema segnala le frasi che valgono solo in certi casi.
- I testi usano il tu; si portano nel registro scelto per il sito (tu, voi o Lei), lo stesso in tutta la pagina.
- Ogni norma citata si ricontrolla alla data sulla fonte primaria prima di pubblicare.
- Le pagine legali seguono le regole di accessibilità della landing: titoli in ordine, link descrittivi, raggiungibili anche senza JavaScript.

## Riga dei dati obbligatori

Nel piè di pagina di ogni pagina, in chiaro, mai dietro un link; voci separate da " · ". Si prova l'andata a capo a 320 px e allo zoom del 200%. Lunghezza attesa per una società di capitali: circa 130-175 caratteri con i dati veri.

Società di capitali (S.r.l., S.p.A.):

```
DENOMINAZIONE · VIA_E_NUMERO, CAP COMUNE (PROVINCIA) · P. IVA PARTITA_IVA · C.F. CODICE_FISCALE · Registro imprese di UFFICIO_REGISTRO n. NUMERO_REGISTRO · REA NUMERO_REA · Capitale sociale CAPITALE € VERSATO · SOCIO_UNICO · LIQUIDAZIONE · EMAIL
```

Società di persone (s.n.c., s.a.s.):

```
DENOMINAZIONE · VIA_E_NUMERO, CAP COMUNE (PROVINCIA) · P. IVA PARTITA_IVA · Registro imprese di UFFICIO_REGISTRO n. NUMERO_REGISTRO · REA NUMERO_REA · EMAIL
```

Impresa individuale:

```
TITOLARE_O_DITTA · VIA_E_NUMERO, CAP COMUNE (PROVINCIA) · P. IVA PARTITA_IVA · REA NUMERO_REA · EMAIL
```

Professionista iscritto a un ordine:

```
NOME_E_COGNOME, TITOLO_PROFESSIONALE (titolo conseguito in STATO_TITOLO) · iscritto all'ALBO_O_ORDINE di CITTÀ_ORDINE n. NUMERO_ISCRIZIONE · VIA_E_NUMERO, CAP COMUNE (PROVINCIA) · P. IVA PARTITA_IVA · EMAIL · Norme professionali: LINK_NORME
```

- DENOMINAZIONE: come nell'atto costitutivo, con la forma (per esempio "Studio Rossi S.r.l."), mai il solo nome commerciale.
- VIA_E_NUMERO, CAP, COMUNE, PROVINCIA: la sede legale; PROVINCIA è la sigla.
- PARTITA_IVA: 11 cifre.
- CODICE_FISCALE: solo se diverso dalla partita IVA; se una visura conferma che coincide, la voce si toglie.
- UFFICIO_REGISTRO e NUMERO_REGISTRO: ufficio e numero del Registro imprese (art. 2250 c.c.); NUMERO_REA: sigla della provincia e numero REA (per esempio `BG-123456`). Si pubblicano entrambi. Per l'impresa individuale la voce REA solo se iscritta.
- CAPITALE: la somma effettivamente versata risultante dall'ultimo bilancio; VERSATO è "i.v." solo se il capitale è versato per intero, altrimenti si toglie.
- SOCIO_UNICO: "Società con socio unico", solo se vero; LIQUIDAZIONE: "In liquidazione", solo se vero. Altrimenti le voci si tolgono.
- TITOLARE_O_DITTA: nome del titolare o della ditta. Il codice fiscale del titolare non si pubblica senza una norma che lo imponga o il suo consenso scritto.
- TITOLO_PROFESSIONALE, ALBO_O_ORDINE, CITTÀ_ORDINE, NUMERO_ISCRIZIONE: come nell'iscrizione all'ordine.
- STATO_TITOLO: lo Stato in cui è stato rilasciato il titolo professionale. LINK_NORME: un link alla pagina dell'ordine con il codice deontologico e le norme professionali vigenti (art. 7 c.1 lett. f D.Lgs. 70/2003).
- EMAIL: indirizzo email dell'impresa, obbligatorio (art. 7 D.Lgs. 70/2003); il modulo non lo sostituisce.

Studio associato o società tra professionisti (schema da verificare alla data sulle norme della professione):

```
DENOMINAZIONE · VIA_E_NUMERO, CAP COMUNE (PROVINCIA) · P. IVA PARTITA_IVA · PROFESSIONISTI · EMAIL · Norme professionali: LINK_NORME
```

- DENOMINAZIONE: il nome dell'associazione o della società tra professionisti, con la forma (per esempio "S.t.p. a r.l.") se è una società; per una società valgono anche i dati della riga delle società.
- PROFESSIONISTI: per ogni professionista nominato nella pagina, nome, titolo con lo Stato che lo ha rilasciato, ordine e numero d'iscrizione.

Startup innovativa: in più, nella home page, un link o un testo verso le informazioni della sezione speciale del Registro imprese.

## Informativa privacy del modulo

Un paragrafo introduttivo e sette sottosezioni con `h3`; lunghezza indicativa 2.900-3.600 caratteri.

Introduzione:

> Questa informativa riguarda i dati che ci invii con il modulo di contatto, i registri di sicurezza del modulo e il cookie tecnico che lo protegge. Versione VERSIONE del DATA_VERSIONE.

**1. Titolare e contatti**

> Titolare del trattamento è DENOMINAZIONE, SEDE, P. IVA PARTITA_IVA. Per qualunque richiesta sui tuoi dati scrivi a EMAIL_PRIVACY o a PEC. Non abbiamo designato un responsabile della protezione dei dati.

L'ultima frase solo se vero; se il responsabile è designato, al suo posto i suoi contatti.

**2. Dati trattati**

> Trattiamo i dati che scrivi nel modulo: CAMPI_OBBLIGATORI e, se li indichi, CAMPI_FACOLTATIVI. Senza i campi obbligatori non possiamo risponderti. Per la sicurezza del modulo trattiamo anche dati tecnici: l'indirizzo IP sostituito da un codice che non si può ricondurre all'indirizzo senza una chiave che cambia ogni mese, data e ora, esito dei controlli automatici. Il modulo usa un cookie tecnico, descritto nella cookie policy.

**3. Finalità e basi giuridiche**

> Usiamo i tuoi dati per rispondere alla tua richiesta: se scrivi per te, la base è l'esecuzione di misure precontrattuali chieste da te (art. 6.1.b GDPR); se scrivi per conto di un'impresa, il nostro legittimo interesse a rispondere alle richieste delle imprese (art. 6.1.f). La risposta non si basa sul consenso. Trattiamo i dati tecnici per il nostro legittimo interesse a proteggere il modulo e la casella da spam e abusi (art. 6.1.f). I messaggi sono controllati in modo automatico contro lo spam; se un invio viene respinto puoi scriverci a EMAIL. Nessun altro scopo: niente pubblicità, niente profilazione, niente analisi del comportamento.

> Solo se spunti la casella facoltativa ti inviamo email promozionali (art. 6.1.a GDPR e art. 130 del Codice privacy); puoi revocare il consenso in ogni momento con il link presente in ogni email o scrivendoci, senza conseguenze sulla risposta. Se dalla richiesta nasce un contratto, conserviamo i dati per gli obblighi contabili e fiscali (art. 6.1.c).

Il secondo paragrafo solo se c'è la casella per le email promozionali; la frase "Nessun altro scopo" solo se vera. Se la pagina offre WhatsApp o rimanda a profili social, un paragrafo in più descrive i dati ricevuti su quei canali e il trattamento del fornitore della piattaforma.

**4. Destinatari**

> Ricevono i dati, come responsabili del trattamento, HOSTING, che ospita il sito, e SERVIZIO_DI_INVIO, che recapita le richieste: il servizio di invio riceve DATI_AL_SERVIZIO e nient'altro. Leggono le richieste solo le persone autorizzate di IMPRESA. Non cediamo né diffondiamo i dati.

**5. Trasferimenti**

Una delle tre varianti della sezione seguente.

**6. Conservazione**

I termini della tabella di [privacy-e-obblighi.md](privacy-e-obblighi.md), sezione "Conservazione dei dati", scritti per esteso: richieste senza seguito, richieste da cui nasce un contratto, consenso al marketing, registri, richieste salvate dopo un invio fallito, cookie. In più:

> Le copie di sicurezza conservano i dati anche dopo la cancellazione, cifrate, finché vengono sostituite: un dato cancellato sparisce del tutto entro TEMPO_MASSIMO.

**7. Diritti e reclamo**

> Puoi chiedere accesso, rettifica, cancellazione, limitazione e portabilità dei tuoi dati (artt. 15-22 GDPR) e revocare il consenso dato. Rispondiamo entro un mese. Puoi proporre reclamo al Garante per la protezione dei dati personali (garanteprivacy.it).

Poi, in una frase a sé, separata da ogni altra informazione come chiede l'art. 21.4:

> Puoi opporti in ogni momento ai trattamenti basati sul nostro legittimo interesse, scrivendo a EMAIL_PRIVACY.

Segnaposto:
- VERSIONE e DATA_VERSIONE: numero e data dell'informativa, gli stessi che l'email del modulo riporta accanto ai consensi.
- DENOMINAZIONE, SEDE, PARTITA_IVA, IMPRESA: dati del titolare, uguali alla riga dei dati obbligatori.
- EMAIL_PRIVACY, PEC, EMAIL: recapito per i diritti, PEC se c'è, email dell'impresa.
- CAMPI_OBBLIGATORI, CAMPI_FACOLTATIVI: i nomi dei campi come li vede la persona, uguali alle etichette del modulo.
- HOSTING, SERVIZIO_DI_INVIO: nome e sede dei fornitori scelti; finché non sono scelti restano segnaposto visibili.
- DATI_AL_SERVIZIO: l'elenco esatto, per esempio "nome e indirizzo di chi riceve il messaggio, il tuo nome e il testo".
- TEMPO_MASSIMO: la somma del termine di conservazione e della rotazione delle copie di sicurezza.

## Trasferimenti: tre varianti

Fornitori con dati solo nello Spazio economico europeo (circa 200 caratteri):

> I dati restano nello Spazio economico europeo: HOSTING e SERVIZIO_DI_INVIO li trattano su server in PAESI.

Fornitore europeo con sub-responsabili fuori dallo SEE (circa 280-330 caratteri):

> SERVIZIO tratta i dati nell'UE; alcuni suoi sub-responsabili possono trattarli fuori dallo Spazio economico europeo, sulla base di GARANZIA. Puoi chiederne copia a EMAIL_PRIVACY.

Fornitore fuori dall'UE (circa 280-330 caratteri):

> SERVIZIO tratta i dati in PAESE, sulla base di GARANZIA. Puoi chiedere copia delle garanzie a EMAIL_PRIVACY.

- PAESI, PAESE: i paesi dei server, dalla documentazione del fornitore.
- SERVIZIO: il fornitore che trasferisce.
- GARANZIA: una fra "decisione di adeguatezza della Commissione europea", "Data Privacy Framework" (solo dopo aver verificato l'iscrizione nell'elenco ufficiale) e "clausole contrattuali tipo della Commissione europea".

## Cookie policy con soli strumenti tecnici

Un paragrafo introduttivo e cinque sottosezioni; lunghezza indicativa 1.200-1.600 caratteri.

Introduzione:

> Questo sito non usa cookie di profilazione né strumenti di terze parti, e non ti chiede nessun consenso.

1. **Archiviazione nel browser:** le chiavi di `localStorage` (per esempio il tema scelto e la lettura dell'avviso), con finalità e durata, e la frase "Il valore resta nel tuo browser e non viene inviato al server".
2. **Cookie del modulo:** nome esatto, finalità (protezione dell'invio da richieste contraffatte), attributi (`Secure`, `HttpOnly`, `SameSite=Strict`), quando viene impostato (alla prima interazione con il modulo), durata; perché non serve il consenso (art. 122 c.1 del Codice privacy: strumento tecnico necessario al servizio richiesto).
3. **Strumenti di terze parti:** "Nessuno: caratteri, immagini e script sono serviti da questo dominio." Più che cosa cambierebbe se si aggiungesse uno strumento di misura.
4. **Avviso e scelte:** l'avviso è solo informativo; chiuderlo salva la chiave indicata al punto 1.
5. **Cancellazione e aggiornamenti:** come cancellare i dati dal browser, data della versione, rimando all'informativa privacy.

| Nome | Tipo | Finalità | Durata | Impostato da | Inviato al server |
|---|---|---|---|---|---|
| CHIAVE_TEMA | localStorage | ricordare il tema scelto | DURATA_PREFERENZE | questo sito | no |
| CHIAVE_AVVISO | localStorage | non mostrare di nuovo l'avviso | DURATA_PREFERENZE | questo sito | no |
| `__Host-NOME_COOKIE` | cookie tecnico | protezione dell'invio del modulo | DURATA_TOKEN | questo sito | sì, solo all'invio |

- CHIAVE_TEMA, CHIAVE_AVVISO, NOME_COOKIE: i nomi esatti usati dal codice.
- DURATA_PREFERENZE: la scadenza scelta (per esempio 12 mesi, con la data salvata insieme al valore).
- DURATA_TOKEN: la validità del token del modulo (per esempio 24 ore).

Una riga per ogni altro strumento che il sito usa davvero, compresi quelli impostati da un CDN o firewall davanti al dominio.

## Cookie policy con strumenti non tecnici

Serve quando il sito usa statistiche che richiedono il consenso, tag di conversione, mappe o video caricati da terzi, chat o widget social. Si aggiungono alla versione precedente:

Introduzione:

> Questo sito usa strumenti tecnici, che non richiedono consenso, e gli strumenti di terze parti elencati sotto, che si attivano solo se li accetti. Puoi cambiare le tue scelte in ogni momento dal link "Rivedi le tue scelte sui cookie" in fondo a ogni pagina.

Sottosezione **Strumenti che richiedono il consenso**, con una tabella:

| Nome | Fornitore | Tipo | Finalità | Durata | Trasferimento fuori dall'UE | Informativa del fornitore |
|---|---|---|---|---|---|---|
| NOME_STRUMENTO | FORNITORE | TIPO | FINALITÀ | DURATA | TRASFERIMENTO | LINK_INFORMATIVA |

Sottosezione **Come scegli**:

> Al primo accesso un banner ti chiede se accettare questi strumenti, per finalità. "Rifiuta" e la X chiudono il banner senza attivarli; scorrere la pagina non è un consenso. Se rifiuti, il banner non ricompare prima di sei mesi, salvo cambiamenti sostanziali di questa policy.

- NOME_STRUMENTO: il nome del cookie o dello strumento, come lo dichiara il fornitore.
- FORNITORE: società e sede.
- TIPO: cookie, pixel, `localStorage`, contenuto incorporato.
- FINALITÀ: statistica, misura delle campagne, mappa, video, chat.
- DURATA: la durata dichiarata dal fornitore.
- TRASFERIMENTO: "no", oppure il paese e la garanzia (come nella sezione "Trasferimenti: tre varianti").
- LINK_INFORMATIVA: l'indirizzo dell'informativa del fornitore.

## Avviso informativo

Solo se il cliente lo vuole: con soli strumenti tecnici è facoltativo e non è un banner di consenso. Testo d'esempio (124 caratteri), da usare solo se ogni parte è vera:

> Niente tracciamento: il browser conserva solo il tema scelto e la lettura di questo avviso; il modulo usa un cookie tecnico.

Seguito dal link "Cookie policy" e da un pulsante "Ho capito". Mai "Accetta", "Rifiuta" o caselle.

## Testi del modulo legati agli obblighi

- Senza casella di presa visione: il link "Informativa privacy" accanto al pulsante d'invio.
- Con la casella di presa visione, se c'è: "Ho letto l'informativa privacy.", con "informativa privacy" come link; mai "Accetto" o "Acconsento".
- Consenso facoltativo al marketing: "Voglio ricevere da IMPRESA email promozionali." (dice chi, che cosa e con quale canale); mai spuntata, mai obbligatoria.
- Dopo un invio respinto o non riuscito: una frase con l'indirizzo email dell'impresa come alternativa.
- Messaggio per il codice d'errore dei caratteri non ammessi: "Riscrivi il messaggio a mano: contiene caratteri non ammessi."

IMPRESA è il nome con cui l'impresa si presenta nella pagina.

## Dichiarazione di accessibilità per chi ne ha l'obbligo

Per i soggetti obbligati (pubbliche amministrazioni, grandi imprese oltre la soglia, e il caso dubbio dei siti finanziati con contributi pubblici: [privacy-e-obblighi.md](privacy-e-obblighi.md), sezione "Accessibilità: quando è un obbligo"). Si usa il modello ufficiale AgID in vigore alla data, compilato come indica AgID, raggiunto da un link "Dichiarazione di accessibilità" nel piè di pagina e aggiornato ogni anno entro il 23 settembre. Per i privati obbligati è l'allegato 1 alle linee guida AgID (16/05/2022); per le pubbliche amministrazioni il modello e la procedura indicati da AgID alla data. Lo schema sotto raccoglie i dati prima di compilarlo; il modello per i privati aggiunge le informazioni sul sito (data di pubblicazione, test di usabilità, CMS) e sulla struttura (dipendenti e postazioni per persone con disabilità). Se differiscono, vale il modello AgID.

1. **Stato di conformità:** "Questo sito è CONFORMITÀ ai requisiti previsti dall'appendice A della norma UNI CEI EN 301549" e il motivo, in una frase.
2. **Contenuti non accessibili:** per ogni contenuto, il criterio non rispettato e il motivo: inosservanza della norma (con la data prevista della correzione), onere sproporzionato (con la valutazione), contenuto fuori dall'ambito della legge; e l'alternativa accessibile offerta.
3. **Redazione della dichiarazione:** DATA_DICHIARAZIONE, metodo di valutazione (autovalutazione o verifica di terzi), DATA_ULTIMA_VERIFICA.
4. **Feedback e recapiti:** come segnalare un contenuto non accessibile o chiedere un contenuto escluso, con EMAIL_ACCESSIBILITÀ e il tempo di risposta.
5. **Procedura di attuazione:** a chi rivolgersi se la risposta manca o non soddisfa, come indicato da AgID alla data.

- CONFORMITÀ: "pienamente conforme", "parzialmente conforme" o "non conforme", secondo le verifiche fatte; mai più di quanto le verifiche provano.
- DATA_DICHIARAZIONE, DATA_ULTIMA_VERIFICA: date vere, aggiornate a ogni revisione.
- EMAIL_ACCESSIBILITÀ: un indirizzo letto da una persona.

## Pagina di accessibilità volontaria

Per chi non ha l'obbligo e vuole dire quanto il sito è accessibile: nessuna dichiarazione formale, nessun modello dei soggetti obbligati, nessuna conformità dichiarata che nessuno ha verificato, nessuna presentazione come obbligo di legge. Collegata dal piè di pagina con un link "Accessibilità". Titolo e descrizione nella lingua di tutti, per esempio "Quanto NOME_SITO è accessibile".

1. **Che cosa dice questa pagina:** quanto il sito si lascia usare da chi non vede lo schermo, da chi non usa il puntatore, da chi ha bisogno di caratteri grandi o di contrasti alti, da chi è disturbato dal movimento; e dove la verifica si ferma.
2. **Il livello raggiunto, in parole e non in sigle:** per esempio contrasto del testo almeno 4,5:1 nei due temi; con il contrasto alto, testo almeno 7:1 e bordi almeno 3:1 su superfici opache; tutto si fa da tastiera e il focus si vede sempre; ogni comando dichiara nome, ruolo e stato; ogni campo ha un'etichetta; gli errori si annunciano; nessuna informazione passa solo dal colore; le immagini che informano sono descritte, quelle decorative no; movimento ridotto e colori forzati del sistema rispettati. Si scrive solo ciò che le verifiche provano; l'obiettivo dichiarato è WCAG 2.2 livello AA.
3. **Come si verifica:** controlli automatici a ogni versione (contrasto di ogni coppia di colori nei due temi, focus, movimento ridotto, testi alternativi, etichette, ordine dei titoli; un valore sotto soglia blocca la versione); percorsi principali a mano con la sola tastiera e con lettori di schermo; DATA_PROVA_LETTORI.
4. **Che cosa non raggiunge il livello:** le parti sotto soglia, ognuna con la misura, il motivo e l'alternativa; dove la verifica si ferma (per esempio lettori di schermo provati su un solo sistema, nessun ente indipendente, larghezze sotto 320 px, aspetto con i colori forzati).
5. **Se incontri una barriera:** EMAIL_ACCESSIBILITÀ; che cosa scrivere (la pagina, che cosa si provava a fare, dispositivo, browser, tecnologia assistiva o impostazione); "Una segnalazione incompleta vale più di una mancata."; il primo riscontro entro GIORNI_RISCONTRO giorni, che dice se la segnalazione è stata capita e riprodotta e che cosa succede dopo.

- NOME_SITO: il nome del sito come nel `title`.
- DATA_PROVA_LETTORI: la data dell'ultima prova con i lettori di schermo, e quali lettori.
- EMAIL_ACCESSIBILITÀ: un indirizzo letto da una persona.
- GIORNI_RISCONTRO: un numero di giorni che l'impresa rispetta (per esempio sette).
