# Interfaccia moderna, testi e immagini

Le regole che portano la direzione artistica nel codice e nei testi: brand e tono di voce, sistema di design a token, temi chiaro e scuro, tipografia e colore, layout, telefono, movimento, icone, documento dei testi, leggibilità, immagini e passata di finitura. Il codice da cui si parte è in [ricette-visive.md](ricette-visive.md). Traguardo, riferimenti, concetto, scelte estetiche, vetro, composizione, griglia di giudizio e luoghi comuni da evitare sono in [direzione-artistica.md](direzione-artistica.md): ogni scelta viene dal brand, dal pubblico e dal contenuto, non dai valori predefiniti di uno strumento, e accessibilità e prestazioni si raggiungono con la tecnica, senza togliere resa (sezione "Bellezza e punteggi insieme" di quel file).

## Indice
- Brand e tono di voce del cliente
- Sistema di design
- Temi chiaro e scuro
- Tipografia
- Colore
- Layout
- Telefono e tocco
- Movimento e interazioni
- Icone e logo nella pagina
- Dettagli che fanno la differenza
- Funzioni CSS e HTML moderne: come usarle
- Documento dei testi
- Testi che non sembrano scritti da un'AI
- Leggibilità
- Microtesti: messaggi ed etichette
- Tipografia italiana
- Immagini che non sembrano generate
- Passata di finitura

## Brand e tono di voce del cliente

- La guida del brand (logo, colori, caratteri, forme, immagini) e il tono di voce sono dati in ingresso: vincono sui gusti di chi scrive e sui valori predefiniti degli strumenti. Se mancano o non reggono la valutazione, si studiano e si propongono con il metodo di [studio-e-proposte.md](studio-e-proposte.md).
- I colori del brand diventano token per ruolo, con i contrasti verificati in entrambi i temi. Se un colore del brand non raggiunge il contrasto per il testo, si usa una sua variante più scura o più chiara per il testo e lo si dichiara.
- Ogni testo si confronta con le regole del tono di voce (registro, parole da usare e da evitare, lunghezza delle frasi) prima della consegna.

## Sistema di design

- Un'interfaccia curata viene percepita come più facile da usare: la cura visiva fa parte dell'usabilità. Quando il pubblico comprende molte persone adulte e anziane che usano il telefono, leggibilità, contrasto e chiarezza pesano più di ogni effetto.
- Termine di paragone per la cura: un'applicazione nativa ben fatta, di iOS sul telefono e di macOS sul computer, in ogni stato e a ogni larghezza. Si confronta la finitura (stati, tocco, scorrimento, tipografia, allineamenti), non lo stile, che viene dal brand.
- Dal sistema operativo si eredita il comportamento, non l'aspetto: scorrimento nativo, tastiere e selettori nativi dei campi, preferenze di sistema (tema, movimento, trasparenza, contrasto, dimensione del testo).
- Token per tutto ciò che si ripete: colori per ruolo (`--color-surface`, `--color-text`, `--color-accent`), scala degli spazi, scala tipografica, raggi, ombre ed elevazione, durate e curve del movimento, livelli di sovrapposizione (`z-index`).
- Pochi valori per scala (per esempio 6-8 spazi, 3 raggi, 3 elevazioni): la coerenza si vede più della quantità.
- Dettaglio ottico nei token: raggi concentrici (il raggio interno è quello esterno meno lo spessore che li separa), filetti di un pixel, ombre solo nei livelli dichiarati.
- Componenti con tutti gli stati disegnati: normale, passaggio, focus, attivo, disabilitato, caricamento, errore, vuoto.
- L'utente non legge, riconosce forme: lo stesso problema si risolve nello stesso modo in tutta la pagina, e un errore, un'attesa, una conferma hanno lo stesso componente e lo stesso tono ovunque, con e senza JavaScript.
- Si riusano i componenti già presenti (pulsanti, avvisi, messaggi del modulo, finestre) e le icone del set scelto; un pezzo nuovo si scrive solo se nessuno di quelli esistenti fa il lavoro.
- Su una landing esistente ogni miglioramento si fa dentro l'estetica del sistema esistente (variabili CSS, temi, componenti già in uso). Un intervento su testi o comportamento cambia che cosa la pagina dice e come si comporta, non il suo aspetto; un cambiamento di aspetto si fa solo quando il lavoro lo chiede, e si propone al cliente con le alternative.
- Ogni pagina si prova dalla larghezza di 320 px a quella di uno schermo grande, non solo ai punti di rottura, e ogni sezione chiude con la passata di finitura (ultima sezione).

## Temi chiaro e scuro

- All'apertura il tema segue il dispositivo (`prefers-color-scheme`); un interruttore a due stati permette di passare all'altro tema, e la scelta si ricorda (preferenza chiesta dall'utente: strumento tecnico) e prevale.
- Il comando è un solo `button` con due stati, chiaro e scuro, senza una terza opzione "automatico": il tema del dispositivo vale già come punto di partenza, e un comando a tre stati costa una scelta in più a chi visita. Il nome accessibile dice l'azione ("Passa al tema scuro") e si aggiorna a ogni cambio ([accessibilita.md](accessibilita.md)).
- L'interruttore del tema nasce con `hidden` nell'HTML e lo mostra lo script, perché senza JavaScript non funzionerebbe.
- Finché il visitatore non sceglie, il tema segue il dispositivo anche quando cambia a pagina aperta, subito, senza lampo e senza ricaricare: con le sole media query CSS il cambio è immediato; lo script ascolta il cambio (`matchMedia(...).addEventListener("change", ...)`) solo per ciò che il CSS non fa.
- La preferenza si salva solo dopo una scelta esplicita: il tema ricavato dal dispositivo non si salva. Nello storage del browser va solo la scelta del tema.
- La scelta salvata si applica prima del primo disegno con un piccolo script in linea nel `head` (con hash nella CSP), così la pagina non lampeggia nel tema sbagliato. Lo script:
  - gira dentro `try/catch`, perché con lo storage negato (navigazione privata) il browser lancia un errore: allora la scelta vale solo per quella visita e il tema segue il dispositivo senza rompere la pagina;
  - legge un valore salvato con la data (`{ valore, salvato }`) e lo accetta solo se è uno dei temi ammessi e se ha meno di 12 mesi, la durata dichiarata nell'informativa sui cookie;
  - imposta `data-theme` sulla radice e i `theme-color`.
- Con `light-dark()` ogni token tiene i due valori in una riga: `color-scheme: light dark` sulla radice e `light` o `dark` da soli in `:root[data-theme="light"]` e `:root[data-theme="dark"]`, così token, controlli nativi e barre di scorrimento seguono insieme anche il tema scelto a mano. `color-scheme: light dark` senza le due regole del tema scelto lascia l'interruttore a metà.
- Dove i browser da servire non hanno `light-dark()`, i token stanno in tre blocchi uguali: radice, `@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { ... } }` e `:root[data-theme="dark"]`, ciascuno con il suo `color-scheme`; un token che manca in uno dei tre lascia quel tema a metà.
- `theme-color`: due `<meta name="theme-color">` con `media="(prefers-color-scheme: light)"` e `media="(prefers-color-scheme: dark)"`, prima dello script del tema. Con una scelta manuale lo script mette `media="all"` sul meta del tema scelto e `media="not all"` sull'altro, così anche la barra del browser segue la scelta. Con un framework si controlla l'HTML prodotto: alcuni deduplicano i meta per nome e ne lasciano uno solo.
- Immagini diverse per tema (schermate di un prodotto, illustrazioni) con `<picture>` e `<source media="(prefers-color-scheme: dark)">` e `(prefers-color-scheme: light)`. Con una scelta manuale, lo script nel `head`, che gira prima che il corpo sia letto, riscrive i `media` delle `source` man mano che arrivano (con un `MutationObserver` fermato a `DOMContentLoaded`): per il tema scelto la condizione sul tema diventa `(min-width: 0px)`, per l'altro `not all`; il valore originale resta in un attributo `data-` per tornare al tema del dispositivo. Così si scarica solo l'immagine del tema scelto.
- Il tema scuro non è l'inversione del chiaro: superfici grigio scuro (non nero puro), testo non bianco puro, colori d'accento meno saturi, ombre sostituite da superfici più chiare per l'elevazione.
- Contrasti calcolati e provati in entrambi i temi, per ogni stato.
- Variante per `prefers-contrast: more`: testo almeno 7:1, bordi almeno 3:1, nessuna superficie trasparente, niente sfocature, grana o sfumature. Con `forced-colors: active` i colori del sistema vincono su quelli del brand.

## Tipografia

- Scala fluida con `clamp()` fra un minimo leggibile su telefono e un massimo per schermi grandi; corpo del testo almeno 16 px.
- `text-wrap: balance` per i titoli, `text-wrap: pretty` per i paragrafi; `hyphens: auto` con `lang` corretto dove le colonne sono strette.
- Righe da 45 a 75 caratteri (sul telefono verso il minimo, sul computer `max-inline-size: 65ch`), interlinea 1,5-1,7 nel corpo, più stretta nei titoli grandi.
- In un titolo grande nessun articolo, preposizione o numero resta appeso a fine riga: si lega alla parola che segue con uno spazio che non si spezza (`a&nbsp;Bergamo`).
- Al massimo due famiglie, con pesi scelti per ruolo; caratteri con licenza valida per web, stampa e immagini. I titoli usano i caratteri del brand, mai il carattere di sistema.
- Nessun grassetto o corsivo inventato dal browser: si servono i pesi e gli stili usati e si imposta `font-synthesis: none`. Con `font-synthesis: none` un corsivo usato ma non servito compare dritto senza avvisi: ogni stile usato nei testi ha il suo file nel sottoinsieme dei caratteri.
- Cifre tabellari (`font-variant-numeric: tabular-nums`) ovunque i numeri si allineano o cambiano: tabelle, orari, telefono, anni, contatori, tempo che scorre.
- Negli importi (listini, preventivi) cifre allineate a destra e valuta attaccata all'importo con uno spazio che non si spezza.

## Colore

- Palette definita in OKLCH (luminosità percepita uniforme), con `color-mix()` per le varianti e `light-dark()` per i valori dei due temi dove il supporto è sufficiente.
- Un colore d'accento per le azioni principali, usato con parsimonia, così l'invito all'azione si vede subito.
- Ogni coppia testo e sfondo verificata (4,5:1 per il testo, 3:1 per testo grande e componenti).
- Ogni token OKLCH sta dentro il gamut sRGB, e lo script dei contrasti lo verifica: fuori gamut il browser riduce il colore a un valore che lo script non ha misurato. Il contrasto si calcola con la formula WCAG sul valore sRGB, non sulla luminosità L di OKLCH. Un accento più saturo per gli schermi P3 si aggiunge dentro `@media (color-gamut: p3)`, con il contrasto calcolato anche su quel valore.
- `accent-color` per caselle, opzioni e barre native, coerente con il brand.
- Testo con gradiente (`background-clip: text`): colore pieno di riserva (`-webkit-text-fill-color` ripristinato) dove il gradiente non è supportato e con `forced-colors`; contrasto misurato nel punto più chiaro del gradiente rispetto allo sfondo, in entrambi i temi.
- Un gradiente che non viene dai token è un difetto.

## Layout

- CSS Grid per le strutture, `subgrid` per allineare contenuti di schede vicine, Flexbox per le righe.
- Container query per i componenti che cambiano in base allo spazio disponibile, non alla larghezza dello schermo.
- Proprietà logiche, `dvh` o `svh` per l'altezza reale sui telefoni, `scrollbar-gutter: stable` per evitare spostamenti.
- Il layout regge testi più lunghi del 40% (testi cambiati in futuro, nomi lunghi, testo ingrandito), e la prova sui trabocchi gira anche con i testi allungati.
- Nomi e recapiti non si troncano: telefono, email e nomi dei comuni vanno a capo (per un indirizzo email lungo `overflow-wrap: anywhere`) invece di finire con i puntini. Dove un testo si tronca (un'anteprima), il valore intero resta raggiungibile con un tocco o da tastiera, non solo al passaggio del puntatore.
- Lo spazio per il messaggio di esito del modulo è riservato, così la pagina non salta.
- Una casella accanto a un'etichetta lunga, dentro un contenitore flex, si restringe quando l'etichetta va a capo: `flex-shrink: 0` sulla casella la tiene della sua misura.
- L'invito all'azione principale è raggiungibile in ogni momento sul telefono: regole in [conversione-e-usabilita.md](conversione-e-usabilita.md).

## Telefono e tocco

- Telefono e computer si progettano insieme, come due composizioni dello stesso contenuto: chi parte da una sola larghezza finisce per stirare o rimpicciolire l'altra. Il contenuto è lo stesso: niente di importante sparisce sul telefono per farci stare il resto.
- Il testo dei campi misura almeno 16 px: sotto, i browser di iOS ingrandiscono la pagina al tocco.
- Sul telefono gli effetti si alleggeriscono: al massimo due superfici sfocate insieme, scene ferme più corte, nessun effetto legato al puntatore.
- Nessun segno di pagina web sotto il dito: niente lampo grigio al tocco (`-webkit-tap-highlight-color: transparent`, con uno stato premuto proprio al suo posto); `user-select: none` solo sui comandi, mai sul testo informativo come il numero di telefono, che resta copiabile; `-webkit-touch-callout: none` sui comandi, non sui collegamenti `tel:` e `mailto:`, dove il menu di sistema serve.
- Il rimbalzo e il "trascina per aggiornare" del sistema restano sulla pagina, perché sono comportamenti nativi che chi visita si aspetta; menu e finestre che scorrono hanno `overscroll-behavior: contain`, così lo scorrimento non passa alla pagina sotto.
- Gli effetti di passaggio del puntatore stanno dentro `@media (hover: hover)`, così non restano accesi dopo il tocco.
- Aree sicure dello schermo (tacche, angoli arrotondati) rispettate: `viewport-fit=cover` nel meta `viewport` e margini con `env(safe-area-inset-*)`, in particolare sotto la barra di contatto fissa.
- Nessun gesto senza un comando gemello che si usa con un tocco o da tastiera.

## Movimento e interazioni

- Ogni movimento ha una funzione: spiega un cambio di stato (invio, errore, menu, tema, sezione che entra) oppure dà vita al brand senza distrarre; non è decorazione continua.
- Ogni movimento è interrompibile: un'animazione in corso non blocca tocco né tastiera, un menu che si sta aprendo si richiude subito, lo scorrimento morbido verso un'ancora si ferma appena il visitatore scorre.
- Nulla si muove accanto al testo mentre lo si legge, e nessun effetto ritarda il telefono e WhatsApp. La parallasse si usa su marchio, immagini e motivi, mai sul testo.
- Nessun festeggiamento animato (per esempio coriandoli) sull'esito dell'invio: chi scrive per un problema è preoccupato, e la conferma si cura con la chiarezza e un movimento sobrio che segnala il cambio di stato.
- Durate brevi (150-350 ms per le micro-interazioni, 500-900 ms per una scena a tempo), curve morbide, solo `transform` e `opacity`; `transition` elenca le proprietà, mai `transition: all`.
- View Transitions per il passaggio fra stati (apertura del menu, invio del modulo, cambio di tema), come miglioramento progressivo.
- Animazioni legate allo scorrimento con `animation-timeline: view()` o `scroll()` dove supportate, altrimenti `IntersectionObserver`; mai un listener di scorrimento che ricalcola il layout.
- Comparse allo scorrimento solo come miglioramento: lo script marca la radice (per esempio `data-js`) prima del primo disegno, e solo le regole legate a quel segno nascondono gli elementi da far comparire. Senza JavaScript, senza `IntersectionObserver` o con movimento ridotto tutto è visibile da subito; gli elementi della sezione aperta da un'ancora nell'indirizzo si mostrano subito; la stampa li mostra tutti. Lo script toglie e non aggiunge: senza di lui la pagina si legge per intero.
- Effetti da scegliere secondo il brand, preferendo il CSS alle librerie: luce che segue il puntatore sul vetro, bordi che si accendono vicino al puntatore, inclinazione 3D leggera delle schede, pulsanti magnetici sui primari, barra che si stacca allo scorrimento, barra di avanzamento con `animation-timeline: scroll()`, comparse a taglio di immagini e riquadri con due `transform` opposti ([ricette-visive.md](ricette-visive.md), sezione "Movimento"), sezioni a racconto fermo con `position: sticky`, titoli `h2` animati parola per parola con il testo intero letto dai lettori di schermo, cambio di tema con View Transitions.
- Vincoli degli effetti, ognuno con il suo motivo:
  - effetti al puntatore solo dentro `@media (hover: hover) and (pointer: fine)`: sui telefoni non esistono e resterebbero accesi;
  - gli effetti legati al puntatore (luce sul vetro, bordi che si accendono, pulsanti magnetici) non spostano il bersaglio di un clic lontano dal puntatore e non coprono testo;
  - `h1` visibile dal primo fotogramma, e tutto il testo nell'HTML iniziale e visibile senza JavaScript: un'animazione di comparsa non parte da contenuto nascosto che solo lo script rivela;
  - immagini, filigrane e motivi non riducono il contrasto del testo né rallentano l'elemento LCP; un fondale in movimento si verifica perché non tolga contrasto né attenzione al testo.
- Tutti gli effetti pesanti (vetro, sfondi animati, effetti legati al puntatore) si spengono con `prefers-reduced-motion`, `prefers-reduced-transparency` e dove il browser non li regge (`@supports`), lasciando una pagina completa e leggibile: è anche la difesa per i telefoni vecchi.
- Con `prefers-reduced-motion: reduce` restano solo dissolvenze brevi.
- Gli effetti si costruiscono per gruppi, uno alla volta (icone e pulsanti; vetro e sfondo; puntatore e scorrimento; componenti; controllo finale), verificando dopo ciascuno resa, prestazioni e accessibilità: tutti insieme ne riescono a metà e ne rompono altri.
- I numeri della pagina (anni di attività, lavori eseguiti, persone seguite) hanno il valore vero nell'HTML dal primo fotogramma. Un contatore che parte da 0 nell'HTML mostra "0+" a motori di ricerca, crawler AI e a chi non esegue JavaScript, e chi controlla trova un numero diverso da quello dichiarato altrove.
- Un contatore animato è ammesso solo se tutto questo regge, altrimenti il numero non si anima:
  - il valore vero sta nell'HTML e in un testo per i lettori di schermo, e le cifre animate sono `aria-hidden`, così il lettore di schermo legge il valore finale e mai quelli intermedi;
  - l'animazione parte solo quando il numero entra nello schermo, e con il movimento ridotto compare subito il valore finale;
  - cifre tabellari, formattate con `Intl.NumberFormat` nella lingua della pagina;
  - numero confermato dal cliente.
- Scorrimento nativo: niente librerie che dirottano lo scorrimento della pagina; `scroll-behavior: smooth` solo senza `prefers-reduced-motion`; `scroll-margin-top` per le ancore sotto barre fisse.
- Risposta immediata a ogni azione (stato premuto, caricamento visibile), senza spostamenti del layout.
- Esclusi, perché rompono un obiettivo fisso:
  - librerie 3D e di animazione, e WebGL caricato all'avvio o sui telefoni (prestazioni); la sola eccezione, facoltativa, è lo shader descritto in [ricette-visive.md](ricette-visive.md), sezione "Movimento";
  - rifrazione e aberrazione cromatica con filtri SVG (solo Chromium, scorrimento lento);
  - cursore personalizzato (inesistente sui touch, ostacola chi non è pratico);
  - scorrimento sostituito da una libreria e scorrimento orizzontale (accessibilità e reattività);
  - testo che compare lettera per lettera, a macchina da scrivere o rimescolato (lettori di schermo, LCP);
  - animazione degli assi dei caratteri variabili (peso);
  - caroselli automatici e scorrimenti continui senza pausa;
  - preloader e transizioni di pagina (ritardano il primo contenuto).
- Se il brand vuole comunque un cursore personalizzato o pulsanti che seguono il mouse, e il cliente accetta il compromesso: script caricato a parte solo con `(hover: hover) and (pointer: fine)`, mai con `forced-colors: active` né con movimento ridotto; il cursore del sistema torna sui campi di testo e quando il puntatore esce dalla finestra; gli elementi del cursore sono `aria-hidden`.

## Icone e logo nella pagina

- Un solo set di icone coerente (stesso spessore del tratto, stessi angoli, stessa griglia), colore da `currentColor`, dimensione legata al testo vicino.
- Logo e icone in uno sprite SVG in linea (`<symbol>` riusati con `<use>`): nessuna richiesta in più, e un solo tracciato per il logotipo nei due temi, con il colore da `currentColor`.
- Due file raster del logo scambiati dal JavaScript secondo il tema mostrano il logo sbagliato finché lo script non gira: il logo nella pagina è SVG.
- Nel tema scuro il logo ha la stessa altezza del tema chiaro, non una lastra scura con il logotipo rimpicciolito.
- Il logo si usa nel suo disegno originale, mai ricomposto con il carattere dell'interfaccia, e la favicon non prende mai il posto del logo (file e varianti in [brand-e-materiali.md](brand-e-materiali.md)).
- Icone decorative con `aria-hidden="true"`; un'icona da sola che è un comando ha un nome accessibile.
- Niente emoji al posto delle icone nell'interfaccia.

## Dettagli che fanno la differenza

- Stati di focus disegnati con i colori del brand, visibili e coerenti.
- Colore della selezione del testo (`::selection`) e del cursore (`caret-color`) coerenti con la palette.
- Pagine d'errore curate come le altre, ciascuna con un `<title>` suo: la 404 con i link utili; la 500 con telefono, WhatsApp e collegamenti alla pagina principale e alle sezioni principali, scritta come file statico, così si vede anche quando il codice del server non risponde. La risposta 403 dei percorsi protetti resta senza contenuto ([sicurezza.md](sicurezza.md)).
- Stati vuoti e di caricamento con lo spazio riservato (niente salti).
- Stampa: un foglio di stile essenziale in un file a parte con `media="print"`, che non pesa sul caricamento:
  - `color-scheme: light`;
  - nascosti barra, menu, comandi del tema, modulo, effetti e sfondi decorativi; visibili i contatti e gli elementi nascosti per le comparse;
  - `break-after: avoid` sui titoli e `break-inside: avoid` sulle immagini;
  - i link mostrano l'indirizzo, per esempio con `a[href^="http"]::after { content: " (" attr(href) ")"; }`.
- Favicon, icona per la schermata iniziale e immagine di anteprima curate come il resto ([brand-e-materiali.md](brand-e-materiali.md)).

## Funzioni CSS e HTML moderne: come usarle

- Si controlla il supporto su Baseline (web.dev) o caniuse: le funzioni "ampiamente disponibili" si usano liberamente, le altre come miglioramento progressivo con un'alternativa che funziona.
- Elementi nativi prima delle librerie: `dialog`, attributo `popover`, `details` con `name` per le fisarmoniche esclusive, `input` con i tipi giusti.
- Nessuna libreria grafica o di animazione caricata per un effetto che il CSS fa da solo.

## Documento dei testi

- Tutti i testi stanno in un unico documento, scritto prima della pagina (modello in [modelli.md](modelli.md)): `title`, meta description, testi visibili sezione per sezione, testi alternativi, etichette, suggerimenti, messaggi d'errore e di conferma del modulo, nomi accessibili, informative, `llms.txt`, testi del JSON-LD e di Open Graph, testo dell'email che il modulo manda all'impresa.
- Accanto a ogni promessa, numero o fatto sta la fonte; accanto a ogni titolo la query che serve.
- I titoli del primo schermo e delle sezioni nascono insieme alla composizione che li ospita: nel documento ognuno ha due o tre versioni di lunghezza diversa con la stessa promessa e la stessa parola chiave, si provano nella pagina, e quella scelta torna nel documento, che resta la sola fonte. Un titolo scritto senza vedere dove va obbliga la grafica a fare da contenitore.
- Il codice prende i testi da lì invece di riscriverli. Tutti i testi, quelli della pagina e i messaggi del JavaScript e del server (errori, conferme, attese, limiti, email all'impresa), stanno in un unico catalogo letto dal build e dal server, con chiavi raggruppate per componente (per esempio `contactForm.sentTitle`) ([codice-e-struttura.md](codice-e-struttura.md), sezione "Testi e numeri"); il build li scrive nell'HTML iniziale, mai il JavaScript, e scrive dallo stesso catalogo anche i messaggi delle pagine o ancore di esito senza JavaScript, così i due percorsi dicono le stesse parole.
- Le frasi non si compongono concatenando pezzi: si usano modelli di frase intera con segnaposti con un nome (`{phone}`, `{contact}`, `{minutes}`). I plurali stanno scritti per intero nel catalogo e una sola funzione sceglie la forma giusta (nel browser `Intl.PluralRules` con `it-IT`).
- Una prova automatica controlla che ogni testo pubblicato (pagina, attributi, meta, JSON-LD, `llms.txt`) sia nel documento dei testi.
- Quando la grafica è già approvata e cambiano solo i testi, si registrano prima i caratteri disponibili in ogni contenitore (occhiello, titolo, sottotitolo, nota, pulsanti, etichette) e ogni testo nuovo resta vicino a quella lunghezza. Poi si verifica a 360×640 px che `h1` e azione principale restino nel primo schermo e che nessun testo esca dal contenitore; un trabocco a una larghezza stretta si corregge prima con la formulazione ("da 450 € al mese" invece di "da 450 €/mese") che con il CSS approvato.

## Testi che non sembrano scritti da un'AI

- Concreti: fatti veri e verificati, dettagli del mestiere e del luogo, numeri con l'unità, esempi reali. Ciò che non è confermato non si scrive.
- Numeri al posto degli aggettivi, e numeri prudenti: uno prudente e motivato vale più di uno ambizioso non dimostrato. Un numero arrotondato dice di esserlo ("circa", "oltre").
- Ogni stima dichiara di essere una stima ("di solito"): tempi di risposta e di intervento che non sono impegni confermati si scrivono come tali, e un impegno confermato si scrive come impegno. Nessuna disponibilità che non è reale, per esempio "24 ore su 24".
- Un dato che può invecchiare (orari, periodi di chiusura) porta la data di aggiornamento.
- Prosa manierata, il segno più diffuso dopo le parole vuote: sostituisce l'affermazione con una metafora ("trasformiamo il tempo in valore" invece di "consegniamo in quattro mesi"; "un investimento che si ripaga da solo" invece di "costa 9.000 euro"), fa lavorare di più chi legge ed è imprecisa, perché la metafora porta significati che chi scrive non controlla. Quando esiste la frase letterale si usa quella: "ti richiamiamo entro due ore", non "siamo sempre al tuo fianco".
- Una idea per frase. Nella voce di chi parla (l'impresa, la persona) e nelle parole di chi legge, raccolte da domande vere.
- Ritmo vario: frasi di lunghezza diversa, paragrafi brevi, forma attiva, un registro (tu, voi, Lei) scelto e mantenuto.
- Un termine del mestiere si spiega in parole semplici alla prima occorrenza, nella pagina stessa (per un dentista, che cos'è un "impianto" prima di parlarne). Un termine tecnico si scrive per esteso alla prima occorrenza, poi nella forma breve; le sigle si sciolgono alla prima occorrenza, con il nome per esteso prima della sigla, e nel codice con `<abbr title="...">`. Nei testi per il pubblico nessuna sigla non sciolta (per esempio SLA, ROI, API).
- Termini italiani quando esistono ("flusso di lavoro", "contatto" invece di "workflow", "lead").
- Nessun testo dei concorrenti o di altre fonti entra nella pagina: si riformula con parole proprie; una citazione letterale è breve, fra virgolette e con la fonte.
- Da evitare, perché sono i segni tipici dei testi generati:
  - trattini lunghi (—) e medi (–) usati come punteggiatura: si usano virgola, punto, due punti o parentesi;
  - aperture come "In un mondo in cui", "Benvenuti nel nostro sito", "Scopri", "Che tu sia ... o ...";
  - costruzioni come "non solo ... ma anche", "non è solo ..., è ...";
  - terne di aggettivi e liste sempre di tre elementi; simmetrie retoriche;
  - parole vuote: eccellenza, passione, soluzioni su misura, a 360 gradi, all'avanguardia, innovativo, partner ideale, qualità senza compromessi, cruciale, fondamentale, rivoluzionario, sinergia, olistico, sbloccare, potenziare, navigare, panorama, leader, "soluzione" o "soluzioni" al posto del nome della cosa, "trasformazione digitale" come promessa, "garantito" senza dire che cosa e come, "partner" riferito ai produttori degli strumenti che si usano;
  - entusiasmo vuoto, domande retoriche seguite dalla risposta, domande e risposte finte;
  - sezioni di cortesia, nelle pagine e nei documenti: introduzioni che ripetono il titolo, chiusure che riassumono ciò che si è appena letto ("In sintesi", "In conclusione");
  - grassetti sparsi, punti esclamativi, emoji decorative, maiuscole a ogni parola dei titoli (in italiano solo la prima);
  - anglicismi quando esiste la parola italiana di uso comune.
- La sostituzione dei trattini lunghi e medi non è meccanica, perché in italiano il trattino lungo regge costruzioni diverse e sostituirlo alla cieca produce frasi sgrammaticate: dove introduceva una spiegazione dopo un termine si usano i due punti; per aprire e chiudere un inciso le virgole o le parentesi tonde; fra titolo e sottotitolo i due punti o il punto fermo.
- Il divieto dei trattini come punteggiatura vale ovunque: testi della pagina, codice, commenti, email composte dal server, messaggi degli script, documenti, rapporti, risposte. Il trattino semplice `-` resta ammesso per un intervallo, nei nomi di file, negli intervalli di righe, negli elenchi puntati, nelle opzioni dei comandi e per "niente" in una cella di tabella.
- Il controllo automatico copre ogni file scritto, di ogni tipo e non solo i Markdown, ed esclude solo dipendenze, cartella generata, output delle prove, materiali del cliente e citazioni alla lettera, che restano come sono arrivate: nessuno corregge una citazione per far passare il controllo. Il comando cerca i byte dei due caratteri, così l'esito non dipende dalla lingua del sistema ([prove-e-verifica.md](prove-e-verifica.md), sezione "Che cosa provare").
- Esempio di riscrittura: invece di "In un mondo in cui il sorriso conta sempre di più, offriamo soluzioni all'avanguardia a 360 gradi", una frase con il fatto e la conseguenza: "La prima visita dura 40 minuti e finisce con il preventivo scritto: prima di cominciare sa quanto spenderà".
- Niente emoji, firme o note di generazione automatica in nessun file. Ciò che esce dal lavoro (file del sito, email del modulo, documenti consegnati, commenti nel codice) non porta tracce dell'assistente o del metodo con cui è stato scritto: si scrive come lo scriverebbe uno sviluppatore esperto del progetto.
- Ogni testo si rilegge ad alta voce e da qualcuno che conosce il mestiere; un testo generato con l'AI si riscrive, non si ritocca.

## Leggibilità

- Si misura con l'indice Gulpease, con un metodo fisso: G = 89 + (300 × frasi - 10 × lettere) / parole, da 0 (leggibilità minima) a 100.
- Un testo è difficile sotto 80 per chi ha la licenza elementare, sotto 60 per chi ha la licenza media, sotto 40 per chi ha il diploma (Lucisano e Piemontese, 1988).
- Soglia predefinita per la prosa visibile di una landing: almeno 60 sull'aggregato, obiettivo 65. Informativa privacy e cookie si calcolano a parte: almeno 40, obiettivo 50, perché la precisione giuridica viene prima. Il motivo: in Italia il 35% degli adulti fra 16 e 65 anni è al livello 1 di literacy o sotto (media OCSE 26%; OCSE, Survey of Adult Skills 2023), e chi è sotto il livello 1 capisce al massimo frasi brevi e semplici; sul telefono i testi difficili si leggono più lentamente, e il piccolo vantaggio di comprensione misurato sul telefono si riduce con i testi difficili (Nielsen Norman Group, 2016).
- La soglia del tono di voce è un criterio di finito, e l'indice si calcola in automatico sul testo pubblicato.
- Che cosa si misura: paragrafi, testi di schede e passi, risposte delle domande frequenti, note e didascalie, in aggregato. Si escludono titoli, voci di menu, pulsanti, etichette, dati legali del piè di pagina, numeri isolati, testi alternativi e segnaposto `[DA COMPLETARE: ...]`.
- L'indice per sezione si riporta come diagnosi, senza soglia: sui testi brevi non ha senso (cinque microtesti d'interfaccia danno da 84 a 163 secondo lo strumento).
- Regole di conteggio, scritte nella prova:
  - parola: sequenza fra spazi con almeno una lettera o cifra;
  - lettera: carattere alfabetico o cifra (scelta prudente, abbassa l'indice);
  - frase: uno o più segni fra `.`, `!`, `?` seguiti da spazio o fine blocco, esclusi i punti dentro i numeri (2.400); ogni blocco di prosa conta almeno una frase;
  - il punto dopo un'abbreviazione (art., artt., n., lett., par., c., p., pag., ecc., es.) non chiude la frase: le informative citano molti articoli e il conteggio ingenuo gonfierebbe l'indice.
- Strumento: un contatore scritto nel progetto con queste regole, confrontato una volta con un calcolatore pubblico (per esempio quello del progetto Farfalla) su un testo di controllo, per documentare la differenza. Librerie e calcolatori contano in modo diverso (punteggiatura come lettere, due punti, punto e virgola o a capo come fine frase, punti dei numeri come fine frase, frasi di due parole ignorate, risultato tagliato a 100) e sullo stesso paragrafo danno fino a 5 punti di scarto.
- Quanto devono essere corte le frasi: per arrivare a 60 la frase media non supera 300 / (10 × L - 29) parole, con L lettere medie per parola: 13,0 parole con L = 5,2; 12,0 con 5,4; 11,1 con 5,6; 10,3 con 5,8. In pratica frasi medie di 10-12 parole e nessuna oltre 25.
- Il Gulpease misura solo la lunghezza di parole e frasi, non lessico, sintassi e coesione: è un controllo minimo, affiancato dalle regole sul lessico.
- Lessico comprensibile: si preferiscono le circa 2.000 parole fondamentali del Nuovo vocabolario di base di Tullio De Mauro (coprono l'86% delle occorrenze dei testi) e le circa 3.000 di alto uso (un altro 6%; nel vecchio vocabolario di base del 1980 quelle di alto uso erano filtrate con un test, e restavano solo quelle comprese da almeno metà degli alunni di terza media). Le parole comuni sono anche più corte e alzano l'indice. I termini tecnici necessari restano, spiegati alla prima occorrenza; verbi concreti e in forma attiva.
- Frasi che si capiscono alla prima lettura.

## Microtesti: messaggi ed etichette

- Un messaggio d'errore dice che cosa è andato storto, perché e che cosa fare adesso, senza dare la colpa al visitatore.
- Gli errori del sistema si scrivono al plurale di chi gestisce il sito, per esempio "Non siamo riusciti a inviare il messaggio. Ci chiami al numero {phone} oppure riprovi fra qualche minuto." (il registro lo fissa il tono di voce).
- Un messaggio non è mai il testo grezzo di un'eccezione, mai un codice numerico da solo, mai la sola parola "Errore"; nessun termine interno è l'unica informazione (niente "Errore 422" o "timeout" da soli).
- Nei messaggi del modulo niente "per favore", "spiacenti", "ops", "non valido" o "errore" da soli.
- Le etichette dicono che cosa contiene il campo con le parole del visitatore, non il nome interno del dato ("Numero di telefono per richiamarla", non `phone`).
- Un aiuto breve sta accanto al punto difficile, non in una pagina a parte (per esempio, accanto al campo del messaggio, che cosa conviene scrivere per ricevere una risposta utile).
- Esiti, tempi e comportamento dei messaggi del modulo in [moduli-ed-email.md](moduli-ed-email.md).

## Tipografia italiana

- Accenti corretti (perché, è, È, più; mai `E'` o `e'`), anche nelle email del modulo, nei messaggi degli script e nelle stringhe del codice; apostrofo e virgolette tipografici coerenti in tutto il sito.
- I nomi di elementi a schermo citati in un testo (una voce di menu, un pulsante, un campo) stanno fra virgolette tipografiche, sempre nella stessa forma: premi “Invia la richiesta”.
- Numeri: punto per le migliaia e virgola per i decimali (1.250, 2,5); date per esteso o in formato `16/12/2026`; ore `9:00` o `9.00`, sempre uguali; euro in una forma sola (`50 €` o `€ 50`).
- Spazio che non si spezza fra numero e unità e dopo le abbreviazioni brevi, così non vanno a capo separati: `&nbsp;` nell'HTML e il carattere U+00A0 nei messaggi del JavaScript e nelle email ("20 m²", "30 minuti" con lo spazio unificatore).
- Il numero di telefono si scrive a gruppi di cifre separati da spazi, uguale in ogni punto della pagina; nel collegamento `tel:` sta in forma internazionale, con `+39` e senza spazi.
- Titoli e inviti non si scrivono in maiuscolo nel testo: si leggono peggio, e il testo copiato o indicizzato resta tutto maiuscolo. Se il disegno vuole il maiuscolo, il testo si scrive normale e lo stile lo dà con `text-transform: uppercase`.

## Immagini che non sembrano generate

- Le immagini si procurano prima della grafica, da sé e in quest'ordine; si passa al gradino dopo solo se quello prima non dà un'immagine che regge da sola ([direzione-artistica.md](direzione-artistica.md), sezione "Immagini e materia"):
  1. fotografie vere dell'attività già fornite, con il consenso delle persone ritratte: `immagini.py --foto FILE` le taglia per telefono e computer entro il peso;
  2. foto libere per uso commerciale: `immagini.py` cerca, compone il foglio da guardare, scarica la scelta con licenza e provenienza ([fonti-e-automazione.md](fonti-e-automazione.md), sezione "Condizioni d'uso, costi e dati personali");
  3. lo strumento di generazione dell'ambiente, se c'è, con il metodo qui sotto;
  4. un oggetto del mestiere disegnato in codice con `scena.py`, oppure una composizione di sola luce e tipografia ([ricette-visive.md](ricette-visive.md)): riescono sempre, senza rete né licenze.
- Render e visualizzazioni di progetti si usano come tali, con una didascalia che dice che sono progetti; un oggetto disegnato con `scena.py` è un'illustrazione, e il testo alternativo dice che cosa raffigura senza presentarlo come un lavoro dell'impresa. Le foto di un fotografo portano il credito e la licenza d'uso scritta.
- Titoli, prezzi, orari e tutto ciò che serve a decidere sono testo vero sopra l'immagine, mai disegnati dentro (WCAG 1.4.5).
- Ogni posizione prevista nella struttura della pagina ha un'immagine pensata per lei. Quelle inserite in automatico da strumenti, temi o modelli di pagina sono segnaposto da sostituire prima dell'approvazione; un riempitivo senza motivo si toglie.
- Il sistema di immagini fissa soggetti ammessi ed esclusi, luce, inquadrature, trattamento del colore coerente con la palette e rapporto con il vetro e con i due temi; una libreria di prompt lo rende ripetibile.
- Modello: il più capace disponibile alla data per il fotorealismo, verificandolo; i prompt seguono la sua guida ufficiale e le regole per i testi destinati ad altri strumenti di [metodo-di-lavoro.md](metodo-di-lavoro.md).
- Senza lo strumento, i prompt si consegnano pronti insieme alla pagina, che intanto usa il gradino successivo.
- Prompt scritti come la descrizione di uno scatto: soggetto e azione, luogo con dettagli del paese (prese, interruttori, finiture, targhe, vegetazione), ora e direzione della luce, obiettivo e lunghezza focale, apertura e profondità di campo, inquadratura, grana, trattamento del colore coerente con la palette, piccole imperfezioni reali (usura, oggetti fuori posto).
- Una serie coerente: stessi parametri di luce, obiettivo e colore per tutte le immagini; immagini di riferimento quando il modello le accetta.
- Nessuna scritta nell'immagine, salvo che sia corretta e voluta.
- Controllo a piena risoluzione; si scarta al primo segno di generazione: mani e dita, scritte e loghi deformati, simmetrie troppo perfette, pelle o materiali plastici, luce, ombre e riflessi incoerenti, prospettive impossibili, oggetti fusi, meccanismi e dettagli del settore che non potrebbero funzionare, dettagli del paese sbagliati, volti che si ripetono.
- Mai presentate come lavori, clienti, persone o luoghi dell'attività; testi alternativi onesti.
- Trasparenza: si verificano le regole dell'AI Act (art. 50) e delle piattaforme su cui le immagini compaiono, e fra le forme di indicazione conformi si sceglie la più discreta. I segni di provenienza inseriti dal modello (filigrane invisibili, credenziali C2PA) non si manomettono, mentre i metadati personali (EXIF, GPS) delle foto vere si tolgono.
- Licenza e condizioni d'uso commerciale del modello verificate; per ogni immagine registrati modello e versione, data, prompt completo e parametri.
- Schermate di un prodotto: una versione per tema e per orientamento (larga per il computer, alta per il telefono), scelta con `<source media>`; caricamento secondo [prestazioni.md](prestazioni.md). Il testo alternativo dice che cosa la schermata mostra, con il contenuto concreto ("il calendario della settimana, con gli appuntamenti presi e i posti ancora liberi"); una copia decorativa della stessa schermata ha `alt=""` e sta in un contenitore `aria-hidden`.
- Una riproduzione dell'interfaccia di un prodotto fatta in HTML non contiene comandi veri (`button`, `a`) che non fanno niente: o è un'immagine con il suo testo alternativo, o il riquadro è `aria-hidden` e `inert`.

## Passata di finitura

Ogni sezione e ogni stato del modulo che il lavoro crea chiude con una passata di dodici punti, guardati nei fogli di `python3 SKILL_DIR/script/schermate.py --larghezze 320x640,390x844,768x1024,1440x900`, che mettono insieme larghezze e schermi, nei due temi, e scritti uno per riga nel rapporto:
1. nessun a capo sbagliato, niente fuori dal contenitore, nessuno scorrimento orizzontale;
2. entrambi i temi, passando dall'uno all'altro a pagina aperta, con l'interruttore e con la preferenza di sistema;
3. ritmo verticale secondo la scala delle spaziature dei token;
4. colonne di numeri allineate e cifre che non ballano (telefono, orari, anni);
5. primo disegno senza lampo di tema, senza salto del carattere e senza riquadri che si spostano;
6. gli stati di ogni comando, uno per uno: premuto, focus, passaggio del puntatore, disattivato;
7. con il testo ingrandito al 200% tutto resta leggibile e usabile;
8. con il movimento ridotto attivo nel sistema il movimento si spegne;
9. con il telefono in mano nessun segno di una pagina web sotto il dito e nessun gesto senza comando gemello;
10. gli stati del modulo diversi dal pieno (pronto, invio in corso, errore, esito ignoto) curati quanto il pieno;
11. i principi di composizione: regione comune, posizione seriale, picco e fine ([direzione-artistica.md](direzione-artistica.md), sezione "Composizione");
12. nessuno degli effetti esclusi, e i luoghi comuni di [direzione-artistica.md](direzione-artistica.md) verificati uno per uno.

Se manca il browser, ogni riga dice "non fatta: manca il browser" con il comando per farla, e il criterio della resa visiva resta "non verificato": una riga vuota è un dubbio.
