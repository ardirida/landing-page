# Modelli

Modelli pronti da compilare e inoltrare, per qualunque settore. I segnaposto sono in maiuscolo (`NOME_IMPRESA`, `DATA`) e si sostituiscono tutti prima dell'invio; gli esempi di risposta sono per uno studio dentistico e si riscrivono con le parole di un cliente del settore. I modelli dei testi legali (informativa privacy, dichiarazione di accessibilità) sono in [modelli-pagine-legali.md](modelli-pagine-legali.md).

## Indice
- Regole comuni
- Questionario per il cliente
- Domanda per il cliente
- Nota sulle fonti
- Elenco delle ricerche da fare
- Scheda per il lavoro fuori rete
- Documento dello studio e delle proposte
- Scheda visiva
- Documento del tono di voce
- Documento dei testi
- Messaggi del modulo
- Pagina 404
- Copione della prova a mano
- Rapporto del revisore
- Rapporto della revisione visiva
- Rapporto delle modifiche
- Rapporto di consegna
- Rapporto del controllo periodico
- Guida per il cliente
- Guida per chi mantiene il sito

## Regole comuni

- Ogni documento si regge da solo: chi lo apre fra sei mesi non ha il contesto della sessione in cui è nato e non deve aprire altro per capirlo.
- In testa: titolo, data, che cosa copre e che cosa non copre (con il rimando a chi copre il resto); una deviazione dalla forma del modello si dichiara lì.
- Prima il fatto, poi la spiegazione, senza mescolarli. Tabelle per i dati tabellari e gli inventari, elenchi per gli elementi discreti, prosa per i ragionamenti. La lunghezza segue la sostanza: un documento gonfiato è peggio di uno corto.
- Nessuna sezione, casella o riga resta vuota: si scrive "niente", "nessuno" o "non pertinente" con il perché, perché una sezione vuota non distingue "non serve" da "non ci ho pensato".
- Niente ellissi né rimandi vaghi: mai "come sopra", "ecc.", "e così via", "vedi più avanti"; una cosa da ripetere in più punti si scrive in ogni punto.
- Ogni rimando dice file e sezione, e prima di consegnare si controlla che la sezione citata esista ancora (`grep -n "^#" FILE`).
- Le date dei documenti di lavoro si scrivono `AAAA-MM-GG`; i fatti portano i marcatori di [metodo-di-lavoro.md](metodo-di-lavoro.md).
- Le spiegazioni lunghe stanno fuori dai blocchi di codice.
- In un modello che resta nei documenti di lavoro le righe d'esempio stanno in corsivo, con nomi e numeri inventati, e si cancellano quando si compila: nessuna riga d'esempio è un fatto.
- I messaggi per il cliente seguono [metodo-di-lavoro.md](metodo-di-lavoro.md) (sezione "Comunicazione con chi commissiona"): voce calma, niente sigle, nessun punto esclamativo, nessuna scadenza sotto le 24 ore.

## Questionario per il cliente

Solo i fatti che nessuno studio può ricavare, in un messaggio solo, ordinati per importanza ([studio-e-proposte.md](studio-e-proposte.md), sezione "Chiedere solo i fatti"). Si tolgono le domande a cui il codice, il contesto o i materiali già ricevuti rispondono e quelle che non riguardano il settore, e si aggiungono, nella stessa forma (domanda semplice ed esempio con le parole di un cliente del settore), quelle che il settore chiede: per un prodotto in rete piani e prezzi, prova gratuita, pagamento e piattaforma, dove stanno i dati; per un ristorante menu, prenotazioni, allergeni; per un negozio orari, consegne, prodotti; per chi vende ad altre imprese chi decide l'acquisto, chi lo influenza e quanto dura una trattativa. Il registro (voi, Lei, tu) segue il modo in cui si parla con il cliente. Le risposte si riportano alla lettera nei documenti di lavoro, con la data e il numero della domanda, che diventa la fonte dei fatti pubblicati.

```
Buongiorno NOME_REFERENTE,

per preparare la pagina di NOME_IMPRESA ci servono alcune informazioni che conoscete solo voi. Potete rispondere con parole vostre, anche con un messaggio vocale: gli esempi servono solo a capire che cosa intendiamo. Sulla pagina scriveremo solo ciò che ci confermate voi.

Le domande sono in ordine di importanza. Se avete poco tempo, rispondete prima alle prime NUMERO_PRIME, che ci permettono di cominciare, e alle altre appena potete.

LE PIÙ IMPORTANTI

1. Quali servizi offrite? E quali non fate, anche se qualcuno ve li chiede?
Esempio: "Visite e igiene, otturazioni, devitalizzazioni, impianti, apparecchi trasparenti. La chirurgia complessa no, la mandiamo da un collega."

2. Quali sono i tre servizi che vorreste fare di più, e perché?
Esempio: "Impianti, perché è il lavoro che sappiamo fare meglio. Poi apparecchi trasparenti. Poi igiene, perché porta pazienti nuovi."

3. Che cosa vorreste che la pagina vi portasse, in numeri e in quanto tempo? E quanto vale per voi, di solito, un cliente nuovo?
Esempio: "Dieci pazienti nuovi al mese per gli impianti, entro sei mesi. Un paziente per gli impianti vale in media 2.000 euro."

4. Dove lavorate? Da dove arrivano i clienti per un'urgenza, e da dove per un lavoro importante?
Esempio: "Studio in centro a Bergamo. Per le urgenze vengono dalla città e dai paesi vicini, per gli impianti anche da Brescia."

5. Nome, indirizzo, telefono e orari, scritti esattamente come nella vostra scheda Google, se l'avete.
Esempio: "Studio Dentistico Rossi, via Roma 1, 24121 Bergamo, 035 000 0000, dal lunedì al venerdì 9:00-19:00."

6. Come preferite che i clienti vi contattino (telefono, WhatsApp, modulo sul sito, email)? Chi risponde? Quando siete occupati, entro quanto richiamate, sempre, anche nei periodi di ferie?
Esempio: "Telefono dello studio, risponde la segreteria. WhatsApp sul cellulare dello studio. Richiamiamo entro due ore; dopo le 18 il giorno dopo."

7. A quale indirizzo email devono arrivare le richieste che partono dalla pagina?
Esempio: "segreteria@studiorossi.it"

8. Da quanti anni fate questo lavoro? Avete recensioni, certificazioni o premi che si possono vedere da qualche parte? Scrivete solo ciò che potete dimostrare.
Esempio: "Lo studio è aperto dal 2009. Abbiamo 120 recensioni sulla scheda Google. Nessuna certificazione."

9. Dati per il piè di pagina: denominazione, partita IVA e, per una società, sede, numero del Registro imprese e capitale versato.
Esempio: "Studio Dentistico Rossi S.r.l., P. IVA 01234567890, sede in via Roma 1, Bergamo, REA BG-123456, capitale versato 10.000 euro."

IMPORTANTI

10. Facoltativa, ma aiuta molto la grafica: c'è qualche sito, anche di un altro settore, che vi piace o che non sopportate? Basta il nome o l'indirizzo e una parola sul perché.
Esempio: "Ci piace il sito di un hotel di montagna: calmo, foto grandi. Non sopportiamo le pagine piene di scritte che si muovono."

11. Il primo appuntamento è gratuito o a pagamento? Entro quanti giorni lo date? Il preventivo è scritto, e in quanto tempo lo consegnate?
Esempio: "Prima visita 50 euro, di solito entro una settimana. Preventivo scritto voce per voce, il giorno stesso."

12. Che cosa potete promettere per iscritto a ogni cliente, sempre, senza eccezioni?
Esempio: "Il prezzo del preventivo non cambia senza il suo sì. Ogni cura si spiega prima di cominciare."

13. Che garanzia date sul vostro lavoro? Che cosa copre, per quanto tempo, che cosa esclude? È scritta in un contratto o nel preventivo?
Esempio: "Cinque anni sugli impianti, scritti nel preventivo. Non copre i danni da trauma."

14. Possiamo pubblicare i prezzi? Se sì, quali, e con l'IVA inclusa o esclusa? Se no, da che cosa dipende il prezzo?
Esempio: "Solo l'igiene, 80 euro IVA inclusa. Per il resto dipende dal numero di denti da curare e dai materiali."

15. Chi lavora con voi e chi fa che cosa? Possiamo scrivere i vostri nomi sulla pagina, anche senza foto?
Esempio: "La dottoressa Rossi fa impianti e chirurgia, il dottor Bianchi gli apparecchi, poi due igieniste e una persona in segreteria. I nomi dei due dottori sì, gli altri no."

16. Quante richieste nuove riuscite a seguire in una settimana? Se in un giorno ne arrivassero dieci, riuscireste a rispondere a tutti in giornata?
Esempio: "Fino a 20 a settimana. Sì, la segreteria richiama tutti in giornata."

17. Quali domande vi fanno sempre i clienti, al telefono o al primo incontro?
Esempio: "Quanto costa? Fa male? Quante sedute servono? Si può pagare a rate?"

18. Perché un cliente dovrebbe scegliere voi? Che cosa fate diversamente dagli altri, da quello che avete visto?
Esempio: "Altrove il preventivo cambia a metà cura. Noi lo scriviamo voce per voce e non lo cambiamo."

19. Avete qualcosa che gli altri non hanno e che si può mostrare: dati vostri, casi documentati, un modo di lavorare con un nome, foto o video veri del vostro lavoro?
Esempio: "Facciamo la TAC in studio, così il piano di cura è pronto il giorno stesso. Abbiamo foto vere dello studio e delle attrezzature."

20. Quali concorrenti conoscete nella vostra zona, anche senza sito? A chi sono andati gli ultimi clienti che avete perso, e perché?
Esempio: "Due studi in città, che si chiamano NOME e NOME, e una catena di centri dentistici in periferia. Gli ultimi due pazienti persi sono andati alla catena, per il prezzo."

21. Usate WhatsApp per lavoro? Va bene se i clienti vi mandano lì foto o documenti?
Esempio: "Sì, con WhatsApp Business. Le foto delle lastre ci aiutano a capire prima."

UTILI PER COMPLETARE

22. Come si svolge il lavoro, passo per passo, dal primo contatto alla fine?
Esempio: "Telefonata, prima visita con lastra, preventivo, cure in due o tre sedute, controllo dopo sei mesi."

23. Quanto durano di solito i servizi principali?
Esempio: "Igiene 45 minuti. Un impianto: intervento di un'ora, poi tre mesi prima della corona."

24. Come si paga: acconto, a fine lavoro, a rate, con quali metodi?
Esempio: "Acconto del 30% all'inizio, il resto a fine cura. Carta, bonifico, rate senza interessi fino a 12 mesi."

25. Aiutate i clienti con documenti, rimborsi o detrazioni?
Esempio: "Sì, diamo la fattura per la detrazione e compiliamo i moduli delle assicurazioni sanitarie."

26. Con i clienti date del tu o del Lei?
Esempio: "Del Lei, tranne con i ragazzi."

27. Che cosa avete già: logo, colori, caratteri, foto con il permesso di usarle, testi, profili social, scheda Google, accesso a Search Console o alle statistiche del sito, un elenco delle richieste ricevute?
Esempio: "Il logo in PDF, la scheda Google, una pagina Facebook. Le foto dello studio sono nostre. In un foglio segniamo da dove arriva ogni paziente nuovo."

28. Potete mandarci il testo delle ultime 30 richieste ricevute (email, messaggi, appunti delle telefonate), togliendo nomi, numeri e indirizzi? Ci servono le parole che usano i clienti, non chi sono.
Esempio: "Vi mandiamo una ventina di email, con i nomi cancellati."

29. C'è qualcosa che non volete sulla pagina?
Esempio: "Nessuna foto dei pazienti. Nessun prezzo degli impianti."

30. Dove sarà pubblicata la pagina (fornitore e piano dell'hosting) e chi ne ha gli accessi?
Esempio: "Hosting condiviso con PHP, gli accessi li ha il nostro tecnico."

31. Vi servono mappe, video, prenotazioni online, chat o statistiche di altri fornitori?
Esempio: "Ci piacerebbe la mappa per arrivare allo studio."

32. Quante persone lavorano nell'impresa e qual è, a grandi linee, il fatturato annuo? Il sito riceve contributi pubblici? Ci serve per sapere quali obblighi di accessibilità valgono.
Esempio: "Siamo in sei, fatturato sotto i due milioni, nessun contributo."

33. Siete iscritti a un ordine o a un albo, e in quale Paese avete preso il titolo? La vostra attività ha bisogno di un'autorizzazione? Vi siete impegnati a usare un organismo di conciliazione per le controversie con i clienti? Il vostro settore ha regole sulla pubblicità che conoscete?
Esempio: "Albo degli odontoiatri di Bergamo, laurea in Italia. Nessuna conciliazione. Sappiamo che non possiamo fare promozioni."

Grazie. Se una domanda non è chiara, rispondete pure "non so": la sistemiamo insieme.

NOME_MITTENTE
TELEFONO_MITTENTE
```

NUMERO_PRIME è il numero delle domande del gruppo "LE PIÙ IMPORTANTI", contato dopo aver composto il messaggio.

## Domanda per il cliente

Ogni domanda aperta dal lavoro ha una voce con un numero che non si riusa ([metodo-di-lavoro.md](metodo-di-lavoro.md), sezione "Domande e decisioni del cliente"). Le voci vanno tutte insieme, in un unico messaggio, con in coda le decisioni prese senza chiedere.

```
D-NN. DOMANDA, SCRITTA COME DOMANDA?

Perché la chiediamo: MOTIVO, in parole semplici.
Intanto: CHE COSA FA IL LAVORO FINO ALLA RISPOSTA.

Risposte possibili:
A. OPZIONE A. Che cosa cambia: CONSEGUENZA VISIBILE O DI COSTO.
B. OPZIONE B. Che cosa cambia: CONSEGUENZA VISIBILE O DI COSTO.

Raccomandazione: A, perché MOTIVO.
In vigore fino alla risposta: OPZIONE PIÙ PRUDENTE.

Risposta:
```

Esempio di tabella per la domanda sulla misura delle visite ([conversione-e-usabilita.md](conversione-e-usabilita.md), sezione "Misurare senza cookie"):

| Opzione | Script nella pagina | CSP | Lighthouse | Consenso e banner |
|---|---|---|---|---|
| A. Strumenti dei motori, registri del server e conteggio aggregato dei contatti | uno, piccolo, dalla stessa origine | invariata | invariato | non servono |
| B. Statistiche ospitate in proprio senza cookie | uno, dalla stessa origine | `connect-src 'self'` | da rimisurare | non servono alle condizioni del Garante; informativa da aggiornare |
| C. Statistiche o tag pubblicitari di terzi | uno o più, da altri domini | aperta a domini esterni | rischio sui punteggi | obbligatori |

Per una questione aperta di lavoro, non rivolta al cliente:

```
Q-NN. QUESTIONE
Perché conta: MOTIVO.
Che cosa si sa già: FATTO, con la fonte.
Chi o che cosa risponde: COMANDO ESATTO oppure PERSONA.
Chi lo lancia: NOME O RUOLO.
Che cosa si fa con la risposta: AZIONE.
```

## Nota sulle fonti

Va nella risposta a chi usa la skill, subito dopo il controllo all'avvio ([fonti-e-automazione.md](fonti-e-automazione.md), sezione "Controllo all'avvio"). Elenca solo le fonti mancanti che cambierebbero lo studio, in ordine di guadagno rispetto alla fatica, e non chiede di aspettare: il lavoro è già partito.

```
Sto studiando con ciò che c'è: FONTI DISPONIBILI, IN UNA RIGA.

Con qualche aiuto in più lo studio diventa più preciso. In ordine di utilità:

1. FONTE. Che cosa aggiunge: GUADAGNO, IN PAROLE SEMPLICI.
   Quanto costa: TEMPO O DENARO.
   Come si fa: PASSO 1. PASSO 2. PASSO 3.

2. FONTE. Che cosa aggiunge: GUADAGNO.
   Quanto costa: TEMPO O DENARO.
   Come si fa: PASSO 1. PASSO 2. PASSO 3.

Senza queste fonti lo studio va avanti lo stesso: le parti che ne dipendono restano segnate come "non osservate" nel documento.
```

Esempio di voce compilata:

```
1. Le ricerche su Google fatte da te. Che cosa aggiunge: le domande che Google mostra sotto i risultati, la risposta AI in cima con le fonti che cita, le attività nel riquadro della mappa; senza, di queste cose posso dire solo che non le ho viste.
   Quanto costa: circa 40 minuti.
   Come si fa: apri il file ricerche-da-fare.md. Fai le ricerche nell'ordine, salvando ogni pagina in PDF come spiega il file. Metti i PDF nella cartella materiali/ricerche.
```

## Elenco delle ricerche da fare

Per la persona che fa le ricerche nel browser ([fonti-e-automazione.md](fonti-e-automazione.md), sezione "Ricerche fatte dalla persona"). Si salva come file nella cartella dei materiali e si tiene aperto accanto al browser.

```
# Ricerche da fare per NOME_IMPRESA
Data: AAAA-MM-GG. Tempo: circa MINUTI minuti.

Prima di cominciare
- Usa sempre lo stesso browser, con l'accesso al tuo account Google.
- Se non sei a CITTÀ, aggiungi "CITTÀ" alla fine di ogni ricerca su Google.
- Salva i file nella cartella CARTELLA, con il nome indicato nella tabella.

Su Google, per ogni ricerca
1. Scrivi la ricerca così com'è, senza correggerla.
2. Se in cima c'è una risposta scritta dall'AI, apri "Mostra altro".
3. Sotto "Le persone chiedono anche", apri le prime quattro domande.
4. Salva la pagina in PDF: menu del browser, Stampa, Salva come PDF.

Negli assistenti (AI Mode, ChatGPT, Gemini, Copilot, Perplexity), per ogni domanda
1. Apri una conversazione nuova.
2. Incolla la domanda così com'è.
3. Copia tutta la risposta, con le fonti e le domande suggerite in fondo, e incollala in un file di testo; oppure salvala in PDF.

| N. | Dove | Ricerca o domanda | Nome del file | Fatto |
|---|---|---|---|---|
| 01 | Google | RICERCA | 01_AAAA-MM-GG.pdf | |
| 02 | ChatGPT | DOMANDA | 02_AAAA-MM-GG.txt | |

Le righe segnate con * si ripetono un altro giorno, in un file nuovo con la nuova data.
```

## Scheda per il lavoro fuori rete

Per chi visita, telefona o scrive a un concorrente come farebbe un potenziale cliente ([fonti-e-automazione.md](fonti-e-automazione.md), sezione "Lavoro fuori rete"). Una scheda per concorrente, compilata subito dopo.

```
# Concorrente: NOME
Data e ora: AAAA-MM-GG HH:MM. Canale: telefono, email, visita o materiale raccolto.

Regole
- Fai solo le domande che farebbe qualunque cliente.
- Non dare dati falsi, non prenotare, non prendere impegni.
- Non registrare. Scrivi gli appunti subito dopo.

Domande da fare
1. DOMANDA SUL PREZZO DEL SERVIZIO PRECISO.
2. DOMANDA SUI TEMPI.
3. Come si procede dal primo contatto?
4. Che cosa è compreso e che cosa no?
5. DOMANDA SULL'OBIEZIONE PIÙ FREQUENTE DEL SETTORE.

Che cosa annotare
- Come hanno risposto: dopo quanti squilli, oppure dopo quante ore all'email.
- Che cosa hanno promesso, e con quali prove.
- Come hanno spiegato il prezzo, con le cifre dette.
- Parole e frasi usate, alla lettera.
- A che cosa non hanno saputo rispondere.
- Materiali ricevuti o fotografati: NOMI DEI FILE.
```

## Documento dello studio e delle proposte

Un solo documento, con la fonte (numero della domanda o identificativo della fonte) accanto a ogni affermazione, o "non misurato". Ogni studio parziale segue la forma di [studio-e-proposte.md](studio-e-proposte.md), sezione "Forma dei documenti di studio": sintesi in al massimo dieci righe, conclusioni con prova e grado, "Non determinato", tabella delle fonti.

```
# Studio e proposte per NOME_IMPRESA
Data: AAAA-MM-GG. Copre: SEZIONI. Non copre: ARGOMENTI, con il rimando a chi li copre.

## Fonti dello studio
| Fonte | Livello | Stato | Che cosa dà | Che cosa si perde senza |

## Pubblico
Gruppi: chi decide, stato d'animo, paure, eventi che fanno partire la ricerca con il segnale, valore, zona.
Gruppo principale e secondario, con il compromesso fra contatti mirati e volume.

## Leve e valori
Leve lecite per ogni gruppo, con il grado della prova.
| Valore | Come diventa prova | Dove si vede |

## Offerta
Servizi per priorità, primo passo per il cliente, come si spiega il prezzo, impegni e garanzie confermati, che cosa non si fa, zone per servizio.

## Messaggi
Posizionamento: per chi, che cosa, dove, differenza osservabile, in una frase.
Proposta di valore: una frase, con il prezzo se si pubblica.
| Promessa | Prova | Documento |
Non si promettono: risultati in percentuale, clienti, certificazioni, partnership, tempi non decisi, ALTRO.
| Obiezione | Risposta | Prova |   (con una nota sull'origine delle obiezioni)
| Affermazione che nessun concorrente fa | Concorrenti che la fanno (n su N) | Prova del cliente |
| Sezione | Query servite | Che cosa dice che le altre pagine non dicono | Prova |
Conseguenze per i messaggi.

## Parole chiave
| Query | Intento | Volume con fonte e data | Cluster | Dove sta nella pagina | Prova |
| Sezione | Cluster servito | Motivo |
Query per la scheda Google; query rimandate ad altre pagine, con la stima del guadagno.

## Domande agli assistenti AI
Pannello con il codice del cluster e della persona per ogni domanda; motori, modelli, ripetizioni, luogo e data.
| Domanda | Motore | Risposte riuscite | Ricerche più frequenti (k su N) | Marchi nominati (k su N) | Fonti più citate |

## Concorrenti
Tre elenchi (affari, anche fuori rete; risultati; risposte AI), ciascuno con la sua fonte.
| Concorrente | Tipo | Sede | Title (caratteri) | h1 (caratteri) | Prezzo | Prove principali | Gratis | JSON-LD | llms.txt | Registro |
Comunicazione: canali e formati, che cosa funziona e che cosa no con le frasi citate, test del logo (pagine che non lo superano, n su N).

## Recensioni
| Tema | Lodi | Critiche | Concorrenti in cui ricorre (n su N) | Frase tipica | Che cosa ne segue per la pagina |

## Tono di voce
Rimando al documento del tono di voce.

## Direzione artistica
Rimando alla scheda visiva. Varianti proposte con la frase di ciascuna, voti, scelta e motivo delle scartate; lo stesso per i loghi.

## Struttura della pagina
Per sezione: ruolo, dubbio a cui risponde, che cosa sa il lettore dopo, che cosa c'è da guardare, query, invito, contenuti di legge.
Barra di contatto, percorsi, domande frequenti scelte dai dati, posto per le recensioni future.

## Piano tecnico
Head, attributi, grafo dei dati strutturati, file di servizio, intestazioni, tabella degli indirizzi con la risposta attesa.

## Piano del modulo
Servizio di invio e alternative, campi, ogni difesa con fonte e prova, tabella degli esiti attesi, configurazione a carico del cliente.

## Misura
Indicatori, strumenti senza cookie, registro dei contatti, soglie che fanno scattare un intervento.

## Scelte fatte al posto del cliente
| Elemento | Scelta | Motivo in due righe | Fonti |

## Elementi del cliente da migliorare
| Elemento | Attuale | Proposta | Perché (prove, fonti, misure) |
Al massimo due alternative per elemento, ciascuna con il suo compromesso.

## Proposte oltre la pagina
| Azione | Query o canale servito | Perché in quella posizione | Fonte | Compromessi |
In ordine di ricavo atteso, dichiarato non misurato.
Per ogni pagina proposta: intento, query, domande da coprire (comprese le ricerche degli assistenti), apporto nuovo, prove, invito.

## Domande per il cliente
Voci D-NN nella forma del modello "Domanda per il cliente".
```

## Scheda visiva

Una pagina, scritta prima di costruire e riletta prima di ogni sezione ([direzione-artistica.md](direzione-artistica.md), sezione "Scheda visiva"). Dopo la scelta fra le varianti si aggiorna con quella scelta.

```
# Scheda visiva di NOME_IMPRESA
Data: AAAA-MM-GG. Intensità: sobria | decisa | spinta, e da dove viene (richiesta, studio, valore di partenza).

Concetto: UNA FRASE che lega mestiere, pubblico e sensazione.
Tratti: È / NON È (tre o quattro).
Elemento firma: CHE COSA, da dove viene, dove compare.
Tema che comanda: chiaro | scuro, e perché.
Luce: da quale parte, di che ora.

| Ruolo | Carattere e assi | Dove |
| Token | Chiaro | Scuro | Contrasto misurato con che cosa |
| Sezione | Composizione | Che cosa si guarda | Movimento | Sul telefono |
| Immagine | Fonte (cliente, archivio, generata, scena) | File | Licenza | Posto |

Questa pagina non farà: TRE COSE.

Critica: potrebbe essere di un concorrente? quale luogo comune le somiglia di più? che cosa resta dopo dieci secondi? qual è la parte più prevedibile, e con che cosa la si sostituisce?
```

## Documento del tono di voce

```
# Tono di voce di NOME_IMPRESA
Data: AAAA-MM-GG.

## Tratti
| È | Non è |   (da tre a quattro righe, per esempio: diretto | brusco)

## Registro
Scelta (tu, voi, Lei), perché, compromesso, alternativa scartata, con la misura sui concorrenti.

## Frasi e paragrafi
Lunghezza media delle frasi della prosa, 10-12 parole, nessuna oltre 25; un'idea per paragrafo, detta nella prima frase.

## Lessico
Da usare: PAROLE DEL PUBBLICO E DEL MESTIERE, verbi concreti.
Da evitare: GERGO, PAROLE VUOTE.
Sigle: sciolte alla prima occorrenza.
Lessico del mestiere: PAROLA, spiegazione in due o tre righe con un paragone (in ordine alfabetico).

## Leggibilità
Soglia Gulpease, testo su cui si calcola, regole di conteggio, indice misurato sui concorrenti.

## Inviti all'azione
Verbo e oggetto dell'invito principale e del secondario, forma breve per gli spazi stretti.

## Invece di / scrivere
| Frase generica | Riscrittura | Fatto e fonte |   (almeno tre righe con esempi reali della pagina)
```

## Documento dei testi

Tutti i testi si scrivono qui prima di toccare l'HTML ([design-e-contenuti.md](design-e-contenuti.md), sezione "Documento dei testi"); una prova automatica confronta ogni testo pubblicato con questo documento.

```
# Testi della pagina di NOME_IMPRESA
Data: AAAA-MM-GG.

Abbreviazioni della colonna Fonte: D-NN = risposta alla domanda NN del questionario; F-NN = fonte NN dello studio; DEC = decisione del cliente.

Testo unico ripetuto:
Nome: NOME_IMPRESA
Descrizione breve: UNA FRASE, identica in meta description, Open Graph, JSON-LD e llms.txt dove serve.

## Sezione SEZIONE
| Elemento (selettore, attributo o campo) | Testo | Caratteri di partenza | Caratteri | Query servita | Fonte |

(una tabella per sezione, comprese head, testi alternativi, nomi accessibili, messaggi del modulo, informative, llms.txt, testi del JSON-LD e di Open Graph, email all'impresa)

## Mappa delle query
| Query | Dove compare |

## Misure
Posizione dell'h1 nel primo schermo a 360×640 e 1366×768 px; larghezze in pixel di title e meta description; spazio degli inviti.

## Leggibilità
| Testo | Parole | Lettere | Frasi | Gulpease | Soglia |
Righe: aggregato della prosa visibile, informative, e ogni sezione come diagnosi senza soglia.
```

## Messaggi del modulo

Una riga per messaggio, nel documento dei testi; le regole sono in [moduli-ed-email.md](moduli-ed-email.md) e in [design-e-contenuti.md](design-e-contenuti.md), sezione "Microtesti: messaggi ed etichette".

| Elemento | Testo |
|---|---|
| Etichetta di ogni campo | obbligatori senza segni, facoltativi con "(facoltativo)" |
| Legenda del gruppo dei consensi | può essere visivamente nascosta |
| Testo di ogni casella di consenso | una per finalità |
| Pulsante d'invio e suo stato durante l'invio | per esempio "Invia la richiesta", "Invio in corso" |
| Errore per campo vuoto, troppo corto, troppo lungo (con il limite), formato (con un esempio), caratteri non ammessi, dominio email inesistente, casella obbligatoria | che cosa è successo e che cosa fare |
| Riassunto degli errori nella regione live | numero di errori e primo campo da correggere |
| Esito inviato | che cosa succede ora, chi risponde, con quale mezzo, entro quando solo se garantito |
| Esito salvato ma recapito in ritardo | che il messaggio è al sicuro e l'invito a scrivere anche per email |
| Esito troppi invii | quando riprovare e il telefono |
| Esito ignoto per un problema di rete | che non si sa se è arrivato, il nuovo tentativo sicuro e il telefono |
| Ogni altro rifiuto | messaggio generico con il telefono |
| Esito senza JavaScript | la pagina o l'ancora di conferma o d'errore, con le stesse parole |

## Pagina 404

Stessa testa della landing, con `<meta name="robots" content="noindex, follow">` e stato 404. Contenuto:
- titolo: "Questa pagina non c'è";
- una frase con le cause probabili e la via d'uscita: "Forse l'indirizzo è stato scritto a mano, o la pagina aveva un altro nome. Quello che c'è, è tutto qui sotto.";
- link alla pagina principale, alle sezioni principali o all'azione principale, all'informativa e alla pagina di accessibilità se c'è;
- i contatti, come nel piè di pagina della landing.

## Copione della prova a mano

Un solo foglio, letto dall'alto in basso, che permette di condurre la prova senza cercare niente a schermo e senza dare niente per scontato ([metodo-di-lavoro.md](metodo-di-lavoro.md), sezione "Prove a mano scritte prima"). Tutto si scrive prima, tranne la sezione "Esito (si compila durante)".

```
# Copione: COSA SI PROVA
Data: AAAA-MM-GG. Ambiente: AMBIENTE DI PROVA. Chi partecipa e su quale dispositivo: NOMI, DISPOSITIVI.

## Preparativi
Che cosa deve essere già in linea, con il comando che lo verifica in trenta secondi: COMANDO, output atteso.
Finestre da aprire: il browser alla pagina giusta, la casella di prova, un terminale nella cartella del progetto, uno per i registri del server.
Dati di partenza, email che possono non partire da sole, lavori pianificati che possono non girare: come si controllano.
Script "prima": prepara l'ambiente, svuota la casella di prova, controlla i dati di partenza, segna da dove parte il registro.

## Dati da usare
| Campo, come si chiama a schermo | Obbligatorio | Valore da scrivere | Perché proprio questo | Se lo lascio vuoto o sbagliato |

## Copione
| N. | Si fa | Deve comparire | Se non compare |
Prima il caso normale, poi i casi limite: campo obbligatorio vuoto, valore anomalo, doppio clic, ricarica durante l'invio, invio senza JavaScript.

## Che cosa non deve succedere
| Cosa | Comando che lo dimostra |
Nessuna risposta automatica al visitatore, nessun cookie, nessuna richiesta verso altri domini, nessuna email doppia.

## Verifica finale
Script "dopo": legge le email arrivate, confronta lo stato finale e le righe del registro con gli attesi calcolati prima.

## Domande prevedibili
| Domanda | Risposta |
Dove arrivano le richieste? Chi le vede? E se il telefono non prende? E se uno non compila quel campo?

## Ritorno indietro
Per ogni passo che scrive su un sistema vero: comando, che cosa deve stampare, che cosa dire mentre lo si lancia.

## Esito (si compila durante)
| N. | Che cosa è successo davvero | Che cosa ha chiesto in più chi guardava | Che cosa è emerso |
```

- Fra un passo e l'altro non si lancia niente: lo schermo dice se il passo è andato, lo script finale se il sistema l'ha registrato.
- Il copione si percorre una prima volta da soli (per esempio con Playwright) prima di consegnarlo: un copione mai percorso è una lista di buoni propositi.
- Una domanda nuova arrivata durante la prova si aggiunge al copione con la risposta data.

## Rapporto del revisore

Il revisore risponde in italiano, senza trattini lunghi o medi, e solo con il rapporto, un blocco per rilievo ([metodo-di-lavoro.md](metodo-di-lavoro.md), sezione "Revisione indipendente"):

```
ESITO: nessun rilievo | N rilievi (D difetti, Q dubbi)

R-1. difetto | dubbio. Gravità: bloccante | importante | minore
Dove: PERCORSO:RIGHE
Che cosa dice il lavoro: CITAZIONE ESATTA
Che cosa dice la fonte: CITAZIONE ESATTA, oppure "la fonte non c'è"
Conseguenza: CHE COSA SUCCEDE, in un caso concreto

CONTROLLATO: CHE COSA HAI LETTO DAVVERO, con i percorsi
NON CONTROLLABILE: CHE COSA NON HAI POTUTO VERIFICARE E PERCHÉ, oppure "niente"
```

La fonte è il requisito, la regola o la risposta del cliente da cui il lavoro si scosta. Chi corregge aggiunge a ogni rilievo accettato la correzione e la nuova verifica, e a ogni rilievo respinto il motivo.

## Rapporto della revisione visiva

Il revisore riceve le schermate, il concetto e la griglia, e nient'altro ([direzione-artistica.md](direzione-artistica.md), sezione "Revisione visiva con le schermate"). Qui il gusto è materia di giudizio.

```
Sembra fatta da un modello? sì | no, perché: UNA FRASE

I cinque punti più brutti, dal peggiore:
1. FILE DELLA SCHERMATA, dove: CHE COSA SI VEDE, perché stona, come lo cambieresti

| Voce della griglia | Voto (1-5) | Difetto visto, con parole precise |
Media: N,N. Sotto soglia: VOCI, oppure "nessuna".

Confronto senza nomi con le altre quattro: per ogni voce, la peggiore delle cinque e perché.
NON GIUDICABILE: CHE COSA MANCAVA (movimento, stati, larghezze), oppure "niente"
```

Cinque punti ci sono sempre: in una pagina ottima sono piccoli, e si scrive che lo sono.

## Rapporto delle modifiche

Per una modifica o un audit con correzioni, le modifiche si elencano nell'ordine in cui sono state fatte. Ogni voce è obbligatoria; "nessuno" o "nessuna" quando non si applica, così chi legge sa che non è stata dimenticata.

```
### M-NN. TITOLO
Prodotto: pagina | modulo | build | regole del server | prove | script
File: PERCORSO ESATTO
Dove: FUNZIONE, SELETTORE O DIRETTIVA PRECISI (mai "in cima", "dopo la classe", "vicino a X")
Tipo: sostituzione | inserimento | eliminazione | file nuovo
Dipende da: M-NN, oppure "nessuna"
Prima e dopo: COMANDO CHE MOSTRA LA DIFFERENZA (il diff non si ricopia)
Perché: MOTIVO
Che cosa cambia in pratica: EFFETTO OSSERVABILE per il visitatore e per chi riceve le email
Rischi e compromessi: CHE COSA SI PERDE, alternative scartate con il motivo, oppure "nessun compromesso individuato"
Elementi muti ma funzionali toccati: ELENCO, oppure "nessuno"
Come si verifica: COMANDI GIÀ LANCIATI, output atteso e ottenuto, che cosa guardare a schermo
Come si torna indietro: PASSI
```

L'identificativo `M-NN` non finisce nel codice; il file scritto è completo e senza segnaposto.

## Rapporto di consegna

Per una landing nuova o un lavoro grande; per un lavoro piccolo bastano i punti della risposta finale di [SKILL.md](../SKILL.md) (sezione "6. Risposta finale"), nello stesso ordine.

```
# Consegna: NOME_IMPRESA
Data: AAAA-MM-GG.

## In parole semplici
Al massimo dieci righe, senza nomi di file, per chi è del mestiere ma non conosce il progetto: che cosa fa adesso la pagina e perché le due o tre scelte principali sono state fatte così. Per un difetto corretto, tre titoli: "Cosa non andava", "Perché succedeva", "Cosa è stato fatto".

## Stato
| Pezzo | Dove sta | Stato (modifiche, collaudo, prova a mano, esito, pubblicazione) |
Dove è arrivato il lavoro: ambiente di prova o sito in linea, con la data.

## Che cosa è stato fatto
Azione principale e parola chiave principale nell'h1.
Scelte fatte al posto del cliente, con il motivo; proposte in attesa della sua decisione.

## Prima e dopo
| Misura | Prima | Dopo | Metodo |
Punteggi Lighthouse minimi per categoria e modalità, LCP, CLS, TBT, INP, byte, richieste.

## Parole chiave e posizionamento
Con le prove.

## Che cosa è cambiato e perché, per area
Testi, semantica e attributi, head, dati strutturati, file di servizio, indirizzi, prestazioni, sicurezza, privacy e misura, accessibilità: ogni voce con la fonte.

## Modulo e invio
Servizio scelto e perché, difese con la prova, limiti noti.

## Verifiche eseguite
| ID | Cosa | Comando | Prima | Dopo | Atteso | Esito (passa, non passa, saltata) |
Una tabella per ambiente; l'output di ogni verifica è nel file citato.

## Verifiche non eseguite
| Cosa | Perché | Come farla |

## Perimetro
Come si è mosso rispetto alla richiesta e perché, oppure "niente".
| Cosa resta com'è | Perché |
| Cosa non è stato fatto | Perché | Chi deve decidere |
Che cosa ha trovato il revisore, e la sorte di ogni rilievo.

## Prima di pubblicare
Segnaposto rimasti, servizio d'invio, record DNS, testi da far rivedere, ognuno con il punto esatto.

## Dopo la pubblicazione
Search Console, Bing Webmaster Tools, IndexNow, schede locali se l'attività è idonea, CDN, strumenti online, prova reale del modulo se c'è, scadenza di security.txt.

## Che cosa resta fuori dal codice
Intestazioni dell'hosting, record DNS (SPF, DKIM, DMARC), bot nel CDN, scheda Google Business Profile, Search Console, informativa privacy e cookie, dati dell'impresa da confermare.

## Domande aperte
Voci D-NN nella forma del modello "Domanda per il cliente".

## Proposte
Proposte che cambiano l'aspetto e proposte oltre la pagina, in ordine di ricavo atteso.
```

Con il rapporto si consegnano la guida per il cliente, i sorgenti, il build, le prove (un comando le rilancia tutte), lo script che genera configurazione privata e chiavi e, se c'è un modulo sul server, lo script che recupera le richieste salvate; la struttura delle cartelle è in [codice-e-struttura.md](codice-e-struttura.md).

## Rapporto del controllo periodico

Per il controllo mensile o trimestrale di una landing pubblicata ([fonti-e-automazione.md](fonti-e-automazione.md), sezione "Controllo periodico"). Ogni numero ha accanto il valore precedente e la fonte.

```
# Controllo periodico di NOME_IMPRESA, MESE AAAA
Tipo: mensile oppure trimestrale. Periodo: dal AAAA-MM-GG al AAAA-MM-GG.
Fonti usate e fonti mancanti: RIGHE DEL REGISTRO DELLE FONTI.

## In breve
Tre righe: che cosa è cambiato, perché se lo si sa, che cosa si fa.

## Numeri
| Indicatore | Ora | Controllo precedente | Punto di partenza | Fonte |
Impressioni e clic da Google, CTR, posizione media delle query principali, impressioni e clic nelle risposte AI di Google, citazioni in Bing, contatti per provenienza e servizio, recensioni nuove e voto medio.

## Presenza nelle risposte AI
| Motore | Modello | Risposte riuscite | Nominano l'impresa (n e %) | Concorrente più nominato (n e %) |
Domande in cui l'impresa compare o sparisce rispetto al controllo precedente; modelli cambiati dal fornitore.

## Concorrenti e recensioni
Novità dei tre concorrenti principali (pagine, prezzi, recensioni); temi nuovi nelle recensioni, con il conteggio.

## Variazioni e cause
| Variazione | Causa | Prova |
Una variazione senza prova porta "causa non determinata".

## Interventi
Al massimo tre, in ordine di effetto atteso. Si applica il primo; il controllo successivo ne misura l'effetto.
| Intervento | Perché | Effetto atteso | Come si misura |

## Domande aperte
Voci D-NN nella forma del modello "Domanda per il cliente".
```

## Guida per il cliente

Un documento breve, in parole semplici, che il cliente usa senza chiedere nulla. Ogni procedura porta `[NON PROVATA]` finché non è stata eseguita una volta con il cliente che guarda e l'output vero salvato.

```
# Guida alla pagina di NOME_IMPRESA
Data: AAAA-MM-GG.

## Accessi
Dove stanno gli accessi a hosting, dominio, servizio di invio, scheda Google, Search Console, Bing Webmaster Tools, ed eventualmente CMS. Qui non si scrive nessuna password.

## Come modificare i testi
Sito statico: i testi stanno in FILE_DEI_TESTI, i dati dell'impresa (nome, indirizzo, telefono, orari, prezzi) in FILE_DEI_DATI e si cambiano solo lì. Dopo una modifica si lancia COMANDO_DI_CONTROLLO, che deve stampare OUTPUT_ATTESO; la pubblicazione si fa con PROCEDURA.
Con un CMS: i testi si cambiano dall'editor della pagina; struttura, titolo principale, dati strutturati, plugin e impostazioni non si toccano.
Le copie dei dati fuori dal sito (scheda Google, profili social, directory, firme email) si aggiornano a mano: ELENCO DELLE COPIE.
Per una modifica più grande si scrive a NOME_E_CONTATTO, con la sezione e il testo nuovo.

## Scadenze
| Cosa | Scadenza | Chi la rinnova |
Dominio; certificato HTTPS (di solito si rinnova da solo: si controlla); Expires di security.txt (meno di un anno nel futuro); piano e limiti del servizio di invio; aggiornamenti di CMS, plugin e librerie; verifica dei backup; revisione dell'informativa quando cambia un fornitore; testi con una data (orari, chiusure).

## Scheda Google Business Profile
Nome reale, senza parole chiave; categoria principale precisa e solo le secondarie necessarie; servizi; zona servita (chi va dai clienti nasconde l'indirizzo); orari veri, comprese festività e chiusure; foto vere; link alla pagina con i parametri UTM: LINK_CON_UTM. Nome, indirizzo, telefono e orari identici a quelli della pagina.

## Search Console e Bing Webmaster Tools
Proprietà di dominio verificata con il record TXT nel DNS; sitemap inviata: https://DOMINIO/sitemap.xml. In Bing Webmaster Tools la proprietà si importa da Search Console.
Una volta al mese: pagine escluse dall'indice e perché, rapporto sui Core Web Vitals, azioni manuali; si annota l'esito.

## Email del dominio: record DNS
SPF: un solo record SPF per il dominio, con i servizi che inviano posta per conto suo (VALORE_DAL_SERVIZIO_DI_INVIO).
DKIM: il record indicato dal servizio di invio, sul selettore che il servizio indica.
DMARC: su _dmarc.DOMINIO, all'inizio "v=DMARC1; p=none; rua=mailto:INDIRIZZO_RAPPORTI"; dopo alcune settimane di rapporti puliti, p=quarantine.
Ogni cambio del DNS si annota con il valore di prima.

## Recensioni
Si chiedono a tutti i clienti dopo ogni lavoro concluso, senza scegliere a chi: con il link diretto della scheda Google (LINK_RECENSIONI) o con un codice QR che porta allo stesso link.
Nessun incentivo (sconti, omaggi) e nessuna recensione scritta da chi lavora nell'impresa o da conoscenti.
Si risponde a tutte, anche alle negative, entro pochi giorni, con calma e con i fatti, senza dati personali del cliente.

## Ritmo consigliato
A ogni contatto: risposta nel tempo dichiarato sulla pagina e annotazione della provenienza nel registro dei contatti ("Come ci ha trovato?").
A ogni lavoro concluso: richiesta della recensione.
Ogni settimana: risposta alle recensioni e aggiornamento della scheda Google.
Ogni mese: lettura degli indicatori, un solo miglioramento della pagina alla volta, controllo che orari, zone e servizi siano uguali su tutti i canali.
Ogni trimestre: revisione delle query in Search Console e delle domande frequenti.

## Dati delle persone
Come si esportano e come si cancellano i dati di una persona che lo chiede: PROCEDURA.
Che cosa fanno le automazioni e quando girano: ELENCO.

## Se qualcosa non va
| Sintomo | Che cosa fare |
Le email del modulo non arrivano: si guardano, in quest'ordine, la configurazione dell'invio, la cartella dello spam, il registro del modulo, le richieste salvate dopo un invio fallito.
La pagina mostra la versione vecchia dopo una pubblicazione: si ricarica saltando la cache del browser (Ctrl+F5, o Cmd+Shift+R sul Mac); se resta vecchia, si svuota la cache del CDN o dell'hosting, se c'è, e si avvisa NOME_E_CONTATTO.
In pagina compare un segnaposto come [DA COMPLETARE: partita IVA]: manca un dato; si completa in FILE_DEI_DATI.
Un controllo sembra rotto dopo una modifica: si lancia COMANDO_DI_CONTROLLO, che dice che cosa e dove.
```

## Guida per chi mantiene il sito

Per ogni procedura consegnata (installazione, configurazione, ritorno alla versione precedente):

```
# NOME DELLA PROCEDURA

## Cos'è questo file
Da dove a dove porta. Ogni passo ha il comando e che cosa deve stampare. Che cosa copre e che cosa no, con il rimando a chi copre il resto. Se le parti indipendenti si possono fare in qualunque ordine.
Ultima prova: AAAA-MM-GG, su SISTEMA OPERATIVO, Node VERSIONE, npm VERSIONE, PHP VERSIONE. Stato: provata | [NON PROVATA].

## Passi
1. COMANDO
   Deve stampare: OUTPUT_ATTESO
   Trappola: PROBLEMA INCONTRATO E RIMEDIO

## Sintomo e rimedio
| Sintomo | Cosa fare |
```

- La guida si legge in verticale, senza saltare fra due file a metà; ogni passo è stato percorso davvero prima di essere scritto.
- Un problema incontrato sta accanto al suo passo, introdotto da "Trappola:"; i casi non ancora incontrati si elencano solo se sono i prossimi in ordine di probabilità, dichiarati "non ancora incontrato".
- Dove sta ogni valore di configurazione si scrive; il valore no.
- Le trappole dell'ambiente emerse durante il lavoro entrano nella guida.
