# Fonti e automazione

Lo studio usa ogni fonte che l'ambiente offre e chiede alle persone solo ciò che nessuno strumento può dare. Questo file dice che cosa Claude raccoglie da solo, che cosa si aggiunge con le ricerche fatte dalla persona, con le chiavi API o con i dati del cliente, come si scopre all'avvio che cosa c'è, come si guida in parole semplici chi deve fornire il resto e come si ripete lo studio dopo la pubblicazione. Come si analizzano i dati raccolti è in [studio-e-proposte.md](studio-e-proposte.md).

## Indice
- Quattro livelli di fonti
- Controllo all'avvio
- Guide per chi fornisce i dati
- Ricerche fatte dalla persona
- Domande agli assistenti AI
- Recensioni da raccogliere
- Lavoro fuori rete
- Condizioni d'uso, costi e dati personali
- Controllo periodico

## Quattro livelli di fonti

Ogni livello si somma al precedente. Lo studio procede con i livelli che ci sono e scrive che cosa resta "non osservato" per quelli che mancano.

- **Livello 0, Claude da solo**, con la ricerca web e la lettura di pagine pubbliche:
  - suggerimenti di ricerca di Google e di Bing, con lo script `suggerimenti.py`;
  - pagine dei risultati di Bing o di Brave lette come testo ([studio-e-proposte.md](studio-e-proposte.md), sezione "Limiti degli strumenti di ricerca");
  - pagine, listini e profili pubblici dei concorrenti, scaricati e misurati;
  - forum, Reddit, gruppi e commenti pubblici, per il lessico e le obiezioni;
  - recensioni su piattaforme che ne permettono la lettura automatica;
  - fonti primarie: norme, statistiche, documentazione dei motori.

  Non dà: volumi di ricerca, ciò che Google mostra nella pagina dei risultati (domande correlate, AI Overview, AI Mode, riquadro locale), le recensioni delle schede Google, le ricerche che gli assistenti fanno per rispondere.
- **Livello 1, la persona davanti al browser:** fa le ricerche su Google e le domande nelle app degli assistenti con l'elenco preparato da Claude e salva ciò che vede (sezione "Ricerche fatte dalla persona"), copia le recensioni delle schede Google dei concorrenti (sezione "Recensioni da raccogliere"), fa il lavoro fuori rete (sezione "Lavoro fuori rete"). Le catture fatte dalla persona con strumenti propri, come un'estensione del browser che registra le domande correlate o le ricerche di AI Mode, si leggono come dati forniti da lei, con la data e il modo in cui sono state raccolte.
- **Livello 2, chiavi API**, a pagamento e con il consenso di chi paga (sezione "Condizioni d'uso, costi e dati personali"):
  - le domande agli assistenti poste alle API di OpenAI e di Claude con lo script `campiona-ai.py`, che restituisce le ricerche fatte per rispondere, le fonti e i marchi nominati;
  - volumi e difficoltà delle parole chiave da uno strumento con dati di ricerca (lo strumento di pianificazione delle parole chiave di Google Ads o un servizio a pagamento), con il nome e la data;
  - le pagine dei risultati di Google con le loro funzioni, da un fornitore di dati a pagamento, se chi usa la skill ne ha uno e ne accetta le condizioni.
- **Livello 3, dati del cliente:** Search Console (query vere con impressioni e clic, rapporto "Generative AI performance"), Bing Webmaster Tools (rapporto "AI Performance", con un campione delle ricerche con cui i sistemi di Bing hanno recuperato le pagine del sito), statistiche del sito, scheda Google (le ricerche con cui le persone la trovano), registro dei contatti o CRM, le richieste ricevute, le recensioni proprie, le trattative perse. Esiste solo per un'attività già in rete o già avviata: per una nuova si scrive "livello 3 vuoto", e il peso passa agli altri.

## Controllo all'avvio

Prima dello studio si accerta, senza chiedere niente a nessuno:
- che cosa si può fare per la grafica: `python3 SKILL_DIR/script/ambiente.py` prova browser, calcolo delle scene 3D, strumenti per i caratteri, Node, registro npm e archivio di foto libere, e per ogni voce che manca dà il rimedio. La sua ultima riga si riporta a chi ha chiesto il lavoro, insieme al modello e all'impegno con cui si lavora se sono sotto il massimo disponibile, perché sulla grafica si vede; intanto si prosegue con l'alternativa che lo script indica;
- quali strumenti offre l'ambiente: ricerca web e lettura delle pagine; un browser per le pagine costruite con JavaScript (quello trovato da `ambiente.py`, Playwright, o l'estensione Claude in Chrome nel browser della persona); Python 3 per gli script, con una richiesta di prova verso la rete;
- se le variabili `OPENAI_API_KEY` e `ANTHROPIC_API_KEY` esistono, senza leggerne né stamparne il valore (`[ -n "${OPENAI_API_KEY:-}" ] && echo presente`);
- quali file sono già nella cartella dei materiali ([metodo-di-lavoro.md](metodo-di-lavoro.md), sezione "Fatti, fonti e marcatori"): esportazioni di Search Console, statistiche, CRM, recensioni, catture del browser, foto dei materiali fuori rete.

Ne esce il registro delle fonti, in testa al documento dello studio: una tabella Fonte | Livello | Stato (disponibile, mancante, rifiutata, non pertinente) | Che cosa dà | Che cosa si perde senza.

Subito dopo, nella risposta a chi usa la skill, va la nota sulle fonti (modello in [modelli.md](modelli.md), sezione "Nota sulle fonti"):
- che cosa Claude sta già facendo con le fonti disponibili;
- per ogni fonte mancante, in ordine di guadagno per lo studio rispetto alla fatica: che cosa aggiungerebbe, quanto costa in tempo o in denaro e come si fornisce, in tre passi;
- le fonti che dipendono da chi usa la skill (chiavi API, ricerche nel browser, lavoro fuori rete) si chiedono nella nota; quelle che dipendono dal cliente (Search Console, statistiche, CRM, richieste ricevute) entrano nel questionario ([modelli.md](modelli.md), sezione "Questionario per il cliente").

La nota non ferma il lavoro: lo studio parte con le fonti che ci sono. Una fonte che arriva dopo riapre il filone che ne dipende, che si aggiorna e si dichiara aggiornato con la data.

## Guide per chi fornisce i dati

Ogni guida è scritta per chi non conosce lo strumento:
- un passo per riga, con il nome dei pulsanti come compare sullo schermo quando è stato verificato alla data, altrimenti con ciò che si cerca sullo schermo;
- che cosa mandare, in che formato, e che cosa togliere prima;
- se la persona non ha l'accesso, chi di solito ce l'ha (il tecnico, l'agenzia, chi ha creato il sito) e come lo concede senza dare la password: questi strumenti permettono di aggiungere un utente con il suo indirizzo email.

Che cosa si chiede, fonte per fonte:
- **Search Console:** il rapporto sulle prestazioni della ricerca con il periodo più lungo disponibile, 16 mesi, esportato una volta per le query e una per le pagine; poi il rapporto "Generative AI performance". L'interfaccia esporta solo le prime righe: per un sito con molte query si chiede l'accesso in lettura.
- **Bing Webmaster Tools:** il rapporto "AI Performance", con le citazioni per pagina e il campione delle ricerche, esportato o copiato.
- **Statistiche del sito:** visite e contatti per pagina e per provenienza negli ultimi 12 mesi, in forma aggregata.
- **Scheda Google Business Profile:** dal rendimento della scheda, le ricerche con cui le persone l'hanno trovata e le azioni (chiamate, indicazioni stradali, visite al sito), in schermata o in esportazione.
- **Registro dei contatti o CRM:** un'esportazione con data, servizio richiesto, provenienza, valore ed esito di ogni richiesta, senza le colonne con nomi, telefoni, email e indirizzi, tolte da chi esporta.
- **Richieste ricevute:** le ultime 30-50 richieste (email, messaggi, appunti delle telefonate, domande arrivate ai commerciali), copiate in un file di testo con nomi, numeri e indirizzi sostituiti da `[NOME]`, `[TELEFONO]`, `[INDIRIZZO]`: servono le parole, non le persone.
- **Trattative perse:** le ultime cinque, una riga ciascuna, con a chi sono andate e perché.
- **Volumi delle parole chiave:** nello strumento di pianificazione delle parole chiave di Google Ads si sceglie la funzione che dà i volumi per un elenco, si incolla l'elenco preparato da Claude, si impostano Italia e italiano e si scarica il file. Senza campagne attive lo strumento mostra fasce di volume, che restano fasce.
- **Chiavi API:** si creano nel pannello del fornitore, con un tetto di spesa se il pannello lo permette. La persona scrive la chiave da sé, in una variabile d'ambiente del proprio terminale prima di avviare Claude o in un file di configurazione fuori dal repository, mai in un messaggio: chi legge una chiave può spendere al posto suo.

## Ricerche fatte dalla persona

Le pagine dei risultati di Google, AI Mode e le app degli assistenti non si leggono con strumenti automatici (sezione "Condizioni d'uso, costi e dati personali"): le legge la persona, con un lavoro preparato da Claude e limitato a un'ora.
- Claude prepara l'elenco numerato (modello in [modelli.md](modelli.md), sezione "Elenco delle ricerche da fare"): la ricerca o la domanda esatta, dove farla (Google, AI Mode, ChatGPT, Gemini, Copilot, Perplexity), che cosa aprire prima di salvare, il nome del file. Da 10 a 30 ricerche su Google, scelte fra le query del filone dei risultati ([studio-e-proposte.md](studio-e-proposte.md), sezione "Lettura delle pagine dei risultati"), e da 5 a 10 domande nelle app, scelte fra le più importanti del pannello.
- Le istruzioni per la persona, in parole semplici:
  - sempre lo stesso browser, con l'accesso all'account Google: in Italia AI Overviews si vede solo da maggiorenni con l'accesso ([seo-geo-e-locale.md](seo-geo-e-locale.md), sezione "GEO: essere citati dalle risposte AI");
  - per un'attività locale si cerca dalla città del cliente; da lontano si aggiunge la città alla ricerca;
  - su Google, prima di salvare, si apre "Mostra altro" della risposta AI, se c'è, e si aprono le prime quattro domande di "Le persone chiedono anche", che ne fanno comparire altre; poi si salva la pagina in PDF con la stampa del browser;
  - in AI Mode e nelle app si apre una conversazione nuova per ogni domanda, si copia la risposta con le fonti e con le domande suggerite in fondo e la si incolla in un file di testo, oppure si salva in PDF;
  - ogni file porta il numero della ricerca e la data, per esempio `07_2026-12-17.pdf`;
  - le tre ricerche più importanti si ripetono un altro giorno, perché le risposte AI cambiano a ogni esecuzione.
- Claude legge i file e li registra come fonti con data, ora, città, account (sì o no) e strumento. Ogni dato è "misurato" su quella lettura; una sola lettura di una risposta AI è un campione di uno, e lo si scrive.

## Domande agli assistenti AI

Il pannello di domande nasce dallo studio della domanda ([studio-e-proposte.md](studio-e-proposte.md), sezione "Domande agli assistenti AI") e resta uguale fra lo studio e i controlli periodici, così i numeri si confrontano. Si raccoglie per due vie, che non si sommano fra loro:
- **API, con `campiona-ai.py`:** ogni domanda a ogni motore disponibile, almeno tre volte e cinque per le domande che decidono una scelta, con la città e il paese del pubblico. Il nome del modello si legge alla data sulla documentazione del fornitore e si scrive nel documento. Prima si lancia lo script senza `--esegui`, che stampa il piano dei costi.
- **App, dalla persona** (sezione "Ricerche fatte dalla persona"): ChatGPT, Gemini, AI Mode, Copilot e Perplexity, per le domande più importanti, con risposta, fonti e domande suggerite.

Che cosa restituiscono le API, secondo la documentazione dei fornitori letta a dicembre 2026:
- OpenAI, strumento `web_search` dell'API Responses: le azioni di ricerca, con le query "di solito, ma non sempre", le fonti consultate e le citazioni nel testo;
- Claude, strumento `web_search` dell'API Messages: ogni ricerca con la sua query, i risultati e le citazioni nel testo;
- Gemini restituisce solo le query legate alle fonti citate, e le sue condizioni sulla ricerca con Google vietano di raccogliere e analizzare le risposte: non si usa per lo studio.

Che cosa se ne ricava, con il grado di [studio-e-proposte.md](studio-e-proposte.md), sezione "Forma dei documenti di studio":
- le ricerche che l'assistente fa per rispondere, cioè la parte osservabile della scomposizione della domanda in più ricerche (query fan-out), con la frequenza: "in 4 risposte su 6" è misurato, che le app facciano le stesse ricerche è un'ipotesi;
- i marchi nominati, con la quota di risposte che nominano ciascuno, per motore: è la presenza nelle risposte;
- le fonti citate, per dominio: i siti terzi su cui l'assistente si appoggia, dove una menzione vera dell'impresa conterebbe;
- il punto di partenza per il controllo periodico.

Limiti, scritti nel documento ogni volta:
- le risposte delle API non sono quelle delle app: modello, istruzioni, personalizzazione e luogo cambiano;
- le ricerche di un assistente non sono le domande delle persone e non hanno un volume;
- gli assistenti non restituiscono tutte le ricerche intermedie;
- tre ripetizioni sono un campione: una risposta su tre di differenza non è un cambiamento;
- un modello sostituito dal fornitore rende i confronti nel tempo non omogenei, e lo si scrive accanto ai numeri.

Una lista di ricerche ottenuta chiedendo a un modello di immaginarle, senza ricerca web, è un'ipotesi: allarga i semi e vale solo se la ritrovano i suggerimenti, le domande correlate o le ricerche restituite dalle API.

## Recensioni da raccogliere

- **Quali:** quelle dell'impresa e dei concorrenti del primo e del secondo elenco ([studio-e-proposte.md](studio-e-proposte.md), sezione "Concorrenza"), sulla scheda Google e sulle piattaforme del settore; per ciascuno tutte quelle degli ultimi 12 mesi, o le ultime 50 se sono di più, comprese le negative.
- **Piattaforme che permettono la lettura automatica**, controllati robots.txt e condizioni alla data: le legge Claude.
- **Schede Google:** le copia la persona. Sulla scheda del concorrente si apre l'elenco delle recensioni, le si ordina dalla più recente, si scorre fino a un anno prima, si seleziona il testo e lo si incolla in un file di testo con il nome del concorrente; circa dieci minuti per scheda.
- **Recensioni dell'impresa:** dal pannello della sua scheda o nello stesso modo.
- Alla lettura si tengono testo, voto, data e piattaforma. Il nome di chi ha scritto non si conserva e non entra in nessun documento: serve che cosa dice, non chi lo dice. L'analisi è in [studio-e-proposte.md](studio-e-proposte.md), sezione "Recensioni".

## Lavoro fuori rete

Una parte della concorrenza non è in rete, o lo è poco: vetrine, insegne, brochure, listini, fiere, preventivi, telefonate, tempi di risposta. Claude non contatta mai imprese, concorrenti o persone ([SKILL.md](../SKILL.md), regola 8): prepara il lavoro e legge ciò che la persona riporta.
- **Dal cliente e dai suoi commerciali:** a chi sono andate le ultime trattative perse e perché; i preventivi dei concorrenti che i clienti hanno mostrato, senza i dati di chi li ha ricevuti; i materiali raccolti a fiere ed eventi.
- **Dalla persona, se vuole farlo:** foto di vetrine, insegne, mezzi, brochure e listini dei concorrenti principali; una telefonata o un'email come le farebbe un potenziale cliente, con la scheda pronta (modello in [modelli.md](modelli.md), sezione "Scheda per il lavoro fuori rete").
- **Regole della telefonata e dell'email**, scritte anche nella scheda: si fanno solo le domande che qualunque cliente fa (prezzo, tempi, come si procede, che cosa è incluso); non si danno dati falsi, non si prenota e non si prende impegno; non si registra; gli appunti si scrivono subito dopo. Chi non vuole presentarsi raccoglie gli stessi dati dai preventivi che i clienti del cliente hanno già ricevuto.
- **Che cosa si annota:** come rispondono (dopo quanti squilli, dopo quante ore all'email), che cosa promettono e con quali prove, come spiegano il prezzo, che parole usano, a che cosa non sanno rispondere. È un'osservazione con la data, con il grado "misurato, un'osservazione".

## Condizioni d'uso, costi e dati personali

Condizioni lette a dicembre 2026, da rileggere prima di usare uno strumento nuovo o dopo un loro aggiornamento:
- i termini di servizio di Google, in vigore dal 30 luglio 2026, escludono i "mezzi automatizzati" che violano il robots.txt, e il robots.txt di `www.google.com` esclude `/search` e `/maps?`: i risultati e le schede di Google non si leggono con un browser automatico, nemmeno con quello della persona guidato da Claude;
- i termini d'uso di OpenAI, in vigore dal 1° gennaio 2026, vietano di estrarre dati o risposte dai suoi servizi "automatically or programmatically": l'app ChatGPT la usa la persona, l'API si usa con lo script;
- le condizioni dell'API Gemini sulla ricerca con Google vietano di conservare, analizzare o raccogliere in modo automatico risposte e link;
- i completamenti di Google (`suggestqueries.google.com`, senza robots.txt alla data) e di Bing si leggono con le regole dello studio: almeno un secondo fra due richieste e poche centinaia di richieste in tutto ([studio-e-proposte.md](studio-e-proposte.md), sezione "Parole chiave");
- le foto libere si cercano con `immagini.py`, che rispetta le condizioni delle due fonti: la WordPress Photo Directory pubblica solo foto CC0, a piena risoluzione e con un'API senza chiave; Openverse senza registrazione concede dieci ricerche al giorno (intestazioni della risposta lette il 28/12/2026) e indicizza anche fonti che consegnano copie ridotte, che lo script esclude. Unsplash, Pexels e Pixabay chiedono una chiave: si usano solo se chi chiede il lavoro ne ha una. CC0 e CC BY permettono uso commerciale e modifiche, ma non danno il consenso delle persone ritratte né i diritti su marchi e opere visibili: quelle foto si scartano;
- un browser automatico, o l'estensione Claude in Chrome, si usa solo dove robots.txt e condizioni permettono di leggere così, per esempio sulle pagine dei concorrenti costruite con JavaScript; le verifiche anti bot non si aggirano.

Costi:
- Prima di ogni raccolta a pagamento si mostra a chi paga il piano dello script (chiamate e ricerche massime per motore), il prezzo letto alla data sulla pagina del fornitore e la stima; si parte solo con il suo sì ([SKILL.md](../SKILL.md), regola 8).
- A dicembre 2026 la ricerca web costa 10 dollari ogni 1.000 ricerche sia nell'API di OpenAI sia in quella di Claude, più i token delle pagine lette. Un pannello di 20 domande, posto 3 volte a 2 motori, fa 120 chiamate e al massimo 600 ricerche: al massimo 6 dollari di ricerche, più i token.

Dati personali ([SKILL.md](../SKILL.md), regola 9):
- nelle domande agli assistenti e nelle ricerche entrano solo domande di mercato, mai nomi di clienti, dati interni o documenti del cliente;
- ciò che arriva con dati di persone (CRM, recensioni, richieste) si riceve già ripulito; se contiene ancora nomi o recapiti, Claude li sostituisce con segnaposto prima di usarlo e lo dice a chi l'ha mandato.

## Controllo periodico

Dopo la pubblicazione lo studio si ripete a cadenza fissa, con le stesse fonti e lo stesso pannello, così ogni numero ha un termine di confronto.
- **Ogni mese**, il controllo operativo:
  - Search Console: query, pagine, CTR e rapporto "Generative AI performance", confrontati con il mese prima e, quando c'è, con lo stesso mese dell'anno prima;
  - Bing Webmaster Tools, rapporto "AI Performance";
  - contatti dal registro, per provenienza e servizio;
  - recensioni nuove dell'impresa e dei tre concorrenti principali, divise per temi ([studio-e-proposte.md](studio-e-proposte.md), sezione "Recensioni");
  - crawler e codici di risposta ([crawler-ai.md](crawler-ai.md), sezione "Misura della presenza");
  - il pannello di domande agli assistenti, con `campiona-ai.py` e gli stessi modelli finché esistono.
- **Ogni trimestre**, il controllo strategico: le pagine dei risultati delle query principali rilette, i tre elenchi dei concorrenti aggiornati, le domande nuove fra i suggerimenti e fra le ricerche degli assistenti, posizionamento e domande frequenti rivisti, i contenuti che perdono visibilità aggiornati o tolti.
- **Il rapporto** (modello in [modelli.md](modelli.md), sezione "Rapporto del controllo periodico"):
  - ogni numero con il valore precedente e con il punto di partenza;
  - ogni variazione con la causa provata, oppure "causa non determinata";
  - al massimo tre interventi in ordine di effetto atteso, applicati alla pagina uno alla volta, così l'effetto di ciascuno si misura.
- **Presenza nelle risposte AI:** le risposte che nominano l'impresa divise per le risposte riuscite, per motore, sempre con il conteggio accanto alla percentuale (33%, 4 su 12): con poche risposte la percentuale da sola esagera le differenze.
