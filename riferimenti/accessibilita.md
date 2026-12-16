# Accessibilità

Obiettivo: WCAG 2.2 livello AA, verificato con strumenti automatici e a mano. Gli strumenti automatici trovano solo una parte dei problemi: la prova a mano è obbligatoria. Quando l'accessibilità è un obbligo di legge e che cosa si pubblica (dichiarazione obbligatoria o pagina volontaria) è in [privacy-e-obblighi.md](privacy-e-obblighi.md), sezione "Accessibilità: quando è un obbligo"; gli schemi sono in [modelli-pagine-legali.md](modelli-pagine-legali.md).

## Indice
- Struttura
- Tastiera e focus
- Colore e contrasto
- Testi e lettura
- Moduli
- Componenti
- Senza JavaScript
- Movimento e animazioni
- Immagini, icone, media e documenti
- Temi, vetro e trasparenze
- Divieti
- Prova a mano

## Struttura

- `lang` sulla pagina e sulle parti in un'altra lingua; `title` unico per pagina.
- Landmark: `header`, `nav` con un nome accessibile, `main` unico, `footer`. La barra di contatto fissa su telefono ha un nome accessibile.
- Ogni `section` ha un titolo e `aria-labelledby` verso di esso. Una sezione che nel disegno non mostra un titolo ha comunque un `h2` visivamente nascosto, così chi naviga per titoli non trova salti.
- Un solo `h1`, titoli in ordine senza salti; un titolo è un titolo, non un modo di ingrandire il testo.
- Elementi per significato: liste per gli elenchi; `dl` per coppie termine e valore (orari, dati dell'impresa, cifre); `figure` e `figcaption` dove c'è una didascalia; `address` per contatti e riga legale; `time` con `datetime` per date e orari; `abbr` con `title` alla prima occorrenza delle sigle poco note.
- Gli elementi semantici aggiunti a una grafica esistente non ne cambiano l'aspetto: si neutralizzano gli stili predefiniti (`abbr[title]` senza sottolineatura, `address` senza corsivo, `fieldset` con `min-inline-size: auto`).
- Tabelle (orari, listino): `th` con `scope` e una `caption` che dice che cosa contengono, anche visivamente nascosta. Sul telefono una tabella larga scorre nel suo contenitore, non la pagina, oppure si ricompone in un elenco.
- Ogni area che scorre per conto suo (una tabella larga, un'informativa dentro un dialogo) ha `tabindex="0"` e un nome, così si scorre da tastiera in ogni browser (regola axe `scrollable-region-focusable`).
- Nessun `id` duplicato, nemmeno quando lo stesso frammento compare due volte (il telefono nella barra di contatto e nel piè di pagina): un `id` doppio rompe etichette e relazioni ARIA.
- Primo elemento raggiungibile: il link "Salta al contenuto". Il `main` di destinazione ha `tabindex="-1"`, così il focus ci arriva davvero in ogni browser e il Tab successivo parte da lì.
- Ordine del codice uguale all'ordine visivo e di lettura (niente `order` o posizionamenti che lo invertono).
- Il nome accessibile dei comandi contiene il testo visibile (2.5.3, livello A) e, come buona pratica indicata dal W3C, inizia con esso.
- Aiuto coerente (3.2.6): se ci sono contatti o aiuto su più pagine, stanno nello stesso ordine relativo.

## Tastiera e focus

- Tutto si usa con la tastiera, in un ordine logico; nessuna trappola del focus (salvo nei dialoghi modali, con l'uscita da Esc).
- Focus sempre visibile con `:focus-visible`: anello spesso almeno 2 px, con contrasto almeno 3:1 rispetto ai colori vicini; mai `outline: none` senza un sostituto.
- L'anello è un `outline`, non solo un `box-shadow`: i colori forzati tolgono le ombre e l'anello sparirebbe. Se il disegno usa un'ombra, si aggiunge un `outline` trasparente, che i colori forzati rendono visibile.
- Il focus non è mai coperto per intero da barre fisse, banner dei cookie, chat o pulsanti fluttuanti (2.4.11, AA). La versione che chiede che non sia coperto neanche in parte (2.4.12) e quella sull'aspetto del focus (2.4.13) sono AAA: buona pratica, non requisito.
- `scroll-padding-block-start` uguale all'altezza delle barre fisse in alto e `scroll-padding-block-end` uguale alla barra fissa in basso più l'area sicura: un'ancora o un elemento con il focus non finiscono sotto una barra.
- Con `viewport-fit=cover` nel meta viewport, barre e contenuti fissi usano `env(safe-area-inset-top)`, `env(safe-area-inset-bottom)` e i lati, con un valore di riserva.
- Nessun cambio di contesto al solo arrivo del focus (3.2.1) e nessuna finestra che compare a sorpresa dove c'era il focus.
- Navigazione prevedibile: gli stessi comandi stanno nello stesso ordine in tutte le pagine; nessuna scorciatoia salta una protezione.
- `tabindex` positivi vietati.

## Colore e contrasto

- Testo almeno 4,5:1; testo grande (almeno 24 px, o 18,66 px in grassetto) almeno 3:1.
- Componenti e grafica che serve a capire (bordi dei campi, icone senza testo, stati) almeno 3:1.
- Il colore non è mai l'unico modo di dare un'informazione (errori, link nel testo, stati).
- Contrasto calcolato per ogni tema e per ogni sfondo reale: sopra immagini, gradienti e vetro si misura nel punto peggiore.
- Colori forzati (`forced-colors: active`, il contrasto elevato di Windows) con un ripiego progettato e guardato: restano visibili i bordi di campi, pulsanti e superfici di vetro, l'anello del focus usa i colori di sistema (per esempio `Highlight`), le icone usano `currentColor`.
- Con `prefers-contrast: more` i token rendono più netti il testo secondario e i bordi.

## Testi e lettura

- Testo in `rem`; zoom al 200% senza perdita di contenuti; a 320 px di larghezza (400% di zoom) nessuno scorrimento orizzontale, salvo tabelle e mappe.
- Quando l'altezza utile è bassa (per esempio `@media (max-height: 30rem)`), l'intestazione torna statica e resta fissa al massimo una barra bassa, la barra di contatto: con lo zoom al 400% (finestra di 320×256 px) e con il telefono in orizzontale il testo non resta coperto e l'azione principale resta a un tocco (1.4.10, 2.4.11).
- Anche il solo testo ingrandito al 200% (dimensione del carattere del browser o del sistema) non taglia contenuti, non rende irraggiungibili i comandi e non fa coprire il contenuto dalle barre fisse (1.4.4 e 1.4.10).
- Spaziatura modificabile dall'utente (1.4.12): con interlinea 1,5 volte il corpo, spazio dopo i paragrafi 2 volte il corpo, spaziatura delle lettere 0,12 volte e delle parole 0,16 volte il corpo, nessun contenuto si perde o si sovrappone. Niente altezze fisse sui contenitori di testo.
- Righe di lunghezza leggibile (al massimo 80 caratteri; la misura di progetto è in [design-e-contenuti.md](design-e-contenuti.md)), interlinea almeno 1,5 nel corpo.
- Link con testo che dice la destinazione anche fuori contesto ("Chiama il 035 ..." invece di "Clicca qui").
- Contenuto che appare al passaggio o al focus: si chiude con Esc, ci si può passare sopra, resta finché serve (1.4.13).

## Moduli

- Ogni campo con una `label` visibile e collegata; i segnaposto non sostituiscono le etichette.
- Gruppi di caselle e opzioni in `fieldset` con `legend`, anche visivamente nascosta (per esempio per le caselle di consenso).
- `autocomplete` corretto per i dati della persona (1.3.5): `name`, `email`, `tel`, `postal-code`, `street-address`.
- Errori in testo accanto al campo, collegati con `aria-describedby`, `aria-invalid="true"` sul campo; all'invio un riepilogo in cima al modulo che riceve il focus e ha un link a ogni campo sbagliato ([moduli-ed-email.md](moduli-ed-email.md), sezione "Messaggi d'errore dei campi"). Ogni messaggio inizia con "Errore:" (identificazione in testo, 3.3.1) e dice l'azione da fare.
- Nessuna informazione già data richiesta di nuovo nello stesso percorso (3.3.7).
- Nessun test cognitivo per accedere (3.3.8): niente enigmi; si accettano incolla e gestori di password.
- Un CAPTCHA con contenuto non testuale richiede alternative per sensi diversi (1.1.1) e, secondo la nota del W3C "Inaccessibility of CAPTCHA" (16/12/2021), resta difficile per molte persone con disabilità e sempre meno sicuro: nel modulo di contatto si usano difese invisibili ([moduli-ed-email.md](moduli-ed-email.md)).
- Limiti di tempo nascosti (2.2.1): un token che scade mentre la persona scrive è un limite di tempo. Il criterio è soddisfatto se il limite supera le 20 ore o si può disattivare, regolare o prolungare: il token del modulo dura più di 20 ore, oppure il JavaScript lo rinnova prima della scadenza senza far perdere nulla.
- Aree di tocco di almeno 44×44 px per ogni comando a sé: pulsanti, voci di menu, icone, interruttore del tema, link fuori dal testo corrente. Il minimo del criterio 2.5.8 resta 24×24 px o uno spazio intorno equivalente.
- Ogni gesto (trascinamento, scorrimento per chiudere un menu) ha un comando gemello visibile, a un solo tocco (2.5.1 e 2.5.7).

## Componenti

- Elementi nativi prima di ARIA: `button`, `a href`, `dialog` con `showModal()`, `details` e `summary`, `input` con `type` giusto.
- Se serve ARIA, il modello completo del componente (APG del W3C): ruolo, stato (`aria-expanded`, `aria-pressed`, `aria-current`), gestione della tastiera.
- Finestre (menu su telefono, informative, dialoghi): un `<dialog>` aperto con `showModal()` dà dal browser focus intrappolato, resto della pagina inerte e chiusura con Esc. All'apertura il focus va sul pulsante di chiusura (`autofocus`); Esc, il clic sullo sfondo e il pulsante chiudono; la pagina sotto non scorre; alla chiusura il focus torna all'elemento che ha aperto la finestra.
- Un menu su telefono fatto senza `dialog`: pulsante con `aria-expanded` e `aria-controls`, focus gestito, chiusura con Esc, il resto della pagina `inert` se il menu copre lo schermo.
- Un dialogo aperto da un'ancora nell'indirizzo (per esempio `#privacy`) funziona anche all'arrivo sulla pagina. Se il browser sposta il focus sull'elemento con quell'`id`, gli `id` si tolgono all'avvio dello script e l'ancora si gestisce in JavaScript.
- Interruttore del tema: un solo `button` il cui nome accessibile dice l'azione che otterrà ("Passa al tema scuro") e cambia a ogni scelta ([design-e-contenuti.md](design-e-contenuti.md), sezione "Temi chiaro e scuro"). Niente `aria-pressed` insieme a un nome che cambia: il lettore di schermo annuncerebbe "Passa al tema scuro, premuto", che dice il contrario dello stato.
- Tooltip dei pulsanti a icona: compare dopo 300 ms solo con il mouse (`pointerType === "mouse"`) o con il focus da tastiera (`:focus-visible`), mai al tocco; si chiude con Esc, all'uscita del puntatore, al clic e alla perdita del focus; ripete il nome accessibile del pulsante ed è `aria-hidden`; resta dentro la finestra (vicino al bordo si allinea all'interno).
- Caroselli: comandi visibili, pausa, nessun avanzamento automatico, ogni diapositiva raggiungibile; meglio evitarli.
- Messaggi di stato annunciati con una regione live senza spostare il focus (4.1.3), per ogni cambio di stato del modulo e non solo per l'esito: invio in corso, inviato, errore, esito ignoto, attesa prima di riprovare.
- La regione live esiste vuota fin dal caricamento e riceve il testo al cambio di stato: una regione creata insieme al suo testo spesso non viene annunciata.
- Un tempo che scorre (l'attesa prima di riprovare) si aggiorna a schermo, ma si annunciano solo l'inizio e la fine.

## Senza JavaScript

- I comandi che senza JavaScript non funzionano (per esempio l'interruttore del tema) si nascondono con uno stile dentro `<noscript>`, con il suo hash nella CSP.
- Il contenuto dei dialoghi (le informative) si mostra con `:target` quando si segue la sua ancora.
- Menu e dialoghi si aprono con i comandi dichiarativi dei pulsanti (`commandfor` e `command`) dove il browser li supporta, verificando il supporto su Baseline.

## Movimento e animazioni

- `prefers-reduced-motion: reduce`: niente parallasse, scorrimenti fluidi, zoom o animazioni legate allo scorrimento; restano solo dissolvenze brevi. La preferenza vale ovunque: cambio di tema con View Transitions, barra di avanzamento legata allo scorrimento, sfondi animati.
- Con il movimento ridotto le comparse allo scorrimento mostrano subito il contenuto; nessuna informazione dipende da un movimento.
- Niente che lampeggi più di tre volte al secondo.
- Movimento automatico che dura più di 5 secondi: si può mettere in pausa o fermare (2.2.2).
- Scorrimento fluido mai imposto sul `html` senza tenere conto della preferenza; niente librerie che dirottano lo scorrimento della pagina.

## Immagini, icone, media e documenti

- `alt` che dice ciò che serve dell'immagine in quel contesto; `alt=""` per le immagini decorative; nessun testo importante dentro le immagini.
- Icone decorative con `aria-hidden="true"`; pulsanti con sola icona con un nome accessibile.
- SVG informativi con `role="img"` e un titolo.
- Video con sottotitoli (1.2.2); audiodescrizione o una trascrizione completa se le immagini dicono cose che l'audio non dice (1.2.3 e, per il livello AA, audiodescrizione 1.2.5); nessuna riproduzione automatica con audio; comandi accessibili.
- Audio con trascrizione.
- Documenti collegati (listini, brochure, informative in PDF): titoli marcati, testo selezionabile, ordine di lettura corretto, lingua dichiarata; altrimenti la stessa informazione in HTML.

## Temi, vetro e trasparenze

- Tema iniziale dal sistema (`prefers-color-scheme`); la scelta manuale si ricorda e prevale.
- Ogni tema rispetta tutti i contrasti; ogni stato (passaggio, focus, attivo, disabilitato, errore) è definito in entrambi.
- Vetro e sfocature: contrasto misurato sullo sfondo peggiore che può passare dietro; con `prefers-reduced-transparency: reduce` si passa a superfici piene.

## Divieti

- Overlay o plugin di "accessibilità automatica": non rendono un sito conforme e interferiscono con le tecnologie assistive; la FTC ha ordinato ad accessiBe di pagare 1 milione di dollari (ordine definitivo del 22/04/2025) per aver dichiarato senza prove che il suo strumento rendeva i siti conformi alle WCAG. Se il cliente ne chiede uno, gli si spiegano questi motivi.
- Blocco dello zoom (`user-scalable=no`, `maximum-scale=1`).
- Testo in immagini, link "clicca qui", segnaposto al posto delle etichette.

## Prova a mano

Sul percorso principale (arrivo, lettura, contatto):
1. Solo tastiera: Tab, Shift+Tab, Invio, Spazio, Esc, frecce dove servono; il focus si vede sempre e non finisce sotto barre o banner.
2. Zoom al 200%, solo testo al 200%, larghezza 320 px e telefono in orizzontale: niente si sovrappone o si taglia, niente scorrimento orizzontale, nessun comando irraggiungibile, al massimo una barra fissa.
3. Spaziatura del testo (1.4.12): si inietta un foglio di stile con i valori della sezione "Testi e lettura" e si controlla che nulla trabocchi.
4. Lettore di schermo sul computer (NVDA o VoiceOver) e sul telefono (VoiceOver su iOS, TalkBack su Android): titoli, landmark, etichette, errori ed esiti annunciati.
5. Se un lettore di schermo non si può eseguire in modo affidabile (per esempio senza sessione grafica), si confronta l'albero di accessibilità di Chromium (in Playwright `locator("body").ariaSnapshot()`) con un elenco atteso: landmark con nome, `h1`, campi e pulsanti con il loro nome, campo trappola assente. Il lettore resta fra le verifiche non eseguite.
6. Movimento ridotto, trasparenza ridotta, contrasto elevato e colori forzati attivi, uno alla volta.
7. Telefono reale, con una mano, all'aperto.
