# Brand e materiali

I materiali del brand nascono insieme alla landing e dalla stessa identità: logo, icone del sito, immagini di anteprima e per i social, firma email, manuale del brand. Si parte da ciò che il cliente ha; ciò che manca si studia ([studio-e-proposte.md](studio-e-proposte.md)) e si crea.

## Indice
- Che cosa si consegna
- Partire dai materiali esistenti
- Logo
- Colori e caratteri
- Icone del sito
- Immagine di anteprima e immagini social
- Firma email
- Manuale del brand
- Come si producono i file
- Controlli

## Che cosa si consegna

| Materiale | File |
|---|---|
| Logo | SVG e PNG di ogni variante, per fondo chiaro e scuro; PNG quadrato 512×512 px su fondo bianco per i dati strutturati |
| Icone del sito | `favicon.ico`, `favicon.svg`, PNG 192×192 px, `apple-touch-icon.png`; manifest e sue icone solo per un'applicazione installabile |
| Anteprima dei link | un'immagine Open Graph per la landing, che le pagine di servizio possono riusare |
| Immagini social | immagine del profilo, post quadrato, post verticale, storia, copertine se i profili esistono |
| Firma email | HTML per i client di posta e versione in testo semplice |
| Manuale del brand | HTML che si apre senza rete, con la versione PDF |

Ogni file ha un nome descrittivo in minuscolo con trattini (per esempio `logo-orizzontale-scuro.svg`) e sta in una cartella `brand/` del progetto, separata dal sito.

## Partire dai materiali esistenti

- Un logo esistente si usa, anche se imperfetto, salvo proposta motivata: si ricava un SVG pulito (tracciati, nessun carattere richiesto) e si creano le varianti mancanti senza cambiarne il disegno.
- Un logo solo in bassa risoluzione o in un formato chiuso si ridisegna in vettoriale fedele all'originale, e lo si dichiara.
- Colori e caratteri esistenti si valutano con i criteri di [studio-e-proposte.md](studio-e-proposte.md) (contrasti, licenze, leggibilità).

## Logo

Se il logo non c'è, si progetta dopo lo studio di concorrenza e posizionamento, da un'idea che racconta il mestiere senza spiegarlo. Non se ne consegna mai uno solo: si propongono cinque strade nella pagina di scelta ([direzione-artistica.md](direzione-artistica.md), sezione "Cinque varianti e cinque loghi"), e l'attività ne sceglie una.
- **Forma:** di norma un logotipo, cioè il nome composto con un carattere vero; un simbolo solo se ha un significato legato all'offerta e resta riconoscibile a 16 px. Le cinque proposte cambiano genere: un nome in minuscolo, uno in maiuscolo, una targa piena, un segno con il nome accanto, un'insegna con le grazie.
- **Come si disegna:** mai a mano libera. `python3 SKILL_DIR/script/logo.py --testo NOME --carattere FILE --uscita brand/proposte/1.svg` prende contorni e spaziatura dal carattere e scrive un tracciato per lettera, nel colore ereditato, con lo spessore dell'asta fra le misure stampate. Poi si fa **un intervento solo**, su una lettera o su una coppia, con lo stesso spessore: per un idraulico le due elle che si uniscono nella curva del sifone, per un dentista il punto della i che diventa una luce, per un fornaio la o tagliata come una pagnotta. Due interventi nello stesso logo si annullano.
- **Come si giudica:** `python3 SKILL_DIR/script/schermate.py --loghi brand/proposte --uscita CARTELLA` li mette in un foglio, su fondo chiaro, su fondo scuro, a 32 e a 16 px. Si scarta quello in cui le lettere si toccano senza volerlo, quello che a 16 px diventa una macchia, quello che ha bisogno della spiegazione per essere visto, quello che ricorda un marchio noto (una emme ad archi gialla ricorda una catena di panini: basta il colore a cambiare tutto).
- **Nome e motivo:** `--titolo` e `--motivo` danno a ogni proposta un nome e una frase, che compaiono nella pagina di scelta.
- **Varianti:** orizzontale, verticale, simbolo da solo; positivo e negativo; a un colore; per fondo chiaro e scuro alla stessa altezza ottica, previste nei file fin dall'inizio.
- **Regole d'uso:** area di rispetto (per esempio l'altezza della lettera più alta del nome), dimensione minima a schermo e in stampa, usi vietati (deformare, cambiare colori, aggiungere ombre, ricomporre il nome con un altro carattere).
- **File:** SVG con i testi convertiti in tracciati, così non richiede un carattere installato, `viewBox` corretto, nessun elemento superfluo; licenza del carattere verificata per l'uso in un logo.
- **Dati strutturati:** un PNG quadrato da 512×512 px su fondo bianco, a un indirizzo stabile, per il `logo` di `Organization` ([seo-geo-e-locale.md](seo-geo-e-locale.md)).
- **Prova:** il logo scelto si riguarda dentro la barra della pagina, nell'icona del sito e in bianco e nero.
- **Nome e marchio nuovi:** se lo studio propone un nome, un logotipo o un marchio nuovo, si segnala al cliente che prima di investirci serve una ricerca di anteriorità per somiglianza, non solo per identità, nelle classi di Nizza pertinenti, sulle banche dati dei marchi (TMview, EUIPO eSearch, UIBM), e si controlla la disponibilità dei domini. Una ricerca web generica non sostituisce quella di anteriorità.
- Nella pagina il logo si usa in SVG con il suo disegno originale ([design-e-contenuti.md](design-e-contenuti.md)).

## Colori e caratteri

- Palette definita per ruolo con i valori in OKLCH e HEX per il web, RGB per le immagini e, se serve la stampa, CMYK; contrasti verificati con uno script nei due temi.
- Caratteri: uno o due, con licenza per web, stampa e immagini, e la famiglia di riserva per ciascun contesto (sito, documenti, email).
- Gli stessi valori alimentano i token della landing ([design-e-contenuti.md](design-e-contenuti.md)), le immagini e il manuale: una sola fonte, per esempio un file `tokens.json`.

## Icone del sito

Tutte le icone si generano da un solo SVG con uno script:
- `favicon.ico` con 16, 32 e 48 px, alla radice e senza impronta nel nome: browser e client lo chiedono lì, e altrimenti ricevono un errore o un reindirizzamento. Si dichiara con `<link rel="icon" href="/favicon.ico" sizes="48x48">`.
- `favicon.svg` con una regola `@media (prefers-color-scheme: dark)` interna, così l'icona resta visibile sulle schede scure.
- Un PNG quadrato da 192×192 px a un indirizzo stabile, perché Google Search non elenca SVG fra i formati del favicon ([seo-geo-e-locale.md](seo-geo-e-locale.md)).
- `apple-touch-icon.png` 180×180 px, opaco su fondo pieno, perché iOS riempie di nero le parti trasparenti. Il `<link rel="apple-touch-icon">` si dichiara sempre: senza, iOS cerca `/apple-touch-icon.png` alla radice.
- `<meta name="theme-color">` per tema chiaro e scuro, nel `head` ([design-e-contenuti.md](design-e-contenuti.md)).
- Il manifest si aggiunge solo se la pagina è un'applicazione installabile: allora `site.webmanifest` con `name`, `short_name`, `icons`, `theme_color`, `background_color`, icone 192×192 e 512×512 px e una versione `maskable` 512×512 con il disegno dentro la zona sicura centrale, così i sistemi che ritagliano a cerchio o a goccia non tagliano il simbolo.

## Immagine di anteprima e immagini social

- **Anteprima dei link (Open Graph):** 1200×630 px (LinkedIn chiede almeno 1200×627), PNG o JPEG fino a 5 MB, servita da un URL raggiungibile e mai come URI `data:`; dichiarata con `og:image`, larghezza, altezza, tipo e testo alternativo ([seo-geo-e-locale.md](seo-geo-e-locale.md)).
  - Google usa `og:image` come immagine preferita della pagina e chiede di evitare un'immagine generica come il logo, un'immagine fatta di solo testo e le proporzioni estreme: l'anteprima è una foto o un'immagine rappresentativa del contenuto, con al massimo il logo e una frase breve.
  - Logo e frase stanno dentro una zona sicura centrale, perché le piattaforme ritagliano i bordi, e restano leggibili anche in miniatura.
  - L'immagine si rigenera quando cambia il titolo, con lo stesso impianto grafico della pagina e il testo preso dal documento dei testi.
- **Formati di partenza per i social**, da verificare sulla documentazione delle piattaforme alla data, perché cambiano:

| Uso | Dimensione |
|---|---|
| Post quadrato (Instagram, Facebook, LinkedIn) | 1080×1080 px |
| Post verticale (Instagram, Facebook) | 1080×1350 px |
| Storia e video verticale | 1080×1920 px, con margini liberi in alto e in basso per l'interfaccia |
| Immagine del profilo | quadrata, almeno 400×400 px, con il simbolo leggibile dentro un cerchio |

- Le immagini social seguono il sistema del brand: stessi caratteri, colori, margini e stile delle immagini; testo nelle immagini breve e sempre ripetuto nel testo del post per chi usa un lettore di schermo.

## Firma email

I client di posta interpretano l'HTML in modi molto diversi (Outlook classico per Windows usa il motore di Word, Gmail toglie gran parte del CSS, alcuni client invertono i colori in tema scuro): la firma si costruisce per il più limitato e si prova su tutti.

- **Struttura:** tabelle HTML con gli stili scritti dentro ogni elemento (`style="..."`), larghezza massima circa 600 px, niente `div` per l'impaginazione, niente CSS esterno, niente JavaScript, niente moduli.
- **Testo:** nome, ruolo, telefono, email e sito come testo vero, non dentro un'immagine, così restano leggibili con le immagini bloccate e si possono copiare; caratteri di sistema (per esempio Arial, Helvetica, Georgia) con la famiglia di riserva, perché la maggior parte dei client ignora i caratteri web.
- **Immagini:** PNG (non SVG: Outlook per Windows fino alla versione 2016 non lo mostra e Gmail, nel test di caniemail del 16/09/2026, lo converte in PNG), al doppio della dimensione mostrata con `width` e `height` espliciti, ospitate in HTTPS su un indirizzo stabile del dominio con `Cross-Origin-Resource-Policy: cross-origin` ([intestazioni-e-csp.md](intestazioni-e-csp.md)); mai incorporate come `data:` (Gmail le toglie) o come allegato; testo alternativo su ogni immagine; poche immagini, per non sembrare spam.
- **Tema scuro:** logo che regge l'inversione (per esempio un PNG con un piccolo fondo chiaro arrotondato, o un disegno leggibile su entrambi i fondi); niente testo nero su fondo trasparente né bianco su trasparente; dove il client lo supporta, una regola `@media (prefers-color-scheme: dark)` e `<meta name="color-scheme" content="light dark">` migliorano la resa, ma la firma resta leggibile anche senza.
- **Collegamenti:** `tel:` con il prefisso internazionale, `mailto:`, sito con parametri UTM (per esempio `utm_source=email&utm_medium=firma`); nessun pixel di tracciamento.
- **Dati obbligatori:** per le società, nella corrispondenza (anche email) vanno sede, ufficio e numero del Registro imprese e gli altri dati dell'art. 2250 c.c. ([privacy-e-obblighi.md](privacy-e-obblighi.md)); per tutti, la partita IVA è una buona pratica.
- **Dimensioni:** HTML breve (Gmail accetta firme fino a 10.000 caratteri).
- **Versione in testo semplice:** per le app che accettano solo testo (per esempio la firma dell'app Gmail sul telefono) e per i messaggi in solo testo.
- **Installazione:** istruzioni brevi per Gmail, Outlook (classico e nuovo), Apple Mail e iOS: di norma si apre la firma in un browser, si seleziona tutto e si incolla nelle impostazioni del client.
- **Facoltativo, BIMI:** il logo accanto ai messaggi nei client che lo supportano; richiede DMARC in applicazione (`quarantine` o `reject`), un logo SVG nel profilo SVG Tiny PS e, per Gmail e Apple Mail, un certificato del marchio a pagamento.

## Manuale del brand

Un documento che chiunque (cliente, tipografia, chi gestisce i social) usa senza chiedere nulla:
1. idea del brand, posizionamento, promessa, valori come impegni verificabili;
2. logo: varianti, area di rispetto, dimensioni minime, usi vietati, file da usare per ogni caso;
3. colori con i valori per web, immagini e stampa, e le coppie testo e fondo ammesse;
4. caratteri, gerarchia tipografica, caratteri di riserva;
5. tono di voce: tratti, registro, parole da usare ed evitare, tabella "invece di / scrivere" per sito, social, email, risposte alle recensioni;
6. immagini: stile, soggetti ammessi ed esclusi, trattamento del colore, prompt per le immagini generate, regole di verità;
7. icone, forme e motivi grafici;
8. applicazioni: landing, social, firma email, documenti, eventuali materiali stampati;
9. elenco dei file consegnati e dove si trovano.

Si produce in HTML che si apre senza rete (caratteri e immagini nella cartella) e si esporta in PDF; segue le stesse regole di accessibilità della landing.

## Come si producono i file

- Il logo si compone con `logo.py`, le icone si disegnano in SVG; immagini Open Graph, social e firma si compongono come modelli HTML e CSS con i token del brand e si convertono in PNG con uno script (per esempio con il browser senza interfaccia di Playwright o con una libreria di immagini), così ogni immagine si rigenera identica dopo una modifica.
- Lo script controlla che gli strumenti necessari ci siano e, se mancano, dice come installarli; si rilancia senza danni e sostituisce i file solo a conversione riuscita ([codice-e-struttura.md](codice-e-struttura.md)).
- PNG ottimizzati senza perdita visibile; metadati tolti.

## Controlli

- Favicon visibile sulle schede chiare e scure dei browser principali e nei risultati di Google dopo l'indicizzazione; icona corretta aggiungendo la pagina alla schermata iniziale di iPhone e Android.
- Anteprima dei link controllata con gli strumenti di verifica delle piattaforme (per esempio il debugger di condivisione di Facebook e Post Inspector di LinkedIn) e incollando il link in un messaggio.
- Firma inviata a caselle Gmail, Outlook e iCloud e letta su computer e telefono, in tema chiaro e scuro, con le immagini bloccate e permesse: nessun elemento illeggibile, nessuna immagine rotta, collegamenti funzionanti.
- Manuale: ogni file citato esiste, ogni valore di colore coincide con i token.
