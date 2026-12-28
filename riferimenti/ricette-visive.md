# Ricette visive

Codice già provato da cui parte la grafica: vetro, luce, composizioni del primo schermo e delle sezioni, movimento legato allo scorrimento, oggetti 3D disegnati in codice. Una pagina scritta da zero ricade nelle abitudini di chi la scrive; una ricetta parte più in alto e si trasforma. Il metodo e il giudizio sono in [direzione-artistica.md](direzione-artistica.md), le regole del sistema nel codice in [design-e-contenuti.md](design-e-contenuti.md), i pesi in [prestazioni.md](prestazioni.md).

## Indice
- Come si usano
- Base: colori, luce, vetro, azioni
- Primo schermo: sei composizioni
- Sezioni: sette composizioni
- Movimento
- Oggetti 3D in codice
- Coppie di caratteri e palette per settore

## Come si usano

- Nessuna ricetta è obbligatoria e nessuna va copiata com'è: si cambiano sempre colori, caratteri, proporzioni, contenuti e almeno un elemento della composizione. Due clienti con la stessa ricetta non devono sembrare fratelli.
- Ogni ricetta è fatta di HTML e CSS senza librerie, con i due temi, il telefono composto a parte, il testo visibile dal primo fotogramma e le preferenze di sistema rispettate. I nomi delle classi si adattano alle convenzioni del progetto ([codice-e-struttura.md](codice-e-struttura.md), sezione "CSS").
- I dati negli esempi sono inventati: nella pagina entrano solo fatti confermati ([SKILL.md](../SKILL.md), regola 1).
- Dopo ogni adattamento la pagina si guarda e si misura con `python3 SKILL_DIR/script/schermate.py --contrasto`: il vetro e il testo sulle immagini si giudicano sul fondo vero, non sulla carta.
- Le ricette sono state provate in Chromium a 390, 768, 1440 e 2560 px nei due temi, con contrasto misurato e Lighthouse 100 nelle quattro categorie (dicembre 2026); Firefox e Safari si provano sulla pagina finita.

## Base: colori, luce, vetro, azioni

Vale per tutte le composizioni. `--scene` è lo stesso colore dato come `fondo` a `scena.py`, così immagine e pagina si fondono. Con `light-dark()` ogni token ha i due valori in una riga, e l'interruttore cambia solo `color-scheme`.

```css
:root {
  color-scheme: light dark;
  --paper: light-dark(#f2faf7, #0a1f1b);
  --surface: light-dark(#ffffff, #112b26);
  --ink: light-dark(#0b2620, #e9f6f1);
  --ink-soft: light-dark(#1c4238, #c3dbd3);
  --scene: light-dark(#c4e8de, #0e2a26);
  --action: light-dark(#a8441f, #f3a37d);
  --on-action: light-dark(#ffffff, #2a0f05);
  --hairline: light-dark(#0b262024, #e9f6f12b);
  --glass: light-dark(#f4fffbcc, #0b231fdb);
  --glint: light-dark(#ffffff, #ffffff70);
  --shade: light-dark(#0a3a2f, #000000);
  --gutter: max(clamp(1rem, 4vw, 4.5rem), env(safe-area-inset-left));
  --radius-l: clamp(1.5rem, 2.2vw, 2.25rem);
  --radius-m: 1rem;
  --glide: cubic-bezier(.16, .8, .24, 1);
  --spring: linear(0, .009, .035 2.1%, .141, .281 6.7%, .723 12.9%, .938 16.7%, 1.017, 1.077, 1.121, 1.149 24.3%, 1.159, 1.163, 1.161, 1.154 29.9%, 1.129 32.8%, 1.051 39.6%, 1.017 43.1%, .991, .977 51%, .974 53.8%, .975 57.1%, .997 69.8%, 1.003 76.9%, 1.004 83.8%, 1);
}
:root[data-theme="light"] { color-scheme: light; }
:root[data-theme="dark"] { color-scheme: dark; }
*, *::before, *::after { box-sizing: border-box; }
* { margin: 0; min-width: 0; }
body { font: 400 1.0625rem/1.55 "Testo", "Testo riserva", system-ui, sans-serif; color: var(--ink); background: var(--paper); overflow-x: clip; }
h1, h2, h3 { font-family: "Titolo", "Titolo riserva", system-ui, sans-serif; font-weight: 500; line-height: 1; letter-spacing: -.045em; text-wrap: balance; }
h2 { max-width: 15ch; font-size: clamp(2.2rem, 5vw, 5.8rem); font-weight: 400; letter-spacing: -.055em; }
a { color: inherit; }
img { display: block; }
:focus-visible { outline: 3px solid var(--action); outline-offset: 3px; border-radius: .5rem; }

/* Vetro liquido: superficie, luce interna, filo di luce sul bordo, riflesso che segue il puntatore. */
.glass { position: relative; border-radius: var(--radius-l); background: var(--glass); box-shadow: inset 0 1px 0 color-mix(in srgb, var(--glint) 70%, transparent), inset 0 0 1.6rem color-mix(in srgb, var(--glint) 18%, transparent), 0 1px 2px color-mix(in srgb, var(--shade) 10%, transparent), 0 2rem 4rem -2rem color-mix(in srgb, var(--shade) 55%, transparent); }
@supports (backdrop-filter: blur(1px)) {
  .glass { background: linear-gradient(140deg, color-mix(in srgb, var(--glass) 92%, transparent), color-mix(in srgb, var(--glass) 70%, transparent) 55%, color-mix(in srgb, var(--glass) 86%, transparent)); backdrop-filter: blur(1.25rem) saturate(1.8); }
}
.glass::before { content: ""; position: absolute; inset: 0; padding: 1px; border-radius: inherit; pointer-events: none; background: linear-gradient(135deg, var(--glint), transparent 32%, transparent 64%, color-mix(in srgb, var(--glint) 70%, transparent)); mask: linear-gradient(#000 0 0) content-box exclude, linear-gradient(#000 0 0); }
.glass::after { content: ""; position: absolute; inset: 0; border-radius: inherit; pointer-events: none; opacity: 0; transition: opacity .4s; background: radial-gradient(16rem circle at var(--x, 50%) var(--y, 0%), color-mix(in srgb, var(--glint) 45%, transparent), transparent 70%); }
@media (hover: hover) and (pointer: fine) { .glass:hover::after { opacity: 1; } }
@media (prefers-reduced-transparency: reduce), (prefers-contrast: more) { .glass { background: var(--surface); backdrop-filter: none; } }

/* Azione principale: luce in alto, ombra tinta, un lampo che passa. */
.action { position: relative; isolation: isolate; overflow: clip; display: inline-flex; align-items: center; justify-content: center; gap: .75rem; min-height: 3.5rem; padding: 0 1.4rem; border-radius: var(--radius-m); background: var(--action); color: var(--on-action); font-weight: 600; text-decoration: none; box-shadow: inset 0 1px 0 #ffffff59, inset 0 -.6rem 1.2rem -.75rem #00000040, 0 .9rem 1.9rem -.9rem color-mix(in srgb, var(--action) 80%, #000); transition: transform .35s var(--spring); }
.action::before { content: ""; position: absolute; z-index: -1; inset: 0 auto 0 -40%; width: 40%; background: linear-gradient(100deg, transparent, #ffffff66, transparent); transform: skewX(-18deg); transition: transform .7s var(--glide); }
.action:active { transform: scale(.97); }
@media (hover: hover) { .action:hover { transform: translateY(-2px); } .action:hover::before { transform: translateX(420%) skewX(-18deg); } }
.quiet { display: inline-flex; align-items: center; min-height: 3.5rem; font-weight: 500; text-underline-offset: .35em; text-decoration-thickness: 1px; }

/* Barra che galleggia. */
.bar { position: fixed; z-index: 6; inset: .9rem var(--gutter) auto; display: flex; align-items: center; gap: .4rem; min-height: 3.9rem; padding: 0 .5rem 0 1.3rem; border-radius: 1.3rem; }
.bar__name { margin-right: auto; font: 500 1.25rem/1 "Titolo", sans-serif; letter-spacing: -.03em; text-decoration: none; }
.bar__links { display: none; }
.bar__links a { padding: .75rem .9rem; border-radius: .75rem; font-weight: 500; text-decoration: none; }
.bar .action { display: none; min-height: 3rem; padding: 0 1.1rem; border-radius: .85rem; }
/* Sul telefono l'azione sta in basso, sotto il pollice. */
.dock { position: fixed; z-index: 6; inset: auto .75rem max(.75rem, env(safe-area-inset-bottom)); display: grid; grid-template-columns: 1.5fr 1fr; gap: .5rem; padding: .5rem; border-radius: 1.4rem; }
.dock .action { padding: 0 .6rem; border-radius: .95rem; }
.dock .action + .action { background: var(--surface); color: var(--ink); box-shadow: inset 0 0 0 1px var(--hairline); }
@media (max-width: 59.99rem) { body { padding-bottom: 6rem; } }
@media (min-width: 60rem) { .bar__links { display: flex; } .bar .action { display: inline-flex; } .dock { display: none; } }
```

```html
<header class="bar glass"><a class="bar__name" href="#">Mella</a><nav class="bar__links" aria-label="Principale"><a href="#lavoro">Come lavoriamo</a></nav><a class="action" href="tel:+39030000000">030 000 000</a></header>
<div class="dock glass"><a class="action" href="tel:+39030000000">Chiama</a><a class="action" href="https://wa.me/39030000000">WhatsApp</a></div>
```

Il riflesso che segue il puntatore vuole poche righe di JavaScript, che senza script semplicemente non ci sono:

```js
if (matchMedia("(hover: hover) and (pointer: fine)").matches) {
  for (const glass of document.querySelectorAll(".glass")) {
    glass.addEventListener("pointermove", (event) => {
      const box = glass.getBoundingClientRect();
      glass.style.setProperty("--x", `${event.clientX - box.left}px`);
      glass.style.setProperty("--y", `${event.clientY - box.top}px`);
    }, { passive: true });
  }
}
```

Che cosa si è visto provando:
- il vetro si legge quando dietro c'è qualcosa: un oggetto, una foto, un campo di luce. Su un fondo piatto sembra una scheda grigia;
- l'opacità del vetro si decide sul punto peggiore che ci passa dietro: qui l'80% nel chiaro e l'86% nello scuro tengono il testo sopra 4,5:1 anche davanti al metallo lucido;
- al massimo tre superfici sfocate per schermo, contando la barra; sul telefono la barra e l'azione in basso bastano già;
- `transition` elenca sempre le proprietà: `transition: all` anima anche ciò che ricalcola l'impaginazione.

## Primo schermo: sei composizioni

Le cinque varianti da proporre ([direzione-artistica.md](direzione-artistica.md), sezione "Cinque varianti e cinque loghi") si scelgono fra queste, ognuna di un tipo diverso. Le immagini `scene-*.webp` sono oggetti disegnati da `scena.py`, che scrive anche le versioni per il tema scuro, oppure foto preparate da `immagini.py`: una foto sola per i due temi vuole un velo del colore `--scene` abbastanza denso da reggere il testo in entrambi. Con l'interruttore del tema le `source` si riscrivono come in [design-e-contenuti.md](design-e-contenuti.md), sezione "Temi chiaro e scuro".

### 1. Oggetto e foglio di vetro

Una natura morta del mestiere a tutto schermo e, sopra, un foglio di vetro con un fatto vero: il prezzo, gli orari, il listino di oggi. Per artigiani, negozi, chi vende un prodotto. La sezione dopo sale sopra la scena con gli angoli tondi.

```css
.stage { position: sticky; top: 0; min-height: 100svh; display: grid; align-content: start; overflow: clip; isolation: isolate; background: var(--scene); }
.stage__picture { position: absolute; inset: 0; z-index: -2; }
.stage__picture img { width: 100%; height: 100%; object-fit: cover; object-position: 62% 100%; }
.stage::after { content: ""; position: absolute; inset: 0; z-index: -1; pointer-events: none; background: linear-gradient(180deg, color-mix(in srgb, var(--scene) 80%, var(--glint)) 0, color-mix(in srgb, var(--scene) 60%, transparent) 34%, transparent 58%); }
.stage__copy { padding: 7rem var(--gutter) 0; }
.stage h1 { font-size: clamp(2.75rem, 11.4vw, 3.6rem); }
.stage p { margin-top: 1rem; max-width: 34ch; font-size: 1.125rem; color: var(--ink-soft); }
.stage__actions, .quote { display: none; }
@media (min-width: 60rem) {
  .stage { grid-template-columns: minmax(0, 1fr) minmax(20rem, 25vw); column-gap: 4vw; align-content: center; padding-inline: var(--gutter); }
  .stage::after { background: radial-gradient(90rem 60rem at 0 0, color-mix(in srgb, var(--scene) 70%, var(--glint)), color-mix(in srgb, var(--scene) 55%, transparent) 45%, transparent 72%); }
  .stage__copy { padding: 6rem 0 2rem; }
  .stage h1 { max-width: 10.6ch; font-size: clamp(4rem, 6.05vw, 8.4rem); line-height: .95; letter-spacing: -.052em; }
  .stage p { margin-top: clamp(1.1rem, 2vw, 2rem); font-size: clamp(1.15rem, 1.4vw, 1.5rem); }
  .stage__actions { display: flex; align-items: center; gap: 1.4rem; margin-top: clamp(1.5rem, 2.6vw, 2.6rem); }
  .quote { display: block; align-self: start; padding: 1.4rem 1.5rem 1.25rem; }
}
.quote h2 { max-width: none; font: 600 1rem/1.3 "Testo", sans-serif; letter-spacing: 0; }
.quote dl { margin-top: .9rem; }
.quote dl div { display: flex; justify-content: space-between; gap: 1rem; padding: .7rem 0; border-top: 1px solid var(--hairline); }
.quote dd { margin: 0; font-variant-numeric: tabular-nums; }
.quote__total { align-items: end; font-weight: 600; }
.quote__total dd { font: 500 3rem/.9 "Titolo", sans-serif; letter-spacing: -.05em; }
.after { position: relative; z-index: 1; margin-top: -2.1rem; padding: clamp(4rem, 9vw, 9rem) var(--gutter); border-radius: 2.1rem 2.1rem 0 0; background: var(--paper); box-shadow: 0 -2rem 4rem -2.5rem #00000059; }
```

```html
<section class="stage">
  <picture class="stage__picture"><source media="(max-width: 700px) and (prefers-color-scheme: dark)" srcset="scene-telefono-scuro.webp" width="828" height="1104"><source media="(max-width: 700px)" srcset="scene-telefono.webp" width="828" height="1104"><source media="(prefers-color-scheme: dark)" srcset="scene-computer-scuro.webp" width="1920" height="1080"><img src="scene-computer.webp" width="1920" height="1080" alt="Raccordi in rame al sole di una finestra" fetchpriority="high"></picture>
  <div class="stage__copy">
    <h1>Idraulico a&nbsp;Brescia, con il prezzo scritto prima.</h1>
    <p>Guardiamo il guasto, scriviamo quanto costa e iniziamo solo quando dice sì.</p>
    <div class="stage__actions"><a class="action" href="tel:+39030000000">Chiama 030 000 000</a><a class="quiet" href="https://wa.me/39030000000">Manda una foto su WhatsApp</a></div>
  </div>
  <aside class="quote glass" aria-label="Esempio di foglio del prezzo"><h2>Il foglio del prezzo, un esempio</h2><dl><div><dt>Uscita in città</dt><dd>45&nbsp;€</dd></div><div><dt>Cambio del gomito</dt><dd>38&nbsp;€</dd></div><div class="quote__total"><dt>Totale</dt><dd>83&nbsp;€</dd></div></dl></aside>
</section>
<section class="after" id="lavoro"><h2>La sezione che sale sopra la scena.</h2></section>
```

### 2. Mosaico d'apertura

Il primo schermo è un insieme di riquadri che si incastrano: uno grande con immagine, titolo e azione, due piccoli con fatti che si leggono in un'occhiata. Per studi, servizi su appuntamento, prodotti con più di una cosa da dire subito. La testa della pagina sta nel riquadro grande, quindi qui non c'è la barra che galleggia; sul telefono l'azione resta solo in basso, come nelle altre composizioni. L'immagine si calcola nella misura del riquadro (`scena.py --formati 1440x1250`), non si ritaglia da un 16:9.

```css
.mosaic { --gap: clamp(.5rem, .85vw, .9rem); display: grid; gap: var(--gap); padding: var(--gap); }
.tile { position: relative; isolation: isolate; overflow: clip; display: flex; flex-direction: column; padding: clamp(1.25rem, 1.8vw, 2rem); border-radius: clamp(1.6rem, 2.3vw, 2.5rem); background: var(--surface); box-shadow: inset 0 0 0 1px var(--hairline); }
.tile h2 { max-width: none; font-size: clamp(1.55rem, 2.05vw, 2.4rem); font-weight: 500; line-height: 1.04; letter-spacing: -.045em; }
.tile--main { min-height: calc(100svh - 6rem); background: var(--scene); }
.tile--main picture { position: absolute; inset: 0; z-index: -2; }
.tile--main img { width: 100%; height: 100%; object-fit: cover; object-position: 60% 100%; }
.tile--main::before { content: ""; position: absolute; inset: 0; z-index: -1; background: linear-gradient(180deg, color-mix(in srgb, var(--scene) 75%, var(--glint)), color-mix(in srgb, var(--scene) 55%, transparent) 36%, transparent 58%); }
.tile__top { display: flex; align-items: center; justify-content: space-between; gap: 1rem; font-weight: 600; }
.tile__top a { padding: .65rem 0; text-decoration: none; }
.tile--main h1 { margin-top: 1.4rem; max-width: 9.5ch; font-size: clamp(2.9rem, 12.4vw, 4rem); font-weight: 400; }
.tile--main p { margin-top: .9rem; max-width: 30ch; font-size: 1.1rem; color: var(--ink-soft); }
.tile--main .action { display: none; }
.steps { flex: 1; display: grid; align-content: space-evenly; list-style: none; padding: 1.2rem 0 0; }
.steps li { display: grid; grid-template-columns: 3.4rem 1fr; gap: .75rem; align-items: baseline; padding: .55rem 0; }
.steps li + li { border-top: 1px solid var(--hairline); }
.steps b { font: 400 1.5rem/1 "Titolo", sans-serif; font-variant-numeric: tabular-nums; }
.tile--warm { background: #ffe0c9; color: #35160a; box-shadow: none; }
.week { display: grid; grid-template-columns: repeat(7, 1fr); gap: .45rem; margin-top: auto; padding: 1.5rem 0 0; list-style: none; }
.week li { display: grid; justify-items: center; gap: .5rem; font-weight: 600; font-size: .95rem; }
.week li::before { content: ""; width: 100%; height: clamp(3.4rem, 8.6vh, 6rem); border-radius: .8rem; background: linear-gradient(180deg, #fff3ea, #f0a47e 52%, #c4623a); box-shadow: inset 0 1px 0 #ffffff, 0 .75rem 1.25rem -.9rem #6e240a; }
.week .is-closed { color: #7a4a35; }
.week .is-closed::before { background: #35160a14; box-shadow: none; }
@media (min-width: 60rem) {
  .mosaic { grid-template-columns: minmax(0, 1fr) minmax(21rem, 27.5vw); grid-template-rows: minmax(0, 1.5fr) minmax(0, 1fr); height: max(100svh, 41rem); max-height: 94rem; }
  .tile--main { grid-row: 1 / -1; min-height: 0; padding: clamp(1.5rem, 2vw, 2.5rem) clamp(1.6rem, 2.6vw, 3.25rem) clamp(1.6rem, 2.6vw, 3rem); }
  .tile--main::before { background: radial-gradient(70rem 50rem at 0 0, color-mix(in srgb, var(--scene) 65%, var(--glint)), color-mix(in srgb, var(--scene) 55%, transparent) 50%, transparent 76%); }
  .tile--main h1 { margin-top: clamp(1.6rem, 5.4vh, 4.4rem); font-size: clamp(4rem, 6.6vw, 9.6rem); line-height: .92; letter-spacing: -.06em; }
  .tile--main .action { display: inline-flex; align-self: start; margin-top: auto; }
}
```

```html
<div class="mosaic">
  <section class="tile tile--main">
    <picture><source media="(max-width: 700px) and (prefers-color-scheme: dark)" srcset="scene-telefono-scuro.webp" width="828" height="1104"><source media="(max-width: 700px)" srcset="scene-telefono.webp" width="828" height="1104"><source media="(prefers-color-scheme: dark)" srcset="scene-computer-scuro.webp" width="1920" height="1080"><img src="scene-computer.webp" width="1920" height="1080" alt="Raccordi in rame al sole di una finestra" fetchpriority="high"></picture>
    <header class="tile__top"><span>Mella</span><a href="tel:+39030000000">030 000 000</a></header>
    <h1>Idraulico a&nbsp;Brescia, senza sorprese.</h1>
    <p>Sa quanto spende prima che apriamo la cassetta degli attrezzi.</p>
    <a class="action" href="tel:+39030000000">Chiama adesso</a>
  </section>
  <section class="tile"><h2>Un'ora, e sa tutto</h2><ol class="steps"><li><b>0</b><span>guardiamo il guasto insieme</span></li><li><b>20</b><span>termocamera, se la perdita è nel muro</span></li><li><b>40</b><span>il prezzo scritto, voce per voce</span></li><li><b>60</b><span>se dice sì, cominciamo</span></li></ol></section>
  <section class="tile tile--warm"><h2>Dal lunedì al sabato, 7:30-19</h2><ul class="week"><li>lun</li><li>mar</li><li>mer</li><li>gio</li><li>ven</li><li>sab</li><li class="is-closed">dom</li></ul></section>
</div>
```

### 3. Titolo dietro l'oggetto

La scena sotto, il titolo in mezzo, la sagoma degli stessi oggetti sopra: le lettere passano dietro, e scorrendo i tre strati si muovono a velocità diverse. Per chi ha un prodotto da mostrare. La scena si inquadra apposta, con gli oggetti nella metà bassa (`guarda` più in alto), e la sagoma si calcola con `scena.py --sagoma` sulla stessa scena, quindi combacia. L'oggetto copre al massimo un sesto delle lettere e mai la parola chiave: lo dice il controllo del contrasto, che segna le lettere coperte.

```css
.depth { position: relative; height: max(100svh, 38rem); max-height: 94rem; overflow: clip; isolation: isolate; background: var(--scene); }
.depth__layer { position: absolute; inset: 0; }
.depth__layer img { width: 100%; height: 100%; object-fit: cover; object-position: 50% 100%; }
.depth__layer--front { z-index: 2; pointer-events: none; }
.depth h1 { position: absolute; z-index: 1; inset: clamp(5.6rem, 13vh, 9rem) var(--gutter) auto; font-size: clamp(3.4rem, 17.4vw, 6rem); line-height: .88; letter-spacing: -.05em; }
.depth h1 span { display: block; }
.depth__note { position: absolute; z-index: 3; inset: auto .75rem 6.4rem; padding: 1.1rem 1.2rem; }
.depth__note p { color: var(--ink-soft); }
@media (min-width: 60rem) {
  .depth h1 { inset-block-start: clamp(6rem, 12vh, 9rem); font-size: clamp(6rem, 12.4vw, 19rem); line-height: .82; }
  .depth h1 span + span { text-align: right; }
  .depth__note { inset: auto auto clamp(1.5rem, 4vh, 3rem) var(--gutter); width: min(24rem, 30vw); padding: 1.4rem 1.5rem; }
}
```

```html
<section class="depth">
  <picture class="depth__layer"><source media="(max-width: 700px) and (prefers-color-scheme: dark)" srcset="scene-telefono-scuro.webp" width="828" height="1104"><source media="(max-width: 700px)" srcset="scene-telefono.webp" width="828" height="1104"><source media="(prefers-color-scheme: dark)" srcset="scene-computer-scuro.webp" width="1920" height="1080"><img src="scene-computer.webp" width="1920" height="1080" alt="Raccordi in rame al sole di una finestra" fetchpriority="high"></picture>
  <h1><span>Idraulico</span> <span>a&nbsp;Brescia</span></h1>
  <picture class="depth__layer depth__layer--front" aria-hidden="true"><source media="(max-width: 700px)" srcset="cutout-telefono.webp" width="828" height="1104"><img src="cutout-computer.webp" width="1920" height="1080" alt=""></picture>
  <aside class="depth__note glass"><p>Il prezzo è scritto prima di iniziare, e non cambia senza il suo sì.</p></aside>
</section>
```

### 4. Interfaccia vera

Al centro c'è il servizio mentre funziona: la conversazione, il preventivo, il calendario, la schermata del prodotto. Per servizi che si capiscono vedendoli, software compreso. I testi dentro sono contenuto vero, non comandi finti: nessun `button` che non fa niente ([design-e-contenuti.md](design-e-contenuti.md), sezione "Immagini che non sembrano generate").

```css
.live { position: relative; min-height: 100svh; display: grid; align-content: center; gap: 2rem; padding: 7rem var(--gutter) 7.5rem; overflow: clip; isolation: isolate; background: radial-gradient(60rem 42rem at 78% 18%, light-dark(#ffd9c2, #6b2c12), transparent 68%), radial-gradient(56rem 44rem at 96% 88%, light-dark(#8fd3c3, #12483d), transparent 70%), radial-gradient(50rem 40rem at 40% 110%, light-dark(#fff1c9, #3a3312), transparent 66%), var(--paper); }
.live h1 { font-size: clamp(2.8rem, 11.6vw, 3.8rem); }
.live__copy p { margin-top: 1rem; max-width: 34ch; font-size: 1.125rem; color: var(--ink-soft); }
.live__actions { display: none; }
.thread { display: grid; gap: .65rem; padding: 1.1rem; }
.thread h2 { max-width: none; display: flex; justify-content: space-between; gap: 1rem; padding: .1rem .3rem .4rem; font: 600 1rem/1.3 "Testo", sans-serif; letter-spacing: 0; }
.thread h2 span { font-weight: 400; color: var(--ink-soft); }
.bubble { max-width: 86%; padding: .75rem 1rem; border-radius: 1.25rem 1.25rem 1.25rem .4rem; background: var(--surface); box-shadow: 0 .6rem 1.4rem -1rem var(--shade); }
.bubble--ours { justify-self: end; border-radius: 1.25rem 1.25rem .4rem; background: var(--action); color: var(--on-action); }
.bubble--price { display: grid; grid-template-columns: 1fr auto; gap: .1rem 1.5rem; align-items: end; width: 86%; }
.bubble--price strong { grid-row: span 2; font: 500 2.6rem/.9 "Titolo", sans-serif; letter-spacing: -.05em; }
@media (min-width: 60rem) {
  .live { grid-template-columns: minmax(0, 1.12fr) minmax(24rem, .88fr); align-items: center; gap: 5vw; padding-block: 7rem 4rem; }
  .live h1 { max-width: 9.4ch; font-size: clamp(4rem, 6.6vw, 9rem); line-height: .93; letter-spacing: -.055em; }
  .live__copy p { font-size: clamp(1.15rem, 1.4vw, 1.5rem); }
  .live__actions { display: flex; align-items: center; gap: 1.4rem; margin-top: 2rem; }
  .thread { padding: 1.5rem; gap: .9rem; rotate: 1.4deg; font-size: clamp(1.05rem, 1.15vw, 1.35rem); }
}
```

```html
<section class="live">
  <div class="live__copy"><h1>Una foto, e sa quanto costa.</h1><p>Idraulico a&nbsp;Brescia. Risponde Paolo, dal lunedì al sabato, 7:30-19.</p><div class="live__actions"><a class="action" href="https://wa.me/39030000000">Manda una foto</a><a class="quiet" href="tel:+39030000000">Chiama 030 000 000</a></div></div>
  <aside class="thread glass" aria-label="Esempio di conversazione"><h2>Una richiesta di stamattina <span>esempio</span></h2><p class="bubble">Perde sotto il lavello, da ieri sera.</p><p class="bubble bubble--ours">È la guarnizione del sifone. Chiuda il rubinetto azzurro: alle 15 siamo lì.</p><p class="bubble bubble--price"><span>Uscita e guarnizione</span><strong>58&nbsp;€</strong><span>IVA compresa</span></p><p class="bubble bubble--ours">Se le va bene, basta un sì.</p></aside>
</section>
```

### 5. Luce e tipografia

Senza immagini: un campo di luce con una sola direzione, il titolo grande e leggero, una riga di fatti. Per consulenti, studi legali, notai, chi vende parole e metodo. Il movimento è della luce, legato allo scorrimento, e il testo resta fermo: si sposta lo strato intero con `transform`, non il gradiente, che andrebbe ridisegnato a ogni fotogramma.

```css
.lumen { position: relative; min-height: 100svh; display: grid; align-content: end; padding: 8rem var(--gutter) 7.5rem; overflow: clip; isolation: isolate; background: radial-gradient(70% 62% at -14% -12%, light-dark(#f2fffb, #0a1f1b), transparent 72%), var(--scene); }
.lumen::before { content: ""; position: absolute; inset: -20% -68% -20% -20%; z-index: -1; background: radial-gradient(31% 58% at 52% 22%, light-dark(#fff6e6, #f7b48f) 0, light-dark(#ffcfae, #a5451c) 24%, transparent 66%), radial-gradient(45% 60% at 36% 74%, light-dark(#7cc7b5, #0f5a4b), transparent 70%); }
.lumen::after { content: ""; position: absolute; inset: 0; z-index: -1; background: repeating-linear-gradient(90deg, light-dark(#ffffff40, #ffffff0d) 0 1px, transparent 1px clamp(2.4rem, 6.94vw, 8rem)); mask: linear-gradient(transparent, #000 30%, #000 70%, transparent); }
.lumen h1 { max-width: 13ch; font-size: clamp(3rem, 13vw, 4.4rem); font-weight: 400; line-height: .92; letter-spacing: -.06em; }
.lumen__row { display: grid; gap: 1.4rem; margin-top: 1.6rem; }
.lumen p { max-width: 36ch; font-size: 1.15rem; color: var(--ink-soft); }
.lumen .action { display: none; }
@media (min-width: 60rem) {
  .lumen { padding-bottom: clamp(2.5rem, 5vw, 5rem); }
  .lumen h1 { font-size: clamp(5rem, 9.6vw, 14.5rem); line-height: .86; letter-spacing: -.07em; }
  .lumen__row { grid-template-columns: 1fr auto; align-items: end; margin-top: clamp(2rem, 4vw, 4rem); padding-top: 1.4rem; border-top: 1px solid var(--hairline); }
  .lumen p { font-size: clamp(1.15rem, 1.4vw, 1.6rem); }
  .lumen .action { display: inline-flex; }
}
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: scroll()) {
    .lumen::before { animation: sunrise linear both; animation-timeline: scroll(root); animation-range: 0 100svh; }
    @keyframes sunrise { to { transform: translateX(-25%); } }
  }
}
```

```html
<section class="lumen"><h1>Idraulico a&nbsp;Brescia. Prima il prezzo, poi il lavoro.</h1><div class="lumen__row"><p>Uscita in città 45&nbsp;€. Il resto lo legge sul foglio, prima che cominciamo.</p><a class="action" href="tel:+39030000000">Chiama 030 000 000</a></div></section>
```

### 6. Fotografia editoriale

Una foto vera, alta, che esce dal margine e prende luce; il titolo le entra dentro di una parola. Per ristoranti, hotel, studi con foto proprie belle. Con foto mediocri si sceglie un'altra composizione.

```css
.cover { position: relative; min-height: 100svh; display: grid; grid-template-rows: auto minmax(20rem, 1fr); gap: 1.6rem; padding: 7rem var(--gutter) 6.8rem; isolation: isolate; }
.cover h1 { font-size: clamp(3rem, 13vw, 4.4rem); font-weight: 400; line-height: .92; }
.cover figure { position: relative; margin-inline-end: calc(var(--gutter) * -1); }
.cover img { width: 100%; height: 100%; min-height: 20rem; object-fit: cover; object-position: 78% 70%; border-radius: var(--radius-l) 0 0 var(--radius-l); }
.cover figcaption { position: absolute; left: .9rem; bottom: .9rem; padding: .55rem .9rem; border-radius: .9rem; font-size: .95rem; }
.cover p { margin-top: 1rem; max-width: 32ch; font-size: 1.15rem; color: var(--ink-soft); }
.cover .action { display: none; }
@media (min-width: 60rem) {
  .cover { grid-template: 1fr / minmax(0, 1fr) minmax(0, 46%); gap: 0; padding-block: 0; }
  .cover__copy { z-index: 1; align-self: end; padding: 8rem 0 clamp(2.5rem, 5vw, 5rem); margin-inline-end: -9vw; pointer-events: none; }
  .cover__copy > * { pointer-events: auto; }
  .cover h1 { max-width: 9ch; font-size: clamp(5rem, 8.7vw, 13rem); line-height: .86; letter-spacing: -.065em; }
  .cover p { font-size: clamp(1.15rem, 1.4vw, 1.5rem); }
  .cover figure { margin-block: 0; }
  .cover img { height: 100svh; border-radius: 0; }
  .cover .action { display: inline-flex; margin-top: 1.8rem; }
}
```

```html
<section class="cover"><div class="cover__copy"><h1>Idraulico a&nbsp;Brescia dal rame al rubinetto.</h1><p>Tubi, bagni e caldaie, con il prezzo scritto prima di iniziare.</p><a class="action" href="tel:+39030000000">Chiama 030 000 000</a></div><figure><picture><source media="(prefers-color-scheme: dark)" srcset="scene-computer-scuro.webp" width="1920" height="1080"><img src="scene-computer.webp" width="1920" height="1080" alt="Raccordi in rame al sole di una finestra" fetchpriority="high"></picture><figcaption class="glass">Raccordi del magazzino di via Milano</figcaption></figure></section>
```

## Sezioni: sette composizioni

Mai due uguali di fila. Ognuna risponde a una domanda di chi decide ([conversione-e-usabilita.md](conversione-e-usabilita.md), sezione "Ordine delle sezioni") e ha una cosa da guardare, fatta con il contenuto della sezione.

### Mosaico con figure vive

Riquadri di misure diverse, ognuno con una piccola figura che spiega: una mappa termica, una conversazione, la giornata come barra, un numero. Figure in CSS o SVG, `aria-hidden`, con il fatto ripetuto nel testo. Schede tutte uguali con un'icona sono il contrario di questa ricetta.

```css
.bento { display: grid; gap: clamp(.75rem, 1.2vw, 1.25rem); padding: clamp(3rem, 7vw, 7rem) var(--gutter); }
.bento h2 { grid-column: 1 / -1; padding-bottom: clamp(1rem, 2.4vw, 2.4rem); }
.card { position: relative; isolation: isolate; overflow: clip; display: flex; flex-direction: column; min-height: 19rem; padding: clamp(1.25rem, 1.9vw, 2rem); border-radius: var(--radius-l); background: var(--surface); box-shadow: 0 0 0 1px var(--hairline), 0 1.5rem 3rem -2.5rem var(--shade); }
.card h3 { margin-top: auto; padding-top: 1.4rem; font-size: clamp(1.4rem, 1.9vw, 2.15rem); line-height: 1.08; letter-spacing: -.035em; }
.card p { margin-top: .5rem; max-width: 38ch; color: var(--ink-soft); }
.card--heat { min-height: 27rem; background: #0c1035; color: #ffffff; }
.card--heat p { color: #d5d9f5; }
.heat { position: absolute; inset: 0; z-index: -1; background: linear-gradient(transparent 46%, #0a0d33 74%), radial-gradient(46% 34% at 62% 40%, #fff6c4 0, #ffd04a 12%, #ff7a2f 28%, #d8286f 46%, #6a1fae 64%, transparent 82%), linear-gradient(160deg, #1b2178, #0a0d33); }
.day { position: relative; height: 4.6rem; border-radius: 1.25rem; background: color-mix(in srgb, var(--ink) 8%, transparent); }
.day::before { content: ""; position: absolute; inset: .45rem 20.8% .45rem 31.2%; border-radius: .9rem; background: linear-gradient(90deg, #8ed3c1, #c4e8de 60%, #f0a47e); box-shadow: inset 0 1px 0 #ffffffb0, 0 .6rem 1.5rem -.75rem #0a3a2f99; }
.day__marks { display: flex; justify-content: space-between; margin-top: .7rem; font-size: .92rem; color: var(--ink-soft); font-variant-numeric: tabular-nums; }
.card--copper { background: linear-gradient(155deg, #f0b28e, #b9582a 30%, #8a3211 60%, #6e240a); color: #ffffff; }
.card--copper p { color: #ffffff; }
.card__figure { font: 500 clamp(7rem, 12vw, 14rem)/.74 "Titolo", sans-serif; letter-spacing: -.08em; color: #fff2e9; }
@media (min-width: 60rem) { .bento { grid-template-columns: repeat(12, minmax(0, 1fr)); } .card { grid-column: span 5; } .card--heat { grid-column: span 7; grid-row: span 2; } }
```

```html
<section class="bento"><h2>Prima si capisce il guasto, poi si apre il muro.</h2>
  <article class="card card--heat"><div class="heat" aria-hidden="true"></div><h3>La perdita si trova con la termocamera</h3><p>L'acqua calda lascia un'impronta dietro le piastrelle. Apriamo solo quella.</p></article>
  <article class="card"><div aria-hidden="true"><div class="day"></div><div class="day__marks"><span>0</span><span>6</span><span>12</span><span>18</span><span>24</span></div></div><h3>Rispondiamo dalle 7:30 alle 19</h3><p>Dal lunedì al sabato.</p></article>
  <article class="card card--copper"><div class="card__figure" aria-hidden="true">2</div><h3>Due anni di garanzia</h3><p>Sul lavoro e sui pezzi, scritta sul foglio.</p></article>
</section>
```

### Scena ferma con i passi

L'immagine resta ferma e cambia inquadratura, i passi scorrono accanto. Per spiegare come funziona. Sul telefono l'immagine sta sopra e i passi sotto, senza niente di fermo.

```css
.pinned { display: grid; gap: 2rem; padding: clamp(4rem, 9vw, 9rem) var(--gutter); }
.pinned__frame { overflow: clip; aspect-ratio: 1; border-radius: var(--radius-l); background: var(--scene); }
.pinned__frame img { width: 100%; height: 100%; object-fit: cover; object-position: 70% 80%; }
.pinned ol { display: grid; gap: clamp(2.2rem, 16vh, 12rem); padding: 0; list-style: none; }
.pinned h3 { font-size: clamp(1.6rem, 2.5vw, 2.9rem); line-height: 1.04; }
.pinned li p { margin-top: .75rem; max-width: 38ch; font-size: clamp(1.05rem, 1.2vw, 1.3rem); color: var(--ink-soft); }
@media (min-width: 60rem) {
  .pinned { grid-template-columns: 1.05fr 1fr; align-items: start; column-gap: 6vw; }
  .pinned h2 { grid-column: 1 / -1; }
  .pinned__frame { position: sticky; top: 8vh; height: min(84vh, 62rem); aspect-ratio: auto; }
  .pinned ol { padding-block: 18vh 26vh; }
}
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) {
    .pinned__frame img { animation: drift linear both; animation-timeline: view(); animation-range: entry 0% exit 100%; }
    @keyframes drift { from { transform: scale(1.12) translate(3%, 2%); } to { transform: scale(1.5) translate(-9%, -6%); } }
  }
}
```

```html
<section class="pinned"><h2>Dalla chiamata al rubinetto che va.</h2><div class="pinned__frame"><img src="scene-computer.webp" width="1920" height="1080" alt="" loading="lazy"></div><ol><li><h3>Ci racconta il problema</h3><p>Al telefono o con una foto. Le diciamo subito se è urgente.</p></li><li><h3>Riceve il prezzo scritto</h3><p>Uscita, ore e materiali su un foglio solo.</p></li><li><h3>Ripariamo e puliamo</h3><p>Proviamo l'impianto davanti a lei e portiamo via tutto.</p></li></ol></section>
```

### Dalla notte al giorno

La stessa scena calcolata nei due temi, una sopra l'altra: scorrendo, la chiara si accende sulla scura. Racconta un tempo che passa, un prima e un dopo, un turno di lavoro. Si anima solo l'opacità.

```css
.dawn { position: relative; background: #081713; color: #ffffff; }
.dawn__frame { position: relative; min-height: 100svh; display: grid; grid-template-rows: 48svh auto; overflow: clip; isolation: isolate; }
.dawn img { grid-area: 1 / 1; width: 100%; height: 100%; object-fit: cover; object-position: 70% 80%; }
.dawn__text { align-self: center; padding: 2rem var(--gutter) 7rem; }
.dawn h2 { font-size: clamp(1.5rem, 2.2vw, 2.6rem); }
.dawn ol { display: grid; gap: 1.5rem; margin-top: clamp(1.5rem, 4vh, 3rem); padding: 0; list-style: none; }
.dawn li { display: grid; grid-template-columns: 6.6rem minmax(0, 26ch); gap: 1.1rem; align-items: baseline; }
.dawn b { font: 400 2.5rem/.9 "Titolo", sans-serif; letter-spacing: -.04em; font-variant-numeric: tabular-nums; }
@media (min-width: 60rem) {
  .dawn__frame { grid-template-rows: 100svh; }
  .dawn img, .dawn__text { grid-area: 1 / 1; }
  .dawn__frame::after { content: ""; grid-area: 1 / 1; z-index: 1; background: linear-gradient(90deg, #081713eb, #081713b3 38%, transparent 70%); }
  .dawn__text { z-index: 2; padding-block: 0; }
  .dawn ol { gap: clamp(1.25rem, 4vh, 2.75rem); }
  .dawn li { grid-template-columns: clamp(10rem, 16.5vw, 19rem) minmax(0, 26ch); font-size: clamp(1.05rem, 1.35vw, 1.4rem); }
  .dawn b { font-size: clamp(3rem, 5.4vw, 6.4rem); }
}
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) {
    .dawn { height: 260svh; view-timeline: --dawn block; }
    .dawn__frame { position: sticky; top: 0; height: 100svh; }
    .dawn__light { animation: light-up linear both; animation-timeline: --dawn; animation-range: contain 6% contain 86%; }
    @keyframes light-up { from { opacity: 0; } }
  }
}
```

```html
<section class="dawn"><div class="dawn__frame"><img src="scene-computer-scuro.webp" width="1920" height="1080" alt="" loading="lazy"><img class="dawn__light" src="scene-computer.webp" width="1920" height="1080" alt="" loading="lazy"><div class="dawn__text"><h2>Una giornata di lavoro</h2><ol><li><b>7:30</b><p>Il telefono è acceso, il furgone è carico.</p></li><li><b>12:00</b><p>Le urgenze della mattina sono chiuse.</p></li><li><b>19:00</b><p>Il foglio di oggi è firmato.</p></li></ol></div></div></section>
```

### Schede che si impilano

Ogni scheda si ferma e la successiva le sale sopra, mentre quella sotto arretra. Per tre, quattro o cinque servizi con una cosa sola da ricordare ciascuno. Ogni scheda ha la sua figura: qui sono tre inquadrature della stessa immagine già scaricata, che non pesano niente in più.

```css
.services { padding: clamp(3rem, 7vw, 7rem) var(--gutter); }
.stack { display: grid; gap: 1rem; margin-top: clamp(1.5rem, 4vw, 4rem); padding: 0; list-style: none; }
.stack li { position: sticky; top: calc(5.6rem + var(--step, 0) * 1.1rem); transform-origin: 50% 0; display: grid; grid-template-rows: 13rem auto; overflow: clip; border-radius: var(--radius-l); background: var(--surface); box-shadow: 0 0 0 1px var(--hairline), 0 -1.5rem 3rem -2.5rem var(--shade); }
.stack li:nth-child(2) { --step: 1; background: var(--scene); }
.stack li:nth-child(3) { --step: 2; background: light-dark(#0b2620, #1d4a40); color: #f2faf7; }
.stack__copy { display: flex; flex-direction: column; justify-content: space-between; gap: 1.5rem; padding: clamp(1.4rem, 3vw, 3.25rem); }
.stack h3 { max-width: 11ch; font-size: clamp(2.2rem, 5vw, 5.6rem); line-height: .95; letter-spacing: -.055em; }
.stack p { max-width: 36ch; font-size: clamp(1.1rem, 1.35vw, 1.45rem); }
.stack__figure { overflow: clip; }
.stack__figure img { width: 100%; height: 100%; object-fit: cover; object-position: 76% 100%; }
.stack li:nth-child(2) img { object-position: 78% 60%; transform: scale(1.5); transform-origin: 55% 62%; }
.stack li:nth-child(3) img { transform: scale(2.3); transform-origin: 96% 78%; }
@media (min-width: 60rem) {
  .stack li { grid-template: minmax(26rem, 62svh) / minmax(0, 1fr) minmax(0, 1.05fr); }
  .stack__figure { order: 2; }
}
```

```html
<section class="services"><h2>Tre lavori, una squadra sola.</h2><ul class="stack"><li><div class="stack__figure"><img src="scene-computer.webp" width="1920" height="1080" alt="" loading="lazy"></div><div class="stack__copy"><h3>Perdite nascoste</h3><p>Le troviamo senza rompere: si apre una piastrella, non una parete.</p></div></li><li><div class="stack__figure"><img src="scene-computer.webp" width="1920" height="1080" alt="" loading="lazy"></div><div class="stack__copy"><h3>Bagni nuovi</h3><p>Demolizione, impianto e posa con una squadra sola, in dieci giorni.</p></div></li><li><div class="stack__figure"><img src="scene-computer.webp" width="1920" height="1080" alt="" loading="lazy"></div><div class="stack__copy"><h3>Caldaie</h3><p>Controllo annuale, bollino e la pratica per la detrazione.</p></div></li></ul></section>
```

### Elenco che si accende

Righe grandi che passano da tenui a piene mentre attraversano lo schermo. Per zone, materiali, principi. Il testo tenue resta sopra 4,5:1, perché si deve leggere anche prima.

```css
.area { padding: clamp(4rem, 9vw, 9rem) var(--gutter); }
.ledger { margin-top: clamp(1.5rem, 4vw, 4rem); padding: 0; list-style: none; }
.ledger li { display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: .3rem 2rem; padding: clamp(.9rem, 1.6vw, 1.6rem) 0; border-top: 1px solid var(--hairline); }
.ledger b { font: 400 clamp(2.4rem, 7.4vw, 8rem)/.95 "Titolo", sans-serif; letter-spacing: -.06em; }
.ledger span { color: var(--ink-soft); }
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) {
    .ledger b { animation: ignite linear both; animation-timeline: view(); animation-range: entry 40% cover 45%; }
    @keyframes ignite { from { opacity: .68; transform: translateX(1.6rem); } }
  }
}
```

```html
<section class="area"><h2>Dove arriviamo.</h2><ul class="ledger"><li><b>Brescia</b><span>uscita 45&nbsp;€, in giornata</span></li><li><b>Rezzato</b><span>uscita 55&nbsp;€</span></li><li><b>Gussago</b><span>uscita 55&nbsp;€</span></li></ul></section>
```

### Domande

`details` veri, con le risposte nell'HTML; si aprono subito e la risposta scende al suo posto, senza animare l'altezza.

```css
.faq { display: grid; gap: 2rem; padding: clamp(4rem, 9vw, 9rem) var(--gutter); }
.faq details { border-top: 1px solid var(--hairline); }
.faq summary { display: flex; align-items: center; justify-content: space-between; gap: 1rem; min-height: 4.4rem; font: 500 clamp(1.2rem, 1.6vw, 1.7rem)/1.2 "Titolo", sans-serif; letter-spacing: -.02em; cursor: pointer; list-style: none; }
.faq summary::-webkit-details-marker { display: none; }
.faq summary::after { content: ""; flex: none; width: 1.1rem; height: 1.1rem; background: linear-gradient(currentColor 0 0) center / 100% 2px no-repeat, linear-gradient(currentColor 0 0) center / 2px 100% no-repeat; }
.faq [open] summary::after { transform: rotate(135deg); }
.faq details p { max-width: 62ch; padding-bottom: 1.4rem; color: var(--ink-soft); }
@media (min-width: 60rem) { .faq { grid-template-columns: 5fr 7fr; align-items: start; } .faq h2 { position: sticky; top: 7rem; } }
@media (prefers-reduced-motion: no-preference) {
  .faq summary::after { transition: transform .35s var(--glide); }
  .faq [open] p { animation: answer .35s var(--glide); }
  @keyframes answer { from { opacity: 0; transform: translateY(-.75rem); } }
}
```

```html
<section class="faq"><h2>Prima di chiamare</h2><div><details name="faq"><summary>Quanto costa l'uscita?</summary><p>45&nbsp;€ in città, IVA compresa. Se il lavoro parte, è già dentro il prezzo.</p></details><details name="faq"><summary>Venite anche la domenica?</summary><p>No. Le diciamo al telefono come fermare l'acqua, e arriviamo lunedì alle 7:30.</p></details></div></section>
```

### Chiusura luminosa

L'ultima cosa che si vede è l'invito: un campo di luce pieno, il numero grande quanto il titolo, il vetro con gli orari. Riprende la luce del primo schermo.

```css
.finale { position: relative; display: grid; gap: 2rem; margin: 0 var(--gutter) clamp(1rem, 4vw, 4rem); padding: clamp(2rem, 6vw, 6rem) clamp(1.25rem, 5vw, 5rem); overflow: clip; isolation: isolate; border-radius: var(--radius-l); color: #ffffff; background: radial-gradient(60% 90% at 88% 0, #ffb48f, #c65f33 34%, transparent 72%), radial-gradient(70% 80% at 10% 110%, #1f7b68, transparent 70%), #0a2a24; }
.finale h2 { font-size: clamp(1.8rem, 3.4vw, 4rem); }
.finale__number { display: block; font: 500 clamp(2.9rem, 12.2vw, 13.5rem)/.9 "Titolo", sans-serif; letter-spacing: -.06em; text-decoration: none; white-space: nowrap; }
.finale__hours { justify-self: start; padding: 1rem 1.25rem; color: var(--ink); }
```

```html
<section class="finale"><h2>Ci racconti il guasto.</h2><a class="finale__number" href="tel:+39030000000">030 000 000</a><p class="finale__hours glass">Dal lunedì al sabato, 7:30-19. Fuori orario scriva su WhatsApp.</p></section>
```

## Movimento

- **Arrivo**, una volta sola e in 800 ms: l'immagine si assesta, il vetro sale con la molla. Solo `transform`, da valori piccoli; il testo del titolo è fermo e leggibile dal primo fotogramma.
- **Scorrimento**, la parte che fa sembrare viva la pagina: strati a velocità diverse, scene ferme, schede che si impilano. Sempre dentro `@supports (animation-timeline: view())` e `prefers-reduced-motion: no-preference`: chi non li ha vede la pagina finita, ferma.
- **Comparsa a taglio**, senza `clip-path`: il contenitore scende mentre il contenuto risale della stessa quantità, e resta tutto sul compositore.
- **Curve:** `--glide` per ciò che si assesta, `--spring` per ciò che si tocca; le durate sono in [design-e-contenuti.md](design-e-contenuti.md), sezione "Movimento e interazioni".

```css
@media (prefers-reduced-motion: no-preference) {
  .stage__picture img, .tile--main img { animation: settle .8s var(--glide); }
  @keyframes settle { from { transform: scale(1.045); } }
  .quote, .thread, .depth__note { animation: rise .8s var(--spring); }
  @keyframes rise { from { transform: translateY(2.9rem); } }
  @supports (animation-timeline: view()) {
    .stage__picture { animation: recede linear both; animation-timeline: scroll(root); animation-range: 0 100svh; }
    @keyframes recede { to { transform: scale(1.12) translateY(-4%); } }
    .depth h1 { animation: sink linear both; animation-timeline: scroll(root); animation-range: 0 100svh; }
    @keyframes sink { to { transform: translateY(16vh); } }
    .depth__layer { animation: lag linear both; animation-timeline: scroll(root); animation-range: 0 100svh; }
    @keyframes lag { to { transform: translateY(6vh) scale(1.05); } }
    .card { animation: enter linear both; animation-timeline: view(); animation-range: entry 0% entry 85%; }
    @keyframes enter { from { transform: translateY(4.4rem) scale(.94); } }
    .stack li:not(:last-child) { animation: retreat linear both; animation-timeline: view(); animation-range: exit-crossing 0% exit-crossing 100%; }
    @keyframes retreat { to { transform: scale(.93); } }
    .cut { overflow: clip; animation: cut-down linear both; animation-timeline: view(); animation-range: entry 10% cover 40%; }
    .cut > * { animation: cut-up linear both; animation-timeline: view(); animation-range: entry 10% cover 40%; }
    @keyframes cut-down { from { transform: translateY(100%); } }
    @keyframes cut-up { from { transform: translateY(-100%); } }
  }
}
```

**Luce calcolata dal vivo (facoltativa, intensità spinta).** Un piccolo shader WebGL 2 scritto a mano può muovere la luce dietro il titolo. Vale solo se serve all'idea, e solo così: parte dopo `load` e dentro `requestIdleCallback`, sui computer con puntatore fine, con densità al massimo 1,5, fermo quando è fuori schermo o la scheda è nascosta, spento con il movimento ridotto; sotto c'è sempre lo stesso campo di luce in CSS, che resta per chi non lo carica. Three.js, GSAP e le altre librerie restano fuori: pesano più di tutta la pagina.

## Oggetti 3D in codice

Quando non c'è una foto bella, l'immagine si disegna: `scena.py` calcola una natura morta con luce da studio, nel colore della pagina, in un minuto circa per immagine e in 30-90 KB. Per chi visita è un'immagine come le altre.

Come si sceglie il soggetto: un oggetto vero del mestiere che si riconosce in un secondo ed è fatto di forme semplici. Riescono bene metalli, vetro, porcellana, carta, pasta, frutta liscia, attrezzi, pile di cose. Riescono male persone, mani, volti, piatti composti, tessuti: lì si usa una foto o un'altra composizione.

| Mestiere | Soggetto | Materiale e fondo |
|---|---|---|
| Idraulico | raccordi e tubi | rame su verderame |
| Elettricista | lampadina, cavi intrecciati | vetro e ottone su blu carta |
| Dentista | mascherina trasparente | vetro su lilla |
| Studio legale, notaio | fogli rilegati, sigillo | carta e smalto rosso su grigio caldo |
| Pastificio, trattoria | rigatoni, farfalle | semola su azzurro carta da zucchero |
| Fruttivendolo | arance, limoni, foglie | smalto e gomma su verde bosco |
| Enoteca, bar | calici, cubi di ghiaccio | vetro su terra rossa |
| Falegname | incastro a coda di rondine | legno su verde salvia |
| Palestra | manubri, dischi | gomma e acciaio su arancio |
| Gioielliere | anelli | ottone su velluto scuro |
| Farmacia, fisioterapista | capsule, sassi levigati | smalto su pesca |
| Software | lastre di vetro con una colorata | vetro su grigio luminoso |

Come si compone:
- da tre a sette oggetti di due misure, uno tagliato dal bordo, uno più lontano e fuori fuoco, almeno uno in una posa inattesa;
- il lato del testo resta vuoto: nel formato per il computer gli oggetti stanno a destra e in basso, in quello per il telefono nella metà bassa, con `camera-telefono` e `guarda-telefono`;
- `luce=finestra` disegna sul piano il sole che entra da una finestra, e va bene quasi sempre; `morbida` per ciò che deve sembrare calmo, `radente` per i metalli, `controluce` per il vetro scuro;
- un colore di fondo solo, preso dal soggetto o dalla sua storia, mai il grigio predefinito; nel tema scuro la stessa tinta, molto più scura;
- si prova con `--bozza` (pochi secondi), si guarda, si corregge, e solo alla fine si calcola la versione definitiva;
- le forme complesse si avvolgono in un controllo di distanza (`if (length(p - c) > 1.) return length(p - c) - .9;`), che dimezza i tempi; in GLSL l'operatore `? :` non vale fra due `Materiale`.

```glsl
// impostazioni: fondo=#c4e8de fondo-scuro=#0e2a26 camera=-1.35,1.55,5.6 guarda=-.62,.80,0 campo=27 fuoco=5.3,.05 luce=finestra
// impostazioni: camera-telefono=-.7,2.1,7.4 guarda-telefono=.98,1.42,0 campo-telefono=29 fuoco-telefono=7.1,.05
float raccordo(vec3 p) {            // gomito con due bicchieri e i loro bordi
  float d = gomito(p, .62, .30, .022);
  vec3 a = p - vec3(.62, -.16, 0.), b = (p - vec3(-.16, .62, 0.)).yxz;
  d = min(d, min(tubo(a, .325, .022, .17), anello(a + vec3(0., .165, 0.), .332, .026)));
  return min(d, min(tubo(b, .325, .022, .17), anello(b + vec3(0., .165, 0.), .332, .026)));
}
vec2 scena(vec3 p) {
  vec3 a = p - vec3(.72, .36, .95); a.yz *= giro(1.5708); a.xy *= giro(.55);      // sdraiato, bocca verso chi guarda
  vec3 b = p - vec3(1.30, .98, -.45); b.xz *= giro(-.45); b.xy *= giro(3.1416);    // in piedi, a ponte
  vec3 c = p - vec3(2.35, .31, .75); c.xz *= giro(1.15); c = c.yxz;                // tubo dritto, tagliato dal bordo
  vec3 e = p - vec3(1.55, .31, -2.1); e.xz *= giro(-.22); e = e.yxz;               // tubo lontano, fuori fuoco
  return vec2(min(min(raccordo(a), raccordo(b)), min(tubo(c, .285, .022, .75), tubo(e, .285, .022, 1.7))), 1.);
}
Materiale materiale(float quale, vec3 p) { return rame(p); }
```

```glsl
// impostazioni: fondo=#c9ccf7 fondo-scuro=#1b1a33 camera=-1.5,2.6,5.4 guarda=-.85,.50,0 campo=28 fuoco=5.3,.04 luce=finestra
// impostazioni: camera-telefono=-.5,3.5,7.4 guarda-telefono=0,1.05,0 campo-telefono=29 fuoco-telefono=7.4,.04
float dente(vec3 p, float largo, float alto) {
  p.y -= alto; float s = 1. - .13 * clamp(-p.y / alto, -1., 1.);
  return scatola(vec3(p.x / s, p.y, p.z / s), vec3(largo, alto, largo * .86), largo * .66) * .85;
}
vec2 scena(vec3 p) {                // mascherina trasparente: un guscio sottile sull'arcata
  float d = 1e5; vec3 q = p; q.x = abs(q.x);
  for (int i = 0; i < 6; i++) {
    float a = .15 + float(i) * .30; vec3 r = q - vec3(sin(a) * 1.45, 0., cos(a) * 1.75 - .75); r.xz *= giro(-a * .95);
    d = unisci(d, dente(r, i < 1 ? .25 : i < 3 ? .215 : .27, i < 2 ? .40 : .35), .10);
  }
  float guscio = max(abs(d) - .016, .03 + .02 * sin(atan(p.x, p.z + .75) * 14.) - p.y);
  return vec2(guscio * .8, 1.);
}
Materiale materiale(float quale, vec3 p) { return vetro(vec3(.90, .94, 1.)); }
```

## Coppie di caratteri e palette per settore

Due strade per settore, lontane fra loro: punti di partenza da provare insieme ad almeno un'alternativa nata dallo studio, non un elenco da cui pescare. I caratteri si prendono con `caratteri.py` nella forma scritta qui; sono tutti con licenza SIL Open Font License 1.1, con lettere accentate italiane ed € verificati sui file di Fontsource (28/12/2026). Nelle palette l'ordine è fondo della scena, inchiostro, azione: l'inchiostro sul fondo supera 7:1 e il bianco sull'azione 4,5:1, calcolati. Il tema scuro prende la stessa tinta del fondo, molto più scura, e un'azione più chiara.

| Contesto | Prima strada | Seconda strada |
|---|---|---|
| Noleggio con conducente, alta gamma | `titolo=gloock:wght=400` con `testo=instrument-sans:wdth=88,wght=400..700`; #d8d3e3, #1d1330, #4a2a7a: carta da visita viola scuro, luce di lampione | `titolo=red-hat-display:wght=300..700` con `testo=red-hat-text:wght=400..700`; #cfd8d2, #10201a, #1f5140: verde inglese, pelle e ottone |
| Dentista, sanità | `titolo=host-grotesk:wght=300..600` con `testo=wix-madefor-display:wght=400..700`; #c9ccf7, #17163a, #2f2a86: lilla e sole giallo, vetro | `titolo=young-serif:wght=400` con `testo=golos-text:wght=400..700`; #ffd9cc, #3a1410, #a83a22: pesca e corallo, porcellana |
| Fruttivendolo, alimentari | `titolo=gabarito:wght=500..800` con `testo=rethink-sans:wght=400..700`; #cfe8a9, #17290b, #c23a12: verde foglia e arancia rossa | `titolo=brygada-1918:wght=500..700` con `testo=onest:wght=400..700`; #ffd97a, #33210a, #8a2d12: giallo limone, carta del pane |
| Studio legale, notaio, commercialista | `titolo=newsreader:opsz=60,wght=400..600` con `testo=schibsted-grotesk:wght=400..700`; #dfe3e6, #15191d, #a11226: grigio perla e ceralacca | `titolo=geologica:wght=200..500` con `testo=literata:opsz=14,wght=400..600`; #e6ddd0, #1f1a12, #5b4212: carta di registro, ottone |
| Palestra, allenatore | `titolo=anybody:wdth=75,wght=600..800` con `testo=onest:wght=400..700`; #ffb27a, #2a1002, #b02a00: arancio gomma, acciaio | `titolo=big-shoulders:opsz=72,wght=700..900` con `testo=host-grotesk:wght=400..700`; #d7e05a, #1c1f05, #3d4a00: lime spento e nero gomma |
| Ristorante, pastificio | `titolo=gloock:wght=400` con `testo=rethink-sans:wght=400..700`; #a9c8ec, #071226, #0f1f3a: azzurro carta da zucchero e semola | `titolo=piazzolla:opsz=30,wght=400..700` con `testo=wix-madefor-display:wght=400..700`; #f3b8a2, #3b0f0a, #9c2413: rosa salmone, pomodoro |
| Idraulico, elettricista, artigiano | `titolo=funnel-display:wght=400..700` con `testo=onest:wght=400..700`; #c4e8de, #0b2620, #a8441f: rame e verderame | `titolo=radio-canada-big:wght=500..700` con `testo=reddit-sans:wght=400..700`; #ffd36b, #2a1d00, #1c4fb0: giallo cantiere, blu elettrico |
| Software, servizi in rete | `titolo=funnel-display:wght=400..600` con `testo=golos-text:wght=400..700`; #dfe6f5, #0f1626, #1a4fd0: grigio luminoso, vetro e un blu netto | `titolo=sora:wght=300..600` con `testo=onest:wght=400..700`; #ffd0dd, #33081a, #b0124f: rosa freddo, lastre di vetro |
| Corso, scuola, associazione | `titolo=parkinsans:wght=500..700` con `testo=golos-text:wght=400..700`; #b9e3ff, #08243a, #0b5a94: cielo e matite colorate | `titolo=gabarito:wght=500..700` con `testo=literata:opsz=14,wght=400..600`; #ffe08f, #2f2200, #7a3aa0: giallo quaderno e viola |
| Architettura, design, falegnameria | `titolo=instrument-sans:wdth=80,wght=400..600` con `testo=instrument-sans:wdth=100,wght=400..600`; #cdd3c6, #171b13, #3c5130: salvia, legno e ombra netta | `titolo=roboto-serif:opsz=72,wght=300..500` con `testo=radio-canada-big:wght=400..700`; #e9c9ad, #2b170a, #7b3410: argilla e intonaco |
