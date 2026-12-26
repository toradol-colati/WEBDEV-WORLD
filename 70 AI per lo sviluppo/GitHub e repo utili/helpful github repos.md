---
evergreen: true
---
- donnemartin / system-design-primer è una repo per il design di sistemi per milioni di utenti
- freecodecamp che è un hub unico ed interamente open source sulla qualunque
- sindresorhus / awesome è anche questa sulla qualunque
- public-apis ([[list of APIs]])
- codecrafters-io / build-your-own-x insegna in teoria a buildare una app traendo ispirazione dai servizi più famosi
- punkpeye / awesome-mcp-servers is a directory of MCP servers that let the AI do whatever (interact with browsers, databases, apis, and much more) ([[MCPs]])
- nexu-io / open-design is an open design workflow that turns AI into a design assistant ([[design with AI]])
- D4Vinci / Scrapling ([[web scraping]])
- crawl4AI ([[web scraping]])
- ripienaar / free-for-dev I didn't understand exactly wha this is but it should contain helpful tools
- AgriclDaniel / claude-seo ([[SEO best practices]])
- system design (to learn how big tech actually build)
- engineering blogs, where real companies explain how they built
- bytebytego where system design is broken down with diagrams
- EbookFoundation / free-programming-books (is a repo with them)
- codecrafters-io/build-your-own-x ( to build tech from scratch)


# for finance
[[]]

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC AI tooling]]
- [[helpful github skills]]: trucchi sugli URL
- [[repos]]: repo per Claude
- [[UGT useful github repos]]: repo per la finanza (sostituisce il link vuoto sotto "for finance")

> [!info] Contenuto duplicato
> codecrafters-io / build-your-own-x compare due volte in questa nota.

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### baidu / Unlimited-OCR (video @riccardo_belli_contarini)
Modello OCR gratuito di Baidu: trasforma documenti scansionati in testo leggibile dal computer.
- Repo: github.com/baidu/Unlimited-OCR (licenza MIT, 31.3k stelle nel frame).
- Legge tutte le pagine insieme invece di una alla volta, quindi non perde il filo su documenti lunghi (es. contratto da 40 pagine); restituisce testo pulito con le tabelle al loro posto.
- Prova gratis dalla demo su Hugging Face (trascini un PDF), oppure installazione in locale così i documenti non escono dall'azienda.
- Utile per: fatture, contratti, bilanci da PDF scansionati. Si collega a [[documents]] e a [[web scraping]] (estrazione dati).
- Da verificare: qualità reale su documenti in italiano e requisiti hardware per l'uso locale.
- Video: https://www.instagram.com/reel/DgFHeR9gPkf/

> [!quote]- Trascrizione
> Il lavoro più noioso del mondo l'ha appena automatizzato la Cina, gratis. Si chiama Unlimited OCR, è un modello gratis di Baidu, che è praticamente il Google della Cina, e ha più di 31.000 stelle su GitHub. Un OCR prende un documento scansionato e lo trasforma in testo che il computer può leggere. Molti OCR lavorano pagina per pagina per poi perdere il filo a metà documento. Questo legge tutte le pagine insieme, anche se sono 40 pagine di contratto, e ti ridà il testo pulito con le tabelle al suo posto. Lo puoi provare gratis dalla demo di Hugging Face, ti basta trascinare dentro un PDF, oppure lo installi sul tuo computer, così i documenti non escono dall'azienda. Vuoi provarlo? Commenta OCR qui sotto e ti manda il link.

%% Sezione aggiunta da AI: video del 2026-12-16 %%
- [[Claude (strumenti)]]: PhoneBox, app open source che usa un vecchio Android come pannello di controllo (notifiche e permessi di Claude Code)

%% Sezione aggiunta da AI: video del 2026-12-17 %%
- [[AI for cybersecurity]]: 12 repo GitHub per la sicurezza delle app (Strix, Trivy, Semgrep, TruffleHog…)

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Unlimited-OCR, secondo video (video @kayvon.ai)
Stesso modello della sezione sopra (baidu / Unlimited-OCR). Dettagli in più dalla descrizione:
- 3 miliardi di parametri, contesto da 32K, decine di pagine in un solo passaggio; 93% sul benchmark OmniDocBench.
- Mantiene formule e ordine di lettura (es. bilanci scansionati).
- In locale: si installa con Python e si lancia un file (nel repo c'è `infer.py`), oppure si elabora una cartella intera di PDF con lo script incluso.
- Per una pipeline RAG o una ricerca documentale si può usare come server vLLM, al posto di tutta la pre-elaborazione dei PDF. Vedi [[Knowledge base personale per agenti AI]].
- Da verificare: qui dice "27.000+ stelle", il video precedente ne mostrava 31,3k; i numeri del benchmark sono del creator.
- Video: https://www.instagram.com/reel/DehD9WBq0Qb/

> [!quote]- Trascrizione
> The most boring job on earth just got automated by China for free. It's called unlimited OCR. It comes from Baidu, which is basically the Google of China. And it's tiny enough to run on your own computer. An OCR tool takes a scanned document and turns it into text your computer can actually work with. And every other OCR tool chops your document into pages and loses the thread somewhere in the middle. This one reads the whole thing at once. So you can drop in a 40-page contract and get clean, structured text back with every table exactly where it should be. Feed it a scanned financial report and it even keeps the formulas in the reading order intact. And if you're building a rag pipeline or a document search tool, you can delete the messy preprocessing stack you built just to handle the PDFs. It also runs entirely locally so your documents don't leave your system and it's MIT licensed and free for commercial use. Follow me then comment OCR and I'll send you the link.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
- [[Knowledge base personale per agenti AI]]: RAG-Anything, sistema RAG multimodale open source basato su LightRAG

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 6 repo GitHub da trasformare in servizi per i clienti (carosello @jackroberts___)
Idea: il cliente non vuole un link GitHub, vuole il risultato. Prendi un repo gratis, provalo su un piccolo campione, controlla ogni output, annota quanto costa farlo girare, poi vendi il risultato e non il codice ("nessuno paga la farina, pagano il pane"). Vedi [[selling]].
- **Claude Ads**: dai dati delle campagne a un audit con piano d'azione (comandi `/ads audit`, `/ads google`, `/ads meta`, `/ads budget`, `/ads creative`, `/ads plan`, `/ads competitor`). Già in [[ads AIs]].
- **FinceptTerminal** (32.3k stelle a schermo): workspace di ricerca di mercato con i feed che servono. Già in [[UGT data sources]].
- **Vibe-Trading** (35k): esplorare una strategia con ricerca e backtest prima dell'esecuzione live. Vedi [[UGT useful project ideas]].
- **camofox-browser**: "anti-detection browser server for AI agents, powered by Camoufox"; dà a un agente un browser per ricerche web ripetibili. Vedi [[web scraping]].
- **HyperFrames** (59.4k): scrivi un video in HTML e lo renderizzi in MP4. Già in [[Claude skills and plugins]].
- **Open Generative AI**: flussi immagine, video e voce in un solo workspace (nello screenshot: Nano Banana, Flux Dev, Flux Kontext, HiDream).
- Da verificare: link e note di setup solo a chi commenta "GIT"; owner dei repo non mostrati; le stelle sono quelle a schermo.
- Post: https://www.instagram.com/p/DeZZz9-Fgx9/

> [!quote]- Testo delle slide
> 6 GitHub repos to build useful services. Start with a deliverable your client actually needs. (hyperframes 59.4k, Vibe-Trading 35k, FinceptTerminal 32.3k)
> 02 Claude Ads: Turn campaign data into an audit and action plan. (The Paid-Ads Operating System: /ads audit, /ads google, /ads meta, /ads budget, /ads creative, /ads plan <type>, /ads competitor)
> 03 Fincept Terminal: Build a market research workspace around the feeds you need.
> 04 Vibe Trading: Explore a strategy with research and backtests before live execution.
> 05 Camofox Browser: Give an agent browser access for repeatable web research. (camofox-browser: Anti-detection browser server for AI agents, powered by Camoufox)
> 06 HyperFrames: Write a video as HTML, then render it to MP4.
> 07 Open Generative AI: Bring image, video and voice workflows into one workspace.
> 08 Comment "GIT" and I'll send the repo links and setup guide over. 6 repos: official links, setup notes, what to test first.
> Didascalia: Free repos are everywhere. The money is in the service around them. Clients don't want a GitHub link. They want the deliverable. An ad audit with an action plan. A market research workspace. A strategy tested on historical data first. A video template they can reuse every week. Each one starts as a free repo. Like buying flour. Nobody pays for flour. They pay for the bread. Pick one repo. Run it on a small sample. Check every output yourself. Write down what it costs to run. Then sell the outcome, not the code.

%% Sezione aggiunta da AI: post del 2026-12-17 %%
- [[Providers]]: 6 repo open-source (Openship, Polar, PocketBase, Appwrite, Screenize, DeepDiagram)

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 10 repo GitHub che ogni developer dovrebbe conoscere (video @algorithmswithpeter)
Build Your Own X, Awesome, Public APIs, freeCodeCamp, Free Programming Books e System Design Primer sono già in cima alla nota. Nuovi:
- **Developer Roadmap** (~360k stelle): roadmap visive per frontend, backend, DevOps, machine learning, data science; dicono cosa imparare e in che ordine (es. frontend: Internet → HTML → CSS → JavaScript → version control → package manager...).
- **Coding Interview University** (~360k stelle): piano di studio completo di informatica per i colloqui tecnici: strutture dati, algoritmi, fondamenti, problem solving.
- **Awesome Python** (~300k stelle): raccolta di framework, librerie, software e tutorial Python.
- **Project Based Learning** (~280k stelle): idee di progetti e tutorial in vari linguaggi, per imparare costruendo invece di guardare tutorial.
- Consiglio: non limitarti a mettere la stella, scegline uno e costruisci qualcosa.
- Da verificare: numeri di stelle del creator; nomi esatti dei repo (owner) non mostrati nel video.
- Video: https://www.instagram.com/reel/DdzOasRCJ9h/

> [!quote]- Trascrizione
> 10 GitHub repositories that will make development way easier. Number one, build your own X. This repository has around 550,000 stars. It contains step-by-step tutorials for building technologies from scratch, including databases, operating systems, web servers, programming languages, and more. It's great when you want to understand how technology actually works under the hood. Number two, awesome. With around 510,000 stars, this is basically a directory of curated resources. You can find awesome lists for Python, JavaScript, machine learning, DevOps, security, databases, and almost any technology you can think of. Number three, public APIs. This repository has around 480,000 stars and contains a huge collection of public APIs organized by category. It's extremely useful when you need an API for a project, prototype, or portfolio application. Number four, free code camp. With more than 450,000 stars, this repository contains a massive open-source learning platform covering web development, JavaScript, Python, databases, machine learning, and more. It's useful when you want structured learning combined with practical projects. Number five, free programming books. This repository has nearly 400,000 stars and is a huge collection of free programming books and learning resources. You can find resources for programming languages, computer science, web development, data science, and many other topics. Number six, system design primer. With more than 370,000 stars, this repository teaches system design concepts such as scalability, caching, databases, load balancing, cues, and distributed systems. It's especially useful when preparing for system design interviews. Number seven, developer roadmap. This repository has more than 360,000 stars and provides visual learning roadmaps for front-end, back-end, DevOps, machine learning, data science, and many other career paths. It helps you understand what to learn and in what order. Number eight, coding interview university. With more than 360,000 stars, this is a complete computer science study plan focused heavily on technical interview preparation. It covers data structures, algorithms, computer science fundamentals, and problem solving. Number nine, awesome Python. This repository has more than 300,000 stars and is a massive collection of Python frameworks, libraries, software, tutorials, and useful resources. If you work with Python, this can save you hours of searching. Number 10, project-based learning. This repository has more than 280,000 stars and collects project ideas and tutorials across different programming languages and technologies. Instead of only watching tutorials, you can use it to find projects and actually build things. And here's the important part. Don't just star these repositories and forget about them. Use build-your-own-ex to understand how things work. Awesome. And public APIs to discover resources. Free code camp and free programming books to learn. Develop a roadmap to plan your path. System design primer to understand scalable systems. Coding interview university to prepare for interviews. Awesome Python to discover Python tools. And project-based learning to actually build. These repositories can turn GitHub from a place where you store code into a computer.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Free Programming Books (video @algorithmswithpeter)
Il repo EbookFoundation / free-programming-books, già in cima alla nota.
- Migliaia di libri, PDF, libri online, corsi, documentazione e tutorial gratuiti, organizzati per linguaggio e per argomento: AI, Python, JavaScript, C++, Rust, web development, Linux, algoritmi, cybersecurity, DevOps, machine learning, system design.
- Gratuito, open source e mantenuto dalla community.
- Libri visti a schermo: "An Introduction to Programming in Go" (Caleb Doxsey), "Learn Python the Hard Way", "Thinking in Java" (Bruce Eckel), "Producing Open Source Software" (Karl Fogel), "Apprenticeship Patterns", "97 Things Every Programmer Should Know".
- Da verificare: a schermo compaiono anche "Programming Books distilled into rules for AI agents" (AGENTS.md rules/skills per Codex, Cursor e Claude Code) e "All Icons and Photos download from Git", ma il video non dice nomi né link (solo "Link available in Broadcast Channel").
- Video: https://www.instagram.com/reel/DasrkDUyWPH/

> [!quote]- Trascrizione
> Peter, how are people out here mastering AI, cybersecurity, Linux, and system design without paying a single dollar? Because GitHub has a repo called Free Programming Books, and it's basically a free developer library for the entire internet. Wait, actual books? Thousands of them. Programming, AI, web development, Linux, algorithms, cybersecurity, DevOps, pretty much every tech topic imaginable. Ah yes, humanity finally uploaded college tuition onto GitHub. So these are like PDFs? PDFs, online books, courses, documentation, tutorials, all organized by language and topic. That actually sounds insanely useful. It's one of the biggest educational repos on GitHub. Developers use it to learn Python, JavaScript, C++, Rust, machine learning, everything. Incredible. Years of university debt, defeated by bullet points and hyperlinks. And it's really free? Completely free and open source. Community maintained too.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Risorse per imparare il system design (video @livmanish)
È la fonte delle righe "system design", "engineering blogs" e "bytebytego" più sopra.
- **System Design** ("learn how big tech actually builds"): nel video si vede il README di `donnemartin/system-design-primer`, con le flashcard Anki per i colloqui di system design.
- **ByteByteGo**: system design spiegato con diagrammi.
- Il punto 2 non si vede nei frame (probabilmente gli engineering blog delle aziende, come nella riga sopra).
- Da verificare: i link sono solo su commento "code".
- Video: https://www.instagram.com/reel/DdLhoRmzd0C/

> [!quote]- Trascrizione
> Okay
> (quasi senza parlato: il contenuto è nel testo a schermo)

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 10 repo open source che sostituiscono software a pagamento (post @hypertech)
freeCodeCamp, awesome e public-apis sono già sopra. Le altre sette:
- **TensorFlow**: framework completo di machine learning per costruire e addestrare modelli.
- **Plausible**: analytics open source, senza cookie e attento alla privacy, alternativa a Google Analytics; si può fare self-hosting. Vedi [[Google Analytics]].
- **AppFlowy**: alternativa open source a Notion (licenza AGPL), self-hosting per utenti illimitati.
- **Penpot**: alternativa open source a Figma (MPL-2.0), self-hosting gratuito. Vedi [[MOC Design]].
- **n8n**: automazioni tra centinaia di app (1500+ integrazioni), self-hosting con esecuzioni illimitate.
- **Cal.diy**: edizione community di Cal.com per lo scheduling. Il README avverte che è solo per uso personale, non per la produzione: per uso commerciale serve Cal.com. Vedi [[booking]].
- **Bitwarden**: password manager open source. Vedi [[zero-knowledge passwords]].
- Da verificare: i prezzi dei software a pagamento (Notion 20 $/utente/mese, Figma 45 $/editor/mese, Calendly 16 $/utente/mese, Google Analytics 360 a 150.000 $/anno: GA4 standard è gratis); "1.400+ API in 50 categorie" di public-apis; n8n è "fair-code", non open source in senso stretto.
- Post: https://www.instagram.com/p/DdYdMA2lUTK/

> [!quote]- Testo delle slide
> 1. 10 OPEN-SOURCE GITHUB REPOS SO POWERFUL, THEY FEEL ILLEGAL. THEY'RE REPLACING BILLION-DOLLAR SOFTWARE
> 2. FREECODECAMP — freeCodeCamp.org's open-source codebase and curriculum. Offers 9,000+ free tutorials and 11 core certifications, covering web development, Python, machine learning, and more. Provides an open-source learning platform where users can learn, build projects, and contribute code.
> 3. AWESOME — Curates community-made lists of the best resources, tools, apps, websites, and more across countless topics. Covers everything from programming and companies to books, movies, events, and templates.
> 4. PUBLIC-APIS — Lists 1,400+ free APIs across 50 categories for developers to use in web and software projects. Includes APIs for finance, animals, photography, image editing, and many other use cases.
> 5. TENSORFLOW — Provides a complete machine-learning framework with tools and libraries for building and training AI models. Includes installation guides, learning resources, courses, and support for community contributions.
> 6. PLAUSIBLE — A privacy-first alternative to Google Analytics. Skip the $150K/year Google Analytics 360. Self-host Plausible for free.
> 7. APPFLOWY — A free, open-source alternative to Notion. Notion costs $20/user/month. AppFlowy lets you run unlimited users on your own server for free.
> 8. PENPOT — An open-source alternativeb to Figma. Figma costs $45/editor/month. Penpot offers similar features, can be self-hosted, and is free forever.
> 9. N8N — Automate workflows across hundreds of apps. Get full flexibility and complete ownership. Self-host it and run unlimited executions for free.
> 10. CAL.DIY — A free alternative to expensive scheduling tools. Skip Calendly's $16/user/month Teams plan. Cal.com gives you a free, open-source option.
> 11. BITWARDEN — Why pay $8/user/month for a password manager? Bitwarden is open-source, free, and built for unlimited password storage.
> 12. YOU WON'T SEE THIS PAGE AGAIN. FOLLOW BEFORE IT DISAPPEARS FROM YOUR FEED
>
> Didascalia: "10 GitHub repositories that feel almost illegal to know about. 🤯 Some open-source projects are so powerful that they can replace tools people pay hundreds or even thousands of dollars for. From AI and automation to design, development, analytics, and productivity, these repositories give creators, developers, and builders access to serious capabilities without the usual paywalls. That is the real power of open source. A single repository can now provide features that once required expensive software, larger teams, or complicated technical setups. These 10 repos show just how quickly software is evolving and how much powerful technology is becoming accessible to anyone willing to learn and use it."

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### 10 repo GitHub con 1,8M+ stelle (post @get2ai)
Probabile fonte di diverse righe in cima alla nota: public-apis, punkpeye / awesome-mcp-servers, nexu-io / open-design, sindresorhus / awesome, D4Vinci / Scrapling e ripienaar / free-for-dev ci sono già. Cosa aggiunge il post:
- **free-for-dev** (ripienaar/free-for-dev): raccolta di strumenti e servizi per sviluppatori con piani gratuiti permanenti, non prove a tempo. Risponde al dubbio scritto sopra. Vedi [[Providers]].
- **open-design**: nel README si presenta come "the open-source Claude Design alternative".
- **Scrapling**: framework di scraping con anti-bot e bypass di Cloudflare integrati.
- **Awesome LLM Apps** (github.com/Shubhamsaboo/awesome-llm-apps): 100+ agenti AI e app RAG pronte, con il codice completo, da studiare o da usare come base. Vedi [[Struttura di un progetto RAG]].
- **Ollama** (github.com/ollama/ollama): fa girare in locale modelli come Llama, Mistral e DeepSeek, senza costi API né limiti d'uso.
- **Langflow** (github.com/langflow-ai/langflow): costruisci agenti e workflow RAG in modo visuale (drag-and-drop) e li pubblichi come API o server MCP.
- **OpenHands** (github.com/All-Hands-AI/OpenHands): agente di coding autonomo che scrive codice, lancia i test e fa debug; nel README "Agent Canvas", pannello self-hosted per agenti come Claude Code, Codex, Gemini.
- Da verificare: stelle a schermo (public-apis 456K, awesome-mcp-servers 92K, open-design 85K, awesome-llm-apps 132K, awesome 495K, Scrapling 73.6K, free-for-dev 132K, Ollama 178K, Langflow 153K, OpenHands 84K) e la promessa di "sostituire strumenti da 40.000 $/anno".
- Post: https://www.instagram.com/p/Dcs-8irjYBN/ (slide di @coderss_world)

> [!quote]- Testo delle slide
> 10 GITHUB REPOS WITH 1.8M+ COMBINED STARS THAT REPLACE TOOLS COSTING $40,000+/YEAR
> 1/ Public APIs ⭐456K: 1,400+ free APIs covering 50+ categories, from weather and finance to games and images. Repo: https://github.com/public-apis/public-apis
> 2/ Awesome MCP Servers ⭐92K: A huge directory of MCP servers that let AI agents interact with browsers, databases, APIs, and much more. Repo: https://github.com/punkpeye/awesome-mcp-servers
> 3/ Open Design ⭐85K: An open-source design workflow that turns your coding agent into a powerful design assistant. Repo: https://github.com/nexu-io/open-design
> 4/ Awesome LLM Apps ⭐132K: 100+ ready-to-use AI agents and RAG applications with complete source code to learn from or build upon. Repo: https://github.com/Shubhamsaboo/awesome-llm-apps
> 5/ Awesome ⭐495K: The ultimate collection of curated resources. If you're looking for something, there's a good chance you'll find it here. Repo: https://github.com/sindresorhus/awesome
> 6/ Scrapling ⭐73.6K: A powerful web-scraping framework with built-in anti-bot and Cloudflare bypass capabilities. Repo: https://github.com/D4Vinci/Scrapling
> 7/ Free-for-dev ⭐132K: A massive collection of developer tools and services offering permanent free tiers. No trial countdowns. Repo: https://github.com/ripienaar/free-for-dev
> 8/ Ollama ⭐178K: Run models like Llama, Mistral, and DeepSeek directly on your machine. No API fees or usage limits. Repo: https://github.com/ollama/ollama
> 9/ Langflow ⭐153K: Build AI agents and RAG workflows visually with drag-and-drop components, then deploy them as APIs or MCP servers. Repo: https://github.com/langflow-ai/langflow
> 10/ OpenHands ⭐84K: An autonomous coding agent that can write code, run tests, debug, and work through development tasks. Repo: https://github.com/All-Hands-AI/OpenHands
>
> Didascalia: 10 GitHub repositories with 1.8M+ combined stars that can replace or reduce the need for expensive software costing thousands every year. From running AI models locally to building agents, automating workflows, finding free APIs, scraping the web, discovering developer tools, and accessing huge collections of open-source resources, these repos cover an insane amount of ground.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### 10 repo che sostituiscono app in abbonamento (post @hypertech, settembre)
Secondo carosello di @hypertech, diverso da quello sopra. Le slide 01 e 09 sono uscite nere nello screenshot: si leggono 8 repo su 10.
- **OpenHands** (81.2K): dai un compito di coding a un agente e lui scrive codice, esegue comandi e naviga sul web da solo. Anche nella sezione @get2ai sopra.
- **Maxun** (16.7K): scraping di qualsiasi sito senza codice; punti e clicchi, lui costruisce lo scraper e trasforma il sito in API o fogli di calcolo. Vedi [[web scraping]].
- **Open WebUI** (140K): interfaccia tipo ChatGPT sul tuo computer, con Ollama o qualsiasi modello compatibile OpenAI; può funzionare tutto offline, i dati non escono dal dispositivo.
- **Browser Use** (83.5K): un agente AI che usa il browser al posto tuo: compila form, fa acquisti, prenotazioni o scraping su richiesta. Vedi [[web scraping]].
- **Langflow** (194K): workflow AI con drag-and-drop, agenti e pipeline RAG, esportabili come API Python. Anche nella sezione @get2ai sopra.
- **Supabase** (102K): database Postgres in pochi secondi, con autenticazione, storage e API real-time; alternativa open source a Firebase. Vedi [[Providers]] e [[Database]].
- **Stirling PDF** (80K): oltre 50 strumenti PDF (unire, dividere, firmare, OCR) sul tuo computer o server; i file non vanno su siti esterni.
- **Dify** (143.8K): nel README "Build Production-ready Agentic AI Solutions" (dify.ai).
- Da verificare: il testo della slide di Dify ("converte qualsiasi sito in dati puliti per l'LLM, gestisce le pagine piene di JavaScript") descrive uno scraper, non Dify: probabilmente un errore del post (sembra la descrizione di Firecrawl o Crawl4AI). Stelle a schermo non controllate; le due slide mancanti.
- Post: https://www.instagram.com/p/DdUI4inkfVs/

> [!quote]- Testo delle slide
> 1. THESE GITHUB PROJECTS ARE SHAKING UP THE WORLD OF SUBSCRIPTION APPS
> 2. (slide nera nello screenshot)
> 3. 02. OPENHANDS 81.2K: Assign a coding task to an AI agent and step away. It writes code, executes commands, and browses the web autonomously. An autonomous developer that actually ships your projects.
> 4. 03. MAXUN 16.7K: Scrape any website with no coding, just a few clicks. Point and select, and it builds the scraper for you. Automatically converts websites into APIs and spreadsheets.
> 5. 04. OPEN WEB UI 140K: Run a ChatGPT-style interface directly on your own machine. Integrate Ollama or any OpenAI-compatible model. Fully offline, no data leaves your device.
> 6. 05. BROWSER USE 83.5K: Command an AI agent to navigate and use any website for you. It can fill forms, shop, make bookings, or scrape data on demand. Let your computer handle all the boring tasks automatically.
> 7. 06. LANGFLOW 194K: Create AI workflows with drag-and-drop, no coding required. Visually build agents and RAG pipelines. Export the entire workflow as a Python API.
> 8. 07. SUPABASE 102K: Launch a Postgres database in seconds. Access authentication, storage, and real-time APIs for free. The open-source alternative to Firebase that many have switched to.
> 9. 08. STIRLING PDF 80K: Merge, split, sign, and OCR PDFs entirely on your own machine. Includes over 50 PDF tools and runs on your own server. Your files stay local and are never uploaded to third-party websites.
> 10. (slide nera nello screenshot)
> 11. 10. DIFY 143.8K: Convert any website into clean data ready for your LLM. Produces outputs that can be fed directly into AI models. Handles JavaScript-heavy pages that most scrapers struggle with.
> 12. YOU WON'T SEE THIS PAGE AGAIN. FOLLOW BEFORE IT DISAPPEARS FROM YOUR FEED
>
> Didascalia: "10 GitHub repositories are replacing costly paid software. Open-source software is advancing faster than ever, with developers building free alternatives to tools that can normally cost hundreds or even thousands of dollars each year. These projects cover everything from AI assistants and automation to design, programming, research, and productivity. The biggest benefit isn't only saving money. Many open-source tools also offer more control, deeper customization, and the freedom to use powerful software without being tied to another monthly subscription."

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Top 5 repo GitHub per programmatori (video @alessandrocalista.it)
Fonte delle prime righe della nota (system-design-primer, freeCodeCamp, awesome, public-apis, build-your-own-x). La classifica:
5. **donnemartin/system-design-primer**: progettare sistemi per milioni di utenti; serve per diventare ingegnere software di alto livello (anche per i colloqui di system design).
4. **freeCodeCamp**: hub open source per imparare a programmare da zero.
3. **public-apis/public-apis**: lista di API gratuite per i progetti personali.
2. **sindresorhus/awesome**: "elenco di elenchi", circa mezzo milione di stelle; liste su sicurezza, media, database, gaming, programmazione e altro.
1. **codecrafters-io/build-your-own-x**: solo file Markdown; guide passo passo per ricostruire da zero servizi famosi (es. il tuo Docker).
- Battuta finale: su GitHub la stella è solo un segnalibro per cose che non leggeremo mai.
- Video: https://www.instagram.com/reel/DdelJJOirx6/

> [!quote]- Trascrizione
> Ecco la top 5 repository GitHub che ogni programmatore dovrebbe conoscere e la numero 1 non ha nemmeno una riga di codice. Al posto numero 5 troviamo System Design Primer, una repository che ci insegna a progettare sistemi per milioni di utenti ed è essenziale per chi vuole diventare un ingegnere software di alto livello. Al quarto posto invece troviamo FreeCodeCamp che è un hub unico e interamente open source dove si può imparare a programmare partendo da zero. Entrando invece in classifica troviamo Public APIs, è una lista definitiva di API gratuite per i tuoi progetti personali quindi se vuoi fare qualcosina ti permette appunto di gestire tutte quante le tue richieste API in modo molto semplice. Al secondo posto troviamo Awesome che è un elenco di elenchi e ha mezzo milione di stelle e le pull request disattivate per quanto ne ha. Infatti le liste trattano appunto di qualsiasi cosa che ci può interessare come sicurezza, media, database, gaming, programmazione e chi più ne ha più ne metta. Come vincitore invece abbiamo Build Your Own X. Fatto solamente di file markdown ti insegna e ti guida passo passo a creare la tua app da zero per rendere ispirazione dai servizi più famosi. Per esempio pensiamo a Docker, come costruire il tuo Docker. E ammettiamolo inoltre su GitHub la stella è solo un segnalibro per cose che non leggeremo mai. Quante di queste avevi già nei preferiti? Scrivilo nei commenti, salva il video prima di perderlo nei meandri del feed e seguimi. E noi ci vediamo al prossimo video. Ciao! Ciao!

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### 9 repo gratis al posto di 3.570 $/anno di SaaS (video @cooper.simson)
Video di 13 secondi senza parlato: nei frame salvati si leggono solo 2 schede su 9.
- **openproject** (n. 4, project management): diagrammi di Gantt, board Kanban e Scrum, time tracking incluso. Sostituisce Asana (risparmio 13,49 $/mese). Già citato in [[project management]].
- **cap** (n. 7, registrazione schermo): link condivisibili anche nel piano gratuito, video fino a 5 minuti nel piano gratuito, nessun limite al numero di video. Sostituisce Loom (risparmio 18 $/mese).
- Da verificare: le altre 7 repo e la guida di installazione sono solo su commento "REPOS"; prezzi dei SaaS del creator.
- Video: https://www.instagram.com/reel/Ddx-cbVNEva/

> [!quote]- Testo a schermo
> 9 FREE Git Repos That Replace $3,570/yr In SaaS Tools
> 04 · Free · open source · Project Management · openproject · Gantt charts: yes · Kanban and Scrum boards: yes · Time tracking: included · Replaces Asana · Saves $13.49/mo
> 07 · Free · open source · Screen Recording · cap · Shareable links on free: yes · Length on free tier: 5 minutes · Lifetime video cap: none · Replaces Loom · Saves $18/mo
> Comment REPOS for the full setup guide
> (Trascrizione: solo musica)

%% Sezione aggiunta da AI: post del 2026-12-18 %%
### 10 alternative open source per lo stack di una startup (post @startupgeeks_ita)
Carosello in italiano del 2026-09-05. Lo stack di tool (hosting, database, PDF, automazioni, assistenti AI) costa facilmente 500-1.500 € al mese; su GitHub ci sono alternative mature. Sono quasi gli stessi 10 del secondo carosello di @hypertech qui sopra, e completano le due slide che lì mancavano:
1. **Coolify**: metti online l'app senza pagare un cloud ogni mese; fa quello che fanno Heroku o Vercel ma sul tuo spazio (self-hosting). *Nuovo in questa nota*, già in [[Providers]].
2. **OpenHands**: programmatore AI a cui affidi un compito; scrive il codice, lo prova, lo sistema.
3. **Maxun**: raccogli dati da qualsiasi sito senza programmare e li trasforma in un foglio di calcolo. Vedi [[web scraping]].
4. **Open WebUI**: un ChatGPT tutto tuo sul computer, anche offline.
5. **Browser Use**: dici a un'AI cosa fare sul web (compilare moduli, prenotare, raccogliere informazioni) e lo fa lei.
6. **Langflow**: assistente AI costruito trascinando blocchi, senza codice.
7. **Supabase**: account utenti, dati e file dell'app, pronti e gratis.
8. **Stirling PDF**: oltre 50 strumenti PDF (unire, dividere, firmare, comprimere) sul tuo computer.
9. **Crawl4AI**: trasforma interi siti in dati ordinati da dare a un'AI. Già in cima alla nota.
10. **Dify**: crea e lancia la tua app AI (assistenti e automazioni) su un'unica piattaforma installabile da te.
- Da verificare: nella slide di Maxun l'immagine dice "The AI-native Backend Platform", che non corrisponde alla descrizione da scraper; gli altri 10 repo sono solo su commento "GITHUB".
- Post: https://www.instagram.com/p/Dc6HlGkjAJH/

> [!quote]- Testo delle slide
> Cos'è GitHub? GitHub è la più grande libreria pubblica di codice al mondo. Milioni di sviluppatori ci caricano progetti, spesso completi e funzionanti, che chiunque può scaricare e usare gratis. Molti di questi progetti sono cloni open source di software famosi. Fanno esattamente quello che fanno Notion, Zapier o Figma, ma senza costi di abbonamento.
> Nei primi mesi di una startup ogni euro conta. Lo stack di tool che serve per lavorare può facilmente costare oltre 1000€ al mese. Su GitHub esistono alternative gratuite a quasi tutti. Ecco 10 che vale la pena conoscere.
> 1. Coolify: Metti online la tua app senza pagare un servizio cloud ogni mese. Fa quello che fanno Heroku o Vercel, ma gira su un tuo spazio: la tua app resta online e i costi non ti esplodono man mano che cresci.
> 2. OpenHands: Un programmatore AI a cui affidi un compito e ci pensa lui. Gli dici cosa ti serve e scrive il codice, prova, sistema. Utile quando hai un'idea da validare ma non un developer sottomano.
> 3. Maxun: Raccogli dati da qualsiasi sito senza saper programmare. Clicchi le informazioni che ti servono e lui te le trasforma in un foglio di calcolo ordinato. Perfetto per analisi di mercato o liste di potenziali clienti.
> 4. Open WebUI: Un ChatGPT tutto tuo, sul tuo computer. Ci colleghi i modelli AI che vuoi e funziona anche offline. Quello che ci scrivi resta sulla tua macchina, non finisce su server altrui.
> 5. Browser Use: Dici a un'AI cosa fare sul web e lo fa al posto tuo. Compila moduli, prenota, raccoglie informazioni da sola. Tutto il lavoro ripetitivo che ti ruba ore, sbrigato in automatico.
> 6. Langflow: Costruisci il tuo assistente AI trascinando blocchi, senza codice. Colleghi i pezzi come uno schema e crei un'AI che risponde ai clienti o lavora sui tuoi documenti. Zero righe di programmazione.
> 7. Supabase: Tutta la parte "dietro le quinte" della tua app, pronta e gratis. Gestisce gli account degli utenti, i loro dati e i loro file: la base tecnica che di solito costa tempo e sviluppatori, qui è già pronta.
> 8. Stirling PDF: Oltre 50 strumenti per i PDF, senza siti a pagamento. Unisci, dividi, firma, comprimi: tutto sul tuo computer. E i tuoi documenti (contratti, fatture) non finiscono caricati su siti di cui non sai niente.
> 9. Crawl4AI: Trasforma interi siti in dati ordinati da dare alla tua AI. Raccoglie i contenuti del web e te li restituisce puliti, pronti da usare. La materia prima per far lavorare un'AI sui dati del tuo settore.
> 10. Dify: Crea e lancia la tua app AI da un'unica piattaforma. Metti insieme assistenti e automazioni senza incastrare mille strumenti diversi. La installi sul tuo spazio e i dati restano tuoi.
> Questi erano 10. Abbiamo raccolto in un documento altri 10 repository altrettanto utili, con cui puoi smettere di pagare abbonamenti che non ti servono. Commenta GITHUB e ti inviamo la lista in DM.
> Didascalia: "Nei primi mesi di una startup lo stack di tool costa più del previsto. Hosting, database, gestione dei PDF, automazioni, assistenti AI: sommando gli abbonamenti si arriva facilmente a 500-1.500€ al mese, prima ancora di aver assunto qualcuno. [...] Non sono compromessi al ribasso, ma progetti maturi, mantenuti da community attive, usati anche da aziende enterprise."

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### 10 repo GitHub "che sembrano illegali" (video @startupgeeks_ita)
Tabella a schermo (nome, cosa sostituisce, risparmio dichiarato). Sei voci sono le stesse del post di @hypertech qui sopra, Ollama è già nel vault; nuove sono **yt-dlp**, **Fooocus** e **Whisper**.
- **yt-dlp**: YouTube Premium (14 €/mese).
- **Ollama**: API OpenAI (fino a 500 €/mese).
- **Fooocus**: Midjourney (30 €/mese). Generatore di immagini open source.
- **Whisper**: Otter, Fireflies (20 €/mese). Trascrizione audio.
- **Plausible Analytics**: Google Analytics 360 (150.000 €/anno).
- **AppFlowy**: Notion (20 €/utente/mese).
- **Penpot**: Figma (45 €/editor/mese).
- **n8n**: Zapier (600 €/mese).
- **Cal.com**: Calendly (16 €/utente/mese).
- **Bitwarden**: 1Password (8 €/utente/mese).
- Da verificare: i risparmi sono gli stessi numeri del post di @hypertech con € al posto di $; il confronto con GA 360 non ha senso, GA4 standard è gratis; usare yt-dlp al posto di YouTube Premium va contro i termini di YouTube; Ollama richiede hardware e i modelli locali non valgono quelli di OpenAI; n8n è "fair-code", non open source in senso stretto.
- Video: https://www.instagram.com/reel/Db2yztmq-6e/

> [!quote]- Trascrizione
> (solo musica; la trascrizione automatica dice "Pisa, Pisa, Pisa…")
> Testo a schermo: "10 GitHub Repository che sembrano illegali da usare – Sostituiscono software da migliaia di euro l'anno". yt-dlp | YouTube Premium | 14€/mese · Ollama | API OpenAI | fino a 500€/mese · Fooocus | Midjourney | 30€/mese · Whisper | Otter, Fireflies | 20€/mese · Plausible Analytics | Google Analytics 360 | 150.000€/anno · AppFlowy | Notion | 20€/utente/mese · Penpot | Figma | 45€/editor/mese · n8n | Zapier | 600€/mese · Cal.com | Calendly | 16€/utente/mese · Bitwarden | 1Password | 8€/utente/mese
> Didascalia: "Nei primi mesi di una startup lo stack di tool costa più del previsto. Task management, automazioni, design, analytics, gestione password: sommando gli abbonamenti si arriva facilmente a 500-1.500€ al mese, prima ancora di aver assunto qualcuno. Su GitHub esistono alternative open source a quasi tutti questi software. Alcune richiedono un minimo di setup tecnico, altre sono plug-and-play. Abbiamo raccolto 10 tra i più utili per chi sta costruendo qualcosa oggi. Non sono compromessi al ribasso, ma progetti maturi, mantenuti da community attive, usati anche da aziende enterprise. 👉 Commenta GITHUB e ti mandiamo la lista completa con i link diretti a ognuno dei repository."

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Testo completo delle slide (@get2ai / @coderss_world)
Il testo delle slide 1-11 è già nella sezione "10 repo GitHub con 1,8M+ stelle" sopra. Cosa si legge in più negli screenshot dei README:
3. **Open Design**: nel banner "The open-source Claude Design alternative", con 150 design system, 261 plugin, 21 coding agent e 14 media provider; licenza Apache-2.0.
4. **Awesome LLM Apps**: "100+ open-source AI agents, agent skills, and RAG apps. Hand-built, tested end-to-end, Apache-2.0"; funziona con Claude, Gemini, GPT, DeepSeek, Llama, Qwen e altri modelli open source; tutorial passo passo su theunwindai.com.
6. **Scrapling**: "Effortless Web Scraping for the Modern Web"; il parser impara dai cambiamenti del sito e ritrova da solo gli elementi quando la pagina cambia; sezioni Fetchers, Spiders, Proxy Rotation, CLI, MCP.
8. **Ollama**: installazione su macOS con `curl -fsSL https://ollama.com/install.sh | sh` (oppure download manuale).
9. **Langflow**: piattaforma per agenti e workflow AI, con builder visuale e server API e MCP integrati che trasformano ogni workflow in uno strumento.
12. Slide finale: pubblicità della pagina ("We share interesting content of AI news you won't ever find again"), niente di utile.
- Post: https://www.instagram.com/p/Dcs-8irjYBN/

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Testo completo delle slide (@hypertech, settembre)
Le due slide che nella sezione "10 repo che sostituiscono app in abbonamento" risultavano nere ora si leggono (nella nuova estrazione è nera invece la slide 4, Maxun, che però è già riportata sopra):
2. **01. COOLIFY 58.8K**: "Deploy any app without worrying about cloud bills. A self-hosted alternative to Heroku and Vercel. Push your code to Git, and it automatically ships and runs on your own server." Dal README a schermo: "An open-source & self-hostable Heroku / Netlify / Vercel alternative"; gestisce server, applicazioni e database sul tuo hardware, basta una connessione SSH (VPS, bare metal, Raspberry Pi); nessun vendor lock-in, le configurazioni restano sul tuo server; sito coolify.io. Vedi [[Providers]].
10. **09. CRAWL4AI 67.8K**: "Convert any website into clean data ready for your LLM. Produces outputs that can be fed directly into AI models. Handles JavaScript-heavy pages that most scrapers struggle with." Dal README: "Open-source LLM Friendly Web Crawler & Scraper", pacchetto pypi, Crawl4AI Cloud API in closed beta. Vedi [[web scraping]].
- Conferma del dubbio sopra: la slide 11 (Dify) ripete parola per parola il testo di Crawl4AI, quindi è un errore di copia del post. Dal banner: Dify è "Build Production-ready Agentic AI Solutions" (dify.ai).
- Slide 3 (OpenHands), dal README a schermo: "The self-hosted developer control center for coding agents and automations. Run OpenHands, Claude Code, Codex, Gemini, or any ACP-compatible agent across local, remote, and cloud backends."
- Post: https://www.instagram.com/p/DdUI4inkfVs/

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dalle slide (@hypertech, "so powerful they feel illegal")
Il testo delle 12 slide è già nella sezione "10 repo open source che sostituiscono software a pagamento". Negli screenshot dei README si legge in più:
6. **Plausible**: "open source, privacy-first web analytics tool. Lightweight, cookie-free alternative to Google Analytics. Available in managed cloud or self-hosted community edition"; nell'elenco delle caratteristiche "GDPR, CCPA, PECR compliant", "Simple, fast dashboard", "Lightweight script". Licenza AGPL-3.0. Utile per [[GDPR e cookie]].
9. **Cal.diy**, avviso completo del README: "Use at your own risk"; è consigliato solo per uso personale, non in produzione; il self-hosting richiede competenze avanzate di amministrazione server, gestione database e protezione dei dati sensibili. Per uso commerciale e enterprise: Cal.com (cal.com/sales).
- Le altre slide non aggiungono nulla (la slide 4 di public-apis mostra solo un banner pubblicitario di APILayer).
- Post: https://www.instagram.com/p/DdYdMA2lUTK/

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal video (@algorithmswithpeter)
Si aggiunge alla sezione "10 repo GitHub che ogni developer dovrebbe conoscere". Nei frame nuovi si legge:
- **Build Your Own X**, esempio a schermo "how a browser shows that page" (example.com): 1. invia la richiesta HTTP, 2. fa il parse dell'HTML in un DOM, 3. calcola il layout, 4. disegna i pixel. È il tipo di cosa che il repo insegna a ricostruire da zero.
- **freeCodeCamp** (freeCodeCamp.org): lezioni in ordine (impari il concetto, ti eserciti, passi i test) più progetti reali (costruisci il progetto, rispetti i requisiti, ottieni la **certificazione**). Motto: "Learn it, then build it."
- **Developer Roadmap**: conferma l'ordine dei primi passi della roadmap front-end già riportato sopra (Internet → HTML → CSS → JavaScript → version control → package managers).
- Video: https://www.instagram.com/reel/DdzOasRCJ9h/

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal video (@kayvon.ai)
Riferito alle sezioni su baidu / Unlimited-OCR sopra.
- Repo a schermo: `baidu/Unlimited-OCR`, cartelle `assets` e `wheel`, file `infer.py`, `Unlimited-OCR.pdf` (il paper), licenza MIT; 53 issue e 28 pull request al momento del video.
- Confronto mostrato con **PP-OCRv5** (Baidu PaddleOCR) su testo cinese fitto: l'OCR "classico" spezza il documento in blocchi.
- Esempio a schermo: una pagina di report finanziario (PDF/immagine con grafici) convertita in **Markdown** con le tabelle ricostruite.
- Dal paper mostrato (testo piccolo, lettura parziale): rispetto alla baseline **DeepSeek OCR** (attenzione MHA standard, KV cache che cresce con la lunghezza) usa **R-SWA** (Reference Sliding Window Attention), che tiene la KV cache limitata: è questo che permette di leggere documenti lunghissimi in un passaggio.
- L'output grezzo del modello contiene tag con coordinate, tipo `<|det|>title [x, y, x, y]<|/det|>` e `<|det|>text …`, e le formule in LaTeX.
- Video: https://www.instagram.com/reel/DehD9WBq0Qb/

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
> [!warning] Correzione dell'AI
> Nella sezione "Dettagli in più dal video (@nick_saraev)" di [[Claude skills and plugins]] ho scritto che il dubbio su Graphify è "più sotto" e che il video lo "conferma": in realtà il dubbio sta più sopra nella stessa nota, e il video è solo una seconda fonte per `Graphify-Labs/graphify`, non una verifica.
