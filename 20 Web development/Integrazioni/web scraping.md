---
evergreen: true
---
- crawl4AI (github repo) ([[helpful github repos]])
- D4Vinci / Scrapling ([[helpful github repos]])
- Maxun
- Dify
- a custom connector to add manually copy-pasting the MCP from ultimatewebscraper.com 

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC Web]]
- [[UGT data sources]]: dati da raccogliere
- [[list of APIs]]: quando esiste già un'API

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### Firecrawl dentro Claude Code (video @dario.fontanel)
Firecrawl fa scraping di qualsiasi sito e lo porta dentro Claude Code. Si usa come skill, come MCP (vedi [[MCPs]]) o da CLI.
- Installazione come skill (a schermo): `npx -y firecrawl-cli@latest init --all --browser`
- Repo: `firecrawl/firecrawl` su GitHub, open source (licenza AGPL-3.0), circa 99k stelle; esiste anche come servizio hosted.
- Rispetto alla WebFetch nativa di Claude Code legge anche le pagine piene di JavaScript. Output in markdown pulito, JSON strutturato o screenshot.
- Secondo i benchmark del video è migliore di Apify (l'alternativa più nota) per qualità e copertura.
- Scraping solo sui siti che lo permettono: controlla termini di servizio e privacy policy.
- Da verificare: i numeri del README ("96% del web", latenza P95 3,4 s) e il confronto con Apify vengono dagli autori; con la licenza AGPL, attenzione se lo integri in un prodotto.
- Licenza (dal README a schermo): il progetto è AGPL-3.0, ma l'SDK e alcuni componenti UI sono MIT.
- Video: https://www.tiktok.com/@dario.fontanel/video/7623847516882095382

> [!quote]- Trascrizione
> Se vuoi scaricare interi siti web all'interno di Cloakode devi assolutamente usare questo tool. Sto parlando di Firecrow, un tool che ci permette di fare scraping di qualsiasi sito web. Offre un'integrazione davvero completa perché è possibile utilizzarlo tramite Skill, tramite NCP, anche tramite CLI. Quindi ad esempio per installarlo è sufficiente copiare questa riga di codice, incollarla nel nostro terminale e abbiamo fatto. Come vediamo nei benchmark di qualità e coverage è il migliore. Supera di gran lunga Appify che è probabilmente l'alternativa più conosciuta e utilizzata. E a differenza della webfetch nativa in Cloakode, Firecrow permette di fare scraping anche di tutte quelle pagine che hanno tanto codice JavaScript. Che generalmente è bloccante. In più è anche un tool open source, quindi può essere tranquillamente utilizzato a proprio piacimento. Ovviamente è bene precisare, come fanno gli autori, che lo scraping è consentito su tutti quei siti che lo permettono. E quindi bisogna sempre controllare di non violare i termini di servizio e privacy policy dei siti che vogliamo scaricare.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
- Agent Reach: CLI che fa leggere e cercare a un agente AI X, Reddit, YouTube, GitHub e altri siti senza API a pagamento. Dettagli in [[Claude skills and plugins]].

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Ultimate Web Scraper come connettore di Claude (video @zoey.scrapes)
Come usare dall'app di Claude il connettore già citato sopra (ultimatewebscraper.com).
1. In Claude: **Connectors → Add custom connector**.
2. Copia il link MCP dal sito di Ultimate Web Scraper e incollalo nel campo "MCP server URL", con il nome del connettore.
3. Apri un catalogo, copia l'URL e incollalo in Claude con il prompt: `Use Ultimate Web Scraper to extract the product data from this catalog:`
4. Claude scansiona il sito e restituisce un file con tutti i dati dei prodotti, immagini comprese (a schermo: 8.213 prodotti, colonne immagine, titolo, URL, variante, prezzo). Dalla dashboard (cloud.ultimatewebscraper.com) si esporta.
- Avviso di Anthropic nella schermata: usa solo connettori di sviluppatori di cui ti fidi. Vedi anche [[MCPs]].
- Da verificare: prezzo e limiti del servizio; il video non mostra l'URL MCP esatto.
- Video: https://www.instagram.com/reel/DeXR9rJgbdC/

> [!quote]- Trascrizione
> What the fuck? Go to Claude, click Connectors, and add custom connector. Then go to this website and copy the MCP link. Paste it here under the connector name. Now Claude has access to a web scraping tool. So then you're going to open a catalog, copy the website URL, and paste it into Claude with this prompt. Claude will then use the tool to scan the website and give you a file with all the product data, including all the images. And then of course you can export it.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
- [[helpful github repos#10 repo che sostituiscono app in abbonamento (post @hypertech, settembre)]]: Maxun (scraper no-code, siti in API o fogli di calcolo) e Browser Use (agente che usa il browser). Attenzione: nel post la descrizione da scraper è attaccata a Dify, che invece è una piattaforma per app e agenti AI.

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal video (@dario.fontanel)
Per la sezione "Firecrawl dentro Claude Code" qui sopra.
- Sul sito di Firecrawl ("Power AI agents with clean web data. The API to search, scrape, and interact with the web at scale. It's also open source.") ci sono quattro modalità: **Search**, **Scrape**, **Map**, **Crawl**. Banner: "2 Months Free — Annually".
- Accanto al comando della skill c'è il riquadro **MCP**, con la configurazione JSON (`"mcp…"`), tagliata.
- Dal README, "Why Firecrawl?": "We handle the hard stuff: rotating proxies, orchestration, rate limits, JS-blocked content" e "Agent ready: connect Firecrawl to any AI agent or MCP client with a single command".
- Video: https://www.tiktok.com/@dario.fontanel/video/7623847516882095382
