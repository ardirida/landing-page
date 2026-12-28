# Prestazioni

## Indice
- Soglie
- Come si misura
- Come Lighthouse calcola Prestazioni
- HTML e risorse critiche
- Che cosa incorporare nell'HTML
- Immagini
- Caratteri
- JavaScript
- CSS
- Animazioni e scorrimento
- Servizio e cache

## Soglie

- Soglie "buone" di Google per i Core Web Vitals, al 75° percentile delle visite reali, separando telefono e computer: LCP entro 2,5 s, INP entro 200 ms, CLS entro 0,1.
- Obiettivo di questa skill, più severo: LCP ≤ 1,5 s, INP ≤ 100 ms, CLS ≤ 0,05 nelle visite reali; in laboratorio Lighthouse 100 in Prestazioni, Accessibilità, Best practice e SEO, con il profilo mobile e con quello desktop, in ognuno dei 5 giri; nella categoria Agentic Browsing tutti i controlli superati.
- Dove 100 non è raggiungibile (per esempio per un servizio esterno indispensabile o un limite dell'hosting), ogni punto perso ha la causa misurata e scritta, con che cosa servirebbe per recuperarlo.
- Tetti per la prima visita: HTML sotto 50 KB compressi, CSS critico sotto 14 KB compressi, JavaScript del primo schermo sotto 50 KB compressi, immagine del primo schermo sotto 100 KB sul telefono e 200 KB sul computer. Sono larghi: una pagina con vetro, scene e due caratteri ha HTML e CSS in 5 KB compressi, quindi il CSS non si taglia mai per stare in un tetto.
- Oltre ai tetti, un budget di peso per pagina diviso fra HTML, CSS, JavaScript, caratteri e immagini, fissato dalle misure e verificato da una prova a ogni build: è la difesa per i telefoni vecchi e la rete debole.
- Dell'esperienza della pagina Google usa nel ranking solo i Core Web Vitals; HTTPS e l'assenza di interstiziali invadenti non fanno salire di posizione, e un punteggio perfetto non garantisce posizioni (Google Search Central, "Understanding page experience in Google Search results", pagina del 22/09/2026). Lighthouse 100 si persegue per le persone e per la conversione, e al cliente lo si presenta così.

## Come si misura

- Non si ottimizza a intuito. La pagina la apre ogni visitatore, quindi peso e tempi della pagina si misurano sempre; uno script di build gira di rado, e lì la leggibilità del codice viene prima della velocità.
- Dati reali: CrUX (PageSpeed Insights, Search Console) quando il sito ha abbastanza traffico; altrimenti la libreria `web-vitals` che invia ai propri conteggi aggregati senza cookie.
- PageSpeed Insights mostra due insiemi di dati: laboratorio (Lighthouse, telefono di fascia media emulato o computer) e campo (CrUX, utenti reali degli ultimi 28 giorni, 75° percentile). Senza abbastanza dati per la pagina passa all'origine; senza dati per l'origine non mostra il campo. Google non dichiara dopo quanto un sito nuovo inizia ad avere dati CrUX: fino ad allora valgono il laboratorio e `web-vitals`.
- Laboratorio: Lighthouse sul sito costruito per la produzione, servito con compressione e cache come in linea, mai sul server di sviluppo.
- Lighthouse varia da un giro all'altro: 5 giri, ognuno in un Chrome nuovo e con un profilo pulito. Il 100 vale per ognuna; la mediana delle metriche serve a confrontare due varianti.
- Sulla macchina gira una sola misura alla volta (build di prova, Lighthouse, prove di prestazioni): misure prese mentre girano altri processi pesanti non sono confrontabili. Ogni confronto fra varianti si fa nelle stesse condizioni, con almeno 5 giri per variante.
- L'INP non entra nel punteggio di Lighthouse: si misura in laboratorio con interazioni reali scriptate (menu, cambio di tema, barra di contatto, domande, modulo, informative). Per ogni interazione si prende la durata massima delle voci Event Timing (`durationThreshold` 16 ms); sotto le 50 interazioni l'INP è la più lenta. Telefono con CPU rallentata 4 volte, computer senza rallentamento.
- Le prove girano anche su un profilo di telefono di fascia bassa con rete lenta.
- Byte trasferiti e richieste si misurano per tipo di risorsa, sia al caricamento sia dopo aver fatto scorrere tutta la pagina, così contano anche le immagini differite.
- Si misura prima e dopo ogni ottimizzazione; un miglioramento non misurato non c'è. Il confronto sta in una tabella con peso della pagina, numero di richieste, LCP e CLS, presi nello stesso ambiente.
- Su una pagina esistente si ottimizza senza cambiare la resa: schermate di riferimento prima, confronto dopo ogni ottimizzazione, e si annulla quella che cambia l'aspetto o il movimento.

## Come Lighthouse calcola Prestazioni

In Lighthouse 13.8.0 (rilascio del 9/12/2026, `core/config/default-config.js`; pesi e curve invariati dalla 13.5.0) pesano solo cinque metriche: TBT 30, LCP 25, CLS 25, FCP 10, Speed Index 10. Ognuna ha una curva log-normale fissata dal valore p10 (punteggio 0,9) e dalla mediana (punteggio 0,5), diverse per telefono e computer:

| Metrica | Mobile p10 / mediana | Desktop p10 / mediana |
|---|---|---|
| Total Blocking Time | 200 / 600 ms | 150 / 350 ms |
| Largest Contentful Paint | 2.500 / 4.000 ms | 1.200 / 2.400 ms |
| Cumulative Layout Shift | 0,1 / 0,25 | 0,1 / 0,25 |
| First Contentful Paint | 1.800 / 3.000 ms | 934 / 1.600 ms |
| Speed Index | 3.387 / 5.800 ms | 1.311 / 2.300 ms |

- Per avere 100 in ogni prova servono valori molto sotto p10, soprattutto su desktop: LCP ben sotto 1,2 s, FCP sotto 0,9 s.
- Gli altri 45 audit della categoria (diagnostica, "insight", `interaction-to-next-paint`, `non-composited-animations`, `unused-css-rules` e simili) hanno peso 0: avvisano senza togliere punti, e si correggono lo stesso quando segnalano un difetto vero.

## HTML e risorse critiche

- Il contenuto principale e il testo dell'`h1` sono nell'HTML iniziale (generato al build o sul server), non inseriti dal JavaScript.
- Nel `<head>`: charset, viewport, titolo, CSP se nel meta, poi il CSS critico, i precaricamenti mirati, poi il resto.
- Nessuna cascata di richieste: le risorse della pagina partono insieme e quelle critiche sono dichiarate nell'HTML; nessun `@import` nel CSS; nessuno script che carica altri script.
- Si precaricano solo le risorse del primo schermo che le misure giustificano: i file dei caratteri usati nel primo schermo e l'immagine LCP se non è scoperta subito.
- `preconnect` solo verso origini davvero usate subito.
- La pagina di conferma d'invio si può precaricare con le Speculation Rules (`<script type="speculationrules">` con `prefetch`, con il suo hash nella CSP), come miglioramento progressivo; nessun'altra pagina si precarica.
- 103 Early Hints per le risorse critiche, se il server o il CDN li supportano.
- Nessuna risorsa che blocca il rendering oltre al CSS necessario.

## Che cosa incorporare nell'HTML

- In linea solo CSS critico, JavaScript della pagina (con hash nella CSP), sprite SVG e JSON-LD. Caratteri, foto, favicon e ogni risorsa per cui una specifica chiede un URL restano file.
- Misure su una landing reale (Lighthouse 13.5.0, 16/10/2026, 5 giri per variante su mobile e desktop, server con Brotli):
  - base con CSS, JavaScript e sprite SVG in linea: HTML 15,5 KB Brotli, 100 in tutte le categorie, LCP mobile 1.502 ms, FCP 902 ms, CLS 0;
  - caratteri incorporati in base64 nel CSS: HTML 108,5 KB, LCP mobile 1.353 ms (meglio del 10%) ma FCP 1.316 ms (peggio del 46%) e CLS desktop 0,011: da escludere;
  - foto incorporate, anche sotto la piega e con `loading="lazy"`: HTML 274,6 KB, Prestazioni mobile 94 in 5 giri su 5, LCP 2.702 ms, e la CSP deve ammettere `data:` per le immagini: da escludere;
  - favicon SVG incorporata: 379 byte, nessun effetto, ma Google vuole una favicon raster a un URL.
- Quanto margine c'è per la grafica (Lighthouse 13.8.0, 28/12/2026, tre giri per peso sul profilo mobile, server locale con Brotli, foto del primo schermo come elemento LCP, due caratteri, vetro, grana e animazioni legate allo scorrimento):

  | Peso della foto | LCP | Prestazioni |
  |---|---|---|
  | 30 KB | 1,13 s | 100 |
  | 60 KB | 1,36 s | 100 |
  | 100 KB | 1,50 s | 100 |
  | 150 KB | 1,80 s | 99-100 |

  In linea si aggiunge il tempo di risposta dell'hosting, quindi il tetto resta 100 KB. Un'immagine che copre tutto lo schermo per Chrome è uno sfondo e non un elemento LCP: allora conta il titolo, ma il peso si tiene uguale per chi guarda.
- Il bilancio dei caratteri incorporati si rimisura se i sottoinsiemi diventano molto più piccoli.
- HTML, CSS, JavaScript e JSON-LD si minimizzano, conservando gli spazi che separano le parole fra elementi in linea.

## Immagini

- AVIF con WebP come riserva (`<picture>`); JPEG solo se servono compatibilità estreme. SVG per loghi e icone.
- Filigrane, motivi e sfondi grafici in SVG o CSS quando pesano meno di un'immagine. Un video non è mai l'elemento LCP: un video d'atmosfera nel primo schermo è ammesso solo con la tecnica di [direzione-artistica.md](direzione-artistica.md), sezione "Bellezza e punteggi insieme" (fotogramma fisso come LCP, video muto caricato dopo il primo disegno, con pausa, assente con il movimento ridotto).
- `width` e `height` sempre, o `aspect-ratio` nel CSS, così lo spazio è riservato.
- `srcset` con larghezze reali e `sizes` corrispondenti al layout. Sulle immagini con `loading="lazy"` si può usare `sizes="auto, 100vw"` (il browser calcola la larghezza dal layout, il secondo valore è la riserva per chi non lo conosce), dopo averne verificato il supporto su Baseline.
- L'immagine del primo schermo è tagliata apposta per il telefono con `<picture>` e `media` (direzione artistica), invece della stessa immagine rimpicciolita.
- Immagine LCP: `fetchpriority="high"`, mai `loading="lazy"`, mai inserita dal JavaScript, mai come sfondo CSS se si può evitare.
- Sotto la piega: `loading="lazy"` e `decoding="async"`.
- Qualità con un criterio percettivo: per ogni foto la qualità AVIF più bassa con SSIMULACRA 2 (lo strumento `ssimulacra2` di libjxl) di almeno 80 rispetto all'originale approvato, il livello a cui la differenza non si vede in un confronto affiancato, e di almeno 90 per l'immagine del primo schermo se sta nel tetto di peso; tenuta solo se pesa meno della versione WebP; poi un controllo a occhio a piena risoluzione delle zone con grana, pelle e testo. Senza lo strumento il criterio è lo 0,1% di pixel diversi (pixelmatch, soglia 0,1) e oltre 40 dB di PSNR, dichiarato nel rapporto. Su una foto reale il risultato è stato da 186 KB in WebP a 73,5 KB in AVIF (meno 60%).
- Colore e metadati: prima la conversione in sRGB (o il profilo Display P3 conservato, per le foto che lo usano), poi la rimozione di EXIF, GPS, XMP e IPTC; uno strumento che toglie tutto (per esempio `-strip` di ImageMagick) toglie anche il profilo ICC, e la foto cambia colore. Dimensioni non più grandi del necessario.

## Caratteri

- WOFF2 ospitati sul dominio del sito, al massimo due famiglie e pochi pesi (meglio un carattere variabile), mai incorporati in base64 nella pagina.
- Sottoinsieme ai glifi usati dai testi più quelli dell'italiano, con lo stesso `unicode-range` nel `@font-face` e nello script che genera il sottoinsieme. Base per un sito in italiano (latino di base, spazio unificatore, ©, « », ·, vocali accentate, virgolette tipografiche, puntini, euro):

  ```
  U+0020-007E, U+00A0, U+00A9, U+00AB, U+00B7, U+00BB, U+00C0, U+00C8-00C9, U+00CC, U+00D2, U+00D9, U+00E0, U+00E8-00E9, U+00EC, U+00F2, U+00F9, U+2018-2019, U+201C-201D, U+2026, U+20AC
  ```

- `python3 SKILL_DIR/script/caratteri.py` fa tutto in un passo: versione, licenza, assi, sottoinsieme, riserva e CSS ([direzione-artistica.md](direzione-artistica.md), sezione "Caratteri"). Fissare gli assi conta più di tutto: lo stesso carattere da titolo passa da 60 KB con tutti gli assi a 8 KB con uno stile solo.
- Il sottoinsieme si rifà quando i testi aggiungono glifi nuovi, partendo dai file del carattere usati nella grafica approvata: un'altra versione dello stesso carattere può avere larghezze diverse e cambia l'impaginazione (in un caso misurato differivano le larghezze di 214 glifi su 226).
- `font-display: swap` o `optional`, con un carattere di riserva le cui metriche sono corrette con `size-adjust`, `ascent-override`, `descent-override`, `line-gap-override`, così il passaggio non sposta il testo.
- Precaricamento, con `crossorigin`, di tutti i file usati nel primo schermo, compreso il peso del testo in grassetto e non solo quello del titolo; un peso usato solo da una certa larghezza si precarica con `media` (per esempio `media="(min-width: 64rem)"`). Su una landing reale precaricare anche il peso 600 ha portato l'FCP mobile da 1.202 a 902 ms; senza precaricamenti l'FCP saliva a 1.502 ms e compariva un CLS desktop di 0,011.
- Aperta da `file://`, la pagina dà in Chromium errori CORS in console sui precaricamenti con `crossorigin` (origine `null`) anche se i caratteri si disegnano: il criterio "zero errori in console" si misura sulla pagina servita.

## JavaScript

- Solo quello che serve; moduli caricati con `type="module"` o `defer`; ciò che serve solo dopo un'interazione si carica in quel momento (`import()` dinamico).
- Nessuna attività lunga oltre 50 ms nel thread principale; il lavoro pesante in un worker o spezzato.
- Gestori degli eventi brevi; aggiornamenti visivi raggruppati in `requestAnimationFrame`; listener `passive` per tocco e rotella.
- Una pagina che porta a runtime un framework client (per esempio React) di solito resta sotto 100 in Prestazioni su mobile: per una landing si pubblica l'uscita statica, con il comportamento in JavaScript nativo e nessuna libreria a runtime. Dove il framework deve restare, rendering statico o sul server e idratazione solo dove c'è interazione (isole, idratazione parziale o differita).
- Terze parti: misurate una per una, caricate dopo il consenso o all'interazione, mai nel primo schermo se non indispensabili.

## CSS

- CSS critico in linea nel `head` (con hash nella CSP) e foglio completo caricato senza bloccare il primo disegno: `<link rel="preload" href="..." as="style" data-stylesheet>` che un piccolo script esterno con `defer` trasforma in `stylesheet` (un `onload` in linea lo bloccherebbe la CSP), più `<noscript><link rel="stylesheet" href="..."></noscript>`. Il foglio di stampa sta a parte, con `media="print"`.
- Con un framework CSS a classi di utilità, il foglio della landing si compila leggendo solo i modelli e gli script della landing, così contiene solo le regole delle classi usate; i token si condividono, le regole no.
- `content-visibility: auto` con `contain-intrinsic-size` per le sezioni lunghe sotto la piega.
- Effetti costosi (`backdrop-filter`, ombre grandi, filtri) limitati per numero e superficie, misurati su un telefono economico.
- Copertura del CSS di Chrome misurata in tutti gli scenari (temi, stati, preferenze): restano solo le regole usate e quelle di riserva che il browser di misura non può applicare (`@supports not (...)`, lo stile dentro `noscript`).
- Ogni elemento che compare dopo il primo disegno (banner del consenso, messaggi, barra di contatto) si sovrappone al contenuto o ha già il suo spazio riservato: non sposta nulla e non peggiora il CLS.

## Animazioni e scorrimento

- Si animano solo `transform` e `opacity`; mai proprietà che ricalcolano il layout (`top`, `height`, `width`, `margin`).
- `clip-path` e `background-color` animati non girano sul compositore: sono difetti da correggere. `filter` si anima solo su elementi piccoli.
- `will-change` solo durante l'animazione, non fisso.
- Animazioni legate allo scorrimento con le animazioni CSS guidate dallo scorrimento (`animation-timeline`) o con `IntersectionObserver`, mai con un listener di scorrimento che legge e scrive il layout.
- Animazioni ferme quando sono fuori schermo o la scheda è nascosta.
- Rispetto di `prefers-reduced-motion` ([accessibilita.md](accessibilita.md), sezione "Movimento e animazioni").

## Servizio e cache

- HTTP/2 o HTTP/3.
- HTML, CSS, JavaScript, SVG, testi e XML precompressi dal build in Brotli al livello 11 e gzip al livello 9 (non le risposte del backend), serviti con `Vary: Accept-Encoding`. Se il server non serve i file precompressi, comprime lui, una volta sola.
- Risorse con l'impronta nel nome: cache di un anno con `immutable`; HTML rivalidato a ogni visita. I valori delle intestazioni sono in [intestazioni-e-csp.md](intestazioni-e-csp.md), sezione "Tipi, cache e compressione".
- Un solo redirect al massimo prima della pagina; niente redirect in catena.
- Un CDN aiuta solo se rispetta le regole sui terzi (dati, cookie, consenso) e le intestazioni del sito.
