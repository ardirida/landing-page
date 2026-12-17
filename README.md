# landing-page

Una skill per Claude che progetta, costruisce e controlla **landing page di una sola pagina**: belle come i siti premiati dalle giurie di design, scritte per far contattare l'attività, e insieme sicure, accessibili, veloci, conformi alle regole italiane e facili da trovare su Google e nelle risposte degli assistenti AI.

Funziona per qualunque attività: uno studio dentistico, un idraulico, un ristorante, uno studio legale, un servizio di noleggio con conducente, un software per imprese. Tu dai i fatti che conosci solo tu; il resto lo studia e lo propone Claude. Lo studio di mercato e di posizionamento si può chiedere anche da solo, senza costruire la pagina, e dopo la pubblicazione si ripete ogni mese.

## Che cos'è una skill

Una skill è una cartella di istruzioni che Claude legge quando servono. Non è un programma da avviare: una volta installata, Claude la usa da solo quando gli chiedi una landing page, oppure quando la chiami per nome.

## Che cosa ottieni

- **Una pagina bella e riconoscibile.** Prima di scrivere il codice Claude raccoglie riferimenti, sceglie un concetto e prova tre direzioni grafiche del primo schermo; poi guarda ogni sezione in schermata e la corregge finché non supera una griglia di giudizio costruita sui criteri delle giurie di design. Ogni settore ha la sua estetica, con lo stesso filo moderno: tipografia curata, luce, profondità, vetro dove serve, movimento sobrio.
- **Una pagina che fa contattare.** Un solo obiettivo, il primo schermo che dice che cosa, per chi e come contattare, le sezioni nell'ordine delle domande di chi decide, i canali di contatto che l'attività gestisce davvero (e, se serve, un modulo corto che funziona anche senza JavaScript), fiducia costruita solo con fatti veri.
- **Uno studio che non si ferma alla media.** Prima di scrivere, Claude studia che cosa cercano le persone e che cosa chiedono agli assistenti AI, ripetendo le stesse domande più volte perché le risposte cambiano; i concorrenti in tre elenchi (chi ti toglie clienti, anche fuori rete, chi occupa i risultati di Google, chi nominano gli assistenti); le loro recensioni divise per temi e il modo in cui comunicano. Poi sceglie il posizionamento dove c'è domanda, nessuno risponde bene e l'attività ha qualcosa di vero da dire, e per ogni sezione scrive che cosa dice che le altre pagine non dicono.
- **Testi che non sembrano generati.** Scritti nel tono di voce dell'attività, con la leggibilità misurata (indice Gulpease) e senza le formule tipiche dei testi automatici.
- **Il brand, se manca.** Logo, colori e caratteri nati dalla direzione artistica, icone del sito, immagine per le anteprime dei link; se ti servono, immagini per i social, firma email che funziona in ogni programma di posta, manuale del brand.
- **Una pagina sicura e rispettosa delle regole.** Intestazioni di sicurezza, modulo protetto dallo spam senza CAPTCHA visibili, nessun servizio esterno prima del consenso, dati obbligatori dell'impresa, bozze di informativa e cookie policy da far rivedere a un professionista.
- **Una pagina veloce e accessibile.** Obiettivo Lighthouse 100 su telefono e computer, Core Web Vitals più severi delle soglie di Google, accessibilità WCAG 2.2 livello AA verificata con strumenti e a mano.
- **Una pagina trovabile.** Parole chiave studiate su dati reali, dati strutturati coerenti con il testo, indicazioni per la scheda Google dell'attività, scelte consapevoli sui crawler dei motori AI.
- **Un controllo ogni mese.** Dopo la pubblicazione Claude rilegge le stesse fonti, ripete le domande agli assistenti e ti dice che cosa è cambiato, perché, quando lo sa, e al massimo tre cose da fare, una alla volta.
- **Tutto ciò che serve per consegnare.** Il messaggio con le domande per il cliente, il documento delle scelte fatte e delle proposte, il rapporto delle verifiche, la guida per il cliente.

## Come si installa

Serve [Claude Code](https://code.claude.com) oppure l'app di Claude.

**Claude Code, per tutti i tuoi progetti:**

```bash
git clone https://github.com/ardirida/landing-page.git ~/.claude/skills/landing-page
```

**Claude Code, per un solo progetto** (dalla cartella del progetto):

```bash
git clone https://github.com/ardirida/landing-page.git .claude/skills/landing-page
```

**App di Claude:** scarica `landing-page.zip` dall'[ultima versione](https://github.com/ardirida/landing-page/releases/latest) e caricalo così com'è, senza aprirlo, seguendo la [guida di Claude sulle skill](https://support.claude.com/en/articles/12512180-use-skills-in-claude). Serve l'esecuzione del codice attiva.

Per aggiornare la skill installata con Claude Code:

```bash
git -C ~/.claude/skills/landing-page pull
```

## Come si usa

In Claude Code scrivi `/landing-page` seguito dalla richiesta, oppure chiedi in parole tue: Claude riconosce da solo quando serve. Cinque esempi:

```text
/landing-page crea la landing di uno studio dentistico a Bergamo. Fatti: prima visita 50 euro,
igiene 80 euro (esenti IVA), aperti dal lunedì al venerdì 9-19, telefono 035 000 0000.
```

```text
/landing-page rifai la grafica di questa landing (index.html): deve sembrare un sito di alta gamma.
```

```text
/landing-page fai l'audit della pagina pubblicata su https://www.dominio.it, senza modificare niente.
```

```text
/landing-page fai solo lo studio di mercato e posizionamento per un'officina di Verona, senza costruire la pagina.
```

```text
/landing-page fai il controllo mensile della landing pubblicata su https://www.dominio.it.
```

Che cosa succede in una landing nuova:

1. **Raccolta.** Claude legge i materiali che hai, controlla quali fonti ha a disposizione e prepara un solo messaggio con le domande sui fatti che mancano, pronto da inoltrare al cliente. Al cliente non chiede nient'altro: obiettivo di conversione, parole chiave, tono di voce, brand e testi li studia lui. A te dice in una nota che cosa aggiungerebbe ogni fonte in più e come fornirla, senza fermarsi ad aspettarla.
2. **Studio.** Materiali del cliente, ricerche delle persone e domande agli assistenti AI, risultati di Google, concorrenti online e fuori rete con le loro recensioni e la loro comunicazione, pubblico, posizionamento, regole del settore sulla pubblicità.
3. **Struttura e testi**, scritti prima della grafica, ognuno con la sua fonte.
4. **Direzione artistica e identità.** Tre direzioni del primo schermo costruite e confrontate in schermata, la scelta motivata, e il logo se manca.
5. **Materiali del brand**: icone, anteprima dei link e, se servono, immagini social, firma email e manuale.
6. **Costruzione**, sezione per sezione, ognuna guardata e corretta.
7. **Verifica** con gli strumenti e a mano, e un controllo indipendente prima di pubblicare.
8. **Consegna**, con il rapporto e la guida per il cliente.

Claude lavora in autonomia e si ferma solo per una domanda senza la quale non può andare avanti, o prima di un'azione verso l'esterno: pubblicare, inviare email vere, cambiare il DNS, spendere su un servizio a pagamento. Un fatto che manca resta un segnaposto visibile, come `[DA COMPLETARE: partita IVA]`, e blocca la pubblicazione: la skill non inventa recensioni, numeri, prezzi o certificazioni.

## Le fonti dello studio

Claude studia con le fonti che trova e ti dice che cosa aggiungerebbe ciascuna di quelle che mancano. Sono quattro livelli, e ognuno si somma al precedente:

1. **Claude da solo:** ricerca web, suggerimenti di ricerca di Google e di Bing, siti e recensioni pubbliche dei concorrenti, forum.
2. **Tu davanti al browser:** alcune ricerche su Google e alcune domande a ChatGPT, Gemini e AI Mode, con un elenco già pronto, perché le condizioni di Google e di OpenAI non permettono di farle leggere a un programma; le recensioni delle schede Google dei concorrenti; se vuoi, una telefonata a un concorrente come la farebbe un cliente, con una scheda pronta.
3. **Chiavi API**, a pagamento e solo con il tuo sì: le stesse domande poste più volte agli assistenti di OpenAI e di Claude, per vedere che cosa cercano, chi citano e chi nominano; i volumi di ricerca delle parole chiave. A dicembre 2026 un pannello di 20 domande, posto 3 volte a 2 assistenti, costa al massimo 6 dollari di ricerche, più i token.
4. **I dati del cliente:** Search Console, statistiche, scheda Google, le richieste ricevute, sempre senza nomi né recapiti delle persone.

Una fonte che manca non ferma il lavoro: lo studio scrive che cosa non ha potuto osservare, invece di inventarlo.

## Gli strumenti di verifica

La skill funziona da sola. Se nell'ambiente ci sono, Claude usa anche questi strumenti per verificare il lavoro; se mancano, lo dice e spiega come fare la verifica, invece di inventarne l'esito:

- un browser senza interfaccia con [Playwright](https://playwright.dev), per le schermate e le prove della pagina;
- [Lighthouse](https://github.com/GoogleChrome/lighthouse) e [axe-core](https://github.com/dequelabs/axe-core) per prestazioni e accessibilità;
- il [Nu Html Checker](https://validator.github.io/validator/) per l'HTML;
- uno strumento di generazione di immagini; senza, Claude consegna i prompt pronti.

La skill contiene anche quattro script, che Claude lancia da solo e che puoi lanciare anche tu: due per bash controllano il codice e la pagina pubblicata, due per Python raccolgono i dati dello studio.

```bash
bash ~/.claude/skills/landing-page/script/cerca-rischi.sh percorso/del/progetto
bash ~/.claude/skills/landing-page/script/controlla-intestazioni.sh https://www.dominio.it
python3 ~/.claude/skills/landing-page/script/suggerimenti.py --uscita studio/suggerimenti semi.txt
python3 ~/.claude/skills/landing-page/script/campiona-ai.py --motori openai=MODELLO,claude=MODELLO --uscita studio/ai domande.txt
```

`cerca-rischi.sh` cerca nel codice i punti rischiosi più comuni (HTML inserito da stringhe, chiavi nel codice, risorse di terzi, immagini senza testo alternativo, trattini lunghi nei testi e altri) ed esce con 0 se non trova niente, con 1 se ci sono righe da guardare. `controlla-intestazioni.sh` controlla una pagina pubblicata (redirect, certificato, intestazioni di sicurezza, `robots.txt`, `sitemap.xml`, `security.txt`, pagina 404 e altro) ed esce con 0 se tutto va, con 1 se almeno una voce non va, con 3 se la pagina non risponde. Entrambi escono con 2 se sono usati male, senza scrivere niente, e con `--help` spiegano tutto. Richiedono bash 3.2 o successivo, compresa quella di macOS, e sono provati su Linux; il secondo richiede anche `curl`.

`suggerimenti.py` raccoglie i suggerimenti di ricerca di Google e di Bing in italiano per ogni parola di partenza, con una pausa fra le richieste e un tetto al loro numero, e ne scrive il registro. `campiona-ai.py` pone ogni domanda più volte alle API di OpenAI e di Claude con la ricerca web e conta le ricerche che fanno, le fonti che citano e i marchi che nominano; senza `--esegui` mostra solo quante chiamate servirebbero, e le chiavi le legge dalle variabili `OPENAI_API_KEY` e `ANTHROPIC_API_KEY`, che imposti tu senza scriverle nella chat. Richiedono Python 3.8 o successivo, senza librerie da installare, e la rete; sono provati su un server locale che imita i motori e le API.

## Limiti

- **Una pagina sola.** Pensata per landing page e siti vetrina di una pagina, più le pagine di servizio (informativa, conferma d'invio, 404); anche per vendere un solo prodotto o corso, con il pagamento sulla pagina del fornitore di pagamento. Non per siti di più pagine, negozi online con catalogo e carrello o applicazioni con area riservata: per le ricerche che una pagina sola non può vincere, lo studio propone altre pagine senza costruirle.
- **Regole italiane ed europee.** Obblighi di legge, privacy e pubblicità sono quelli italiani ed europei; le regole tecniche valgono ovunque. La skill è scritta in italiano.
- **Non sostituisce un professionista.** Informativa, cookie policy e dati obbligatori sono bozze fondate sulle fonti ufficiali: la skill indica che cosa far rivedere a un avvocato o a un commercialista prima di pubblicare.
- **I fatti invecchiano.** Norme, documentazione di Google e Bing, elenco dei crawler e versioni degli strumenti sono verificati sulle fonti primarie a dicembre 2026, con la data scritta accanto; la skill chiede di ricontrollarli prima di applicarli.
- **Lo studio dipende dalle fonti.** Senza ricerca web, senza le ricerche fatte da te o senza i dati del cliente, Claude lo dichiara e limita lo studio. Le risposte degli assistenti cambiano a ogni esecuzione, e quelle ottenute via API non sono identiche a quelle delle app: la skill le ripete e le conta, ma restano un campione.

## Contenuto

```text
SKILL.md                      il percorso, le regole di sempre, le liste di controllo, gli errori frequenti
riferimenti/                  i dettagli per area, letti solo quando servono
  direzione-artistica.md      traguardo, riferimenti, direzioni per settore, caratteri, vetro, revisione visiva
  design-e-contenuti.md       sistema di design, temi chiaro e scuro, movimento, testi, leggibilità, immagini
  conversione-e-usabilita.md  decisione di chi visita, primo schermo, sezioni, inviti, fiducia, prezzi, modulo
  studio-e-proposte.md        domande al cliente, ricerca, assistenti AI, concorrenti, recensioni, posizionamento, proposte
  fonti-e-automazione.md      livelli di fonti, guide per chi fornisce i dati, ricerche, costi, controllo periodico
  brand-e-materiali.md        logo, icone, anteprime, immagini social, firma email, manuale del brand
  seo-geo-e-locale.md         parole chiave, titoli, dati strutturati, attività locale, risposte AI
  crawler-ai.md               crawler dei motori e degli assistenti AI, robots.txt, llms.txt
  accessibilita.md            WCAG 2.2 AA in pratica e prova a mano
  prestazioni.md              Core Web Vitals, Lighthouse, immagini, caratteri, JavaScript
  sicurezza.md                validazione, codifica, segreti, terze parti
  intestazioni-e-csp.md       Content Security Policy, HSTS e le altre intestazioni, Apache e nginx
  moduli-ed-email.md          il modulo di contatto, l'antispam invisibile, le email
  robustezza-e-registri.md    errori, tempi massimi, scritture atomiche, registri
  privacy-e-obblighi.md       cookie e consenso, informative, dati obbligatori, pubblicità, accessibilità per legge
  codice-e-struttura.md       cartelle, nomi, HTML, CSS, JavaScript, build, script, dipendenze
  cms.md                      WordPress e altri CMS
  prove-e-verifica.md         prove, strumenti, criteri di superamento, audit
  metodo-di-lavoro.md         fatti e fonti, perimetro, difetti, subagent, definizione di finito
  modelli.md                  questionario, documenti di lavoro, rapporti, guida per il cliente
  modelli-pagine-legali.md    riga dei dati obbligatori, informativa, cookie policy, accessibilità
script/
  cerca-rischi.sh             cerca nel codice i punti rischiosi più comuni
  controlla-intestazioni.sh   controlla la pagina pubblicata
  suggerimenti.py             raccoglie i suggerimenti di ricerca di Google e di Bing
  campiona-ai.py              pone le stesse domande più volte agli assistenti AI via API
CHANGELOG.md                  le novità di ogni versione
LICENSE                       la licenza MIT
```

## Licenza

[MIT](LICENSE). Le novità di ogni versione sono nel [CHANGELOG](CHANGELOG.md).

## In English

A Claude skill, written in Italian, that designs, builds and audits single-page landing pages for any kind of business. It asks the client only for facts, researches everything else (goal, keywords, tone of voice, brand, competitors), designs the logo and brand assets when missing, and delivers a page built to award-site visual standards through a screenshot review loop, written to convert, secure, accessible (WCAG 2.2 AA), aiming at Lighthouse 100, compliant with Italian and EU rules, and visible in search and AI answers. It can also run the market and positioning study on its own (search intent, questions repeated to AI assistants, competitors online and offline, reviews) and a monthly visibility check. Install it with `git clone https://github.com/ardirida/landing-page.git ~/.claude/skills/landing-page`.
