# Crawler AI, robots.txt e controlli di Google

Nomi e comportamenti dei crawler cambiano spesso: prima di scrivere un `robots.txt` con gruppi per singoli bot si verifica la pagina ufficiale di ogni fornitore. Elenco verificato a dicembre 2026.

## Indice
- Tre famiglie di accesso
- Crawler per fornitore
- Che cosa decidere
- robots.txt
- Direttive di anteprima
- Search Console, Bing e IndexNow
- CDN, firewall e hosting
- Verifica dei crawler veri
- llms.txt e altri file per agenti
- Misura della presenza

## Tre famiglie di accesso

- **Ricerca (R):** indicizzano per mostrare e citare il sito nelle risposte. Bloccarli toglie il sito da quelle risposte.
- **Su richiesta di una persona (U):** leggono una pagina quando qualcuno la chiede a un assistente. Molti dichiarano di poter ignorare `robots.txt` perché agiscono per una persona.
- **Addestramento (A) e token di controllo (C):** raccolgono testi per addestrare modelli, o sono nomi usati solo in `robots.txt` per negare quell'uso senza toccare la ricerca.

Bloccare l'addestramento non toglie dalle ricerche; bloccare la ricerca toglie dalle risposte.

## Crawler per fornitore

| Fornitore | Ricerca | Su richiesta | Addestramento o controllo |
|---|---|---|---|
| Google | `Googlebot` (Search, AI Overviews, AI Mode) | `Google-Agent`, `Google-GeminiNotebook` | `Google-Extended` (token: addestramento e grounding dei prodotti di AI generativa di Google fuori dalla ricerca, come l'app Gemini) |
| Microsoft | `bingbot` (Bing e Copilot) | | |
| OpenAI | `OAI-SearchBot` | `ChatGPT-User` | `GPTBot` |
| Anthropic | `Claude-SearchBot` | `Claude-User` (rispetta `robots.txt`), `Claude-Agent` (browser che agisce per una persona) | `ClaudeBot` |
| Perplexity | `PerplexityBot` | `Perplexity-User` | |
| Apple | `Applebot` (Spotlight, Siri, Safari) | | `Applebot-Extended` (token) |
| Meta | `meta-webindexer` | `meta-externalfetcher` | `meta-externalagent` |
| Amazon | `Amzn-SearchBot` | `Amzn-User` | `Amazonbot` |
| Mistral | `MistralAI-Index` | `MistralAI-User` | `MistralAI-Training` |
| DuckDuckGo | `DuckDuckBot`, `DuckAssistBot` | | |
| Common Crawl | | | `CCBot` (archivio riusato per addestrare modelli) |
| ByteDance | | | `Bytespider` (nessuna pagina ufficiale; rispetto di `robots.txt` contestato) |

- Altri da conoscere: `GoogleOther` e `Google-CloudVertexBot` (Google); `OAI-AdsBot` (OpenAI, controlla le pagine di destinazione degli annunci); `meta-externalads` (Meta, miglioramento della pubblicità); `facebookexternalhit` (anteprime dei link su Facebook e WhatsApp: bloccarlo toglie le anteprime, e Meta avverte che può ignorare `robots.txt` per controlli di sicurezza o integrità).
- Segnale condiviso per l'addestramento: il gruppo `User-agent: __usage_ai-training` con `Disallow: /` nega l'uso per addestrare modelli a chi lo adotta (bozza IETF `draft-kelley-aipref-training-preference-signal`, revisione 01 del 16/11/2026). Anthropic lo rispetta dal 30 ottobre 2026; Google ha annunciato di adottarlo all'inizio del 2027, trattandolo come un `Disallow` di `Google-Extended` quando questo non è nominato; Microsoft lo legge dal 1° febbraio 2027. Un gruppo che nomina un bot specifico prevale sul segnale condiviso.
- `Google-GeminiNotebook` ha sostituito `Google-NotebookLM`, valido fino ad agosto 2026.
- Copilot non ha uno user agent proprio: usa `bingbot` (misura di fine 2024). Brave Search non ha uno user agent proprio e non scansiona ciò che è chiuso a `Googlebot`.
- Il browser cloud di ChatGPT (prima chiamato ChatGPT agent) non ha un token in `robots.txt`: si riconosce dall'intestazione `Signature-Agent: "https://chatgpt.com"` con firma HTTP secondo RFC 9421, verificabile con le chiavi in `https://chatgpt.com/.well-known/http-message-signatures-directory`.
- I fetcher su richiesta che dichiarano di poter ignorare `robots.txt` sono `ChatGPT-User`, `Perplexity-User`, `Google-Agent` e gli altri fetcher su richiesta di Google, `meta-externalfetcher`, `Amzn-User`; `Claude-User` lo rispetta. `Claude-Agent`, il browser ospitato da Anthropic che agisce per una persona, non segue le regole dei robot: si governa nel firewall, con gli indirizzi IP pubblicati da Anthropic (sezione "Verifica dei crawler veri").

## Che cosa decidere

Con chi commissiona, una volta, per scritto:
- **Massima presenza** (consigliata per un'attività che vive di contatti): tutto ammesso.
- **Presenza nelle risposte senza addestramento:** ammessi ricerca e richieste, negati `GPTBot`, `ClaudeBot`, `Google-Extended`, `Applebot-Extended`, `CCBot`, `meta-externalagent`, `Amazonbot`, `MistralAI-Training`, `Bytespider`. Ha un costo di visibilità in Gemini da dichiarare: negare `Google-Extended` non tocca Google Search, AI Overviews e AI Mode ("does not impact a site's inclusion in Google Search nor is it used as a ranking signal"), ma toglie il sito dal grounding dell'app Gemini e degli altri prodotti di AI generativa di Google fuori dalla ricerca. Per Apple, `Applebot-Extended` riguarda solo l'addestramento dei modelli. La pagina di Google "Control how your content is used for generative AI at Google" (24/11/2026) riassume in una tabella l'effetto di ogni combinazione fra controllo di Search Console, `Google-Extended`, `GoogleOther`, regole di anteprima e `noindex`: si legge prima di scegliere.
- **Nessun uso AI:** comporta anche l'esclusione dalle funzioni AI di Google (controllo di Search Console o `nosnippet`) e, con `nosnippet`, dalle risposte di conoscenza generale di Siri e Spotlight, con un costo di visibilità da dichiarare.

## robots.txt

Massima presenza:

```
User-agent: *
Allow: /

Sitemap: https://www.dominio.it/sitemap.xml
```

Un unico gruppo `*` ammette tutti, compresi i token di controllo. Un gruppo dedicato a un bot sostituisce per quel bot il gruppo `*` (non si sommano): ripete le regole generali che servono, e un `Disallow` del gruppo `*` si ripete in ogni gruppo specifico. `Applebot` e `Amzn-SearchBot` senza un gruppo proprio seguono le regole degli altri bot di ricerca (`Applebot` quelle di `Googlebot`), e Brave non scansiona ciò che è chiuso a `Googlebot`: un gruppo specifico scritto male può escluderli dove il gruppo `*` li ammette. Per la massima presenza, quindi, nessun gruppo per singolo bot.

Presenza senza addestramento:

```
User-agent: __usage_ai-training
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
User-agent: Applebot-Extended
User-agent: CCBot
User-agent: meta-externalagent
User-agent: Amazonbot
User-agent: MistralAI-Training
User-agent: Bytespider
Disallow: /

User-agent: *
Allow: /

Sitemap: https://www.dominio.it/sitemap.xml
```

Regole generali:
- `robots.txt` non protegge nulla: le pagine private si proteggono sul server. Niente `Disallow` dei percorsi riservati: rivelerebbe che cosa c'è, e rispondono 403 comunque.
- Solo direttive che i motori e gli strumenti conoscono: `User-agent`, `Allow`, `Disallow`, `Sitemap`. L'audit SEO `robots-txt` di Lighthouse 13.8.0 accetta un elenco chiuso di direttive e segnala "Unknown directive" per `Content-Usage` (bozze IETF AIPREF `draft-ietf-aipref-vocab` revisione 09 del 14/12/2026 e `draft-ietf-aipref-attach` revisione 05, nessuna RFC a dicembre 2026). `Agentmap:` è accettata dalla 13.7.0, ma fa partire la ricerca di un catalogo AI: se il catalogo indicato non si carica, l'audit `ard-schema` vale 0.
- La riga `Content-Signal` di Cloudflare (`search`, `ai-input`, `ai-train`) è nell'elenco di Lighthouse, ma Cloudflare avverte che "robots.txt compliance is voluntary", Search Console può segnalarla come "Syntax not understood" e nessun motore documenta di rispettarla: non si aggiunge.
- Non bloccare CSS, JavaScript e immagini che servono a capire la pagina.
- Per togliere una pagina dai risultati serve `noindex`, e la pagina non deve essere bloccata in `robots.txt`, altrimenti il crawler non vede il `noindex`.
- La riga `Sitemap:` ha l'indirizzo assoluto ([seo-geo-e-locale.md](seo-geo-e-locale.md)).
- `robots.txt` risponde 200 come testo. Con un 5xx o un 429 sul `robots.txt` Google sospende la scansione per 12 ore, poi usa l'ultima copia valida fino a 30 giorni; dopo circa 30 giorni, se il sito risponde, si comporta come senza `robots.txt`. Un 4xx vale come assenza di restrizioni. Sulle pagine Google tratta tutti i 4xx allo stesso modo, tranne il 429: escono dall'indice, vengono riscansionate sempre più di rado, e la capacità di scansione del sito non cambia ("Don't use 401 and 403 status codes for limiting the crawl rate"); un 403 sui percorsi protetti è neutro per il ranking.
- Le modifiche hanno effetto con ritardo: Google tiene il file in cache di solito fino a 24 ore, OpenAI per `OAI-SearchBot` e Perplexity indicano circa 24 ore, `DuckAssistBot` 72 ore, Amazon circa 24 ore (con una copia in cache che può avere fino a 30 giorni). La versione giusta si pubblica prima del lancio, non il giorno stesso.
- `Crawl-delay` non è supportato da Google, Applebot e Amazonbot (`ClaudeBot` lo rispetta): non serve a regolare i motori principali.
- Google legge il file fino a 500 KiB e segue almeno 5 redirect per raggiungerlo; RFC 9309 fissa a 500 KiB il limite minimo di lettura.

## Direttive di anteprima

- Per la massima presenza: `<meta name="robots" content="max-snippet:-1, max-image-preview:large, max-video-preview:-1">`, nessun limite allo snippet, alle anteprime e alle funzioni AI. Niente `nosnippet`, `noarchive`, `nocache` né `data-nosnippet` senza una decisione scritta.
- `nosnippet` toglie lo snippet da tutte le superfici di Google, comprese AI Overviews e AI Mode, e impedisce di usare il contenuto come input diretto per le risposte AI.
- `max-snippet:[n]` limita anche il testo usabile dalle risposte AI; `0` equivale a `nosnippet`, `-1` lascia decidere a Google. `max-image-preview` e `max-video-preview` valgono per ricerca web, Immagini, Discover e Assistant; Google non li nomina per AI Overviews e AI Mode.
- `data-nosnippet` esclude solo l'elemento che lo porta, funziona solo su `span`, `div` e `section` e va scritto nell'HTML iniziale: aggiunto o tolto dal JavaScript su nodi esistenti dà un risultato incerto. I dati strutturati dentro un elemento `data-nosnippet` restano utilizzabili.
- Google ignora `noarchive`, `nocache` e `nositelinkssearchbox` (copia cache e casella di ricerca dei sitelink non esistono più). Fra regole in conflitto vale la più restrittiva. I limiti dei meta robots non si applicano ai dati strutturati, salvo la `description` di `Article` e delle altre opere creative.
- Un meta `robots` vale anche se sta nel `body` (comportamento documentato dal 24 marzo 2026): un `noindex` dentro un componente, un widget o un frammento incollato toglie l'intera pagina dall'indice, quindi il controllo del `noindex` si fa su tutto l'HTML, non solo sul `head`.
- Su Bing le regole di anteprima hanno effetti propri: `noarchive` impedisce l'uso nelle risposte di Copilot e nel grounding; `nocache` riduce l'uso in Copilot a URL, titolo e snippet; `noindex` esclude anche da Copilot e dalle API di grounding; `nosnippet` e `data-nosnippet` "may limit Copilot citation quality"; l'attributo `data-snippet` indica il testo che Bing può mostrare o citare. Bing supporta anche `max-snippet`, `max-image-preview` e `max-video-preview`.
- Dal 1° febbraio 2027 Microsoft legge preferenze nuove e separate (annuncio del blog di Bing del 30/10/2026): l'addestramento con il gruppo `User-agent: __usage_ai-training` in `robots.txt` o con `<meta name="Bingbot" content="ai-training:disallow">`, il grounding per pagina con `ai-grounding:disallow` o `ai-grounding:disallowextended`, anche come `X-Robots-Tag`. Dal 1° marzo 2027 `noarchive` e `nocache` non valgono più come preferenze su addestramento e grounding: una scelta fatta con quei due valori si riscrive con le preferenze nuove.
- Amazon legge `noarchive` come "do not use the page for model training".
- `noai` e `noimageai` non sono regole riconosciute da Google.
- Il contenuto deve stare nell'HTML iniziale: non tutti i crawler AI eseguono JavaScript, e Bing chiede di non nascondere i contenuti dietro il rendering nel browser.

## Search Console, Bing e IndexNow

- Dal 31 agosto 2026 Search Console ha per ogni proprietà il controllo "Search generative AI", attivo per impostazione predefinita, che include o esclude il sito da AI Overviews, AI Mode e funzioni generative di Discover. Non è un segnale di ranking e non riguarda l'addestramento, che si governa con `Google-Extended`.
- Proprietà di dominio, sitemap e controlli periodici: [seo-geo-e-locale.md](seo-geo-e-locale.md).
- Bing Webmaster Tools si verifica importando la proprietà da Search Console, oppure con file XML, meta tag o record CNAME; vi si inviano sitemap e IndexNow.
- IndexNow: un invio a un motore partecipante "will be shared across all IndexNow-enabled search engines" (a ottobre 2026 Bing, Yandex, Seznam, Naver, Yep, Internet Archive, Amazonbot; Google no: per Google valgono sitemap e controllo URL di Search Console).
  - La chiave ha da 8 a 128 caratteri fra `a-z`, `A-Z`, `0-9` e trattino e sta in un file UTF-8 `CHIAVE.txt` alla radice dell'host (soluzione raccomandata; un file altrove dichiarato con `keyLocation` limita gli URL ammessi). Il file lo genera il build dai dati, risponde 200 e nessuna regola di redirect lo intercetta.
  - La risposta 200 dice solo che l'URL è stato ricevuto, 202 che la verifica della chiave è in corso; ogni motore decide da sé se indicizzare.
  - Bing chiede una notifica a ogni aggiunta, modifica o rimozione: per una landing basta un invio a ogni pubblicazione, che è un'azione verso l'esterno e si fa con conferma (regola 8 di [SKILL.md](../SKILL.md)).

## CDN, firewall e hosting

- CDN e firewall possono bloccare i bot AI per conto loro (per esempio Cloudflare con le regole gestite sui crawler AI, che può anche anteporre righe al `robots.txt` del sito). La decisione presa sopra va applicata anche lì, e si controlla il `robots.txt` servito davvero.
- Cloudflare raggruppa il traffico AI in Search, Agent e Training ("AI Crawler and Agent access policies", con regole anche per i singoli agenti personali); a dicembre 2026 i domini nuovi partono con "Allow" su tutte e tre, ma un annuncio di luglio 2026 prevedeva blocchi sulle pagine con pubblicità, quindi si controlla l'impostazione reale. Le azioni di blocco su Training valgono anche per i crawler misti di ricerca e addestramento (come Googlebot, Applebot, Bingbot): per la massima presenza le politiche AI del CDN si mettono esplicitamente su "Allow".
- La modalità anti bot non personalizzabile di Cloudflare inietta JavaScript di rilevamento in conflitto con una CSP a hash: si lascia spenta.
- Hosting condivisi e plugin di sicurezza possono rifiutare user agent sconosciuti o richieste troppo frequenti: si verifica con i registri del server.
- I blocchi per IP possono impedire ai crawler di leggere perfino `robots.txt`.

## Verifica dei crawler veri

- La stringa dello user agent si falsifica: si verifica con il DNS inverso seguito dal DNS diretto (per esempio `googlebot.com`, `applebot.apple.com`, `crawl.commoncrawl.org`) o con gli intervalli IP pubblicati dai fornitori.
- File pubblici degli intervalli IP, verificati a ottobre 2026, da ricontrollare prima dell'uso:
  - OpenAI: `https://openai.com/searchbot.json`, `https://openai.com/gptbot.json`, `https://openai.com/chatgpt-user.json`, `https://openai.com/adsbot.json`;
  - Perplexity: `perplexity.com/perplexitybot.json` e `perplexity.com/perplexity-user.json` (reindirizzano a `www.perplexity.ai`);
  - Microsoft: `https://www.bing.com/toolbox/bingbot.json`;
  - Anthropic: `https://claude.com/crawling/bots.json`, e per `Claude-Agent` `https://claude.com/.well-known/sail`;
  - DuckDuckGo: `duckduckgo.com/duckduckbot.json` e `duckassistbot.json`;
  - Mistral: `mistral.ai/mistralai-index-ips.json` e `mistral.ai/mistralai-user-ips.json`;
  - Common Crawl: `index.commoncrawl.org/ccbot.json`;
  - Google: `common-crawlers.json`, `special-crawlers.json`, `user-triggered-fetchers.json`, `user-triggered-fetchers-google.json` e `user-triggered-agents.json` (percorso `/static/crawling/ipranges/`, indicati nella pagina "Verify requests from Google crawlers and fetchers"); `Google-Agent` sperimenta anche un'identità firmata (`https://agent.bot.goog`);
  - Apple: `applebot.json`; Amazon: `amzndevresources.com/amazonbot/amazonbot-ip-addresses.json`, `searchbot-ip-addresses.json` e `amznuser-ip-addresses.json`;
  - Meta non pubblica liste per i suoi crawler; per ByteDance nessuna verifica ufficiale trovata.
- Una riga dei registri si attribuisce a un operatore solo se l'IP sta nel suo file di intervalli o se DNS inverso e diretto coincidono. Un bot che si presenta come noto ma non supera la verifica si tratta come sconosciuto.
- ChatGPT agent si riconosce dall'intestazione `Signature-Agent` verificata con la firma.

## llms.txt e altri file per agenti

- Nessun motore di ricerca o assistente dichiara di usare `llms.txt`; Google dice di ignorarlo e le misure non trovano effetti sulle citazioni. Lighthouse dalla versione 13.3 lo controlla nella categoria Agentic Browsing: costa poco, e lo si tiene corto e vero, con gli stessi fatti della pagina e i link alle sezioni principali.
- Forma (proposta di Jeremy Howard, versione 2.1 di novembre 2026):

  ```
  # Nome dell'impresa

  > Che cosa fa, per chi e dove, in una o due frasi con gli stessi fatti della pagina.

  ## Servizi
  - [Pulizia dei denti](https://www.dominio.it/#pulizia): che cosa comprende, quanto dura
  - [Prezzi](https://www.dominio.it/#prezzi): fasce, IVA, che cosa includono

  ## Contatti
  - [Contatti](https://www.dominio.it/#contatti): telefono, email, orari

  ## Informazioni legali
  - [Informativa privacy](https://www.dominio.it/privacy)
  ```

- Il titolo `#` con il nome è l'unica sezione obbligatoria; seguono un riassunto in blockquote, eventuali paragrafi senza titoli o con titoli `###`, e sezioni `##` con titoli descrittivi, ciascuna con un breve riassunto facoltativo e un elenco nella forma `- [nome](url): note`. La versione 2.1 ammette link relativi con una riga `Base URL:`; per un sito di una pagina si tengono link assoluti (le ancore delle sezioni sono URL validi), ciascuno su una sola riga.
- Che cosa controlla davvero Lighthouse 13.8.0 nel codice, più severo della sua documentazione: scarica `/llms.txt` dall'origine della pagina con un limite di 2 secondi; errore di rete o tempo scaduto: 0; stato 429, 500 o superiore: 0; altri stati da 400 a 499: audit non applicabile, senza penalità; una risposta che è una pagina HTML: 0. Con una risposta di successo il file passa solo se ha insieme una riga che inizia con `#` seguito da spazio e testo, almeno un link `[testo](url)` scritto su una riga e almeno 50 caratteri.
- Errori frequenti, osservati su pagine reali: `/llms.txt` che risponde 200 con l'HTML della home (riscrittura o redirect di ogni indirizzo inesistente, cioè un 404 mascherato: il file non si reindirizza mai alla home); file in una lingua diversa da quella del sito; caratteri codificati male (serve UTF-8); intestazione o link riferiti a un altro dominio; testo senza link Markdown; frasi prima della riga `# Nome`.
- Si controlla con una richiesta diretta: codice 200, tipo di contenuto testuale, prima riga `# Nome`, link verso le pagine del dominio.
- La versione 2 della proposta aggiunge copie Markdown delle pagine (`index.html.md`) e le relazioni `rel="alternate" type="text/markdown"` e `rel="describedby"`: facoltative, nessun motore documenta di usarle e Google dice che non servono.
- Niente `ai-catalog.json`, `ard.json`, `<link rel="ai-catalog">`, intestazione `Link` con `rel=ai-catalog`, riga `Agentmap:` né attributi WebMCP finché un motore non ne documenta l'uso:
  - in Lighthouse 13.8.0 l'audit `ard-schema` è non applicabile se la pagina non indica un catalogo e `/.well-known/ard.json` risponde con un 4xx; vale 0 se un catalogo indicato non si carica, se quel percorso dà un errore di rete o un 5xx, o se il catalogo ha errori; gli audit WebMCP sono non applicabili nei browser che non supportano WebMCP e `webmcp-schema-validity` vale 0 con schemi non validi;
  - gli attributi dichiarativi di WebMCP sono fuori dallo standard HTML e producono errori nel Nu Html Checker;
  - la specifica Agentic Resource Discovery (v0.91 del 26 agosto 2026, stato "Proposal") chiede ai consumatori di leggere sia `/.well-known/ai-catalog.json` sia `/.well-known/ard.json`, mentre Lighthouse dalla 13.6 tratta `ai-catalog.json` come posizione superata: i due riferimenti non concordano ancora; WebMCP è un "Draft Community Group Report", "not a W3C Standard".

## Misura della presenza

- Essere citati non garantisce visite: su 68.879 ricerche di 900 adulti statunitensi (marzo 2025), chi vedeva un riassunto AI di Google cliccava un risultato tradizionale nell'8% delle visite contro il 15% senza riassunto, e un link dentro il riassunto nell'1%. La misura della presenza conta impressioni e citazioni oltre ai clic, e lo si spiega al cliente.
- Registri del server: accessi dei crawler verificati, per famiglia. Le visite di `ChatGPT-User`, `Claude-User`, `Claude-Agent`, `Perplexity-User`, `MistralAI-User`, `meta-externalfetcher`, `Amzn-User` e `Google-Agent` nascono dalla domanda di una persona a un assistente (segnale di domanda); quelle di `OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`, `bingbot` e `Googlebot` indicano indicizzazione.
- Una volta al mese, e dopo ogni pubblicazione che cambia gli indirizzi, si contano le richieste dei crawler per codice di risposta e si elencano gli indirizzi che non rispondono 200. Un 404 è un link da togliere o da reindirizzare; un 301 frequente è un link interno da scrivere nella forma canonica; un 5xx è un guasto. Esempio per nginx, da adattare ai nomi dei crawler e al formato dei registri:

  ```
  zcat -f /var/log/nginx/access.log* | awk -F'"' '$6 ~ /Googlebot|bingbot|DuckDuckBot|Applebot|OAI-SearchBot|ClaudeBot|PerplexityBot/ { split($3, s, " "); print s[1] }' | sort | uniq -c | sort -rn
  zcat -f /var/log/nginx/access.log* | awk -F'"' '$6 ~ /Googlebot|bingbot|DuckDuckBot|Applebot|OAI-SearchBot|ClaudeBot|PerplexityBot/ { split($3, s, " "); if (s[1] != 200) print s[1], $2 }' | sort | uniq -c | sort -rn | head -50
  ```

- Visite da assistenti: parametro `utm_source=chatgpt.com` e referrer dei principali assistenti, contati in forma aggregata senza cookie ([conversione-e-usabilita.md](conversione-e-usabilita.md)). I domini di provenienza di Perplexity, Claude, Copilot e Gemini non sono documentati ufficialmente: si osservano nei registri.
- Se il sito usa Google Analytics 4 (solo con consenso), il canale predefinito "AI Assistant" raccoglie le visite da ChatGPT, Gemini, Deepseek, Copilot e Grok ed esclude AI Overviews e AI Mode, i cui clic restano nella ricerca organica.
- Search Console, rapporto "Generative AI performance" (esteso a tutti i siti il 31 agosto 2026, con clic e CTR dal 1° dicembre 2026): clic, impressioni e CTR in AI Overviews e AI Mode, per pagina, paese, dispositivo, data e tipo di ricerca (testo o multimodale); il rapporto Insights aggiunge i gruppi di domande AI e la quota di impressioni; Discover ha un rapporto a parte.
- Bing Webmaster Tools, rapporto "AI Performance" (anteprima pubblica dal 10 febbraio 2026, con intenti, argomenti, quota di citazioni e confronto dal 16 giugno 2026): citazioni in Copilot, nei riassunti AI di Bing e in alcuni partner, con citazioni totali, pagine citate, citazioni per pagina e un campione delle "grounding queries", aggiornati ogni giorno. Non dice la posizione nella risposta, e una citazione "does not represent traffic, clicks, or user engagement".
- Pannello fisso di domande: lo stesso dello studio ([fonti-e-automazione.md](fonti-e-automazione.md), sezione "Domande agli assistenti AI"), posto più volte per data, a intervalli regolari, alle API con `campiona-ai.py` e alle app (ChatGPT, Gemini, AI Mode, Copilot, Perplexity) dalla persona, registrando per ogni risposta se il sito è citato, in che posizione e con quale frase.
- Le risposte cambiano da un'esecuzione all'altra (gli studi ripetono ogni domanda tre volte), e gli strumenti commerciali di monitoraggio usano lo stesso metodo, con i suoi limiti.
