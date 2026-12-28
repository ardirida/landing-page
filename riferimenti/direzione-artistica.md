# Direzione artistica

La resa visiva è la prima delle priorità di qualità della skill ([SKILL.md](../SKILL.md), sezione "1. Regole di sempre"): chi arriva giudica la pagina in una frazione di secondo, e quel giudizio decide quanto si fida e se contatta. Questo file dice come si arriva a una pagina che regge il confronto con i siti premiati, adattata al contesto, senza perdere niente di accessibilità e prestazioni. Il codice da cui si parte (vetro, luce, composizioni, movimento, oggetti 3D, coppie di caratteri e palette) è in [ricette-visive.md](ricette-visive.md); le regole del sistema nel codice (token, temi, tipografia fluida, movimento, finitura) sono in [design-e-contenuti.md](design-e-contenuti.md); logo e identità in [brand-e-materiali.md](brand-e-materiali.md); lo studio dei concorrenti in [studio-e-proposte.md](studio-e-proposte.md).

## Indice
- Traguardo
- Intensità
- Bellezza e punteggi insieme
- Riferimenti e rassegna visiva
- Concetto ed elemento firma
- Scheda visiva
- Direzioni per contesto
- Il filo moderno
- Caratteri
- Colore e luce
- Composizione
- Vetro e vetro liquido
- Immagini e materia
- Movimento che si nota
- Psicologia della percezione
- Tecniche CSS e HTML
- Cinque varianti e cinque loghi
- Revisione visiva con le schermate
- Griglia di giudizio
- Luoghi comuni da evitare

## Traguardo

- Il livello di un sito del giorno delle giurie di design, giudicato con gli stessi criteri. Awwwards (pagina "About evaluation", lettura del 16/12/2026) fa votare ogni sito da almeno 18 giurati, scarta i 3 voti più lontani dalla media e pesa design 40%, usabilità 30%, creatività 20% e contenuti 10%, con voti su 10; dà il sito del giorno ai voti più alti senza pubblicare una soglia, e una menzione d'onore da 6,5 in su. I CSS Design Awards danno il sito del giorno sopra una media di 8,10. La griglia di giudizio di questo file riprende quei criteri e si tiene sopra quelle soglie.
- Sui siti del giorno Awwwards vota anche una giuria di sviluppatori, che dà il suo premio sopra 7 su 10 pesando prestazioni, responsive e semantica con SEO al 20% ciascuno, markup e animazioni al 15%, accessibilità al 10%, con voci come "Content accessible with no JS" e "Pause controls for any animation that starts automatically and plays for more than 5 seconds": le regole di prestazioni, accessibilità e codice della skill coprono tutte quelle voci.
- Più curata di ogni concorrente reale della rassegna visiva, giudicata con la stessa griglia sulle loro schermate.
- Alta gamma vuol dire cura, non ornamento: proporzioni, spazio, tipografia, luce, materia e ritmo, ogni dettaglio deciso. Un effetto senza un motivo è rumore.
- Ogni contesto ha la sua espressione (sezione "Direzioni per contesto"); tutte condividono lo stesso filo moderno (sezione "Il filo moderno").
- Direzione, codice e giudizio stanno nel lavoro: HTML, CSS e JavaScript nativi scritti e guardati in schermata, nessun servizio esterno che genera l'interfaccia, nessun modello di pagina preso così com'è. Un prototipo, un'immagine o un sito che chi chiede il lavoro fornisce come riferimento si usa per capire che cosa gli piace, e si riscrive in HTML statico.

## Intensità

Quanto si spinge sulla grafica si decide all'inizio, e la si scrive nella scheda visiva. Senza indicazioni è **decisa**; si cambia se la richiesta lo dice con qualunque parola ("sobrio", "istituzionale", "modernissimo", "voglio stupire") o se lo studio del pubblico lo mostra.

| Intensità | Che cosa cambia |
|---|---|
| sobria | una scena sola nel primo schermo, vetro solo sulla barra, movimento breve all'arrivo; il resto lo fanno tipografia, spazio e luce |
| decisa | immagine o luce che occupano il primo schermo, vetro sui livelli sopra il contenuto, due o tre sezioni con una scena legata allo scorrimento, figure vive nei riquadri |
| spinta | tutto ciò che c'è nella decisa, più strati a velocità diverse, titolo dietro l'oggetto, scene ferme lunghe, luce che si muove, e la luce calcolata dal vivo se serve all'idea |

L'intensità non tocca i vincoli: accessibilità, pesi e testo leggibile dal primo fotogramma valgono sempre.

## Bellezza e punteggi insieme

Accessibilità WCAG 2.2 AA e Lighthouse 100 si raggiungono con il modo di costruire. Davanti a un conflitto si cerca prima la tecnica in questa tabella; si toglie resa solo se nessuna tecnica basta, e allora vale l'ordine di [SKILL.md](../SKILL.md): l'accessibilità è un vincolo e vince, le prestazioni sono una priorità sotto la resa visiva e il punto perso si scrive con la causa misurata.

| Che cosa si vuole | Tecnica che lo conserva |
|---|---|
| Un colore del brand vivo che come testo resta sotto 4,5:1 | stessa tinta in OKLCH con la luminosità spostata fino alla soglia per il testo piccolo; il colore pieno resta su superfici, pulsanti con testo grande, grafica e titoli sopra 24 px (3:1) |
| Testo sopra una fotografia | velatura o gradiente locale sotto il testo, misurato nel punto peggiore; foto scelta o tagliata con una zona calma per il testo |
| Caratteri espressivi | un file variabile per famiglia, sottoinsieme ai glifi usati, precaricamento dei file del primo schermo, metriche di riserva corrette ([prestazioni.md](prestazioni.md), sezione "Caratteri") |
| Una grande immagine nel primo schermo | AVIF con riserva WebP, taglio apposta per il telefono con `<picture>` entro 100 KB, `fetchpriority="high"`, qualità minima misurata ([prestazioni.md](prestazioni.md), sezione "Immagini") |
| Un oggetto 3D realistico | calcolato prima con `scena.py` e servito come immagine: nessun calcolo nel browser di chi visita ([ricette-visive.md](ricette-visive.md), sezione "Oggetti 3D in codice") |
| Una luce che si muove dal vivo | shader WebGL 2 di poche righe, caricato dopo la pagina, solo sui computer, con lo stesso campo di luce in CSS sotto ([ricette-visive.md](ricette-visive.md), sezione "Movimento") |
| Un video d'atmosfera | fotogramma fisso come elemento LCP, video muto caricato dopo il primo disegno e solo senza movimento ridotto, con pausa |
| Animazioni ricche | solo `transform` e `opacity`, animazioni guidate dallo scorrimento in CSS, View Transitions, nessuna libreria |
| Vetro e vetro liquido | pochi strati di superficie limitata, effetto dentro `@supports`, superfici piene per le preferenze di sistema, misura su un telefono economico |
| Grana, texture, motivi | SVG piccolo o immagine minuscola ripetuta, mai una foto grande usata come texture |
| Profondità e luce | gradienti e ombre a strati nel CSS; la luce si muove spostando il suo strato con `transform`, e `@property` resta per le superfici piccole |
| Icone e logo | sprite SVG in linea, colore da `currentColor` |
| Un contatore, un titolo animato | valore vero nell'HTML dal primo fotogramma, animazione solo sulle cifre visibili ([design-e-contenuti.md](design-e-contenuti.md), sezione "Movimento e interazioni") |
| Una coreografia d'arrivo sull'immagine del primo schermo | l'immagine LCP è visibile e opaca dal primo fotogramma; il movimento usa solo `transform` (per esempio una scala da 1,04 a 1) o livelli sopra l'immagine (luce, velatura); mai una dissolvenza da `opacity: 0`, che sposta l'LCP alla fine della dissolvenza |

Mai il percorso inverso: colori spenti, caratteri di sistema, immagini rimpicciolite o effetti tolti per alzare un punteggio, senza aver provato la tecnica e senza dirlo.

## Riferimenti e rassegna visiva

- Prima di disegnare si raccolgono almeno dodici riferimenti (con la ricerca web; senza, se ne dichiara l'assenza e si lavora dalla rassegna dei concorrenti e dai principi di questo file), ciascuno con il link e una riga su che cosa si prende ("titoli in serif molto grande con interlinea stretta", "foto a luce radente con ombre lunghe") e che cosa no:
  - quattro siti premiati di recente come sito del giorno o con una menzione, di settori diversi;
  - quattro siti di marchi di alta gamma del settore o di settori vicini;
  - quattro riferimenti fuori dal web, pertinenti al concetto: editoria, architettura, confezioni, fotografia, segnaletica, materiali del mestiere.
- La rassegna visiva dei concorrenti ([studio-e-proposte.md](studio-e-proposte.md), sezione "Identità visiva") dà le schermate del primo schermo a 390 e 1440 px e l'elenco dei luoghi comuni del settore.
- I riferimenti si guardano, non si leggono soltanto: dove robots.txt e condizioni lo permettono si fotografano con `python3 SKILL_DIR/script/schermate.py --primo-schermo --uscita CARTELLA INDIRIZZO...`, e tre fra i più curati restano come metro della revisione visiva. Le schermate stanno nella cartella dei materiali di lavoro, fuori dal sito; non si copiano: nessun impaginato, testo, immagine o codice di un riferimento entra nella pagina, per rispetto del diritto d'autore e perché una copia non distingue il cliente.
- I gusti visivi di chi chiede il lavoro (siti che ama o non sopporta, un prototipo, una parola) si usano se ci sono; se mancano si va avanti senza chiederli una seconda volta.

## Concetto ed elemento firma

- Il concetto è una frase che lega mestiere, pubblico e sensazione, per esempio per un noleggio con conducente "la calma di un'auto di notte in città", per un fruttivendolo "il banco del mattino: colori veri e mani che scelgono".
- Da tre a quattro tratti visivi nella forma "è / non è" ("preciso, non freddo"), coerenti con il tono di voce ([studio-e-proposte.md](studio-e-proposte.md), sezione "Tono di voce").
- Un solo elemento firma, riconoscibile e con un motivo nel brand, che ritorna con coerenza nella pagina e nei materiali: una linea sottile che ricorda una strada, un arco ripreso dalla finestra dello studio, il cartellino del prezzo del mercato, i numeri delle sezioni del codice civile in serif grande per uno studio legale, una grana di carta del listino. Si usa con misura: due o tre apparizioni forti valgono più di dieci deboli.
- Il concetto, i tratti e l'elemento firma stanno nel documento dello studio e nel manuale del brand ([brand-e-materiali.md](brand-e-materiali.md), sezione "Manuale del brand").

## Scheda visiva

Una pagina sola, scritta prima di costruire e riletta prima di ogni sezione: nei lavori lunghi è ciò che impedisce alla direzione di perdersi fra le altre regole (modello in [modelli.md](modelli.md), sezione "Scheda visiva"). Contiene intensità, concetto, tratti, elemento firma, caratteri, palette nei due temi, composizione scelta per ogni sezione, immagini con la loro fonte, movimento, e tre cose che questa pagina non farà.

Appena scritta la si critica, con quattro domande a cui si risponde per iscritto:
1. tolto il nome, potrebbe essere la pagina di un concorrente?
2. quale voce della sezione "Luoghi comuni da evitare" le somiglia di più?
3. che cosa ricorderà una persona dopo dieci secondi?
4. qual è la parte più prevedibile, e con che cosa la si sostituisce?

Se una risposta non regge, si riscrive la scheda, non il CSS.

## Direzioni per contesto

Punti di partenza, da confermare con lo studio e da allontanare dai concorrenti diretti: la stessa scelta di tutti i concorrenti non distingue.

| Contesto | Sensazione | Immagini | Movimento |
|---|---|---|---|
| Noleggio con conducente, alta gamma | notte, calma, precisione | strade e interni di notte, dettagli dell'auto, luce radente | lento, dissolvenze lunghe |
| Dentista, sanità | fiducia, calma, pulizia senza freddezza | lo studio vero a luce naturale, oggetti in vetro e porcellana | sobrio, rassicurante |
| Fruttivendolo, alimentari | freschezza, abbondanza, mani | prodotti veri da vicino, luce del mattino | vivace e breve |
| Studio legale, notaio, commercialista | autorevolezza, chiarezza, riservatezza | carta, rilegature, luce sul tavolo; niente martelletti né bilance | minimo, legato alla luce |
| Palestra, allenatore | energia, progresso | attrezzi, gomma e acciaio, corpi veri in movimento | cinetico ma breve |
| Ristorante, pastificio | sensi, convivialità | piatti veri a luce bassa, ingredienti in primo piano | lento, dal buio alla luce |
| Idraulico, elettricista, artigiano | affidabilità, rapidità | materiali e attrezzi del mestiere, lavori veri | preciso, tutto a un tocco |
| Software, servizi in rete | precisione, controllo | schermate vere del prodotto, lastre di vetro | microinterazioni dell'interfaccia |
| Corso, scuola, associazione | progresso, chiarezza | persone vere, oggetti di carta e colore | sobrio |
| Architettura, design, falegnameria | spazio, materia | fotografia a tutta pagina, modelli, legno e intonaco | transizioni lente |

Caratteri e colori di partenza per ognuno, già verificati, sono in [ricette-visive.md](ricette-visive.md), sezione "Coppie di caratteri e palette per settore".

## Il filo moderno

Una pagina moderna ha profondità: livelli che stanno uno sopra l'altro, una luce che viene da una parte sola, materiali che si riconoscono, oggetti veri. Un titolo enorme su un colore piatto è un manifesto. Ogni pagina, in ogni settore, condivide questi tratti; cambia la loro intensità:
- profondità a livelli: scena, contenuto, livelli che stanno sopra (barra, scheda in evidenza, barra di contatto, dialoghi), con il vetro solo su quelli;
- luce: una direzione sola in tutta la pagina, ombre tinte del colore del fondo, filetti di luce di un pixel sui bordi, gradienti morbidi presi dai colori del brand;
- un oggetto, una fotografia o un campo di luce presi dal soggetto, che occupano una parte importante del primo schermo;
- figure vive al posto delle icone: il prezzo scritto su un foglio, la giornata come una barra, la conversazione com'è davvero;
- tipografia come immagine: scala fluida ampia, interlinea stretta, spaziatura misurata;
- movimento legato allo scorrimento: strati, scene ferme, schede che si impilano, una luce che si accende;
- dettaglio: raggi concentrici, allineamenti ottici, un solo set di icone, stati di ogni comando disegnati, risposta con la molla a ciò che si tocca.

## Caratteri

- Criteri, tutti insieme: personalità coerente con il concetto; leggibilità a 16 px sul telefono; lettere accentate italiane (À È É Ì Ò Ù à è é ì ò ù), il simbolo € e le virgolette tipografiche; cifre tabellari; i pesi e gli assi che servono, meglio un file variabile, con l'asse della dimensione ottica dove c'è; licenza per web, stampa, immagini e logo; ospitato sul dominio in WOFF2; non scelto perché è il valore predefinito di uno strumento.
- Abbinamento: un carattere con personalità per i titoli e uno neutro per il testo, al massimo due famiglie; il contrasto nasce dal genere (serif e sans) o dalla larghezza, con altezze della x vicine; in alternativa una sola famiglia ricca di pesi e larghezze.
- Dettagli che si vedono: spaziatura negativa nei titoli molto grandi, misurata a occhio sulla schermata; interlinea da 1,0 a 1,15 nei titoli display, provata con una riga che contiene maiuscole accentate (È, À) sotto una riga con discendenti (g, p, q): gli accenti non toccano la riga sopra e non vengono tagliati da maschere, `overflow: hidden` delle comparse o `text-box-trim`, altrimenti si alza l'interlinea di quel titolo; `font-optical-sizing: auto`; cifre tabellari dove i numeri si allineano; nessuna parola sola in fondo a un titolo (`text-wrap: balance`); corsivi e grassetti veri, mai inventati dal browser.
- Prova: ogni variante del primo schermo ha la sua coppia; prima di metterla in una variante si guarda la stessa porzione di pagina (titolo, paragrafo, prezzi, numeri, lettere accentate, pulsante) in schermata a 390 e 1440 px nei due temi, e si scarta la coppia sotto la soglia alla voce "Tipografia" della griglia.
- Si parte dalle coppie verificate di [ricette-visive.md](ricette-visive.md), sezione "Coppie di caratteri e palette per settore", insieme ad almeno un'alternativa trovata nello studio: un elenco usato da tutti diventa a sua volta un luogo comune. `caratteri.py` scarica la famiglia, fissa gli assi, tiene i soli glifi dell'italiano, calcola la riserva di sistema e scrive il CSS: un carattere da titolo fissato su uno stile pesa meno di 20 KB, spesso meno di 10.
- Alcune licenze riservano il nome della famiglia (per esempio Playfair Display, DM Serif Display, Mona Sans, IBM Plex): un sottoinsieme è una versione modificata e cambia nome, cosa che lo script fa da solo ([codice-e-struttura.md](codice-e-struttura.md), sezione "Dipendenze").
- I caratteri della licenza ITF Free Font License 2.0 di Fontshare (per esempio Satoshi, General Sans, Clash Display, Cabinet Grotesk) ammettono uso commerciale, sito ospitato in proprio, stampa e logo, ma vietano senza consenso scritto sottoinsiemi e conversioni di formato: si usano i WOFF2 dell'archivio così come sono, e il loro peso si misura.
- Due gruppi si usano solo con un motivo di brand scritto. Il primo sono i valori predefiniti di tutti: Inter, Roboto, Arial, Helvetica, Montserrat, Poppins, Open Sans. Il secondo sono le scelte in cui cade chi genera pagine: Space Grotesk, DM Sans, Plus Jakarta Sans, Manrope, Outfit, Geist, Bricolage Grotesque fra i sans; Fraunces, Playfair Display, Instrument Serif, Cormorant e Georgia fra i serif. La guida di Anthropic per Opus 4.8 (letta il 28/12/2026) descrive come stile di casa del modello proprio il fondo crema, i titoli in Georgia, Fraunces o Playfair, le parole in corsivo e l'accento terracotta.

## Colore e luce

- Una tinta dominante, una di supporto e un accento netto riservato all'azione principale; neutri leggermente tinti con la tinta del brand, non grigi puri. La pagina si impegna: bianco vero, un tono profondo o un colore pieno, non un grigio azzurrino che non dice niente.
- Ogni colore ha una scala in OKLCH (per esempio undici gradini di luminosità con la stessa tinta) da cui i token prendono i ruoli; le coppie di testo e fondo si scelgono dalla scala con il contrasto calcolato ([design-e-contenuti.md](design-e-contenuti.md), sezione "Colore").
- Un tema comanda: si sceglie quello in cui il concetto vive meglio, si disegna fino in fondo e si porta alla soglia della griglia; l'altro si ricava dopo, con gli stessi token e la stessa luce spostata. Disegnarli insieme dall'inizio dà colori che vanno bene a tutti e due e non dicono niente in nessuno.
- Il tema scuro, quando non è quello che comanda, è la stessa idea di notte: superfici a gradini di luminosità invece delle ombre, accento meno saturo, fotografie che reggono il fondo scuro.
- Luce: una sorgente sola, dalla stessa parte in immagini, gradienti e ombre; gradienti radiali sovrapposti dietro le superfici di vetro, un bagliore che segue il puntatore sui computer, un filetto chiaro in alto sui bordi delle superfici sollevate, ombre a due o tre strati con sfocatura crescente e tinte del colore dello sfondo, mai nere pure.

## Composizione

- La composizione nasce dalla struttura studiata ([conversione-e-usabilita.md](conversione-e-usabilita.md), sezione "Ordine delle sezioni"), non da uno schema generico.
- Un punto focale per schermo; contrasto di scala netto (un titolo molto grande accanto a un testo piccolo); spazio generoso come segno di cura; ritmo verticale costante dai token.
- Una griglia sola per tutta la pagina, con sezioni che la usano in modi diversi: a tutta larghezza, divise in modo asimmetrico, con un'immagine che esce dalla colonna, con il testo che si sovrappone a una foto velata. Varietà fra le sezioni, unità della griglia, rotta con intenzione in uno o due punti e non di più.
- Da sei a sette sezioni fra il primo schermo e il piè di pagina, e mai due vicine con la stessa composizione: per ognuna la scheda visiva dice quale usa ([ricette-visive.md](ricette-visive.md), sezione "Sezioni: sette composizioni") e che cosa c'è da guardare.
- Telefono e computer sono due composizioni sullo stesso HTML: cambia l'ordine di ciò che si vede, l'inquadratura delle immagini, il posto dell'azione, non solo la larghezza delle colonne. Si disegnano e si guardano insieme.
- Sopra i 1920 px la scena e i titoli crescono ancora, il testo resta entro 75 caratteri e niente galleggia in mezzo a due fasce vuote.
- Il primo schermo è bilanciato e senza vuoti; le sezioni sotto sono finite quanto la prima, usano tutta la larghezza e mettono in evidenza i numeri veri.
- Regione comune: ciò che sta insieme nel significato condivide un contorno o uno sfondo, ciò che è separato no.
- Posizione seriale: si ricordano meglio il primo e l'ultimo elemento di una serie, dove vanno le cose importanti, come il contatto in apertura e in chiusura.
- Picco e fine: un momento forte a metà pagina (la prova più convincente) e una chiusura curata (l'invito finale e la conferma d'invio).
- Una griglia di schede (anche a mosaico) si usa solo se ogni casella ha un contenuto vero e diverso; schede identiche con un'icona in un cerchio sono un luogo comune.

## Vetro e vetro liquido

- La superficie pronta, con i due temi e le riserve, è in [ricette-visive.md](ricette-visive.md), sezione "Base: colori, luce, vetro, azioni".
- Il vetro dà gerarchia ai livelli che stanno sopra il contenuto (barra di navigazione, barra di contatto, dialoghi, una scheda in evidenza), non a ogni elemento, e si usa dove dietro c'è luce o colore da far vedere: una sfocatura su un fondo uniforme non si legge come vetro e costa.
- Vetro: superficie semitrasparente con `backdrop-filter: blur()` e una leggera saturazione dello sfondo, un bordo sottile a bassa opacità che dà spessore, luce interna, ombre a strati, una grana leggera che evita le bande nei gradienti. Con uno sfondo ricco serve più sfocatura: il Nielsen Norman Group (giugno 2024) osserva che a 25 px i bordi dietro restano riconoscibili e suggerisce di sfocare di più sopra sfondi complessi.
- Vetro liquido: è il materiale che Apple ha presentato il 9 giugno 2025, traslucido, che riflette e rifrange ciò che ha intorno, con riflessi speculari che rispondono al movimento e una tinta che si adatta al contenuto. Le linee guida di Apple lo riservano al livello dei comandi e della navigazione che galleggia sopra i contenuti ("Don't use Liquid Glass in the content layer"), chiedono di usarlo "sparingly" e, nella variante trasparente sopra contenuti chiari, un velo scuro al 35% sotto il testo.
- Sul web si rende con la stessa superficie: spessore dato da un riflesso speculare sul bordo superiore e da una luce interna più forte, angoli continui, tinta adattata con `color-mix()` al colore della superficie, e sui computer un riflesso che segue il puntatore. La rifrazione con un filtro SVG in `backdrop-filter: url()` resta esclusa: funziona solo nei browser Chromium, e la guida di Chrome stessa (novembre 2026) dice di non usarla perché Safari e Firefox non la applicano.
- Il testo sopra il vetro rispetta il contrasto nel punto peggiore che può passare dietro, con un velo sotto il testo quando serve (tecnica G18 del W3C). `prefers-reduced-transparency` esiste solo nei browser Chromium (dicembre 2026), quindi su iPhone chi ha attivato "Riduci trasparenza" vede comunque il vetro: il contrasto deve reggere anche senza quella preferenza. Con `prefers-reduced-transparency: reduce`, `prefers-contrast: more`, `forced-colors: active` o senza supporto di `backdrop-filter` (dentro `@supports`) le superfici diventano piene.
- La sfocatura costa: su un telefono di fascia media un ingegnere di Mozilla ha misurato 24 ms di GPU per fotogramma con `backdrop-filter` contro 2 ms senza, e più superfici di vetro nello stesso riquadro sommano il costo. Pochi strati, di superficie limitata, mai animati, misurati su un telefono economico.

## Immagini e materia

- Un solo stile fotografico per tutta la pagina: soggetti, luce, inquadrature, trattamento del colore coerente con la palette ([design-e-contenuti.md](design-e-contenuti.md), sezione "Immagini che non sembrano generate").
- Un'immagine forte, presa dal soggetto, occupa una parte importante del primo schermo; le altre hanno ciascuna un posto e un motivo. Le immagini si procurano prima della grafica e da sé, nell'ordine di [design-e-contenuti.md](design-e-contenuti.md), sezione "Immagini che non sembrano generate": che nessuno le abbia date non è un motivo per una pagina senza.
- Una foto entra se regge da sola: soggetto riconoscibile in un secondo, luce che viene da una parte, messa a fuoco giusta, risoluzione piena. Altrimenti si passa a un oggetto disegnato con `scena.py`: una foto mediocre toglie più di quanto dia.
- Le forme dell'elemento firma possono ritagliare le immagini (maschere statiche, angoli, archi), sempre con lo stesso disegno.
- Illustrazioni, se servono: poche forme sicure, una sola direzione della luce, ogni forma con il suo lato in ombra e il suo bordo di luce, da tre a cinque piani di profondità; proporzioni vere per gli oggetti fabbricati.

## Movimento che si nota

- L'arrivo sulla pagina è una piccola coreografia di al massimo 800 ms che accompagna l'immagine senza nasconderla, la luce e l'invito; il titolo `h1` e i testi sono visibili dal primo fotogramma ([design-e-contenuti.md](design-e-contenuti.md), sezione "Movimento e interazioni").
- Allo scorrimento la pagina racconta: strati a velocità diverse, una scena che resta ferma mentre i passi scorrono, schede che si impilano, una luce che si accende ([ricette-visive.md](ricette-visive.md), sezione "Movimento"). Ogni sezione ha il suo movimento, preso da ciò che dice: la stessa comparsa dal basso su ogni elemento è il segno di una pagina fatta in serie.
- I comandi rispondono subito al tocco e al passaggio del puntatore con luce e profondità, non con salti; il cambio di tema passa con una transizione.
- Ogni movimento prende durata e curva dai token ([design-e-contenuti.md](design-e-contenuti.md), sezione "Movimento e interazioni"), mai la curva predefinita del browser, e con il movimento ridotto restano solo dissolvenze brevi.

## Psicologia della percezione

| Principio e fonte | Come si applica alla pagina |
|---|---|
| Un'interfaccia bella è giudicata più facile da usare, anche dopo l'uso (Kurosu e Kashimura 1995; Tractinsky, Katz e Ikar 2000) | la cura visiva fa parte dell'usabilità e della fiducia, non è un costo da tagliare |
| L'attrattiva di una pagina si giudica in 50 ms, con lo stesso esito che a 500 ms (Lindgaard e altri 2006) | il primo schermo si progetta e si giudica per primo, e da solo |
| Complessità visiva e quantità di colore spiegano circa metà del giudizio di attrattiva a prima vista, e i livelli preferiti cambiano con pubblico e paese (Reinecke e altri 2013; Reinecke e Gajos 2014) | composizione ordinata, pochi colori usati con decisione, livelli tarati sul pubblico della pagina |
| Più un oggetto si elabora con facilità, più piace (Reber, Schwarz e Winkielman 2004) | gerarchia netta, contrasto figura e sfondo, ripetizione, frasi brevi, convenzioni rispettate |
| L'unico elemento diverso in una serie si ricorda meglio (von Restorff 1933, nella rilettura di Hunt 1995) | l'accento è riservato all'azione principale: se tutto è colorato, niente risalta |
| Il tempo per raggiungere un bersaglio cresce con la distanza e cala con la dimensione (Fitts 1954) | inviti grandi e vicini al pollice sul telefono, mai un piccolo link di testo per l'azione principale |
| Il tempo per scegliere cresce con il numero delle alternative (Hick 1952; Hyman 1953) | un'azione principale, al massimo una secondaria, menu corto |
| Chi usa un sito si aspetta che funzioni come gli altri che conosce (Nielsen 2000) | navigazione, moduli e pulsanti seguono le convenzioni; l'originalità sta nell'aspetto, non nei comandi |
| Gli elementi dentro lo stesso contorno si leggono come un gruppo (regione comune, Palmer 1992) | ciò che va insieme condivide una superficie, ciò che è diverso si separa |

## Tecniche CSS e HTML

- Ogni funzione si sceglie con il suo stato su Baseline alla data, letto su webstatus.dev ([design-e-contenuti.md](design-e-contenuti.md), sezione "Funzioni CSS e HTML moderne: come usarle"): le funzioni ampiamente disponibili si usano liberamente, quelle appena disponibili con una riserva per le versioni dei browser di due o tre anni fa, quelle limitate come miglioramento progressivo con un risultato già bello senza.
- Stato a dicembre 2026 (dati web-features 3.50.0 del 10/12/2026), da ricontrollare prima dell'uso:

  | Stato | Funzioni |
  |---|---|
  | ampiamente disponibili | `oklch()`, `color-mix()`, `light-dark()`, `:has()`, container query di dimensione, `subgrid`, maschere, `mix-blend-mode`, `text-wrap: balance`, `image-set()`, font variabili e `font-optical-sizing` |
  | appena disponibili | `backdrop-filter` (dal 16/09/2024), `@property`, sintassi del colore relativo, `@starting-style`, `font-size-adjust`, `details` con `name`, popover, `fetchpriority`, `content-visibility`, View Transitions nello stesso documento (dal 14/10/2025), comandi `command` e `commandfor` (dal 12/12/2025), container query di stile, `@scope`, `field-sizing`, `contrast-color()`, `sibling-index()`, `text-box`, animazioni guidate dallo scorrimento (dal 27/10/2026), anchor positioning e View Transitions fra documenti (dall'8/12/2026) |
  | limitate | `corner-shape` e `superellipse()`, `interpolate-size` e `calc-size()`, `text-wrap: pretty`, `prefers-reduced-transparency`, container query `scroll-state`, `hanging-punctuation`, `initial-letter`, `dialog` con `closedby`, `sizes="auto"`, `backdrop-filter` con `url()` |

- Strumenti che danno resa senza peso: `oklch()`, `color-mix()` e il colore relativo per palette e varianti; `light-dark()` per i due temi; `@property` per animare gradienti e luci su superfici piccole; `backdrop-filter` per il vetro; maschere e `mix-blend-mode` per immagini e testo; container query e `subgrid` per componenti che si adattano; animazioni guidate dallo scorrimento; View Transitions; `@starting-style` per le comparse di dialoghi e popover; font variabili.
- Nessuna libreria grafica, di animazione o 3D. La sola eccezione al CSS è uno shader scritto a mano, facoltativo e con le condizioni di [ricette-visive.md](ricette-visive.md), sezione "Movimento".

## Cinque varianti e cinque loghi

La prima idea è quasi sempre la più prevedibile, e chi ha chiesto il lavoro riconosce ciò che gli piace solo quando lo vede. Prima di costruire la pagina si mettono a confronto cinque strade vere.

1. Si scelgono cinque tipi diversi fra le sei composizioni di [ricette-visive.md](ricette-visive.md), sezione "Primo schermo: sei composizioni", o fra altre nate dallo studio. Fra una variante e l'altra cambiano sempre il tipo di composizione, i caratteri e la palette; almeno una si allontana dal settore più delle altre. Cinque versioni della stessa idea con colori diversi valgono una variante sola.
2. Ogni variante è una pagina a sé nella cartella di lavoro, in HTML e CSS veri, con i testi del primo schermo e i fatti confermati. Il suo `title` è il nome della strada e la meta description la spiega in una frase: è ciò che si legge nella pagina di scelta.
3. Se il logo manca, si preparano cinque proposte ([brand-e-materiali.md](brand-e-materiali.md), sezione "Logo").
4. `python3 SKILL_DIR/script/schermate.py --scelta --contrasto --loghi brand/proposte --uscita CARTELLA varianti/*/index.html` le fotografa a tutte le larghezze e scrive `scelta.html`: un file solo, che si apre con doppio clic e si può inoltrare, con varianti e loghi numerati.
5. Ognuna si guarda e si giudica con la griglia prima di mostrarla: una variante sotto la soglia si corregge o si sostituisce, non si presenta per fare numero.
6. Qui il lavoro si ferma, una volta sola: si mostra `scelta.html` con la raccomandata e il perché in due righe, e si aspetta la risposta ("la 3 con il logo 2", o parti di varianti diverse). Se la richiesta diceva di fare tutto da soli, o se nessuno può rispondere, vale la raccomandata e lo si dichiara nella risposta finale.
7. Le scartate restano nella cartella di lavoro con il motivo scritto nel documento dello studio.

## Revisione visiva con le schermate

Il codice da solo non dice com'è la pagina: la si guarda. Ogni sezione, ogni stato e la pagina intera passano da questo ciclo prima di dirsi finiti:
1. `schermate.py` fotografa la pagina servita con la sua CSP, uno schermo alla volta e nei due temi, con le animazioni alla fine: a 390 e 1440 px mentre si costruisce una sezione, a tutte le larghezze predefinite (390, 768, 1440, 1920 e 2560 px) per la pagina intera. Con `--fotogrammi` si guarda anche il movimento, con `--contrasto` si misura il testo sul fondo vero;
2. si aprono i fogli e si guardano, poi le singole schermate delle zone dense (titolo, inviti, prezzi, piè di pagina). Una schermata unica di tutta la pagina non serve: rimpicciolita per essere letta, un testo di 16 px ne misura meno di 5;
3. si giudica con la griglia, voce per voce, scrivendo il difetto visto con parole precise ("il titolo lascia una parola sola sull'ultima riga", "tre grigi diversi nello stesso blocco", "l'invito si confonde con il link secondario");
4. si corregge la causa nel sistema (token, componente, griglia), non il caso singolo;
5. nuova schermata e nuovo giudizio, per almeno due giri anche se il primo voto è alto, perché chi ha appena costruito vede ciò che voleva fare; si continua finché ogni voce è alla soglia, e se una sezione resta sotto dopo tre giri si ripensa la sua composizione invece di ritoccarla;
6. alla fine, la pagina accanto ai tre siti veri scelti come metro e al concorrente più curato, alle stesse larghezze e senza nomi: per ogni voce della griglia si scrive qual è la peggiore delle cinque e perché. La pagina non deve mai essere la peggiore;
7. un revisore indipendente, persona o subagent, riceve solo le schermate, il concetto e la griglia, non le conclusioni di chi ha costruito. Il gusto qui è materia di giudizio: elenca i cinque punti più brutti in ordine, dice se la pagina sembra fatta da un modello e perché, e dà i voti ([modelli.md](modelli.md), sezione "Rapporto della revisione visiva").

La resa visiva è un criterio di superamento come gli altri ([prove-e-verifica.md](prove-e-verifica.md), sezione "Criteri di superamento"): sotto la soglia, o senza schermate, il lavoro non è finito.

## Griglia di giudizio

Ogni voce da 1 a 5: 1 sbagliato, 2 debole, 3 corretto ma anonimo, 4 curato e riconoscibile, 5 da sito premiato. Soglia: ogni voce almeno 4, media almeno 4,5; un 1 o un 2 è un difetto importante.

| Voce | Che cosa si guarda | Criterio Awwwards vicino |
|---|---|---|
| Impatto del primo schermo | in cinque secondi si capisce che cosa, per chi e dove, e la pagina sembra di alta gamma | design |
| Gerarchia | un punto focale per schermo; l'occhio va da titolo a prova a invito | usabilità |
| Tipografia | abbinamento, scala, interlinea, spaziatura, a capo, cifre | design |
| Colore e luce | palette coerente, accento riservato all'azione, profondità e luce che danno materia | design |
| Composizione e ritmo | griglia, spazio, varietà fra le sezioni senza perdere unità | design |
| Immagini | qualità, coerenza del trattamento, verità, nessun segno di generazione | contenuti |
| Modernità e profondità | livelli, luce da una parte sola, materiali che si riconoscono, figure vive; né un manifesto piatto né un modello riempito | design |
| Dettaglio | allineamenti ottici, raggi concentrici, bordi, ombre, stati, icone | design |
| Movimento | funzione, durata, coreografia, nessun ritardo al contenuto, giudicato sui fotogrammi | creatività |
| Originalità e brand | elemento firma riconoscibile, nessun luogo comune, non scambiabile con un concorrente | creatività |
| Logo, se nasce con la pagina | si legge a 16 px e su due fondi, un'idea sola legata al mestiere, nessuna somiglianza con un marchio noto | creatività |
| Coerenza fra temi e larghezze | il tema scuro è progettato, il telefono non è il computer rimpicciolito | usabilità |

## Luoghi comuni da evitare

Si verificano uno per uno nella revisione visiva: quando compaiono senza un motivo di brand scritto, fanno sembrare il sito già visto o tolgono chiarezza.
- Lo schema "titolo centrato con un badge sopra e due pulsanti sotto, tre schede identiche con un'icona in un cerchio, testimonianze", ogni sezione centrata con la stessa larghezza.
- Il manifesto piatto: un titolo enorme in maiuscolo su un colore pieno, senza livelli, luce né materia.
- La stessa comparsa dal basso su ogni elemento, i componenti di una libreria lasciati con lo stile di partenza.
- Gradiente viola e blu, bagliori viola o neon, qualunque gradiente che non viene dai token; crema con una serif e un rosso ruggine; blu notte o nero con ambra o neon; grigio azzurrino pallido come fondo.
- I caratteri più diffusi come valore predefinito (Inter, Roboto, Arial, Helvetica, Montserrat, Poppins, Open Sans), e quelli diventati la scelta abituale degli strumenti che generano pagine.
- Occhielli in maiuscolo spaziato o in carattere monospaziato, etichette numerate "01 / 02 / 03", una parola del titolo in un altro colore o in corsivo con un altro carattere, badge a pillola sopra il titolo, barre d'accento sul bordo delle schede.
- Forme astratte fluttuanti, sfere sfocate e aloni messi a caso (la luce ha una causa e una direzione), testo sfumato senza motivo, illustrazioni 3D generiche, illustrazioni isometriche o di repertorio, icone da clip art, emoji al posto delle icone, finti telefoni con schermate inventate.
- Foto di repertorio generiche: strette di mano, sorrisi in ufficio, mani su una tastiera.
- Vetro su ogni elemento, ombre e angoli arrotondati uguali su tutto, sfondo a griglia di puntini senza motivo.
- Testimonianze prima che esistano recensioni reali, slogan al posto dei fatti.
