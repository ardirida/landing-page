# CMS: WordPress e simili

Le regole degli altri file valgono anche qui; questo file aggiunge ciò che è proprio dei CMS. Gli esempi sono per WordPress; per Joomla, Drupal, PrestaShop e CMS ospitati si cercano gli equivalenti.

## Indice
- Scelta: serve davvero un CMS?
- Installazione e accessi
- Aggiornamenti, plugin e temi
- Configurazione di sicurezza
- Prestazioni
- Privacy
- SEO
- Accessibilità
- Backup e manutenzione

## Scelta: serve davvero un CMS?

- Un sito che cambia raramente e non ha un'area riservata si fa meglio statico: superficie d'attacco quasi nulla, prestazioni migliori, nessuna manutenzione di plugin.
- Un CMS serve se chi commissiona deve pubblicare spesso da solo; in quel caso si valuta anche un CMS senza testa (headless) con il sito generato statico.
- Chi manterrà il CMS (aggiornamenti, backup, controlli) si decide prima di installarlo e si scrive.

## Installazione e accessi

- Versione supportata del CMS e del linguaggio (PHP con supporto di sicurezza attivo).
- Utente amministratore con un nome non ovvio, password lunga generata, autenticazione a due fattori per tutti gli amministratori e redattori.
- Ruoli minimi: chi scrive non è amministratore.
- Limite ai tentativi di accesso; pagina di accesso protetta (limiti, eventualmente filtro per IP o autenticazione del server).
- XML-RPC disattivato se non serve (WordPress); API REST senza elenco pubblico degli utenti.

## Aggiornamenti, plugin e temi

- Plugin e temi solo da fonti ufficiali, pochi, mantenuti (aggiornati di recente, molte installazioni, autore noto), ognuno con un motivo scritto.
- Nessun tema o plugin "nulled" (versioni a pagamento distribuite gratis: spesso contengono codice malevolo).
- Aggiornamenti di sicurezza applicati subito; gli altri prima su una copia di prova.
- Plugin disattivati rimossi, non lasciati installati.
- Un costruttore visuale pesante (page builder) si valuta per peso, accessibilità del codice prodotto e dipendenza futura.

## Configurazione di sicurezza

- Modifica dei file dal pannello disattivata (`DISALLOW_FILE_EDIT` in WordPress); installazione di plugin dal pannello disattivata in produzione (`DISALLOW_FILE_MODS`) se gli aggiornamenti passano da un processo controllato.
- Chiavi e sali unici; prefisso delle tabelle non predefinito su installazioni nuove.
- `wp-config.php` (o equivalente) con permessi minimi e, se possibile, fuori dalla radice web.
- Nessuna esecuzione di PHP nella cartella dei caricamenti.
- Debug spento in produzione (`WP_DEBUG` falso, nessun file di registro pubblico).
- Intestazioni di sicurezza e CSP come in [intestazioni-e-csp.md](intestazioni-e-csp.md); i CMS spesso richiedono `unsafe-inline` per gli stili: si introduce la CSP in sola segnalazione e si misura quanto si può stringere.
- Moduli dei plugin verificati con le regole di [moduli-ed-email.md](moduli-ed-email.md): molti plugin non le rispettano tutte.
- Plugin di sicurezza: utili per limiti e avvisi, ma non sostituiscono aggiornamenti e configurazione.

## Prestazioni

- Cache delle pagine (plugin o server), immagini in AVIF o WebP con dimensioni, caratteri ospitati in proprio.
- Script e stili dei plugin caricati solo dove servono.
- Nessun plugin per cose che il tema o poche righe fanno meglio.
- Misure come in [prestazioni.md](prestazioni.md), sul sito con la cache attiva.

## Privacy

- Molti temi e plugin caricano Google Fonts, Gravatar, emoji, mappe o video da terzi: si disattivano o si ospitano in proprio.
- Plugin di statistica e di marketing: verificati con le regole di [privacy-e-obblighi.md](privacy-e-obblighi.md).
- Commenti, se attivi: informativa, nessun Gravatar senza consenso, moderazione.

## SEO

- Un solo plugin SEO, configurato con le regole di [seo-geo-e-locale.md](seo-geo-e-locale.md): `title` e description per pagina, sitemap, canonical, dati strutturati coerenti con i fatti visibili.
- Archivi inutili (autori, date, tag vuoti) esclusi dall'indice o disattivati.
- Permalink leggibili impostati prima di pubblicare.

## Accessibilità

- Tema verificato con gli strumenti e a mano prima di sceglierlo.
- I redattori sanno usare titoli, testi alternativi e link descrittivi: una breve guida scritta, dentro la guida per il cliente di [modelli.md](modelli.md), che dice anche come si modificano i testi senza toccare struttura, dati strutturati e impostazioni.

## Backup e manutenzione

- Backup automatici di file e database fuori dal server, con conservazione di più versioni; ripristino provato almeno una volta su una copia.
- Calendario di manutenzione: aggiornamenti, controllo dei plugin, verifica dei backup, controllo dei moduli; le scadenze stanno nella guida per il cliente ([modelli.md](modelli.md)).
- Un responsabile con nome per la manutenzione, scritto nel contratto o nei documenti del progetto.
