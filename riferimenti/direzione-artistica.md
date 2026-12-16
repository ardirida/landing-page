# Direzione artistica

La resa visiva è la prima delle priorità di qualità della skill ([SKILL.md](../SKILL.md), sezione "1. Regole di sempre"): chi arriva giudica la pagina in una frazione di secondo, e quel giudizio decide quanto si fida e se contatta. Questo file dice come si arriva a una pagina che regge il confronto con i siti premiati, adattata al contesto, senza perdere niente di accessibilità e prestazioni. Le regole del sistema nel codice (token, temi, tipografia fluida, movimento, finitura) sono in [design-e-contenuti.md](design-e-contenuti.md); logo e identità in [brand-e-materiali.md](brand-e-materiali.md); lo studio dei concorrenti in [studio-e-proposte.md](studio-e-proposte.md).

## Indice
- Traguardo
- Bellezza e punteggi insieme
- Riferimenti e rassegna visiva
- Concetto ed elemento firma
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
- Tre direzioni del primo schermo
- Revisione visiva con le schermate
- Griglia di giudizio
- Luoghi comuni da evitare

## Traguardo

- Il livello di un sito del giorno delle giurie di design, giudicato con gli stessi criteri. Awwwards (pagina "About evaluation", lettura del 16/12/2026) fa votare ogni sito da almeno 18 giurati, scarta i 3 voti più lontani dalla media e pesa design 40%, usabilità 30%, creatività 20% e contenuti 10%, con voti su 10; dà il sito del giorno ai voti più alti senza pubblicare una soglia, e una menzione d'onore da 6,5 in su. I CSS Design Awards danno il sito del giorno sopra una media di 8,10. La griglia di giudizio di questo file riprende quei criteri e si tiene sopra quelle soglie.
- Sui siti del giorno Awwwards vota anche una giuria di sviluppatori, che dà il suo premio sopra 7 su 10 pesando prestazioni, responsive e semantica con SEO al 20% ciascuno, markup e animazioni al 15%, accessibilità al 10%, con voci come "Content accessible with no JS" e "Pause controls for any animation that starts automatically and plays for more than 5 seconds": le regole di prestazioni, accessibilità e codice della skill coprono tutte quelle voci.
- Più curata di ogni concorrente reale della rassegna visiva, giudicata con la stessa griglia sulle loro schermate.
- Alta gamma vuol dire cura, non ornamento: proporzioni, spazio, tipografia, luce, materia e ritmo, ogni dettaglio deciso. Un effetto senza un motivo è rumore.
- Ogni contesto ha la sua espressione (sezione "Direzioni per contesto"); tutte condividono lo stesso filo moderno (sezione "Il filo moderno").
- Direzione, codice e giudizio stanno nel lavoro: HTML, CSS e JavaScript nativi scritti e guardati in schermata, nessun servizio esterno che genera l'interfaccia, nessun modello di pagina preso così com'è.

## Bellezza e punteggi insieme

Accessibilità WCAG 2.2 AA e Lighthouse 100 si raggiungono con il modo di costruire. Davanti a un conflitto si cerca prima la tecnica in questa tabella; si toglie resa solo se nessuna tecnica basta, e allora vale l'ordine di [SKILL.md](../SKILL.md): l'accessibilità è un vincolo e vince, le prestazioni sono una priorità sotto la resa visiva e il punto perso si scrive con la causa misurata.

| Che cosa si vuole | Tecnica che lo conserva |
|---|---|
| Un colore del brand vivo che come testo resta sotto 4,5:1 | stessa tinta in OKLCH con la luminosità spostata fino alla soglia per il testo piccolo; il colore pieno resta su superfici, pulsanti con testo grande, grafica e titoli sopra 24 px (3:1) |
| Testo sopra una fotografia | velatura o gradiente locale sotto il testo, misurato nel punto peggiore; foto scelta o tagliata con una zona calma per il testo |
| Caratteri espressivi | un file variabile per famiglia, sottoinsieme ai glifi usati, precaricamento dei file del primo schermo, metriche di riserva corrette ([prestazioni.md](prestazioni.md), sezione "Caratteri") |
| Una grande immagine nel primo schermo | AVIF con riserva WebP, taglio apposta per il telefono con `<picture>`, `fetchpriority="high"`, qualità minima misurata ([prestazioni.md](prestazioni.md), sezione "Immagini") |
| Un video d'atmosfera | fotogramma fisso come elemento LCP, video muto caricato dopo il primo disegno e solo senza movimento ridotto, con pausa |
| Animazioni ricche | solo `transform` e `opacity`, animazioni guidate dallo scorrimento in CSS, View Transitions, nessuna libreria |
| Vetro e vetro liquido | pochi strati di superficie limitata, effetto dentro `@supports`, superfici piene per le preferenze di sistema, misura su un telefono economico |
| Grana, texture, motivi | SVG piccolo o immagine minuscola ripetuta, mai una foto grande usata come texture |
| Profondità e luce | gradienti e ombre a strati nel CSS, `@property` per animarli dove serve |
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
- Le schermate dei riferimenti si salvano nella cartella dei materiali di lavoro, fuori dal sito; si guardano, non si copiano: nessun impaginato, testo, immagine o codice di un riferimento entra nella pagina, per rispetto del diritto d'autore e perché una copia non distingue il cliente.
- Si annotano i gusti visivi del cliente, se li ha dati: sono dati per la direzione, non vincoli.

## Concetto ed elemento firma

- Il concetto è una frase che lega mestiere, pubblico e sensazione, per esempio per un noleggio con conducente "la calma di un'auto di notte in città", per un fruttivendolo "il banco del mattino: colori veri e mani che scelgono".
- Da tre a quattro tratti visivi nella forma "è / non è" ("preciso, non freddo"), coerenti con il tono di voce ([studio-e-proposte.md](studio-e-proposte.md), sezione "Tono di voce").
- Un solo elemento firma, riconoscibile e con un motivo nel brand, che ritorna con coerenza nella pagina e nei materiali: una linea sottile che ricorda una strada, un arco ripreso dalla finestra dello studio, il cartellino del prezzo del mercato, i numeri delle sezioni del codice civile in serif grande per uno studio legale, una grana di carta del listino. Si usa con misura: due o tre apparizioni forti valgono più di dieci deboli.
- Il concetto, i tratti e l'elemento firma stanno nel documento dello studio e nel manuale del brand ([brand-e-materiali.md](brand-e-materiali.md), sezione "Manuale del brand").

## Direzioni per contesto

Punti di partenza, da confermare con lo studio e da allontanare dai concorrenti diretti: la stessa scelta di tutti i concorrenti non distingue.

| Contesto | Sensazione | Caratteri | Colore e luce | Immagini | Movimento |
|---|---|---|---|---|---|
| Noleggio con conducente, servizi di alta gamma | notte, calma, precisione | serif ad alto contrasto per i titoli, grottesco sobrio per il testo | un neutro profondo che non sia nero né blu notte (per esempio un verde o un bruno molto scuri), un accento preso dai materiali dell'auto o del servizio, luce radente | fotografia notturna di strade e interni, grana fine | lento, dissolvenze lunghe |
| Studio dentistico, sanità | fiducia, calma, pulizia senza freddezza | sans umanista, titoli in serif morbido o in sans ampio | bianchi caldi, un colore naturale (salvia, sabbia, terracotta chiara), niente azzurro clinico senza un motivo | foto vere dello studio a luce naturale, persone con il consenso | sobrio, rassicurante |
| Fruttivendolo, alimentari, mercato | freschezza, abbondanza, mani | serif espressiva o grottesco pieno e caldo | colori pieni presi dai prodotti fotografati, carta, grana | foto ravvicinate dei prodotti veri, scontorni, luce del mattino | vivace e breve |
| Studio legale, notaio, commercialista | autorevolezza, chiarezza, riservatezza | serif editoriale, impaginazione da rivista | carta e inchiostro, un colore profondo | ritratti veri o nessuna persona; niente martelletti né bilance | minimo |
| Palestra, allenatore | energia, progresso | grottesco condensato in peso forte | contrasto alto, un accento acceso | foto vere in movimento, tagli dinamici | cinetico ma breve |
| Ristorante | sensi, convivialità | serif calda o carattere da insegna | toni caldi presi dal locale | piatti veri a luce bassa | lento |
| Idraulico, elettricista, artigiano | affidabilità, rapidità | grottesco robusto, numeri grandi | contrasto alto, il colore del furgone o del brand | lavori, attrezzi e furgone veri | minimo, tutto a un tocco |
| Software per imprese | precisione, controllo | sans tecnica di qualità; il monospaziato solo per dati veri | neutri con un accento, tema scuro curato quanto il chiaro | schermate vere del prodotto | microinterazioni dell'interfaccia |
| Corso di formazione | progresso, chiarezza | sans amichevole e molto leggibile | colori luminosi e ordinati | persone vere in aula, programma impaginato | sobrio |
| Studio di architettura, design | spazio, materia | grottesco o serif sottile, molto spazio | neutri, la fotografia domina | foto grandi a tutta pagina | transizioni lente |

## Il filo moderno

Ogni pagina, in ogni settore, condivide questi tratti; cambia la loro intensità:
- tipografia come immagine: un titolo grande con una scala fluida ampia, interlinea stretta e spaziatura misurata;
- profondità a livelli: superficie, contenuto, livelli che stanno sopra (barra, barra di contatto, dialoghi) e il vetro solo su quelli;
- luce: gradienti morbidi presi dai colori del brand, bagliori locali, filetti di luce di un pixel sui bordi;
- materia: una grana leggera, superfici che sembrano carta, vetro, metallo o tessuto secondo il concetto;
- movimento con una funzione, coreografato, interrompibile;
- dettaglio: raggi concentrici, allineamenti ottici, un solo set di icone, stati di ogni comando disegnati;
- una fotografia vera e forte, presa dal soggetto, che occupa una parte importante del primo schermo.

## Caratteri

- Criteri, tutti insieme: personalità coerente con il concetto; leggibilità a 16 px sul telefono; lettere accentate italiane (À È É Ì Ò Ù à è é ì ò ù), il simbolo € e le virgolette tipografiche; cifre tabellari; i pesi e gli assi che servono, meglio un file variabile, con l'asse della dimensione ottica dove c'è; licenza per web, stampa, immagini e logo; ospitato sul dominio in WOFF2; non scelto perché è il valore predefinito di uno strumento.
- Abbinamento: un carattere con personalità per i titoli e uno neutro per il testo, al massimo due famiglie; il contrasto nasce dal genere (serif e sans) o dalla larghezza, con altezze della x vicine; in alternativa una sola famiglia ricca di pesi e larghezze.
- Dettagli che si vedono: spaziatura negativa nei titoli molto grandi, misurata a occhio sulla schermata; interlinea da 1,0 a 1,15 nei titoli display, provata con una riga che contiene maiuscole accentate (È, À) sotto una riga con discendenti (g, p, q): gli accenti non toccano la riga sopra e non vengono tagliati da maschere, `overflow: hidden` delle comparse o `text-box-trim`, altrimenti si alza l'interlinea di quel titolo; `font-optical-sizing: auto`; cifre tabellari dove i numeri si allineano; nessuna parola sola in fondo a un titolo (`text-wrap: balance`); corsivi e grassetti veri, mai inventati dal browser.
- Prova: per due o tre coppie candidate si costruisce la stessa porzione di pagina (titolo, paragrafo, prezzi, numeri, lettere accentate, pulsante) e la si guarda in schermata a 390 e 1440 px nei due temi; vince la coppia con il voto più alto alla voce "Tipografia" della griglia.
- Famiglie di partenza con licenza SIL Open Font License 1.1, lettere accentate italiane ed € presenti nei file del repository ufficiale di Google Fonts (verifica del 16/12/2026). Sono punti di partenza da provare insieme ad almeno un'alternativa trovata nello studio, non un elenco fisso: un elenco usato da tutti diventa a sua volta un luogo comune.

  | Sensazione | Famiglie | Assi utili |
  |---|---|---|
  | lusso, contrasto alto | Bodoni Moda, Gloock, Cormorant, Playfair Display, DM Serif Display | Bodoni Moda: dimensione ottica e peso |
  | editoriale, autorevole | Newsreader, Source Serif 4, Literata, EB Garamond, IBM Plex Serif | Newsreader, Source Serif 4, Literata: dimensione ottica |
  | calda, morbida | Fraunces, Young Serif, Instrument Serif | Fraunces: morbidezza (SOFT), stranezza (WONK), dimensione ottica, peso |
  | neutra per il testo | Instrument Sans, Hanken Grotesk, Schibsted Grotesk, Albert Sans, Inter Tight, Onest, Figtree, Work Sans | Instrument Sans: larghezza |
  | espressiva, tecnica | Mona Sans, Hubot Sans, Archivo, Familjen Grotesk, Syne, Sora, Epilogue, Red Hat Display, Unbounded | Mona Sans, Hubot Sans, Archivo: larghezza |
  | condensata, forte | Big Shoulders, Anton | Big Shoulders: dimensione ottica |

- Playfair Display, DM Serif Display, Mona Sans, Hubot Sans e le famiglie IBM Plex hanno un nome riservato nella licenza: un sottoinsieme è una versione modificata e cambia nome ([codice-e-struttura.md](codice-e-struttura.md), sezione "Dipendenze").
- I caratteri della licenza ITF Free Font License 2.0 di Fontshare (per esempio Satoshi, General Sans, Clash Display, Cabinet Grotesk) ammettono uso commerciale, sito ospitato in proprio, stampa e logo, ma vietano senza consenso scritto sottoinsiemi e conversioni di formato: si usano i WOFF2 dell'archivio così come sono, e il loro peso si misura.
- Inter, Roboto, Arial, Helvetica, Montserrat, Poppins e Open Sans, e le famiglie che ricorrono nelle pagine prodotte dagli strumenti di generazione (per esempio Space Grotesk, DM Sans, Plus Jakarta Sans, Manrope, Outfit, Geist, Bricolage Grotesque), si usano solo con un motivo di brand scritto.

## Colore e luce

- Una tinta dominante, una di supporto e un accento netto riservato all'azione principale; neutri leggermente tinti con la tinta del brand, non grigi puri. La pagina si impegna: bianco vero, un tono profondo o un colore pieno, non un grigio azzurrino che non dice niente.
- Ogni colore ha una scala in OKLCH (per esempio undici gradini di luminosità con la stessa tinta) da cui i token prendono i ruoli; le coppie di testo e fondo si scelgono dalla scala con il contrasto calcolato ([design-e-contenuti.md](design-e-contenuti.md), sezione "Colore").
- Il tema scuro è la stessa idea di notte: superfici a gradini di luminosità invece delle ombre, accento meno saturo, fotografie che reggono il fondo scuro.
- Luce: gradienti radiali sovrapposti dietro le superfici di vetro, un bagliore che segue il puntatore sui computer, un filetto chiaro in alto sui bordi delle superfici sollevate, ombre a due o tre strati con sfocatura crescente e tinte del colore dello sfondo, mai nere pure.

## Composizione

- La composizione nasce dalla struttura studiata ([conversione-e-usabilita.md](conversione-e-usabilita.md), sezione "Ordine delle sezioni"), non da uno schema generico.
- Un punto focale per schermo; contrasto di scala netto (un titolo molto grande accanto a un testo piccolo); spazio generoso come segno di cura; ritmo verticale costante dai token.
- Una griglia sola per tutta la pagina, con sezioni che la usano in modi diversi: a tutta larghezza, divise in modo asimmetrico, con un'immagine che esce dalla colonna, con il testo che si sovrappone a una foto velata. Varietà fra le sezioni, unità della griglia.
- Il primo schermo è bilanciato e senza vuoti; le sezioni sotto sono finite quanto la prima, usano tutta la larghezza e mettono in evidenza i numeri veri.
- Regione comune: ciò che sta insieme nel significato condivide un contorno o uno sfondo, ciò che è separato no.
- Posizione seriale: si ricordano meglio il primo e l'ultimo elemento di una serie, dove vanno le cose importanti, come il contatto in apertura e in chiusura.
- Picco e fine: un momento forte a metà pagina (la prova più convincente) e una chiusura curata (l'invito finale e la conferma d'invio).
- Una griglia di schede (anche a mosaico) si usa solo se ogni casella ha un contenuto vero e diverso; schede identiche con un'icona in un cerchio sono un luogo comune.

## Vetro e vetro liquido

- Il vetro dà gerarchia ai livelli che stanno sopra il contenuto (barra di navigazione, barra di contatto, dialoghi, una scheda in evidenza), non a ogni elemento, e si usa dove dietro c'è luce o colore da far vedere: una sfocatura su un fondo uniforme non si legge come vetro e costa.
- Vetro: superficie semitrasparente con `backdrop-filter: blur()` e una leggera saturazione dello sfondo, un bordo sottile a bassa opacità che dà spessore, luce interna, ombre a strati, una grana leggera che evita le bande nei gradienti. Con uno sfondo ricco serve più sfocatura: il Nielsen Norman Group (giugno 2024) osserva che a 25 px i bordi dietro restano riconoscibili e suggerisce di sfocare di più sopra sfondi complessi.
- Vetro liquido: è il materiale che Apple ha presentato il 9 giugno 2025, traslucido, che riflette e rifrange ciò che ha intorno, con riflessi speculari che rispondono al movimento e una tinta che si adatta al contenuto. Le linee guida di Apple lo riservano al livello dei comandi e della navigazione che galleggia sopra i contenuti ("Don't use Liquid Glass in the content layer"), chiedono di usarlo "sparingly" e, nella variante trasparente sopra contenuti chiari, un velo scuro al 35% sotto il testo.
- Sul web si rende con la stessa superficie: spessore dato da un riflesso speculare sul bordo superiore e da una luce interna più forte, angoli continui, tinta adattata con `color-mix()` al colore della superficie, e sui computer un riflesso che segue il puntatore. La rifrazione con un filtro SVG in `backdrop-filter: url()` resta esclusa: funziona solo nei browser Chromium, e la guida di Chrome stessa (novembre 2026) dice di non usarla perché Safari e Firefox non la applicano.
- Il testo sopra il vetro rispetta il contrasto nel punto peggiore che può passare dietro, con un velo sotto il testo quando serve (tecnica G18 del W3C). `prefers-reduced-transparency` esiste solo nei browser Chromium (dicembre 2026), quindi su iPhone chi ha attivato "Riduci trasparenza" vede comunque il vetro: il contrasto deve reggere anche senza quella preferenza. Con `prefers-reduced-transparency: reduce`, `prefers-contrast: more`, `forced-colors: active` o senza supporto di `backdrop-filter` (dentro `@supports`) le superfici diventano piene.
- La sfocatura costa: su un telefono di fascia media un ingegnere di Mozilla ha misurato 24 ms di GPU per fotogramma con `backdrop-filter` contro 2 ms senza, e più superfici di vetro nello stesso riquadro sommano il costo. Pochi strati, di superficie limitata, mai animati, misurati su un telefono economico.

## Immagini e materia

- Un solo stile fotografico per tutta la pagina: soggetti, luce, inquadrature, trattamento del colore coerente con la palette ([design-e-contenuti.md](design-e-contenuti.md), sezione "Immagini che non sembrano generate").
- Un'immagine forte, presa dal soggetto, occupa una parte importante del primo schermo; le altre hanno ciascuna un posto e un motivo.
- Le forme dell'elemento firma possono ritagliare le immagini (maschere statiche, angoli, archi), sempre con lo stesso disegno.
- Illustrazioni, se servono: poche forme sicure, una sola direzione della luce, ogni forma con il suo lato in ombra e il suo bordo di luce, da tre a cinque piani di profondità; proporzioni vere per gli oggetti fabbricati.

## Movimento che si nota

- L'arrivo sulla pagina è una piccola coreografia di al massimo 800 ms che accompagna l'immagine senza nasconderla, la luce e l'invito; il titolo `h1` e i testi sono visibili dal primo fotogramma ([design-e-contenuti.md](design-e-contenuti.md), sezione "Movimento e interazioni").
- Allo scorrimento le sezioni compaiono una volta sola, con spostamenti brevi; le immagini possono avere una parallasse leggera; i numeri e le prove arrivano quando entrano nello schermo.
- I comandi rispondono subito al tocco e al passaggio del puntatore con luce e profondità, non con salti; il cambio di tema passa con una transizione.
- Ogni movimento ha la sua durata e la sua curva dai token, e con il movimento ridotto restano solo dissolvenze brevi.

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

- Strumenti che danno resa senza peso: `oklch()`, `color-mix()` e il colore relativo per palette e varianti; `light-dark()` per i due temi; `@property` per animare gradienti e luci; `backdrop-filter` per il vetro; maschere e `mix-blend-mode` per immagini e testo; container query e `subgrid` per componenti che si adattano; animazioni guidate dallo scorrimento; View Transitions; `@starting-style` per le comparse di dialoghi e popover; font variabili.
- Nessuna libreria grafica, di animazione o 3D per un effetto che il CSS fa da solo.

## Tre direzioni del primo schermo

1. Si scrivono tre direzioni distinte, ciascuna con nome, concetto in una frase, coppia di caratteri, palette con i ruoli, schema della composizione, effetti scelti ed elemento firma. Distinte vuol dire che cambiano almeno tre fra genere dei caratteri, temperatura e luminosità della palette, composizione, trattamento delle immagini, elemento firma.
2. Ogni direzione si costruisce in HTML e CSS veri, con i testi definitivi del primo schermo, come pagina a sé nella cartella di lavoro.
3. Si prendono le schermate a 390×844 e 1440×900 px, nel tema chiaro e nello scuro, e si guardano davvero (sezione "Revisione visiva con le schermate").
4. Ogni direzione si giudica con la griglia; vince la media più alta con tutte le voci alla soglia. Le altre si scartano per scritto, con il motivo, nel documento dello studio.
5. Se il cliente vuole scegliere lui, vede le tre direzioni in schermata con la raccomandazione ([studio-e-proposte.md](studio-e-proposte.md), sezione "Come si presenta una proposta"); intanto il lavoro prosegue sulla raccomandata.

## Revisione visiva con le schermate

Il codice da solo non dice com'è la pagina: la si guarda. Ogni sezione, ogni stato e la pagina intera passano da questo ciclo prima di dirsi finiti:
1. schermate stabili con un browser senza interfaccia (per esempio Playwright; se manca, vale il paragrafo "Strumenti" in testa a [SKILL.md](../SKILL.md): nessun voto senza schermata), con i caratteri caricati (`document.fonts.ready`) e le animazioni ferme alla fine, a 390×844 e 1440×900 px, nei due temi, e per gli stati del modulo e dei comandi;
2. le immagini si aprono e si guardano: la schermata intera e ritagli ingranditi delle zone dense (titolo, inviti, schede, prezzi, piè di pagina);
3. si giudica con la griglia, voce per voce, scrivendo il difetto visto con parole precise ("il titolo lascia una parola sola sull'ultima riga", "tre grigi diversi nello stesso blocco", "l'invito si confonde con il link secondario");
4. si corregge la causa nel sistema (token, componente, griglia), non il caso singolo;
5. nuova schermata e nuovo giudizio, finché ogni voce è alla soglia; se una sezione resta sotto dopo tre giri, si ripensa la sua composizione invece di ritoccarla;
6. alla fine, la pagina intera accanto ai due riferimenti più vicini e al concorrente più curato, alle stesse larghezze: la pagina deve vincere su ogni voce;
7. un revisore indipendente, persona o subagent, riceve solo le schermate, il concetto e la griglia, non le conclusioni di chi ha costruito, e restituisce i voti con i difetti visti.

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
| Dettaglio | allineamenti ottici, raggi concentrici, bordi, ombre, stati, icone | design |
| Movimento | funzione, durata, coreografia, nessun ritardo al contenuto, giudicato sui fotogrammi | creatività |
| Originalità e brand | elemento firma riconoscibile, nessun luogo comune, non scambiabile con un concorrente | creatività |
| Coerenza fra temi e larghezze | il tema scuro è progettato, il telefono non è il computer rimpicciolito | usabilità |

## Luoghi comuni da evitare

Si verificano uno per uno nella revisione visiva: quando compaiono senza un motivo di brand scritto, fanno sembrare il sito già visto o tolgono chiarezza.
- Lo schema "titolo centrato, tre schede identiche con un'icona in un cerchio, testimonianze", ogni sezione centrata con la stessa larghezza.
- Gradiente viola e blu, bagliori viola o neon, qualunque gradiente che non viene dai token; crema con una serif e un rosso ruggine; blu notte o nero con ambra o neon; grigio azzurrino pallido come fondo.
- I caratteri più diffusi come valore predefinito (Inter, Roboto, Arial, Helvetica, Montserrat, Poppins, Open Sans), e quelli diventati la scelta abituale degli strumenti che generano pagine.
- Occhielli in maiuscolo spaziato o in carattere monospaziato, etichette numerate "01 / 02 / 03", una parola del titolo in un altro colore o in corsivo con un altro carattere, badge a pillola sopra il titolo, barre d'accento sul bordo delle schede.
- Forme astratte fluttuanti, illustrazioni 3D generiche, illustrazioni isometriche o di repertorio, icone da clip art, emoji al posto delle icone, finti telefoni con schermate inventate.
- Vetro su ogni elemento, ombre e angoli arrotondati uguali su tutto, sfondo a griglia di puntini senza motivo.
- Testimonianze prima che esistano recensioni reali, slogan al posto dei fatti.
