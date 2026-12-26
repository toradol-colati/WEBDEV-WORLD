---
evergreen: true
---
it originally was a SEO best practices document but mano a mano si è trasformato in un webdev best practices generale....
# best practices
- build a sitemap.xml that maps the website for the search engine
- baclinks (when other websites link to yours)
- mobile friendliness, load speed, layout shifts and responsiveness ([[speed-up the website]])
- remove/aggiusta broken links
- remove no-index tags
- add meta titles and meta descriptions
- add alt text to images
- improve core web vitals
- add an og:image
- fix header hierarchy
- clean up URL slugs
- add canonical tags
- enforce HTTPS
- compress all images
- add schema markup
- only 1 h1 tag per page
- build a robots.txt
- fix mobile responsiveness
- add a favicon
- allow ChatGPT searchbot (and others analoghi)
- add a "preferred sources" badge to the website
    This makes it so people can literally have you appear more in AI Overviews, AI Mode, Top Stories, and Google Discover.   
    (1) Google Search Central - Help your readers find your site through preferred sources in Google Search --> (2) Paste the documentation into your favorite AI. It’s gonna tell you exactly what to do. You can customize the look of these buttons --> (3) If enough people click this button, it functions as a global ranking signal - your site does better for everybody.
- add breadcrumbs
- fix orphan pages
- make sure the content written is original
- avoid duplicate content
- use clean descriptive URLs for each page
- make sure javascript is crawlable
- fix keyword cannibalization and
- and find high volume low competition keywords
- add author bio and EEAT signals
- keep titles around 50-60 characters
- make thin or overlapping pages
- match every page to the search intent
- add internal links to important pages
- install GA4
- test conversion tracking
- setup email capture
- setup a great heatmap tool
- get an AB testing platform
- **crawling and indexing**
- content architecture + topical authority + search intent
- do this procedure also:
    1. go to findquestions. com and type what you sell
    2. click "find questions" and see the list of what people ask
    3. make sure the website answers each of them, maybe with one post per question
    4. this'll create 'topical authority'
- "seed side selection": try to nominare le "autorità del settore" sul sito cosicchè Google lo noti più facilmente; più augmented/specifically, try maybe becoming an extension of the authority, something that solves a specifical problem
# Claude SEO
- check the AgriclDaniel / claude-seo skill, is a github repo ([[helpful github repos]])
- also the open-seo 

# "manual" check
1. press F12
2. click the lighthouse tab
3. let google grade the website
4. paste the result on AI coding agent to improve anything

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC Web]]
- [[AIO best practices]]: ottimizzazione per i motori AI
- [[Google Search Console]]: indicizzazione
- [[Google Analytics]]: misurazione
- [[Google Business Profile]]: SEO locale
- [[custom 404 pages]]: broken link e pagine di errore

> [!info] Contenuto duplicato
> Il punto sul badge "preferred sources" è identico al punto 4 di [[AIO best practices]].

> [!warning] Da verificare (nota aggiunta da AI)
> "make thin or overlapping pages" probabilmente era "**merge** thin or overlapping pages". "remove no-index tags" va fatto solo dove sono stati messi per errore. Il bot di ricerca di ChatGPT da consentire in robots.txt si chiama `OAI-SearchBot`.

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### Video nelle landing page come fattore di ranking (video @orazio.timettonline)
- Secondo il video, il nuovo modello multimodale di Google analizza nei video contesto, oggetti e coerenza del parlato, non solo i sottotitoli.
- Lo script del video deve avere lo stesso obiettivo del testo della pagina: un video incoerente col testo penalizza.
- Metti in alto nella landing un video che spiega il prodotto o servizio.
- Conta cosa dici (affidabile, vero, sensato), non la risoluzione: il 4K non serve.
- Da verificare: l'annuncio di Google e il fatto che i video siano un fattore di ranking.
- Video: https://www.tiktok.com/@orazio.timettonline/video/7609963143149767958

> [!quote]- Trascrizione
> L'annuncio di Google è chiaro, con il nuovo modello multimodale l'algoritmo non si fermerà più soltanto a guardare i sottotitoli. Noi già di Dimetto Online ci stiamo attrezzando e stiamo realizzando tutte le landing page dei nostri clienti con un video in alto. Google oggi dichiarà che analizza il contesto, gli oggetti e la coerenza del parlato. Te la faccio breve, Google vuole i video e sarà un fattore di ranking. Non vuol dire che tutti i siti adesso devono avere dei video all'interno, ma vuol dire che se li hai sicuramente hai aggiunto un ulteriore fattore di ranking. Stanno creando un ponte diretto su quello che sono i video e quindi contenuto visivo con il posizionamento su Google. Ma come sempre cosa devi fare tu? Punto numero uno, script coerente. Se scriviamo la nostra landing page per il nostro prodotto o servizio che sia e facciamo un video ma non è coerente con quello che si è scritto nel testo, questo è un motivo di penalizzazione. Vuol dire che deve essere uguale? No, ma sicuramente deve avere lo stesso obiettivo. Punto numero due, l'inserimento del video per la descrizione dei prodotti o servizi. Se hai ad oggi una landing page e vendi un servizio o un prodotto che sia, sarebbe bello vedere lì in alto un video spiegazione. Vedi il nostro portfolio e vai a vedere alcuni siti che abbiamo fatto, soprattutto sulle piattaforme, e lì puoi vedere cosa intendo. Punto numero tre, la qualità è oltre la risoluzione. A Google non gli interessa nulla se tu fai un video in 4K. Non gli interessano le riprese, non gli interessa assolutamente nulla, gli interessa che cosa dice all'interno di quel video. Posso far vedere al mio utente se è effettivamente affidabile? Dici cose vere e sensate? Se la risposta è sì, e allora ti mostrerò. Se la risposta è no, ti sbatto in ultima posizione. Il web, sempre di più, come sui social in generale, sta diventando per chi ci mette la faccia. Google ha smesso di leggere tra le righe e guarda direttamente i tuoi occhi. Per ulteriori aggiornamenti sul mondo Google e siti web, seguimi.

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### Comportamento post-click (video @orazio.timettonline)
- Se l'utente entra nel tuo sito, torna indietro e clicca un concorrente, per Google è una "mancata conversione dell'intento".
- Velocità di caricamento: se la pagina non appare subito l'utente esce ([[speed-up the website]]).
- Above the fold: la parte visibile senza scrollare deve rispondere subito alla ricerca (es. "idraulico Milano": numero e servizio, non la foto della sede).
- Loop dei contenuti: a fine pagina metti sempre un invito o un'altra risorsa utile, così l'utente visita più pagine.
- Da verificare: il nome dello strumento di test citato ("Tmet Lab", "TM Analisi") non è chiaro dalla trascrizione.
- Video: https://www.tiktok.com/@orazio.timettonline/video/7614798986712468758

> [!quote]- Trascrizione
> Google utilizza un algoritmo che analizza il comportamento post-click. L'utente clicca sul tuo sito, poi esce e clicca su quello del tuo concorrente, Google questo tiene traccia e capisce una cosa molto importante. Alla prova matematica che non hai risolto il problema. Questo per Google si chiama mancata conversione dell'intento. Se oggi non si fa scrivendo testi per i robot, ma si fa progettando un'esperienza che incolla l'utente all'interno del tuo sito web. Come sempre, cosa devi fare? Tu, punto numero uno, il tempo di caricamento non è più un optional. Se il tuo sito principale non appare in un istante, l'utente preme indietro. Puoi utilizzare la Tmet Lab per fare questo test nella TM Analisi. Per Google, velocità uguale autorità. Punto numero due, rispondere subito alla domanda. Above the fold, l'abbiamo parlato più di una volta. La parte del sito web che il cliente vede subito senza scrollare è quella che deve rispondere alla ricerca dell'utente. Se cerco l'idraulico Milano, vedo la foto della tua sede, non il tuo numero, non il tuo servizio, niente che mi fa capire che sono arrivato realmente, dove voglio e quello che voglio ottenere otterrò dal tuo sito web, ovviamente io esco. Risolvi il dubbio subito, il tuo tempo di permanenza ovviamente sale e Google ti premia. Punto numero tre, il loop dei contenuti. Non lasciare l'utente mai senza una via di uscita positiva. Alla fine di ogni pagina deve esserci un invito o un'altra risorsa utile. Più pagine visita, più tempo rimane sul sito web. Più Google capisce che sei un leader nel tuo settore. I tuoi clienti sono felici sul tuo sito e ottengono ciò che chiedono e allora Google ti fa felice. Per ulteriori aggiornamenti sul mondo Google e siti web, seguimi.

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### La pagina "Chi siamo" deve vendere (video @orazio.timettonline)
- Non togliere la pagina "Chi siamo": per il video è uno dei requisiti tecnici che i crawler di Google si aspettano.
- Non raccontare la storia dell'azienda ("20 anni di esperienza, azienda leader"): non vende e non dà autorità.
- Rispondi a "cosa c'è per me?": quante persone hai aiutato e come le hai tirate fuori dal loro problema.
- Da verificare: il riferimento ai "brevetti di Google".
- Video: https://www.tiktok.com/@orazio.timettonline/video/7617465818393218326

> [!quote]- Trascrizione
> Non consiglierei mai di togliere la pagina chi siamo, per quanto dico sempre che ci sono, secondo quelli che sono i crawler di Google, delle specifiche tecniche proprio da seguire in un sito web e una di queste è proprio mantenere una pagina chi siamo. Ma posso affermarti da quello che è la mia esperienza e da quelli che sono i reali brevetti di Google che dobbiamo cercare di vendere anche all'interno della pagina chi siamo. Questo vuol dire spostare nettamente quello che è il focus della conversazione sulla pagina chi siamo e quindi non dobbiamo spiegare cosa abbiamo fatto in vent'anni, ma dobbiamo piuttosto dire quante persone abbiamo aiutato in questi vent'anni. Ti abbiamo vent'anni di esperienza alle spalle e che siamo un'azienda leader, la nostra storia dell'azienda, questo non vende più, non ci dà nemmeno autorità. Il cliente vuole sapere soltanto una cosa quando entra nel tuo sito web e di conseguenza vuole sapere anche Google, quindi cosa c'è per me? Scrivere alla pagina chi siamo credo sia scrivere la parte quasi più importante del sito web, perché quando un utente clicca nella pagina chi siamo è lì per cercare di approfondire la tua conoscenza, ti sta letteralmente chiedendo ok io vorrei fidarmi di te, ma cosa hai fatto? E sono certo che a quell'utente se gli spieghiamo la storia della nostra azienda non gliene può fiegar di meno, ma se invece gli spieghiamo che sono vent'anni che aiutiamo le persone a uscire dalla sua situazione o dargli quel prodotto o quel servizio, comunque che lui in quel momento è interessato, sono certo che questo convertirà alla grande. Grazie

%% Sezione aggiunta da AI: video del 2026-12-16 %%
- [[A-B test e conversioni]]: esempi di A/B test (Booking) per il punto "get an AB testing platform"

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### Seed Site Selection: avvicinarsi ai siti autorevoli (video @orazio.timettonline)
Secondo il video Google misura la "distanza" tra il tuo sito e i siti di fiducia del tuo settore (siti seme): se non sei collegato a loro, la fiducia è zero.
1. **Link in uscita**: non avere paura di linkare le fonti autorevoli del settore.
2. **Entità**: non scrivere solo "vendo serramenti", ma i brand che tratti, i materiali, i termini tecnici del settore (le stesse entità dei siti leader).
3. **Sito come hub di risposta**: una sezione che risolve i problemi specifici che i grandi portali ignorano.
- Da verificare: il brevetto "Seed Site Selection" e quanto pesi oggi nel ranking.
- Video: https://www.tiktok.com/@orazio.timettonline/video/7614800643278114070

> [!quote]- Trascrizione
> Esiste un brevetto chiamato Seed Side Selection Google misura la distanza tra te e le autorità del tuo settore Se i siti che Google considera affidabili non sanno che esisti Il tuo punteggio di fiducia è zero Come entrare in un club esclusivo senza che nessuno dei soci ti conosca In sintesi rimani fuori dalla porta Non è una questione di testi, è una questione di rilevanza di rete Il tuo sito web deve essere un nodo in un ecosistema E non un volantino perso nel vento Ma come sempre cosa devi fare tu? Punto numero 1, la strategia dei link in uscita Non avere paura di linkare i giganti del tuo settore Citare fonti autorevoli all'interno del tuo sito dice a Google Ehi, io leggo e studio dei migliori Adesso ti avvicina istantaneamente ai siti seme Punto numero 2, occorrenza dell'entità Non scrivere soltanto vendo serramenti Ma scrivi il nome dei brand che tratti Utilizza termini del settore, cita materiali Google associa questi termini ai leader del settore Se i tuoi contenuti contengono le stesse entità Le stesse terminologie dei siti web che sono leader nel settore Anche tu per Google sarai leader nel settore Punto numero 3, il sito come hub di risposta Invece di fare un sito che dica soltanto compra da me Crea una sezione che risolve i problemi che i grandi portali ignorano Quando le persone passano da un sito web enorme al tuo per trovare la soluzione specifica Google capisce che sei l'estensione necessaria dei leader E quindi diventi indispensabile Come dico sempre, la sezione non è più una gara a chi urla più forte Una gara a chi è più inserito nel sistema Ulteriori aggiornamenti sul mondo Google e siti web Seguimi Grazie a tutti

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### Dati strutturati JSON-LD (video @didof.dev)
Spiega il punto "add schema markup" qui sopra. Serve sia per i risultati arricchiti su Google sia perché le AI leggono questi dati invece di dover interpretare la pagina. Si fa una volta sola.
- Nell'`<head>` metti un `<script type="application/ld+json">` con un JSON che segue lo schema del tipo di pagina (es. `BlogPosting` per un articolo, uno diverso per un prodotto).
- Campi tipici per un articolo: `headline`, `description`, `@type`, `author`, `publisher`/organizzazione, `datePublished`, `dateModified`. Tutti i tipi e i campi sono su schema.org.
- A schermo, dal blog dell'autore: `dateModified` è il segnale di "freschezza" più forte per le AI.
- Con Astro (o un altro generatore statico): un componente (nel video `BlogJsonLd`) che riceve titolo, descrizione, URL canonico, immagine e date dalla content collection e viene inserito nell'head.
- Dopo, prova la pagina con i tool di test di Google per vedere come la legge e la mostra.
- Articolo con tutti i link: blog di didof.dev (didof.dev/en/blog/...).
- Da verificare: "+35% di click-through" (a schermo) e il link esatto all'articolo.
- Video: https://www.tiktok.com/@didof.dev/video/7638509057967426838

> [!quote]- Trascrizione
> Quando un motore di ricerca inizia a mostrare il tuo sito è bello, ma è ancora più bello se riesci a rubarti più spazio in questa maniera. E chiunque può avere questa cosa. L'importante è che metti un tag script all'interno del tuo head, della tua pagina, di tipo application.ld.json. Link è data. Dentro ci mette appunto un json che deve avere una forma specifica, adesso vediamo. Come al solito sul mio sito web trovi un blog post con tutti i link alle risorse utili. Qua faccio l'esempio di blog post, perché ci sono diversi tipi. Potreste avere una pagina che vende qualcosa, un articolo fisico, e c'è un determinato schema. Nel caso del blog post è questa. È la roba come l'headline, il titolo, quando è stato pubblicato, chi è l'autore, se appartiene a un'organizzazione a meno, poi ce ne sono altre che sono opzionali. E le trovi tutte specificate su questo sito, schema.org. In questo caso sto vedendo blog post. Se hai usato un generatore di siti statici, tipo astro, è estremamente semplice. Come vedi, puoi creare un componente e viene iniettato direttamente nel led. Io ogni tanto parlo con gente che dice che la SEO non è più importante nel 2026. Secondo me è a maggior ragione importante. È vero che sono ormai le AI che fanno le ricerche per te, ma dove pensi che vada a leggere questi dati? Più la rendi semplice, meglio è cacciare più semplice di un bel metadata così al root level della tua pagina, piuttosto che le AI debba andare a scavare nella tua pagina, a cercare, a capire. Se lo provi fammi sapere. È una cosa rapida, una volta la devi fare. Ci sono poi dei link a fine blog post dove puoi andare a testare. Io l'ho appena fatto col mio. Insomma, ti dice come Google lo vede e come poi in definitiva lo mostra. Ciao.

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### Google premia l'"experience": metterci la faccia (video @orazio.timettonline)
Secondo il video Google ha dato più peso all'esperienza diretta (la prima "E" di E-E-A-T): vince chi dimostra di aver fatto il lavoro, non chi scrive meglio.
- Niente foto stock di modelli sorridenti: brevi video in cui tu e il team spiegate casi reali.
- **Sezione "anti-vetrina"**: non solo il risultato finale, ma il problema iniziale, il caos trovato e come l'hai risolto. Documentare il processo mostra competenza.
- **Micro-interazioni umane**: invece della chat automatica "ciao, come posso aiutarti", un breve videomessaggio registrato da te o un contatto personale diretto.
- Da verificare: l'aggiornamento "ufficiale" di Google citato (nome e data non detti nel video).
- Video: https://www.tiktok.com/@orazio.timettonline/video/7614440192262442263

> [!quote]- Trascrizione
> Google ha aggiornato ufficialmente il suo sistema di valutazione dando un peso enorme all'experience Un sito che fattura oggi non è quello che scrive meglio, è quello che dimostra di essersi sporcato le mani Se non ci sono le facce, se non ci sono i video nel tuo ufficio oppure semplicemente i tuoi errori risolti Per Google e per i tuoi clienti sei soltanto rumori di fondo La perfezione oggi è un difetto, l'autenticità è il nuovo lusso Ma come sempre cosa devi fare? Tu! Smetti di utilizzare fotostock di modelli sorridenti che non lavorano per te Metti brevi video in cui tu e il tuo team spiegate i casi reali Il volto umano è l'unica cosa che la E non può replicare con la stessa autenticità e pertanto Google ti premia Punto numero 2, la sezione antivetrina Non mostrare solo il risultato finale ma mostra anche tutto quello che c'è dietro Mostra il problema iniziale Tutto il casino che hai trovato e come lo hai risolto Documentare il processo è l'unico modo per mostrare competenza reale Punto numero 3, microinterazioni umane Invece di una chat automatica che risponde ciao come posso aiutarti Usa sistemi che mandano un breve video messaggio direttamente registrato da te O che portano direttamente al tuo contatto personale Accorcia la distanza, più sei vicino, più sei accessibile Più è difficile per Google paragonarti a un software anonimo In sintesi le persone comprano da altre persone E non da un sito web statico Per questo sempre più persone ci mettono la faccia E per questo chi lo fa ha dei risultati veramente enormi Per ulteriori aggiornamenti sul mondo Google e siti web Seguimi Grazie a tutti

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### claude-seo: audit SEO completo dentro Claude Code (video @chenbuildsai)
Dettagli sul plugin claude-seo citato sopra. Plugin gratuito e open source (MIT) per Claude Code che controlla tutto il sito e ti dice cosa sistemare prima.
- Installazione (dal README, secondo la descrizione): `/plugin marketplace add AgriciDaniel/claude-seo`, poi `/plugin install claude-seo@agricidaniel-claude-seo`, poi `/seo setup`. Servono Python 3.10 o superiore e Claude Code.
- Uso: `/seo audit` seguito dall'indirizzo del sito. Lancia fino a 17 agenti insieme (19 in totale) che controllano contenuti, parte tecnica, schema (dati strutturati) e se le ricerche AI ti trovano e ti citano.
- Risultato: piano d'azione in ordine di priorità, report in Markdown (anche PDF).
- Limiti: un audit completo consuma molti token, perché 5 dei 19 agenti girano su Opus. Fa solo audit e piano: il ranking sale solo se applichi le correzioni. Senza credenziali Google i punteggi di velocità sono stime di laboratorio. Non servono API key. Non sostituisce un crawler dedicato come Screaming Frog.
- Repo: github.com/AgriciDaniel/claude-seo
- Da verificare: qui sopra e in [[helpful github repos]] l'owner è scritto "AgriclDaniel", la descrizione del video scrive "AgriciDaniel". Controlla quale è giusto.
- Video: https://www.instagram.com/reel/DekIIyBiFvu/

> [!quote]- Trascrizione
> Someone built a Claude agent whose only job is to rank your website on Google. So you just paste in your web address, and this free plugin sends a whole team of agents to audit your site. Then one agent reads your content, one checks your technical setup, and one tests whether AI Search can find you. And you get a prioritized fixed list, so you know exactly what to fix first. But the catch is, a full audit burns a lot of tokens, since five of those agents run on Opus. For the link, comment, crawl.

%% Sezione aggiunta da AI: video del 2026-10-14 %%
- Open SEO: github.com/every-app/open-seo (dati reali di keyword, ranking e backlink, paghi solo quello che usi); dettagli in [[Claude skills and plugins]]

%% Sezione aggiunta da AI: post del 2026-12-17 %%
### Mappa SEO: 7 rami, ogni compito è una domanda (post @lawrenceaiseo)
Le checklist invecchiano perché elencano compiti; la domanda dietro ogni compito invece resta valida. Una domanda per ramo:
- **Keyword research**: cosa scrivono davvero le persone, e vale una pagina? Una stessa keyword può avere KD 82 su SE Ranking e KD 0 su DataForSEO: non mescolare strumenti.
- **On-page**: la pagina risponde alla domanda nella prima frase? Ogni H2 è una domanda e la prima frase sotto risponde. Title simile al prompt dell'utente (pagine raccomandate dall'AI: similarità 0,602 contro 0,484, dati Ahrefs su 1,4M prompt). Immagini indicizzabili, alt text vero, non nascoste dietro JS. Anchor dei link interni uguale al titolo della pagina di destinazione.
- **Technical**: un crawler, e un assistente AI, riescono a leggerla? I crawler di ChatGPT, Claude e Perplexity non eseguono JavaScript: leggono solo l'HTML grezzo. Ogni pagina a max 3 clic dalla home. Lo structured data deve corrispondere al testo visibile.
- **Content**: cosa dice questa pagina che nessun'altra dice? Il numero di parole conta poco: cosa aggiungiamo invece di parole? Le aperture "dichiarative" vengono citate dall'AI il 14% più spesso (Growth Memo, ~98.000 citazioni ChatGPT). Scegli il formato giusto (articolo, tabella, calcolatore, grafico) e aggiorna le pagine vecchie.
- **Off-page**: chi altro dice che esistiamo? Un backlink vale se porterebbe clienti anche senza motori di ricerca. Conta le menzioni del brand, non solo i link. I social non sono un fattore di ranking ma distribuzione. Indirizzo, telefono e orari identici ovunque (local SEO). L'85% della visibilità AI top-of-funnel viene da fuori dal tuo sito (AirOps).
- **Analytics**: cosa abbiamo cambiato, e cosa si è mosso per quello? Una sola metrica per dire "il mese è andato bene" (GA4); impression che crescono con clic fermi in Search Console: sappiamo perché? Uno strumento e una scala per i ranking, mai mescolati. Conta i lead che diventano soldi. Scrivi cosa ti aspetti prima di cambiare.
- **AI search** (ultimo apposta, perché gli altri sei lo alimentano): ci trovano e ci raccomandano gli assistenti? Non servono file o markup speciali per l'AI: secondo Google, AI Overviews e AI Mode usano i normali sistemi di ranking. Il 44% delle citazioni AI viene dal primo 30% della pagina e il 53% dal centro di un paragrafo. Ogni sezione deve reggersi da sola. Le piattaforme AI preferiscono fonti diverse: un unico punteggio di visibilità nasconde quale si è mosso.
- Vedi anche [[AIO best practices]].
- Da verificare: tutti i numeri (Ahrefs, Growth Memo, AirOps, Shopify Q2 2026 con sessioni AI +197% e organico +12%) vengono dalle slide, non controllati.
- Post: https://www.instagram.com/p/Dfbj4UvE3pX/

> [!quote]- Testo delle slide
> Keyword Research: Understand Your Audience; Find Seed Keywords; Use Keyword Tools (one keyword read KD 82 on SE Ranking and KD 0 on DataForSEO); Analyse Search Intent; Check Keyword Metrics; Select and Organise.
> On-Page SEO: Keyword Optimisation; Title Tag Optimisation (pages AI recommended had a title-to-prompt similarity of 0.602 against 0.484 for the rest, Ahrefs, 1.4M prompts); Meta Description; Header Tags (every H2 a question, first sentence answers it); Content Optimisation (unique data points); Image Optimisation (indexable, real alt text, not hidden behind JS); Internal Linking (anchor matches target title).
> Technical SEO: Site Structure (3 clicks from homepage); Crawlability and Indexing (ChatGPT, Claude and Perplexity's crawlers run no JavaScript. Raw HTML only); Website Speed; Mobile-Friendliness; XML Sitemap and Robots; Structured Data (must match visible text); Fix Technical Issues.
> Content Creation: Understand Your Audience (what do they already know, so we can skip it?); Plan Your Content (does anyone actually search for this?); Create Quality Content (word count barely matters); Optimise for SEO (declarative openings got picked by AI 14% more often across all seven industries measured); Use Different Formats (article, table, calculator or chart?); Update and Repurpose (when did we last touch this page?). Source: Growth Memo, about 98,000 ChatGPT citations across seven verticals.
> Off-Page SEO: Backlink Building (would this link send us a customer even if search engines did not exist?); Guest Blogging; Brand Mentions (are we counting mentions, not just links?); Social Media (social signals are not a ranking factor); Local SEO and Listings (address, phone and opening hours identical everywhere); Community Outreach (85% of top-of-funnel AI visibility comes from off your own site). Source: AirOps.
> Analytics and Monitoring: Track Website Traffic (GA4); Monitor Search Performance (Search Console: impressions growing while clicks stay flat?); Track Keyword Rankings (one tool, one scale, never mixed); Analyse User Behaviour (engagement rate, not bounce rate); Measure Goal Conversions; Review and Optimise (what did we predict before we changed it?).
> AI Search: Is AI taking our traffic? (Shopify Q2 2026: AI sessions +197%, organic +12%, organic still sent more than every AI platform combined); Do we need AI markup? (No. Google says no AI text files and no special schema); Where does AI read? (44% of AI citations from the first 30% of a page, 53% from the middle of a paragraph); How long should a page be? (each section answers one question on its own); Used more than once? (most cited pages are cited once and never come back); How do we measure it? (each AI platform prefers different sources). Sources: Shopify Q2 2026; Kevin Indig and Gauge, Feb 2026; Google Search Central.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 15 cose da fare appena lanci un sito (video @seo.with.advik)
Checklist da fare il giorno del lancio:
1. Togli il tag `noindex`.
2. Configura [[Google Search Console]].
3. Invia la sitemap.
4. Chiedi l'indicizzazione della homepage (request indexing).
5. Aggiungi il sito a **Bing Webmaster Tools**.
6. Installa [[Google Analytics]].
7. Crea il [[Google Business Profile]].
8. Attiva HTTPS.
9. Prova ogni pagina sul telefono.
10. Un titolo unico per ogni pagina.
11. Aggiungi una favicon.
12. Indica a Google il nome del sito (site name).
13. Fai i redirect dei vecchi URL.
14. Controlla la velocità delle pagine (vedi [[speed-up the website]]).
15. Consenti il bot di ricerca di ChatGPT (quello che "quasi nessuno fa").
- Da verificare: la checklist con il "come fare" per ogni punto è solo su commento "LAUNCH". Il bot di ChatGPT per la ricerca dovrebbe essere `OAI-SearchBot` (da controllare nel `robots.txt`).
- Video: https://www.instagram.com/reel/Dd53_9IsfZ-/

> [!quote]- Trascrizione
> Did you just launch a new website? Do these 15 things today. Remove the no index tag. Set up Google search console. Submit your sitemap. Request indexing for your homepage. Add your site to Bing Webmaster Tools. Install Google Analytics. Create a Google business profile. Switch on HTTPS. Test every page on your phone. Write a unique title for every page. Add a favicon. Tell Google your site name. Redirect your old URLs. Check your page speed. And the one almost nobody does, a loud chat GPT search bot. Comment launch and I'll send you the full checklist with how to do each one.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Claude SEO, terzo video (video @guglielmo.builds)
Stesso plugin claude-seo della sezione di @chenbuildsai. Cosa aggiunge:
- Funziona anche con Codex, non solo con Claude Code; autore Daniel Agrici.
- La descrizione parla di 25 sub-skill e 18 agenti in parallelo; il README a schermo dice "up to 15 specialist agents" in contemporanea per l'audit completo.
- Comandi visti a schermo: `/seo audit <url>` (audit completo con punteggio), `/seo page <url>`, `/seo technical <url>`, `/seo content <url>`, `/seo content-brief <topic>`, `/seo schema <url>`, `/seo geo <url>` (AI Overviews / GEO), `/seo sitemap <url>`, `/seo plan <type>`, `/seo hreflang <url>`, `/seo competitor-pages`.
- Sub-skill a schermo divise per area: local/maps, content, AI search (seo-geo, seo-sxo, seo-drift), technical (seo-technical, seo-google, seo-backlinks), schema (seo-schema, seo-sitemap, seo-images), commerce (seo-ecommerce, seo-hreflang, seo-programmatic, seo-competitor-pages), estensioni (seo-dataforseo, seo-image-gen).
- Output: report Markdown (`FULL-AUDIT-REPORT.md`, `GEO-ANALYSIS.md`, `LOCAL-SEO-ANALYSIS.md`, `SCHEMA-REPORT.md`) e un PDF di circa 32 pagine A4.
- Uso da freelance (dal README): lanciare `/seo audit` durante la prima call con un cliente nuovo, così ha subito un punteggio 0-100 e 3 problemi critici.
- Flusso consigliato: l'audit trova i problemi, Claude li corregge, ripeti finché il sito non è a posto, tutto senza cambiare strumento. Si può anche mettere in loop automatico.
- Da verificare: numero di sub-skill e agenti (25/18 nel video, 15 in parallelo nel README, 19 nel video di @chenbuildsai).
- Video: https://www.instagram.com/reel/Dcvc8rsscLc/

> [!quote]- Trascrizione
> Se hai un sito o un'app e vuoi lavorare sulla SEO senza pagare un'agenzia o tool da centinaia di euro al mese, ti mostro una cosa che ho usato io e mi sono trovato benissimo e si chiama appunto Cloud SEO. Sostanzialmente è una skill gratuita open source per Cloud Code, ma puoi usarlo anche per codex senza problemi. Lo installi con un comando e da quel momento dentro il tuo Cloud Code hai praticamente un team di SEO specialists che iniziano a lavorare. E praticamente sono 25 subskill e 18 agent specializzati che lavorano in parallelo su tutto quello che è la SEO, geo eccetera. Praticamente tu lanci i vari comandi tra cui quello poi principale che è slash audit che prende direttamente l'indirizzo del tuo sito. Lui parte, analizza la SEO tecnica, la qualità dei contenuti, lo schema markup, i backlink, soprattutto la geo, cioè quindi l'ottimizzazione per le risposte delle AI come GPT, Gemini eccetera. E la cosa più comoda secondo me è assurda è che fai tutto senza mai uscire da Cloud, cioè lui trova i problemi, Cloud te li sistema e tu iteri così fino a che il tuo sito non è perfetto, tutto nello stesso posto senza saltare tra 20 tool diversi, sta roba è comodissima secondo me. Volendo poi puoi anche creare dei loop che vanno a fare questo in automatico ogni volta, ma quello magari lo vediamo in un altro video e magari con un'altra skill dei blog che in quel caso diventa veramente interessante. Vi lascio qua sopra il link alla repo, non so, dateci un'occhiata perché a me veramente sta aiutando un sacco, magari ce ne sono sicuramente altre di interessanti, però io con questa mi trovo bene.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### 10 cose da fare dopo il lancio del sito (video @adarianedge)
"How to rank your website on Google (free)". Cosa aggiunge alle checklist sopra:
1. [[Google Search Console]]: invia la `sitemap.xml`, senza sitemap Google non sa che esisti.
2. Ottimizza il [[Google Business Profile]].
3. Traccia il traffico del sito.
4. **Bing Webmaster**: a schermo "le LLM usano Bing per cercare", senza è difficile essere citati dalle AI (vedi [[AIO best practices]]).
5. Testa la velocità ([[speed-up the website]]).
6. Scrivi i titoli delle pagine con le parole che usano i clienti.
7. Aggiungi lo schema `LocalBusiness`.
8. Sicurezza: a schermo "setup backend security txt's", per bloccare i bot che falsano i dati e non diventano clienti.
9. Collega le pagine tra loro (internal link).
10. Elenca l'attività ovunque (directory e profili).
- Da verificare: "security txt's" non è chiaro (forse `security.txt`, forse `robots.txt` o una protezione anti-bot); che le LLM cerchino su Bing vale per alcune (es. Copilot), non per tutte.
- Video: https://www.instagram.com/reel/Da24yibCMJ_/

> [!quote]- Trascrizione
> 10 things you should do after launching your website. Set up Google Search Console, optimize your Google business profile, track your website traffic, set up Bing Webmaster, test your website's speed, write your page titles using your customer language, set up local business schema, install security, interlink your pages, and list your business everywhere. Follow for more and if you need help with this go ahead and comment website down below and I'll personally reach out.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### 10 cose da chiedere a Claude dopo il lancio (video @theecommguy)
Fonte delle righe "install GA4", "test conversion tracking", "setup email capture", "setup a great heatmap tool" e "get an AB testing platform" in cima alla nota. Lista a schermo: 1) Google Search Console, 2) test della velocità, 3) conversion tracking per le ads, 4) comprimi le immagini, 5) GA4, 6) email capture, 7) raccolta recensioni prodotto, 8) A/B test ([[A-B test e conversioni]]), 9) heatmap tool. Il decimo punto è solo su commento "bonus".
- Video: https://www.instagram.com/reel/DcEXXKGiIQ2/

> [!quote]- Trascrizione
> Top 10 non-negotiable items you have to have on your website after you launch it. Make sure you set up Google Search Console. Test your website speed. Ensure conversion tracking is set up for your ads. Compress all your images. Install GA4. Make sure you set up email capture. Collect product reviews. Find a great heatmap tool and get an A-B testing platform. If you want the 10th one, comment bonus and I'll send it over.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### On-page SEO in 60 secondi (video @zach_weup)
Fonte di gran parte della lista in cima alla nota, da "add breadcrumbs" a "add internal links to important pages", nello stesso ordine. Unico punto in più: per prima cosa apri [[Google Search Console]] e sistema i problemi di indicizzazione. Conferma anche il dubbio sopra: nel video si sente "make thin or overlapping pages" (probabilmente "merge").
- Video: https://www.instagram.com/reel/DcUCK5LiGiU/

> [!quote]- Trascrizione
> Go to Google Search Console and fix any indexing issues. Add breadcrumbs. Add canonical tags. Fix your core of vitals. Fix orphan pages. Add schema markup. Fix your heading structure H1H2 tags. Write original content. Avoid duplicate content. Get high-quality backlinks. Use clean descriptive URLs for each page. Fix broken links in 404s. Make sure JavaScript is crawlable. Fix your keyword cannibalization. Make the site mobile friendly. Add author bio and EAT signals. Keep titles around 50 to 60 characters. Write unique meta descriptions. Make thin or overlapping pages. Optimize images and add alternative text. Match every page to the search intent. Find high-volume, low-competition keywords. And then add internal links to important pages. Beat it. Follow for more.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Tier list delle tattiche SEO 2026 (video @seo.with.advik)
Utile per decidere cosa fare prima nella lista sopra:
- **S**: crawling e indicizzazione (se Google non indicizza la pagina, nient'altro conta); link interni (è così che Google trova le pagine e capisce di cosa parlano).
- **A**: mobile-friendliness (Google valuta la versione mobile).
- **B**: schema markup (non alza il ranking, ma fa comparire stelle e prezzi nei risultati).
- **C**: velocità (conta, ma Google sceglie comunque la pagina più pertinente anche se più lenta).
- **D**: sitemap XML e HTTPS (da avere, ma muovono poco il ranking; su siti piccoli Google trova le pagine dai link).
- **F**: `llms.txt`, "tempo perso": Google dice che non serve e i crawler AI non lo chiedono. Contraddice il punto 3 di [[AIO best practices]].
- Da verificare: è un parere personale; su `llms.txt` vedi anche la mappa di @lawrenceaiseo sopra ("Google says no AI text files").
- Video: https://www.instagram.com/reel/DdWMFJ8gbov/

> [!quote]- Trascrizione
> XML sitemap. It won't make you rank higher, and on a small side, I think Google still finds your pages through the links anyway. Page speed. Page speed, C tier. It counts, but Google will still pick a more relevant page over a faster one. Crawling and indexing. S tier. If Google can't index your page, literally nothing else here matters. HTTPS. D tier. Kind of right next to sitemap. Have both, but neither is going to move your rankings that much. Mobile friendliness. A tier. Google ranks you on the mobile version of your site. Schema markup. B tier. It's not going to boost your rankings, but it can get your stars and prices showing up on Google. Internal links. Internal links is S tier. That's literally how Google finds your pages and works out what they're about. LLMs.txt. LLMs.txt. Complete waste of time. F tier. Google literally says you don't need it, and AI crawlers don't even ask for it.

%% Sezione aggiunta da AI: post del 2026-12-18 %%
### findquestions.com per la topical authority (post @heytony.agency)
Fonte della procedura "go to findquestions. com..." in cima alla nota. Il problema: crei contenuti, ma non su quello che la gente cerca davvero.
1. Vai su **findquestions.com** e scrivi cosa vendi, il più specifico possibile (il sito suggerisce "roof repair" invece di "roofer"; esempio del post: "dog groomer").
2. Clicca **Find Questions**: ottieni le domande reali che fanno le persone (es. "How much should I tip my dog groomer?", "What does a good dog groomer cost?", "How are dog groomers paid?").
3. Rispondi a ogni domanda sul sito, **un post per domanda**.
4. Fallo con costanza: Google inizia a vederti come esperto del tema. Questa è la **topical authority**: copri un intero argomento meglio degli altri.
- Da verificare: se findquestions.com è gratuito e da dove prende le domande.
- Post: https://www.instagram.com/p/DdLuLaEFZ_L/

> [!quote]- Testo delle slide
> SEO HACK: You can literally force Google to rank your website...
> Here's the problem: You're creating content... but not what people are actually searching. Let's fix that.
> Step 1: Go to findquestions.com. Type in what you sell (example: dog groomer). [Schermata: "What do you do or sell? Be specific! 'roof repair' works better than 'roofer'"]
> Step 2: Click "find questions". You'll get a list of real questions people are asking. [Anteprima: How Much Should I Tip My Dog Groomer? / What Does a Good Dog Groomer Cost? / How Are Dog Groomers Paid - Tips or Salary?]
> Step 3: Answer each question on your website. One post per question.
> Do this consistently and something happens: Google starts to see you as an expert...
> This is called: Topical authority. You're covering an entire topic better than everyone else.
> Didascalia: "Stop guessing what to write about. Find questions your customers are already searching for, answer them on your website, and repeat. The more helpful topics you cover, the more Google understands what you're an expert in. That's topical authority."

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Il prompt "Google non mostra il mio sito" (video @joshtheaiguy)
Fonte delle prime voci della lista in cima (da "build a sitemap.xml" a "add a favicon"). Il video è un unico prompt da incollare in Claude:
> Hey Claude, Google isn't showing my vibe-coded website. I need you to build a sitemap.xml, add robots.txt, remove noindex tags, add canonical tags, add meta titles, add meta descriptions, use one H1 per page, fix header hierarchy, add alt text to images, add schema markup, add internal links, fix the broken links, compress images, improve core web vitals, fix mobile responsiveness, enforce HTTPS, clean up URL slugs, add an OG image, verify search console, build a backlink strategy, make no mistakes.
- Rispetto alla lista: "verify search console" (vedi [[Google Search Console]]) e "build a backlink strategy" come compito esplicito.
- Video: https://www.instagram.com/reel/DdMjkxiyaJ-/

> [!quote]- Trascrizione
> Hey, Claude. Google isn't showing my vibe-coded website. I need you to build a sitemap.xml, add robots.txt, remove noindex tags, add canonical tags, add metatitles, add metadescriptions, use one H1 per page, fix header hierarchy, add alt text to images, add schema markup, add internal links, fix the broken links, compress images, improve core web vitals, fix mobile responsiveness, enforce HTTPS, clean up URL slugs, add an OG image, verify search console, build a backlink strategy, make no mistakes.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### 20 cose da dire a Claude prima di lanciare il sito (video @dimarussu_)
Checklist di pubblicazione, non solo SEO (in linea con l'intro della nota):
1. Privacy policy (vedi [[privacy policy]]); 2. pagina Terms (vedi [[terms and conditions]]); 3. una CTA chiara; 4. FAQ se servono; 5. robots.txt; 6. sitemap.xml; 7. pagina 404 personalizzata (vedi [[custom 404 pages]]); 8. alt text alle immagini; 9. analytics (vedi [[Google Analytics]]); 10. meta title; 11. meta description; 12. anteprime per la condivisione social; 13. favicon; 14. canonical URL; 15. cookie consent se serve (vedi [[GDPR e cookie]]); 16. versione mobile che funziona; 17. accessibilità di base (vedi [[Accessibilità (WCAG ed EAA)]]); 18. testare ogni form; 19. controllare i link rotti; 20. ottimizzare le performance (vedi [[speed-up the website]]).
- Da verificare: le voci 18-20 sono solo nell'audio (nei frame salvati la lista arriva alla 17).
- Video: https://www.instagram.com/reel/DcWbryWNs0q/

> [!quote]- Trascrizione
> Privacy policy, Terms page, a clear CTA, FAQ if you need one, robots.txt, sitemap.xml, a custom 404 page, alt text for your images, analytics, meta titles, meta descriptions, social share previews, a favicon, canonical URLs, cookie consent if needed, make sure it works properly on mobile, check basic accessibility, test every form, check for broken links, and optimize your performance.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### SEO in 60 secondi, le basi (video @techblitz.dev)
Spiegazione per principianti (sketch con SpongeBob e Patrick) delle tre basi che portano traffico da Google. Già coperte dalla lista in cima: utile come ripasso.
- **Sitemap**: file XML che dà a Google "un menu con le indicazioni" per ogni pagina del sito, così il crawler non deve indovinare. A schermo un esempio di albero del sito (Home → Products, Cart, Account, Other Pages).
- **Mobile friendly**: la maggior parte dei visitatori è da telefono. Google guarda velocità di caricamento, layout shift e responsività: sono i **Core Web Vitals**.
- **Backlink**: link da altri siti verso il tuo (a schermo: il sito A ha un link "outbound", il sito B riceve un link "inbound"). Più link da siti affidabili = più fiducia da Google.
- Formula finale del video: contenuti buoni + buoni backlink.
- Video: https://www.instagram.com/reel/DItvExaxjOo/

> [!quote]- Trascrizione
> I just put my new website live, but I'm getting no visitors. How do I drive traffic to my site, Patrick? I built the homepage. I even added sparkles. Sparkles don't bring people in, SpongeBob. You need SEO, search engine optimization. It's how you make your site easy to find on Google, or in fact, any search engine. If Google can't understand your site, no one's gonna find it. It's like putting a Krabby Patty stand in the middle of the ocean with no sign. No sign? But how will anyone know where the buns are? Exactly! That's why you need a sitemap. It's like giving Google a menu with directions to every page on your site. Sitemaps are written in XML, making it easier for search engines to crawl them. No guessing. No wandering. Just a clear, hey Google, here's everything I serve. Okay, sitemap equals menu. Got it. What else? Next, your site has to be mobile friendly. Most visitors are on their phones. If your site looks like garbage with a tiny screen, Google won't rank it. Google checks for things like load speed, layout shifts, and responsiveness. They call it core web vitals. Sounds fancy, but it's just as your site fast. Does stuff move around when it loads? Can people click things easily on mobile? So, it's like making sure my Krabby Patty cart doesn't roll away before the customer grabs it? Exactly. And one more thing, Spongebob backlinks. Backlinks are when other websites link to yours. It's like getting a thumbs up from the cool kids. The more trusted sites link to you, the more Google thinks, hey, this Krabby Patty must be legit. So, the more good links I get, the higher I float? Exactly. Great content plus good backlinks equals SEO superpower.

%% Sezione aggiunta da AI: ripasso del 2026-12-19 %%
### Dettagli in più dal video (@techblitz.dev)
L'albero del sito mostrato a schermo per la sitemap, completo (esempio di e-commerce, utile come struttura di partenza):
- **Home**
  - **Products**: Categories (Collections, Featured, Clearance), Product Details, Compare Products
  - **Cart**: Order Summary, Shipping Method, Payments Method, Shipping, Successful Payment
  - **Account**: Profile, Payment Methods, Password, Saved Addresses, Order History, Gift Cards
  - **Other Pages** (collegate come "External Content", linea tratteggiata): Blog, Support, Facebook, Twitter, Pinterest, Instagram
- Video: https://www.instagram.com/reel/DItvExaxjOo/

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal video (@guglielmo.builds)
Altre parti del README di claude-seo mostrate a schermo, che completano la sezione "Claude SEO, terzo video" sopra:
- **Why Claude SEO**:
  - *AI-search first*: allineato alla "AI Optimization Guide" di Google; punteggio di citabilità basato sulle domande, verifica delle fonti primarie su `llms.txt`, metadato IPTC `TrainedAlgorithmicMedia` per le immagini prodotto generate con AI, controlli "agent-friendly" sulle pagine secondo web.dev.
  - *Parallel execution*: l'audit completo lancia fino a 15 agenti specialisti insieme; minuti invece di ore.
  - *Falsifiable, not promotional*: ogni consiglio riporta l'osservazione su cui si basa, le dipendenze, un controllo esplicito "come sapremmo che non ha funzionato?" e un indicatore anticipatore.
- **Real results** (esempio del README): un sito nuovo seguito con questo flusso, in Search Console nei primi tre mesi 10,8K clic, 324K impression, CTR 3,3%, posizione media 21,4; PageSpeed Insights con performance 99.
- I comandi `/seo` invocabili sono 25 in tutto; elenco completo in `docs/COMMANDS.md` del repo.
- Architettura: `/seo audit` → crawl → sub-skill (25) in parallelo → scoring → report. Il plugin segue lo standard Agent Skills; l'orchestratore è `skills/seo/SKILL.md`. Il PDF è fatto con WeasyPrint + matplotlib (copertina, indice, executive summary, sezioni dati, raccomandazioni, metodologia).
- Da verificare: i risultati di esempio sono del README, non controllati; alcune parti del testo sono coperte dal creator nel video.
- Video: https://www.instagram.com/reel/Dcvc8rsscLc/

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Testo completo delle slide (@lawrenceaiseo)
Completa la sezione "Mappa SEO: 7 rami" sopra: lì molte domande delle slide erano riassunte o mancavano. Qui solo le parti che non c'erano.
1. Slide 1: "The whole of SEO on one map. Seven branches. One question at every step." (sfondo: la mappa di Joan Blaeu del 1664).
2. Slide 2, "The map": "Seven branches. 44 questions." I rami: Keyword Research, On-Page SEO, Technical SEO, Content Creation, Off-Page SEO, Analytics and Monitoring, AI Search.
3. Slide 3, Keyword Research:
   - Understand Your Audience: "What problem are they trying to solve, not what words do they type?"
   - Find Seed Keywords: "What would a customer call this if they had never heard our jargon?"
   - Use Keyword Tools: "Which one tool are we using? Never compare difficulty across tools: it is a vendor score." (KD 82 vs KD 0: "our own check of one keyword on both tools, 2026")
   - Analyse Search Intent: "Informational, navigational or transactional? Which one is this, and does our page match it?"
   - Check Keyword Metrics: "Volume, difficulty, CPC, trend. Which of these actually changes our decision?"
   - Select and Organise: "Does this keyword deserve its own page, or is it a section of one?"
4. Slide 4, On-Page SEO:
   - Keyword Optimisation: "Does the page title match how people ask the question?"
   - Title Tag Optimisation: "…Is ours close?" (al dato Ahrefs 0.602 vs 0.484)
   - Meta Description: "Would this make someone choose us over the result above?"
   - Content Optimisation: "How many unique data points does this page carry that the pages above it do not?"
5. Slide 5, Technical SEO:
   - Website Speed: "Is the thing a visitor came for visible before anything else loads?"
   - Mobile-Friendliness: "Does it work on a phone, on mobile data, one-handed?"
   - XML Sitemap and Robots: "Does the sitemap list only pages we would be happy to rank?"
   - Structured Data: "Google's own rule: … If it only exists in the code, it does not count."
   - Fix Technical Issues: "Which broken thing is costing us the most, and how would we know?"
6. Slide 6, Content Creation:
   - Plan Your Content: "Does anyone actually search for this, or do we just want to write it?"
   - Optimise for SEO: "Does our intro state something, or warm up?"
7. Slide 7, Off-Page SEO:
   - Guest Blogging: "Are we publishing where our buyers read, or where links are cheap?"
   - Social Media: "Social is distribution and brand. Who is seeing us there?"
   - Community Outreach: "Who recommends us when we are not in the room?"
8. Slide 8, Analytics and Monitoring:
   - Track Keyword Rankings: "Has the baseline moved, or has the ruler?"
   - Analyse User Behaviour: "Are people finding the bit they came for?"
   - Measure Goal Conversions: "Forms, calls, purchases. Are we counting leads, or leads that became money?"
9. Slide 9, AI Search:
   - Is AI taking our traffic?: dopo i dati Shopify, "Both grew."
   - Do we need AI markup?: "AI Overviews and AI Mode run on Search's core ranking systems."
   - Fonte dei dati su dove legge l'AI (44% / 53%): Kevin Indig and Gauge, Feb 2026.
10. Slide 10: vuota (solo sfondo scuro).
- Post: https://www.instagram.com/p/Dfbj4UvE3pX/

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal video (@didof.dev)
Riguarda la sezione "Dati strutturati JSON-LD" più sopra.
- Articolo esatto: `didof.dev/en/blog/json-ld-structured-data/` (titolo della scheda: "JSON-LD Structured Data for...").
- Quali campi di `BlogPosting` contano, secondo l'articolo:
  - **Obbligatori per i rich results**: `headline` (titolo dell'articolo), `datePublished` (formato ISO 8601), `author` (`Person` o `Organization` con almeno un `name`).
  - **Fortemente consigliati**: `dateModified` (segnale di freschezza: "76% of top AI-cited content was updated within 30 days"), `description` (aiuta le AI a capire di cosa parla l'articolo), `image` (abilita i rich result visivi), `url` (URL canonico).
- Le tre domande a cui rispondono Google AI Overviews, ChatGPT web search e Perplexity quando leggono la pagina:
  1. Di cosa parla? → `headline`, `description`, `@type`
  2. È affidabile? → `author`, `publisher`, `datePublished`, `dateModified`
  3. È aggiornato? → `dateModified` è il segnale più forte
- Esempio reale nei DevTools (sito velocaption.com, fatto con Astro): `<script type="application/ld+json">` con `"@type":"SoftwareApplication"` e un `"offers":{"@type":"Offer","price":59,"priceCurrency":"EUR",...,"availability":"https://schema.org/InStock"}`, più `url` e `downloadUrl`. Nella stessa pagina ci sono 4 script `ld+json`.
- Codice Astro a schermo, nell'`<head>`:
  ```astro
  {schema && (
    <BlogJsonLd
      title={title || "didof.dev"}
      description={description}
      url={canonicalURL.toString()}
      image={new URL(image, Astro.site).toString()}
      datePublished={schema.datePublished}
      dateModified={schema.dateModified}
    />
  )}
  ```
  La pagina del post (`src/pages/[locale]/blog/[...slug].astro`) passa i dati dalla content collection (`post.data.title`, `post.data.description`, `ogImage?.src`).
- Video: https://www.tiktok.com/@didof.dev/video/7638509057967426838

%% Sezione aggiunta da AI: video del 2026-12-22 %%
### Tutta la SEO in una mappa: le 5 parti (video @commercefyofc)
Mappa unica ("All of SEO in One Map", di Commercefy) con le 5 aree che fanno trovare un sito su Google e nelle AI. Il messaggio: quasi tutti i siti curano solo una o due aree, il posizionamento arriva quando lavorano tutte e cinque insieme. Utile come checklist rapida.
1. **On-Page SEO**: Title Tag Optimisation, Meta Descriptions, Header Tags (H1, H2, H3), Keyword Placement, Image Alt Text, Internal Linking, URL Structure.
2. **Off-Page SEO**: Backlink Building, Digital PR, Guest Posting, Brand Mentions, Social Signals.
3. **Technical SEO**: Site Speed (Core Web Vitals), Mobile-Friendliness, XML Sitemap & robots.txt, Canonical URLs, Schema Markup, Crawling & Indexing, HTTPS Security. Vedi anche [[speed-up the website]].
4. **Local SEO**: Google Business Profile, Local Citations, NAP Consistency (nome, indirizzo e telefono uguali ovunque), Reviews Management, Local Landing Pages. Vedi anche [[Google Business Profile]].
5. **AI Search (GEO)** (segnata "NEW"): Recommended by AI Assistants, ChatGPT Visibility, Gemini & AI Overviews, Perplexity Citations, Answer-Ready Content (AEO), Entity & Brand Signals. Vedi anche [[AIO best practices]].
- Da verificare: "Social Signals" come fattore di ranking è discusso (Google ha detto più volte che non li usa direttamente). La didascalia offre un audit SEO gratis via DM: è pubblicità dell'agenzia.
- Video: https://www.instagram.com/reel/DhDt_XPlgAa/

> [!quote]- Trascrizione
> Thank you.
>
> (Il video è senza parlato: solo la mappa a schermo, con le 5 aree evidenziate una alla volta.)

%% Sezione aggiunta da AI: video del 2026-12-24 %%
### Tutta la SEO in una pagina: le 6 aree (video @seo.with.advik)
Altra mappa riassuntiva, simile a quella sopra di @commercefyofc ma con 6 aree: in più c'è **Content** come area a sé. Va bene come checklist da scorrere prima e dopo il lancio.
1. **Content**: Keyword research, Search intent, Helpful blog posts, Updating old pages.
2. **On-page**: Title tags, Meta descriptions, Headings (H1, H2, H3), Internal links, Image alt text.
3. **Technical**: Crawling & indexing, Sitemap & robots.txt, Page speed, Mobile-friendly pages, Schema markup. Vedi anche [[speed-up the website]].
4. **Off-page**: Backlinks, Digital PR, Brand mentions, Reddit & forums.
5. **Local**: Google Business Profile, Google reviews, Local directories, Location pages. Vedi anche [[Google Business Profile]].
6. **AI search**: ChatGPT answers, Google AI Overviews, Perplexity citations, AI crawler access (cioè non bloccare i crawler delle AI nel robots.txt). Vedi anche [[AIO best practices]].
- Rispetto alla mappa di @commercefyofc le novità sono: aggiornare le pagine vecchie, Reddit e forum come canale off-page, e l'accesso dei crawler AI.
- Video: https://www.instagram.com/reel/DhUUtYPgZMg/

> [!quote]- Trascrizione
> We all go, we all go, we all go, we all go Oh, let it go, let it go, let it go We all go, we all go, we all go
>
> (Il parlato è solo la musica di sottofondo: il contenuto è la mappa a schermo, con le aree evidenziate una alla volta.)
