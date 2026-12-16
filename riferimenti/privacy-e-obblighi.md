# Privacy e obblighi in Italia

Le norme cambiano: prima di pubblicare si verifica lo stato di ogni riferimento alla data, sulla fonte primaria (Normattiva, Gazzetta Ufficiale, EUR-Lex, sito del Garante). Questa pagina non sostituisce un parere legale: indica che cosa verificare. Informative e dati obbligatori scritti con la skill sono una bozza fondata sulle fonti lette, senza riferimenti normativi non letti in una fonte: la consegna lo dice e chiede la revisione di un professionista (sezione "Revisione di un professionista"). Gli schemi da compilare sono in [modelli-pagine-legali.md](modelli-pagine-legali.md).

## Indice
- Cookie, storage e strumenti di terze parti
- Misurare le visite: opzioni e obblighi
- Banner e avviso
- Cookie policy
- Mappe, video e contenuti incorporati
- Informativa del modulo
- Basi giuridiche e consensi
- Conservazione dei dati
- Inventario, diritti e violazioni
- Fornitori e trasferimenti di dati
- Dati personali durante il lavoro
- Dati obbligatori dell'impresa
- Pubblicità corretta
- Prezzi, garanzie e confronti
- Recensioni, immagini e persone
- Intelligenza artificiale
- Accessibilità: quando è un obbligo
- Revisione di un professionista

## Cookie, storage e strumenti di terze parti

- La regola (art. 122 del Codice privacy, linee guida del Garante del 10 giugno 2021, GU n. 163 del 9/7/2021) riguarda ogni archiviazione o accesso nel dispositivo: cookie, `localStorage`, `sessionStorage`, IndexedDB, pixel, fingerprinting. Il Garante include gli "altri strumenti di tracciamento", l'EDPB cita il local storage: "senza cookie" non basta a evitare il consenso.
- Senza consenso solo gli strumenti tecnici (l'archiviazione per trasmettere la comunicazione o quella strettamente necessaria a un servizio chiesto esplicitamente) e le statistiche con le cautele della sezione seguente.
- Nessuna risorsa di terzi caricata prima del consenso: caratteri, script, mappe, video, widget social, chat. Anche una sola richiesta comunica l'IP del visitatore: per Google Fonts caricati da Google il Landgericht di Monaco (20 gennaio 2022, 3 O 17493/20) ha riconosciuto un risarcimento. I caratteri si ospitano sul dominio del sito.
- Preferenza del tema in `localStorage`: strumento tecnico "di funzionalità" (il Garante, provvedimento dell'8/5/2014, cita i cookie che permettono la navigazione secondo criteri scelti, per esempio la lingua). Il Gruppo Articolo 29 (Opinion 04/2012) è più restrittivo: esenta le preferenze d'interfaccia per una sessione o poco più e, per durate più lunghe, vorrebbe un'informazione visibile accanto al comando; il Garante non pone limiti di durata. Scelta prudente: dichiararla nella cookie policy con la durata e darle una scadenza.
- Ogni valore salvato nel browser per una scelta tecnica (tema, chiusura di un avviso) porta la data del salvataggio e scade dopo il periodo dichiarato nella cookie policy (per esempio 12 mesi).
- La lettura locale di un valore che non lascia il dispositivo, per l'EDPB, non è un accesso al terminale; la scrittura resta un'archiviazione dell'art. 122, esente perché tecnica.
- Il cookie anti CSRF del modulo è tecnico: serve solo a inviare e proteggere il modulo, un servizio chiesto dalla persona (il WP29 esenta i cookie che aumentano la sicurezza del servizio richiesto). Si imposta solo quando la persona comincia a usare il modulo, non al caricamento, con durata pari alla validità del token.
- Anche la chiave che ricorda la chiusura dell'avviso informativo è tecnica: il Garante ammette di registrare le scelte dell'utente con appositi cookie tecnici.
- Cookie impostati da un CDN o da un firewall davanti al dominio: si verificano sul servizio scelto e si dichiarano.

## Misurare le visite: opzioni e obblighi

- **Nessuna misura:** nessun obbligo in più.
- **Conteggio aggregato dei contatti sul server** ([moduli-ed-email.md](moduli-ed-email.md), sezione "Conteggio dei contatti"): non legge né scrive nel dispositivo e non conserva IP né identificativi; è la misura consigliata senza cookie e senza terze parti, descritta comunque nell'informativa.
- **Statistiche dai registri del server**, elaborate in proprio in forma aggregata: non leggono né scrivono nel dispositivo, quindi l'art. 122 di per sé non chiede il consenso; il Garante assimila ai tecnici gli analytics usati direttamente dal gestore per statistiche aggregate (provvedimento dell'8/5/2014). L'EDPB ritiene però che anche un tracciamento basato sul solo IP possa rientrare nell'art. 5.3 della direttiva ePrivacy e considera IPv6 e IPv4 statici come originati dal dispositivo: servono finalità statistica e base giuridica (art. 6.1.f) nell'informativa, e la conservazione dei registri.
- **Strumento di statistica senza cookie di terzi:** niente consenso solo se davvero non legge né scrive nel dispositivo, maschera almeno l'ultimo ottetto IPv4 prima di qualunque memorizzazione, serve un solo sito senza incrociare dati e ha un accordo art. 28. Si misura il suo effetto su Lighthouse.
- **Cookie analitici**, ammessi senza consenso dal Garante (linee guida del 10/6/2021, par. 7.2) se insieme: servono solo a statistiche aggregate di un solo sito, senza profilare; se li gestisce un terzo, l'IP è mascherato almeno nella quarta componente prima di qualunque memorizzazione e il terzo non combina i dati con altre elaborazioni né li passa ad altri. La skill sceglie in più il cookie di prima parte e il mascheramento anche quando i dati restano al gestore.
- Strumenti che lo permettono, verificando la configurazione: Matomo ospitato in proprio senza cookie, Plausible, Umami, conteggi sul server. Il nome dello strumento e la conservazione vanno nell'informativa.
- **Google Analytics 4 o i tag di conversione delle campagne a pagamento:** consenso, banner con la X che chiude senza tracciare, comando per accettare, scelte di dettaglio, link "Rivedi le tue scelte sui cookie" nel piè di pagina, trasferimento negli Stati Uniti nell'informativa. Una campagna pubblicitaria che porta con sé un tag di conversione ricade in questo caso.
- La riforma "Digital Omnibus" non ha cambiato nulla in vigore: il mandato del Consiglio dell'UE del 21/10/2026 prevede, fra l'altro, un'eccezione al consenso per la misura del pubblico fatta dal gestore per sé e il rifiuto con un solo clic; prima di scegliere lo strumento si controlla se è stata approvata e da quando vale.

## Banner e avviso

- Con soli strumenti tecnici l'obbligo è solo informativo: il Garante ammette che se ne dia informazione nella home page o nell'informativa generale, senza banner.
- Un avviso, se il cliente lo vuole, è solo informazione: niente "Accetta", "Rifiuta" o caselle, niente frasi che suggeriscano un consenso; il pulsante dice "Ho capito". Testo modello in [modelli-pagine-legali.md](modelli-pagine-legali.md).
- Quando serve un banner di consenso:
  - pulsante "Rifiuta" (o la X che chiude senza consenso) con lo stesso peso visivo di "Accetta"; nessuna casella già spuntata; scelte per finalità; scorrere la pagina non è consenso;
  - revoca semplice come il consenso, da un link sempre presente (per esempio nel piè di pagina);
  - il banner non riappare prima di sei mesi dopo un rifiuto, salvo cambi sostanziali;
  - è accessibile: raggiungibile da tastiera, con focus gestito, contrasto sufficiente, e non copre il focus della pagina;
  - non sposta il contenuto ([prestazioni.md](prestazioni.md), sezione "CSS").

## Cookie policy

- Dice con quali criteri si distinguono gli strumenti tecnici dagli altri (linee guida del Garante del 10/6/2021, par. 8.2). Per ogni strumento (anche il cookie `__Host-` del modulo e le chiavi di `localStorage`): nome esatto, tipo (cookie o `localStorage`), finalità, durata, chi lo imposta (solo il sito o un terzo), se il valore viene inviato al server; per il cookie del modulo anche gli attributi `Secure` e `HttpOnly`, per scelta di trasparenza della skill.
- Completa e raggiungibile anche senza JavaScript. Schema con la tabella in [modelli-pagine-legali.md](modelli-pagine-legali.md).

## Mappe, video e contenuti incorporati

- Al posto del contenuto un'anteprima salvata sul dominio del sito, di cui si ha il diritto d'uso: per una mappa una schermata di Google Maps con l'attribuzione intatta e senza cambiarne colori o aspetto, oppure una mappa disegnata nello stile del brand da dati con licenza aperta, con l'attribuzione che la licenza chiede (per OpenStreetMap, licenza ODbL, l'avviso nella mappa e il link alla pagina del copyright); per un video la copertina di cui il cliente ha i diritti. Poi un avviso breve (quale servizio, quali dati, link all'informativa del fornitore) e un pulsante che lo carica.
- In alternativa un link che apre il servizio in una nuova scheda.
- YouTube dal dominio `youtube-nocookie.com` riduce i cookie ma non evita il caricamento di risorse di Google: serve comunque il clic.

## Informativa del modulo

- Si dà "nel momento in cui i dati personali sono ottenuti" (art. 13 GDPR), raggiungibile dal modulo, completa anche senza JavaScript. Può stare in una pagina di servizio o in un dialogo della pagina con le ancore `#privacy` e `#cookie`, mostrate con `:target` anche senza JavaScript, verso cui puntano i link del modulo e del piè di pagina (comportamento del dialogo in [accessibilita.md](accessibilita.md)).
- Contenuto (art. 13):
  - identità e contatti del titolare;
  - contatti del responsabile della protezione dei dati "ove applicabile", altrimenti la frase che non è designato;
  - finalità e base giuridica di ogni trattamento, e i legittimi interessi perseguiti quando la base è l'art. 6.1.f;
  - destinatari o categorie di destinatari;
  - trasferimenti fuori dall'UE, con la decisione di adeguatezza o le garanzie e il modo di ottenerne copia;
  - periodo di conservazione o criteri;
  - diritti di accesso, rettifica, cancellazione, limitazione, opposizione, portabilità; revoca del consenso; reclamo all'autorità di controllo;
  - se fornire i dati è obbligatorio e che cosa succede se non li si fornisce (campi obbligatori e facoltativi);
  - eventuali decisioni automatizzate dell'art. 22.
- Forma (art. 12): concisa, trasparente, intelligibile, facilmente accessibile, con un linguaggio semplice e chiaro. Per un modulo con registri di sicurezza e un cookie tecnico serve circa il doppio del testo di un'informativa minima (misurato: 2.900-3.600 caratteri in sette sottosezioni).
- Porta nel testo una data o un numero di versione, e l'email che il modulo invia riporta i consensi con quella versione: così il titolare dimostra che cosa la persona ha letto e a che cosa ha acconsentito (artt. 5.2 e 7.1 GDPR).
- Ogni fornitore che tratta i dati per conto del titolare compare con il suo ruolo, il riferimento all'accordo art. 28 e i dati esatti che riceve (per esempio: il servizio di invio riceve nome e indirizzo di chi riceve il messaggio, nome di chi lo manda e testo, e nient'altro).
- Compaiono anche il fornitore dell'hosting e il paese dei suoi server, come destinatari e per i trasferimenti: finché l'hosting non è scelto restano segnaposto visibili, perché senza il dato l'informativa non sarebbe vera.
- Se la pagina offre WhatsApp o rimanda a profili social, l'informativa copre anche i dati ricevuti su quei canali e il trattamento da parte del fornitore della piattaforma.
- Gli scopi esclusi si scrivono in chiaro, solo se veri ("Nessun altro scopo: niente pubblicità, niente profilazione, niente analisi del comportamento").
- I controlli automatici antispam non sono, secondo la lettura delle fonti (un'opinione), una decisione con effetti giuridici o analoghi (art. 22), perché la persona riceve un'alternativa di contatto e non perde diritti: l'art. 13.2.f non obbliga a descriverli. Per trasparenza l'informativa lo dice in una frase ("I messaggi sono controllati in modo automatico contro lo spam; se un invio viene respinto potete scrivere a ...").
- Le copie di sicurezza e le richieste salvate dopo un invio fallito conservano i dati anche dopo la cancellazione, cifrate, finché vengono sostituite: l'informativa dice il tempo massimo entro cui un dato cancellato sparisce del tutto.

## Basi giuridiche e consensi

- Solo i dati necessari alla richiesta. Un dato personale nuovo (un campo del modulo, un dato nei registri) entra solo con una finalità scritta nell'informativa: un campo senza finalità non si aggiunge.
- Rispondere a chi chiede informazioni su servizi e prezzi si fonda sulle misure precontrattuali su richiesta dell'interessato (art. 6.1.b; EDPB, Guidelines 2/2019, par. 46-47), non sul consenso. Se il pubblico è fatto di imprese, chi scrive lo fa spesso per conto della sua azienda, che sarà la parte del contratto: per quella persona la base più solida può essere il legittimo interesse (art. 6.1.f) a rispondere alle richieste delle imprese. L'informativa può indicare entrambe le basi, distinguendo chi scrive per sé da chi scrive per un'impresa; la scelta la valida un professionista.
- Controlli anti abuso, limiti di frequenza, chiavi di idempotenza, registri dei rifiuti e cookie anti CSRF si fondano sul legittimo interesse alla sicurezza (considerando 49: dati di traffico trattati nella misura strettamente necessaria e proporzionata per la sicurezza delle reti; l'EDPB lo conferma nelle Guidelines 1/2024, versione definitiva 2.0 del 10/11/2026, par. 125, se superano i test di necessità e bilanciamento). L'informativa scrive l'interesse perseguito (art. 13.1.d) e il diritto di opposizione in una frase a sé, separata da ogni altra informazione (art. 21.4); il bilanciamento si documenta per scritto prima di attivare i controlli.
- Una casella di consenso serve solo per finalità ulteriori. La casella per le email promozionali vale solo se:
  - non è preselezionata (considerando 32; Garante, linee guida su attività promozionale e spam del 4/7/2013);
  - è separata e specifica per quella finalità (art. 7.2, considerando 43);
  - non condiziona la risposta (art. 7.4);
  - dice chi tratta i dati, per quale scopo, quali dati e che il consenso si può revocare (EDPB, Guidelines 05/2020, par. 64), e nomina il canale (email), perché l'art. 130 del Codice privacy riguarda le comunicazioni elettroniche;
  - è revocabile con la stessa facilità con cui è data (art. 7.3), quindi con un link di disiscrizione in ogni email;
  - è documentata con data e versione dell'informativa (art. 7.1).
- Il server accetta quella casella solo se il valore è esattamente vero; la casella non ha mai un messaggio d'errore, perché è facoltativa. Il carattere facoltativo e la revoca stanno anche nell'informativa.
- Marketing via email solo con consenso, anche verso le imprese: l'art. 130 del Codice privacy chiede il consenso del "contraente o utente", che comprende persone giuridiche, enti e associazioni, e gli indirizzi aziendali nominativi (nome.cognome@azienda) sono dati personali di chi li usa. Il Garante esclude il legittimo interesse (provvedimenti del 23/10/2025 e del 17/04/2026).
- L'eccezione del "soft spam" (art. 130 c.4) non copre chi ha solo compilato il modulo: vale per l'email data nel contesto della vendita e richiede un contratto a titolo oneroso già concluso, non un semplice tentativo (Cassazione 7555/2023, richiamata dal Garante). Dopo un contratto si può scrivere ai clienti per servizi analoghi, informandoli del diritto di opporsi alla raccolta e in ogni email.
- La casella "Ho letto l'informativa" non è un consenso: il GDPR chiede di fornire l'informativa, non di accettarla, e la casella non è né richiesta né vietata. Si preferisce il link vicino al pulsante. Se la casella c'è (per scelta del cliente o di un componente esistente) si scrive come presa visione ("Ho letto l'informativa privacy."), mai "Accetto" o "Acconsento", e l'informativa dice che la risposta non si basa sul consenso: far credere che la base sia il consenso quando è un'altra è "fundamentally unfair" per l'EDPB (Guidelines 05/2020, par. 122), e un consenso non si ricava dallo stesso gesto con cui si accettano condizioni (par. 81). Una posizione specifica del Garante su queste caselle non è stata trovata.
- Pixel di tracciamento nelle email (per esempio quelli dei servizi di newsletter): per le linee guida del Garante (provvedimento n. 284 del 17/04/2026, adeguamento entro fine ottobre 2026) il monitoraggio delle aperture di ogni destinatario a fini promozionali richiede il consenso, revocabile anche solo per il tracciamento, e va sempre nell'informativa; restano senza consenso le statistiche aggregate con un pixel uguale per tutti i destinatari. Le email del modulo all'impresa non portano pixel.
- La doppia conferma dell'indirizzo (double opt-in) non è imposta da nessuna fonte letta e contrasta con il divieto di email automatiche all'indirizzo scritto nel modulo. Il consenso al marketing resta provato da casella, data e versione dell'informativa; prima del primo invio promozionale conviene che l'indirizzo sia stato usato in uno scambio reale.

## Conservazione dei dati

- Nessuna norma fissa i tempi per un modulo di contatto o per i registri di sicurezza. Valgono la limitazione della conservazione (art. 5.1.e) e il considerando 39 (il titolare stabilisce un termine per la cancellazione o per la verifica periodica); l'informativa indica il periodo o i criteri.
- Ogni dato personale ha una durata dichiarata e rispettata, anche per registri e copie di riserva. Registri, chiavi e limiti scadono e si cancellano da soli; per la casella di posta la cancellazione la fa il cliente con la procedura scritta.
- Termini proposti, da far validare:

  | Dato | Termine proposto | Ancoraggio |
  |---|---|---|
  | Richiesta senza seguito (email, eventuale gestionale dei contatti) | 12 mesi dall'ultimo scambio | due cicli di vendita tipici più una ripresa del contatto (opinione, da adattare al settore) |
  | Richiesta da cui nasce un contratto | 10 anni dall'ultima registrazione dell'affare | per l'imprenditore commerciale il codice civile chiede di conservare per ciascun affare lettere e copie delle lettere spedite per dieci anni (artt. 2214 c.2 e 2220); non vale per il piccolo imprenditore (art. 2214 c.3), per il quale il termine si fissa sugli obblighi fiscali, da far confermare al commercialista |
  | Dati per le email promozionali | fino alla revoca, con verifica dopo 24 mesi senza interazioni | analogia con il Garante 2005 sulle carte fedeltà (12 e 24 mesi; contesto diverso, precedente al GDPR) |
  | Prova del consenso o della revoca | per tutto l'uso, poi quanto serve a difendersi da contestazioni | art. 7.1 GDPR |
  | Registri dei rifiuti pseudonimizzati | 90 giorni | nessun termine ufficiale trovato; i sei mesi minimi del Garante valgono solo per i registri d'accesso degli amministratori di sistema |
  | Chiave HMAC dei registri | rotazione periodica (per esempio mensile) e cancellazione dopo il termine dei registri | pseudonimizzazione |
  | Voci dei limiti di frequenza | la durata della finestra più lunga (al massimo 24 ore) | minimizzazione |
  | Chiavi di idempotenza e token consumati | 48 ore | coprono i nuovi tentativi |
  | Impronte del contenuto | la finestra anti doppione (per esempio 30 minuti) | oltre non servono |
  | Richieste salvate cifrate dopo un invio fallito | fino al recupero, al massimo 30 giorni, poi cancellazione automatica | considerando 39 |
  | Cookie del modulo | la durata del token | tecnico |
  | Preferenze nel browser (tema, avviso) | fino alla cancellazione o alla scadenza dichiarata | tecnico |
  | Registri d'accesso dell'hosting (IP, pagina, user agent) | quanto dichiara l'hosting scelto | da chiedere al fornitore e scrivere |

## Inventario, diritti e violazioni

- Quali dati personali il sistema conserva, e dove, si accerta e si scrive in un inventario: messaggi nella casella di posta e nei suoi inoltri; richieste salvate cifrate e quelle recuperate sul computer del cliente; registri del server web dell'hosting (indirizzi IP); registri del modulo; file dei limiti e delle chiavi di idempotenza; backup dell'hosting; fornitore del servizio di posta.
- Le persone i cui dati passano dal sito sono chi scrive dal modulo e chi è nominato nel suo messaggio. Il conteggio dei contatti non ne contiene, e una prova lo verifica.
- L'indirizzo IP, anche dinamico, è un dato personale per il gestore del sito, che ha mezzi giuridici per far identificare la persona tramite il fornitore d'accesso (Corte di giustizia UE, C-582/14, Breyer, 19/10/2016). Un IP sostituito da un HMAC con chiave segreta è pseudonimizzato e resta dato personale finché la chiave esiste: il GDPR si applica ai registri del modulo. Distrutta la chiave che ruota, i valori vecchi non sono più riconducibili dal titolare; se diventino anonimi in senso pieno non è stato valutato.
- Esportazione e cancellazione si consegnano come procedure scritte nel documento per il cliente. L'esportazione estrae dalla casella e dai registri tutto ciò che riguarda una persona e dice che cosa i registri non contengono. La cancellazione è verificabile e copre ogni voce dell'inventario; la finestra di tempo è dichiarata nell'informativa e comprende la rotazione di registri e backup.
- Alle richieste sui diritti si risponde entro un mese, prorogabile di due con motivazione (art. 12.3). Il Garante ha sanzionato con 1.000 euro la mancata risposta a una richiesta di accesso (provvedimento del 17/04/2026): servono una procedura interna, una persona che la segue e un recapito per i diritti nell'informativa (la PEC è utile qui). Il recapito deve funzionare: il Garante ha sanzionato con 5.000 euro un titolare il cui indirizzo per i diritti non funzionava e i cui contatti sul sito erano inesatti (provvedimento n. 295 del 17/04/2026). Il recapito si prova a ogni pubblicazione e nella manutenzione periodica, con un messaggio di prova.
- Le persone dell'impresa che leggono le richieste sono autorizzate al trattamento per scritto e istruite (art. 29 GDPR e art. 2-quaterdecies c.2 del Codice privacy); la designazione con compiti specifici (c.1) è facoltativa.
- Responsabile della protezione dei dati: per una piccola impresa che non fa monitoraggio sistematico su larga scala né tratta dati particolari su larga scala non è obbligatorio (art. 37.1), e l'informativa può dire che non è designato. Nei settori con dati sanitari o su larga scala si verifica.
- Una violazione dei dati (per esempio dell'archivio delle richieste salvate o dei registri) si notifica al Garante entro 72 ore, salvo rischio improbabile (art. 33.1). Per le imprese con meno di cinque dipendenti il Codice privacy prevede una procedura semplificata disciplinata dal Garante, la cui adozione non è stata verificata. La cifratura con la sola chiave pubblica sul server è una misura che l'art. 32 cita espressamente.
- Il registro dei trattamenti oggi si tiene anche sotto i 250 dipendenti quando il trattamento non è occasionale (art. 30.5), e un modulo di contatto sempre attivo, secondo la lettura della skill, non lo è (Garante, istruzioni dell'8/10/2018). Il regolamento UE "Omnibus IV" ha un testo definitivo (PE-CONS 49/26 del 2/12/2026) che riscrive l'art. 30.5: niente registro sotto i 1.000 dipendenti, salvo per i trattamenti che possono presentare un rischio elevato o che sono attività principali con obbligo del responsabile della protezione dei dati. Vale dal ventesimo giorno dopo la pubblicazione nella Gazzetta ufficiale dell'UE: si verifica la pubblicazione prima di decidere. La valutazione d'impatto si verifica in base all'impresa e ai trattamenti.

## Fornitori e trasferimenti di dati

- Hosting, servizio di invio e ogni altro fornitore che tratta dati del sito (analytics, CDN, chat) lo fanno per conto del titolare: serve un contratto o atto con i contenuti dell'art. 28 par. 3, spesso incorporato nelle condizioni del fornitore (si legge quello del fornitore scelto), e la scelta di fornitori con garanzie sufficienti. I sub-responsabili richiedono un'autorizzazione scritta, specifica o generale (art. 28.2).
- Trasferimenti fuori dall'UE: leciti con una decisione di adeguatezza (art. 45) o con garanzie adeguate come le clausole tipo della Commissione (art. 46.2.c).
- Per gli Stati Uniti la decisione del 10/07/2023 (Data Privacy Framework) copre solo le organizzazioni iscritte nell'elenco degli aderenti: l'iscrizione si controlla sull'elenco ufficiale, non sulla pagina del fornitore. Un'impugnazione della decisione risultava pendente a ottobre 2026 (fonte secondaria): se cadesse servirebbero le clausole tipo. La Nuova Zelanda ha una decisione di adeguatezza (2013/65/UE).
- Anche un fornitore con sede e server nell'UE può avere sub-responsabili fuori dall'UE (rete di distribuzione, assistenza): si legge l'elenco dei sub-responsabili.
- Il Garante nel 2022 (provvedimento del 9/6/2022) ha giudicato illeciti trasferimenti verso un fornitore statunitense senza misure supplementari efficaci, anche perché l'informativa non li descriveva (art. 13.1.f).
- Se un fornitore opera fuori dall'Unione, il titolare registra il paese e la base del trasferimento, con la valutazione d'impatto del trasferimento quando servono le clausole tipo; finché la registrazione manca, i dati non lasciano l'Unione.
- Fra fornitori UE ed extra UE cambia solo la sottosezione dei trasferimenti dell'informativa (tre varianti in [modelli-pagine-legali.md](modelli-pagine-legali.md)). Il nome del servizio di invio sta in un solo punto dei dati del progetto, da cui il build lo porta nell'informativa e nella configurazione del modulo.

## Dati personali durante il lavoro

- I messaggi veri arrivati dal modulo non si copiano sul computer di lavoro; nei materiali e nelle prove non entrano copie di caselle né esportazioni di messaggi.
- Una copia che contiene dati reali (registri o sito precedente scaricati dall'hosting, messaggi catturati nelle prove) sta fuori dal repository, accessibile solo a chi lavora, e si cancella quando una pubblicazione successiva l'ha resa inutile. Come un segreto, un dato reale entrato in un file versionato resta nella storia per sempre.
- I materiali grezzi del cliente (email, allegati, PDF, foto originali) restano sul computer di lavoro e fuori dal repository: nel progetto e sull'hosting entrano solo le versioni pubblicate.
- Un esempio di dati in un documento o in un rapporto ha valori inventati o oscurati, e lo dichiara. Un estratto di dati personali non va oltre le poche righe che servono a capirne la forma, con i valori identificativi oscurati. La forma dei dati del modulo (campi, limiti, formati) si documenta liberamente, il contenuto dei messaggi no.

## Dati obbligatori dell'impresa

Verificando lo stato delle norme alla data:
- **Partita IVA nella home page:** art. 35 del DPR 633/1972 fino al 31 dicembre 2026; dal 1 gennaio 2027 art. 68, comma 1, del Testo unico IVA (D.Lgs. 10/2026). Una sanzione specifica per la partita IVA mancante non è stata trovata.
- **D.Lgs. 70/2003, art. 7:** vale anche per un sito vetrina senza vendite online, perché la legge definisce "servizi della società dell'informazione" le attività economiche svolte in linea e la direttiva 2000/31/CE (considerando 18) vi comprende anche i servizi non pagati dal destinatario, come l'offerta di informazioni o comunicazioni commerciali in linea. Le informazioni vanno rese facilmente accessibili, in modo diretto e permanente, e tenute aggiornate: denominazione, sede legale, recapiti per un contatto rapido compreso l'indirizzo email, numero REA o del Registro imprese, partita IVA, per le attività soggette ad autorizzazione gli estremi dell'autorizzazione e dell'autorità di vigilanza (lett. e), per le professioni regolamentate l'ordine e il numero di iscrizione, il titolo professionale con lo Stato in cui è stato rilasciato, il riferimento alle norme professionali e ai codici di condotta con il modo di consultarli (lett. f), e per i prezzi dei servizi offerti online l'indicazione chiara se comprendono le imposte (lett. h). Sanzione da 103 a 10.000 euro, raddoppiata nei casi gravi o di recidiva (art. 21).
- **Email obbligatoria, telefono facoltativo:** il modulo di contatto non sostituisce l'indirizzo email. La Corte di giustizia chiede, oltre all'email, un secondo canale rapido, che può essere proprio un modulo di richiesta elettronico (C-298/07, 16/10/2008); il telefono serve solo se una persona rimasta senza accesso alla rete chiede un canale non elettronico. Email più modulo bastano, se alle richieste del modulo si risponde davvero in breve tempo.
- **Società:** art. 2250 c.c., negli atti e nella corrispondenza sede, ufficio e numero del Registro imprese; per le società di capitali anche il capitale versato come risulta dall'ultimo bilancio e, se c'è, lo stato di liquidazione; per S.p.A. e S.r.l. con socio unico, va detto. Per S.p.A., S.a.p.a. e S.r.l. l'ultimo comma estende questi dati al sito; per le società di persone il sito non è nominato e i dati vi arrivano per l'art. 7 del D.Lgs. 70/2003. Sanzione (art. 2630 c.c.): da 103 a 1.032 euro.
- Dettagli che si sbagliano nelle società:
  - la denominazione di una S.r.l. contiene la forma (art. 2463 c.2 n.2 c.c.): sul sito si scrive come nell'atto costitutivo, mai con il solo nome commerciale;
  - il capitale è la somma effettivamente versata risultante dall'ultimo bilancio; "i.v." solo se è versato per intero; un "capitale iniziale" di un piano d'impresa non è il capitale sociale;
  - l'art. 7 del D.Lgs. 70/2003 chiede il numero REA o quello del Registro imprese, ma l'art. 2250 c.c. chiede comunque ufficio e numero del Registro: si pubblicano entrambi;
  - che codice fiscale e numero del Registro coincidano non è stabilito dalle norme lette (il DPR 581/1995, art. 11 c.9, chiede il codice fiscale oltre al numero di iscrizione): si fondono in un'unica voce solo se una visura lo conferma.
- **Impresa individuale:** nome del titolare o ditta, sede, partita IVA, email, eventuale numero REA. Il codice fiscale del titolare è un dato personale: si pubblica solo se una norma lo impone, verificata alla data, o con il consenso scritto della persona, e sta nell'inventario dei dati personali.
- **Startup innovativa:** l'impresa iscritta nella sezione speciale del Registro assicura l'accesso alle informazioni della sezione dalla home page del sito (D.L. 179/2012, art. 25 c.11, versione in vigore dal 18/12/2024): serve un link o un testo nella home. Per la società benefit la relazione annuale sul perseguimento del beneficio comune si pubblica nel sito internet della società (L. 208/2015, comma 383): serve una pagina o un link raggiungibile; dichiararsi società benefit senza perseguire il beneficio comune è pubblicità ingannevole (comma 384).
- **Più imprese sotto un marchio comune:** si verifica quali partite IVA e quali dati compaiono nel piè di pagina, chi è titolare del sito e del trattamento dei dati, e se serve un accordo scritto fra le imprese per l'uso del marchio.
- **Dove vanno:** tutti nella riga legale del piè di pagina di ogni pagina, in chiaro, mai dietro un link. Per una società di capitali con i dati veri la riga misura circa 130-175 caratteri: va a capo su più righe e si prova a 320 px e allo zoom del 200%. L'alternativa (solo denominazione, città e partita IVA nella riga, il resto nell'informativa) rispetta l'obbligo della partita IVA ma è più debole per l'art. 7 del D.Lgs. 70/2003, perché i dati finirebbero dietro un link chiamato "Informativa privacy". Schemi della riga per ogni forma giuridica in [modelli-pagine-legali.md](modelli-pagine-legali.md).
- **PEC:** società e imprese individuali devono avere un domicilio digitale (di solito una PEC) iscritto nel Registro imprese (D.L. 185/2008, art. 16 c.6; D.L. 179/2012, art. 5); nessuna delle norme lette (art. 2250 c.c., art. 35 DPR 633/1972, art. 7 D.Lgs. 70/2003) impone di pubblicare PEC, telefono, codice fiscale o profili social. La PEC è utile nell'informativa come recapito per i diritti.
- **Niente link alla piattaforma europea ODR:** il regolamento (UE) 524/2013 che lo imponeva è abrogato e la piattaforma è chiusa dal 20 luglio 2025 (Regolamento (UE) 2024/3228): un link residuo si toglie.
- **Organismo ADR:** se l'impresa si è impegnata a ricorrere a un organismo di risoluzione alternativa delle controversie con i consumatori, lo indica con l'indirizzo del suo sito "in modo chiaro, comprensibile e facilmente accessibile" sul sito (Codice del consumo, art. 141-sexies c.1-2); si chiede al cliente se ha preso quell'impegno.
- Prima dei testi si compila una tabella dei contenuti obbligatori, ognuno con la norma e il componente della pagina che lo ospita (riga legale del piè di pagina, nota dei prezzi, informativa, caselle del modulo, cookie policy, data o versione dell'informativa).

## Pubblicità corretta

- I testi del sito sono pubblicità (qualsiasi messaggio diffuso nell'esercizio di un'attività per promuovere servizi) e devono essere palesi, veritieri e corretti (D.Lgs. 145/2007). L'AGCM può chiedere prove sull'esattezza dei dati di fatto e, se la prova manca o è insufficiente, i dati si considerano inesatti.
- Codice del consumo (artt. 20-27) e D.Lgs. 145/2007: niente affermazioni non vere o non dimostrabili (primo, migliore, garantito, certificato, esperienza ventennale) senza prova.
- Ogni cifra pubblicata (statistiche di mercato, quote, tempi) ha nei documenti di lavoro la fonte, l'anno e il perimetro esatto, e non fa credere di essere un risultato dell'impresa.
- Identità, capacità, premi, riconoscimenti, certificazioni e partnership sono elementi di valutazione dell'ingannevolezza: compaiono solo se esistono. Verso i consumatori sono in ogni caso ingannevoli le recensioni false o i falsi apprezzamenti (Codice del consumo, art. 23, c. 1, lett. bb-quater) e l'esibizione di un marchio di fiducia o di qualità senza autorizzazione (lett. b): niente testimonianze, loghi di clienti, casi, numeri di risultato, partnership o marchi senza prova.
- Altre affermazioni da provare prima di pubblicarle: ® o "marchio registrato" solo dopo il deposito; qualifiche giuridiche (startup innovativa, PMI innovativa, società benefit) solo se ottenute; partnership, adesioni ad associazioni e programmi solo se attivi; conformità a standard (accessibilità, sicurezza) solo nella misura documentata (per esempio "verifica di base dell'accessibilità", non "conforme WCAG" se la conformità non è verificata).
- Un esempio numerico (risparmio, ore recuperate, ritorno dell'investimento) si presenta come calcolo con le ipotesi scritte accanto ("con 20 richieste al giorno e 5 minuti ciascuna..."), con i valori da sostituire con quelli di chi legge, mai come risultato ottenuto da clienti. Sono risultati che si possono ottenere e vanno provati da chi li pubblica (D.Lgs. 145/2007, art. 3 c.1 e art. 8 c.5): una percentuale di risultato richiede una misura su un cliente vero e il consenso a citarla.
- Stime, simulazioni o calcoli mostrati nella pagina: il testo vicino ai numeri e le eventuali condizioni d'uso dicono che sono stime e non promesse, con il metodo e i limiti; nei rapporti con i consumatori le clausole non escludono i diritti inderogabili (per esempio il foro del consumatore).
- Incentivi e agevolazioni (crediti d'imposta, contributi) si citano solo dopo che un professionista ne ha verificato l'ammissibilità per quell'offerta: le fonti in rete si contraddicono e cambiano con l'anno.
- Verso i consumatori, regole del Codice del consumo che una landing può toccare: se si annuncia uno sconto, il prezzo precedente indicato è il più basso praticato nei 30 giorni prima della riduzione (art. 17-bis, in vigore dal 2 aprile 2023); niente asserzioni ambientali generiche ("green", "ecologico", "sostenibile") se l'impresa non può dimostrare un'eccellenza riconosciuta delle prestazioni ambientali; niente etichette di sostenibilità che non vengono da un sistema di certificazione o da un'autorità pubblica; niente asserzioni sull'intera impresa quando riguardano un solo aspetto; niente "neutrale" o "a impatto ridotto" sulle emissioni grazie a compensazioni (art. 23, lett. b-bis, d-bis, d-ter e d-quater, dal 27 settembre 2026, D.Lgs. 30/2026); niente requisiti di legge comuni a tutti presentati come tratto distintivo dell'offerta (lett. l-bis), né diritti che la legge dà già ai consumatori, come la garanzia legale di conformità, presentati come caratteristica propria dell'offerta (lett. l).
- Se la pagina porta a preventivi o contratti con consumatori, si verificano le regole del Codice del consumo su informazioni precontrattuali, preventivi, contratti conclusi fuori dai locali commerciali e diritto di recesso con le sue eccezioni (per esempio le riparazioni urgenti chieste dal consumatore), e le garanzie proprie del tipo di contratto (per esempio la garanzia per vizi nell'appalto, artt. 1667-1669 c.c.).
- Sanzioni e tutele: verso i consumatori l'AGCM vieta le pratiche commerciali scorrette con una sanzione da 5.000 a 10.000.000 euro (Codice del consumo, art. 27 c.9); la pubblicità ingannevole o comparativa illecita verso le imprese con una sanzione da 5.000 a 500.000 euro (D.Lgs. 145/2007, art. 8 c.9); resta la tutela dei concorrenti davanti al giudice per concorrenza sleale (art. 2598 c.c.). Per le microimprese la tutela contro pubblicità ingannevole e comparativa illecita è assicurata in via esclusiva dal D.Lgs. 145/2007; le altre pratiche scorrette verso di loro ricadono nel Codice del consumo.

## Prezzi, garanzie e confronti

- La pubblicità si valuta anche sul prezzo, sul modo in cui è calcolato e sulle condizioni di fornitura. Accanto a ogni prezzo: se comprende le imposte (D.Lgs. 70/2003, art. 7 lett. h), se è a prezzo fisso o a canone, che cosa è escluso. Un prezzo senza perimetro (che cosa include, che cosa esclude, condizioni come "dopo il sopralluogo") può ingannare.
- Verso i consumatori il prezzo è comprensivo delle imposte e di ogni costo negli inviti all'acquisto (Codice del consumo, art. 22 c.4 lett. c). Un'offerta rivolta solo a imprese e professionisti si dichiara come tale e può indicare "IVA esclusa" (o la formula del regime fiscale del cliente, per esempio "senza IVA" per un regime forfettario).
- Lo stesso prezzo, con la stessa indicazione dell'IVA, compare identico in testo, tabelle, domande frequenti, JSON-LD (`PriceSpecification` con `valueAddedTaxIncluded`) e `llms.txt`.
- Sconti e promozioni si pubblicano con condizioni, numero di posti se limitato e termine.
- "Garanzia", "garantito" e simili solo con la precisazione del contenuto e delle modalità della garanzia (D.Lgs. 145/2007, art. 5 c.2), con durata ed esclusioni; se lo spazio è poco, con un rinvio esplicito a un testo facilmente raggiungibile. Se la parola compare in un titolo o in una scheda, il dettaglio sta nello stesso componente o in una domanda frequente collegata. Impegni scritti in un contratto non ancora firmato si presentano come condizioni del contratto offerto.
- Confronti: è comparativa ogni pubblicità che identifica in modo esplicito o implicito un concorrente, ed è lecita solo se confronta servizi con gli stessi scopi su caratteristiche essenziali, pertinenti, verificabili e rappresentative, senza confusione, discredito o sfruttamento della notorietà altrui (D.Lgs. 145/2007, art. 2 lett. d e art. 4). Per impostazione la pagina non nomina concorrenti, non li rende riconoscibili e non pubblica classifiche del settore (per esempio "i migliori dentisti di Bergamo" con l'impresa al primo posto). Un confronto con categorie generiche (libero professionista, agenzia, catena) non identifica un concorrente ma resta soggetto al divieto di ingannevolezza: ogni dato è dimostrabile.

## Recensioni, immagini e persone

- Recensioni: vietato pubblicarle false, comprarle, scriverle in proprio o selezionarle presentandole come complete; se si mostrano recensioni bisogna dire se e come si verifica che vengano da clienti veri.
- Immagini stock o generate con l'AI: mai presentate come lavori, clienti, dipendenti o luoghi dell'impresa; testi alternativi e didascalie onesti.
- Ritratti: il ritratto di una persona non si espone, riproduce o mette in commercio senza il suo consenso (L. 633/1941, art. 96 c.1). Anche per titolari e dipendenti si raccoglie un consenso scritto di ciascuno alla pubblicazione di foto, nome, ruolo e profili collegati, che vale anche come base per il trattamento dei loro dati.

## Intelligenza artificiale

Obblighi di trasparenza dell'AI Act (Regolamento (UE) 2024/1689, modificato dal Regolamento (UE) 2026/1744; art. 50, che si applica dal 2 agosto 2026; stato verificato al 13/10/2026):
- una chat o un assistente nella pagina dice alle persone che parlano con un sistema di intelligenza artificiale, salvo che sia evidente; in un lavoro su commissione chi mette in servizio con il proprio marchio una chat è "fornitore" ai sensi del regolamento;
- i testi generati o modificati con l'AI e pubblicati per informare il pubblico su questioni di interesse pubblico si dichiarano, salvo una revisione umana o un controllo editoriale con una persona che ne ha la responsabilità editoriale; per i testi della pagina si verifica caso per caso se rientrano; i contenuti pubblicati prima del 2 agosto 2026 non si etichettano a ritroso, e la Commissione ha pubblicato il 10/6/2026 un codice di buone pratiche sulla marcatura e l'etichettatura;
- i deep fake si dichiarano; in un'opera evidentemente artistica, creativa, satirica o di finzione basta segnalarne l'esistenza in un modo che non ne ostacoli la fruizione (art. 50.4); per un'immagine realistica generata si verifica caso per caso se serve un'indicazione e in che forma;
- i professionisti intellettuali comunicano al cliente i sistemi di AI che usano, "con linguaggio chiaro, semplice ed esaustivo" (L. 132/2025, art. 13 c.2): non riguarda il sito in sé, ma una pagina che descrive il metodo di lavoro non deve contraddirlo.

## Accessibilità: quando è un obbligo

- **European Accessibility Act** (Direttiva UE 2019/882, in Italia D.Lgs. 82/2022, obblighi dal 28 giugno 2025): riguarda servizi elencati, fra cui il commercio elettronico verso i consumatori, i servizi bancari, i trasporti, gli e-book. Il commercio elettronico è il servizio fornito su richiesta individuale di un consumatore per concludere un contratto di consumo: un sito che non conclude contratti online o si rivolge solo a imprese non lo è. L'esenzione delle microimprese che forniscono servizi (meno di 10 occupati e fatturato o bilancio annuo fino a 2 milioni di euro) è un secondo motivo indipendente. Si verificano entrambi e si scrivono.
- **Legge Stanca** (L. 4/2004, modificata dal DL 76/2020): pubbliche amministrazioni, enti pubblici economici, concessionari privati di servizi pubblici, aziende di trasporto e telecomunicazioni a prevalente capitale pubblico, organismi di diritto pubblico e gli altri soggetti dell'art. 3 c.1, grandi imprese private con fatturato medio oltre 500 milioni di euro negli ultimi tre anni (art. 3 c.1-bis, per i servizi al pubblico tramite sito o app), e "tutti i soggetti che usufruiscono di contributi pubblici o agevolazioni per l'erogazione dei propri servizi tramite sistemi informativi o internet" (art. 3 c.1). Per i soggetti obbligati serve la dichiarazione di accessibilità, che AgID vuole nel piè di pagina con un link apposito.
- Sito pagato con un contributo pubblico: una lettura letterale dell'art. 3 c.1 può portare l'obbligo della dichiarazione. La pagina AgID sui privati (aggiornata il 29/05/2023) non tratta il caso e nessuna interpretazione ufficiale è stata trovata: si chiede al cliente se il sito è finanziato, si prevede il link nel piè di pagina e la decisione la prende un professionista.
- Lo standard tecnico armonizzato citato oggi è EN 301 549 v3.2.1, che rimanda a WCAG 2.1 AA. ETSI ha pubblicato il 2/9/2026 la versione 4.1.1, fondata su WCAG 2.2 AA: dà presunzione di conformità solo quando è citata nella Gazzetta ufficiale dell'UE, da verificare alla data. WCAG 2.2 AA comprende i criteri di WCAG 2.1 AA, salvo 4.1.1 che è stato eliminato, e ne aggiunge altri: è l'obiettivo consigliato.
- Quando la legge non lo impone, l'accessibilità resta un obiettivo di qualità: non la si presenta come obbligo e non si usa il modello della dichiarazione dei soggetti obbligati. Se il cliente lo vuole, una pagina "Accessibilità" volontaria, collegata dal piè di pagina, dice in parole e non in sigle il livello raggiunto, come lo si verifica, che cosa resta sotto il livello, dove la verifica si ferma e come segnalare una barriera, senza dichiarare una conformità che nessuno ha verificato. Schemi della dichiarazione e della pagina volontaria in [modelli-pagine-legali.md](modelli-pagine-legali.md).

## Revisione di un professionista

Un elenco unico nella risposta finale, ogni voce con il punto esatto della pagina in cui intervenire:
1. testo finale di informativa e cookie policy, con la variante sui trasferimenti del servizio di invio e dell'hosting scelti, i loro accordi art. 28, gli elenchi dei sub-responsabili e la presenza nell'elenco ufficiale del Data Privacy Framework;
2. base giuridica per le richieste di chi scrive per conto di un'impresa e valutazione scritta del legittimo interesse per sicurezza e registri;
3. tempi di conservazione e procedura di cancellazione;
4. formulazione della presa visione e del consenso al marketing, prova del consenso, gestione della revoca e dell'opposizione;
5. dati societari definitivi nella riga legale (forma della denominazione, capitale versato, coincidenza fra codice fiscale e numero del Registro);
6. revisione pubblicitaria dei testi finali: cifre, prezzi, parola "garanzia", confronti;
7. applicabilità della legge Stanca se il sito è finanziato con contributi pubblici;
8. registro dei trattamenti, designazione delle persone autorizzate, procedura per le violazioni;
9. consensi scritti per foto e dati delle persone, licenze dei caratteri e delle immagini;
10. obblighi legati a status particolari (startup innovativa, società benefit);
11. strumento di misura delle visite e CDN davanti al dominio: informativa, cookie che impostano, trasferimenti.

Punti rimasti aperti nelle fonti primarie lette, da segnare come da accertare se il progetto li tocca: sanzione specifica per la partita IVA mancante nella home page; cookie impostati da un CDN o firewall davanti al dominio; posizione del Garante sulla casella di presa visione; stato della notifica semplificata delle violazioni sotto i cinque dipendenti.
