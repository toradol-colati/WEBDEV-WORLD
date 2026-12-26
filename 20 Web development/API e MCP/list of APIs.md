---
evergreen: true
---
## free APIs for data
- public-apis / public-apis   (is a list with various apis on github)
- open-free-llm-api / awesome-freellm-apis

## APIs for services
clerk.com (authentication and account management)
algolia.com (search)
sendgrid.com (transactional email infrastructure)
getstream.io (feeds and chat)
cloudinary.com (image and video management)


---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC Web]]
- [[Providers]]: provider di backend e auth
- [[UGT data sources]]: API di dati finanziari
- [[how-to-build APIs]]: costruire le proprie API

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### Chiavi API gratuite per LLM su NVIDIA (video @ai_swarm_solution)
Da aggiungere alle "free APIs" qui sopra (vicino ad awesome-freellm-apis).
- Sito: build.nvidia.com (a schermo). Cerca i modelli con **free endpoint** che nella scheda **Deploy** permettono il **self-hosted**.
- Clicca "Get API Key": la chiave è gratuita per circa 6 mesi, con molte richieste; quando scade se ne genera un'altra.
- Modelli disponibili: anche modelli cinesi di coding (a schermo MiniMax) e Nemotron di NVIDIA, girano su GPU NVIDIA.
- Da verificare: durata reale (6 mesi), limiti di richieste e quanto dura l'offerta; le affermazioni sulla privacy della descrizione ("i dati non finiscono in database oscuri").
- Video: https://www.tiktok.com/@ai_swarm_solution/video/7633796181012811030

> [!quote]- Trascrizione
> Come ottenere chiavi API potenti e gratuite? Beh, sul sito di Nvidia, perché da un po' Nvidia ha messo fuori delle chiavi API per sviluppatori e sono molto ghiotte, perché sono chiavi API gratuite che scadono dopo sei mesi, quindi con un utilizzo molto ampio e con un numero di richieste molto elevato. E ci sono tanti modelli da cui scegliere, per esempio modelli, bisogna trovare quelli che hanno il free endpoint e che nel deploy consentono di fare self-hosted. E cliccando su self-hosted, ecco, ti consente di generare una chiave API e poi di utilizzarla per sei mesi fino a che non si è esaurito la sua validità gratuita, dopodiché si può semplicemente costituire con un'altra. E questo è solamente un esempio, questa è per esempio un IA cinese di coding, che sapete che non sono molto amico delle IA cinesi, perché hanno i benchmark pompati, però quando girano su schede Nvidia, diciamo che tirano fuori il meglio di loro e quindi diventano estremamente affidabili anche loro. E poi si può accedere anche a Nemoton e a tantissimi, come vedete, altri modelli. Bisogna trovare quelli che hanno il free endpoint e poi che consentono di deployarli in locale. E quindi, niente, se volete affrettatevi perché... Non lo so, perché non so per quanto durerà questo meraviglioso banchetto di chiavi API. E commenta con Nvidia se vuoi la lista dei modelli migliori gratuiti. Così da cominciare col piede giusto.

%% Sezione aggiunta da AI: post del 2026-12-17 %%
### awesome-freellm-apis nel dettaglio (post @fullstackparody)
È lo stesso repo open-free-llm-api / awesome-freellm-apis già in cima alla nota.
- Directory di **452+ API LLM gratuite da 31 provider** (NVIDIA NIM, Google Gemini, Groq, Cloudflare Workers AI, OpenRouter, Mistral, Cohere, Hugging Face...), con tier gratuiti permanenti, niente crediti di prova. Copre testo, immagini, audio ed embeddings.
- Per ogni API: base URL, model ID e config pronta. C'è anche un sito per cercarle (open-free-llm-api.vercel.app negli screenshot).
- Setup: scegli un provider, prendi la chiave gratis (di solito basta un'email), incolla base URL e model ID in Claude Code, Cursor, Codex o Aider (10+ tool supportati).
- Il limite: sono free tier veri, quindi con rate limit; adatti a uso personale. Quando finisci la quota, cambia provider.
- Licenza MIT, lista aggiornata ogni giorno.
- Da verificare: i numeri (452, 31 provider) cambiano; il sito vercel è letto da uno screenshot.
- Post: https://www.instagram.com/p/DeB_xCxDT_F/

> [!quote]- Testo delle slide
> The source: github.com/open-free-llm-api/awesome-freellm-apis. "452+ free LLM APIs from 31 providers, find, compare and configure free models in seconds."
> What it is: a directory. A curated directory of 452 free LLM APIs across 31 providers, each with the base URL, model ID and a ready config, covering text, image, audio and embeddings. More info: text, image, audio, embeds.
> The providers: 31 of them. It spans NVIDIA NIM, Google Gemini, Groq, Cloudflare Workers AI, OpenRouter, Mistral, Cohere and Hugging Face, plus more, all with permanent free tiers. More info: no trial credits.
> Setup: paste and go. Pick a provider, grab a free key with just an email, then paste the base URL and model ID into Claude Code, Cursor, Codex or Aider. Config is provided. More info: 10+ tools supported.
> The catch: free tiers. These are real free tiers, so they have rate limits and are best for personal use. Rotate providers when you hit a cap. The list is MIT and updated daily. More info: MIT, daily-updated.
> Follow for more. @fullstackparody | coding + ai tools
> Didascalia: "🔑 452 free LLM APIs, one directory, zero credit cards. awesome-freellm-apis lists 452+ free LLM APIs from 31 providers like NVIDIA NIM, Gemini, Groq, Cloudflare and OpenRouter, with the base URL, model ID and config for each. One-click setup for Claude Code, Cursor, Codex and Aider. Most need only an email. MIT."

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### public-apis nel dettaglio (video @onlytech.peter)
È il repo github.com/public-apis/public-apis già in cima alla nota.
- Directory di API pubbliche gratuite: meteo, film e serie TV, anime, crypto e borsa in tempo reale, sport, news, finanza, dati NASA.
- Divisa per categorie; per ogni API la tabella dice se serve `apiKey` (Auth), se c'è HTTPS e se supporta CORS. A schermo la categoria Blockchain (Bitquery, Blockscout, Chainlink, Covalent, Etherscan, The Graph...).
- Da verificare: "oltre 460.000 stelle".
- Video: https://www.instagram.com/reel/DcOUTdiz3yZ/

> [!quote]- Trascrizione
> Stewie, just look at this repo. It has over 460k stars and is easily one of the top repositories on all of GitHub. Oh, what could possibly make nearly half a million developers star a single repository, fat man? It's called Public API. It's a massive directory collecting almost every free public API on the planet in one place. We're talking live weather, movie databases, real-time crypto prices, sports stats, finance tools, and even NASA data. All 100% free for your apps and projects. Many people are using it already. Splendid! Never waste time hunting for APIs again. Comment API below and I'll send you the direct repo link right now. Follow for more.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### API che sostituiscono intere funzioni del backend (post @coding_cosmos)
Fonte delle cinque righe "APIs for services" in cima alla nota (stessi siti, stesso ordine). Cosa dicono le slide in più:
- **Clerk** (clerk.com): autenticazione e gestione utenti: social login, sessioni utente, gestione dell'account.
- **Algolia** (algolia.com): ricerca veloce per app: full-text, filtri, risultati istantanei.
- **SendGrid** (sendgrid.com): email transazionali: invio, template, analytics.
- **Stream** (getstream.io): feed social e chat pronti: activity feed, notifiche, messaggi (anche video).
- **Cloudinary** (cloudinary.com): immagini e video: upload, trasformazioni, consegna via CDN.
- Da verificare: piani gratuiti e prezzi (le slide non li dicono); i link "completi" sono solo su commento "API".
- Post: https://www.instagram.com/p/DYJWMWHFFSD/

> [!quote]- Testo delle slide
> APIs THAT REPLACE ENTIRE BACKEND FEATURES
> 01 CLERK (AUTHENTICATION) clerk.com — Handles authentication and user management. ✓ Social login ✓ User sessions ✓ Account management
> 02 ALGOLIA (SEARCH) algolia.com — Lightning-fast search for apps. ✓ Full-text search ✓ Filtering ✓ Instant results
> 03 SENDGRID (EMAILS) sendgrid.com — Transactional email infrastructure. ✓ Email delivery ✓ Email templates ✓ Analytics
> 04 STREAM (FEEDS & CHAT) getstream.io — Ready-made social feeds and chat. ✓ Activity feeds ✓ Notifications ✓ Messaging
> 05 CLOUDINARY (MEDIA PROCESSING) cloudinary.com — Image and video management. ✓ Upload ✓ Transformations ✓ CDN delivery
> comment "API" to get the links in your DM — @coding_cosmos
> Didascalia: "Comment 'API' for the links!"

### public-apis, altro video (video @algorithmswithpeter)
Terzo video sullo stesso repo (vedi sopra). In più rispetto al precedente:
- Idee di progetto con dati veri: app meteo, dashboard finanziarie, tracker sportivi, alert crypto, app di film, strumenti di viaggio, tool AI.
- Come usarlo: apri il repo, scegli una categoria, scegli un'API, leggi la documentazione, prendi l'endpoint e inizia.
- Nota: nella trascrizione la coda "What's the best?" ripetuta è un errore di trascrizione, tagliata qui sotto.
- Video: https://www.instagram.com/reel/DXpLLjigiA9/

> [!quote]- Trascrizione
> Peter, I just found a GitHub repo that gives you thousands of free APIs. Have developers been gatekeeping this from me? Naturally. It's called Public APIs, Public APIs. Wait, free APIs isn't actually useful stuff? Very useful. It's a giant list of free APIs for weather, finance, AI, crypto, sports, movies, maps, email, news, games, basically everything. Ah, yes, the Internet's organs. Available for transplant. What even is an API again? It's how apps talk to other services. Want live weather in your app? Use an API. Want stock prices, memes, cat facts, translation, flights, API. So I don't have to build everything myself? Exactly. Smart developers borrow infrastructure. And these are all free? Many are fully free. Some have generous free tiers. And the repo tells you auth type, HTTPS support, and categories. Incredible. Entire business is charging subscriptions while free tools sit quietly on GitHub. So what can beginners build with this? Weather apps, finance dashboards, sports trackers, AI tools, crypto alerts, movie apps, travel tools, anything data-driven. That's actually huge. It's one of the best repos for project ideas because real apps need real data. How do I use it? Open the repo, pick a category, choose an API, read docs, grab the endpoint, start building. Marvelous. The barrier to building isn't money anymore. It's laziness. So one repo can help me make portfolio projects? Better than fake tutorial clones. Real data, real functionality. Beautiful. People say opportunities are gone. Meanwhile, thousands of free APIs are sitting there waiting. Follow for more GitHub gold like this.

> [!warning] Correzione (AI, stesso giorno)
> Nel primo frame del video di @algorithmswithpeter il repo mostrato è **github.com/public-api-lists/public-api-lists** ("A curated list of free public APIs across 48 categories — searchable, community-maintained, with a free JSON API", ~14k stelle, 207 contributor), non public-apis/public-apis. È un repo diverso: la sezione qui sopra lo chiama per errore "terzo video sullo stesso repo".

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal post (@fullstackparody)
Riferito alla sezione "awesome-freellm-apis nel dettaglio" sopra. Dati letti negli screenshot delle slide (sono esempi del sito, non verificati):
- Slide 2, repo `open-free-llm-api/awesome-freellm-apis`: circa 2,7k stelle e 243 fork; la lista sta in `data.json`, con uno `schema.json` per validarla.
- Slide 3, filtri del sito open-free-llm-api.vercel.app: All 452, Text 329, Image 81, Audio 25, Embeddings 17. Righe d'esempio (provider, modello, contesto): OpenAI `gpt-4o-mini` 128K; Anthropic `claude-3-haiku` 200K; Google `gemini-1.5-flash` 1M; Meta `llama-3.1-8b-instruct`; Mistral `mistral-7b-instruct` 32K; Cohere `command-r` 128K; Groq `llama3-8b-8192`; Together `llama-3.3-70b-instruct`; Fireworks `mixtral-8x7b-instruct`; DeepInfra `qwen2.5-72b-instruct`; Replicate `llama-3.2-90b-vision` (immagini); Hugging Face `stable-diffusion-xl` (immagini).
- Slide 4, modelli per provider: NVIDIA NIM 5, Google Gemini 13, Groq 6, Cloudflare 4, OpenRouter 15 ("accesso a 300+ modelli"), Mistral 7, Cohere 6, Hugging Face 18.
- Slide 5, config d'esempio `configs/openai-compatible.json` per Groq: `"provider": "groq"`, `"name": "Groq (Free)"`, `"base_url": "https://api.groq.com/openai…"` (fine tagliata), modelli `llama3-8b-8192`, `llama3-70b-8192`, `mixtral-8x7b-32768`, `"client": {"type": "openai", …}`. Sotto, un esempio Python con il client `OpenAI(base_url=…, api_key="YOUR_API_KEY")` e `client.chat.completions.create(model="llama3-8b-8192", messages=[{"role": "user", "content": "Hello!"}])`.
- Slide 6, limiti dei free tier (richieste al giorno, esempi): OpenAI 200, Google Gemini 1.500, Groq 14.400, Cloudflare Workers AI 10.000, Mistral 1.000, Cohere 5.000, Hugging Face 5.000, OpenRouter 1.000.
- Da verificare: limiti e modelli cambiano spesso, e alcuni modelli d'esempio (claude-3-haiku, gpt-4o-mini) di solito non sono gratuiti: controllare sul sito prima di usarli.
- Post: https://www.instagram.com/p/DeB_xCxDT_F/

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal video (@ai_swarm_solution)
Per la sezione "Chiavi API gratuite per LLM su NVIDIA" qui sopra. Lo schermo è ripreso col telefono, di sbieco: riporto solo quello che si legge.
- **Catalogo** su build.nvidia.com, scheda "Models": "159 models". Filtri a sinistra: **Free Endpoint**, **Partner Endpoint**, **Download Available**; poi Use Case (Retrieval Augmented Generation, Drug Discovery, Code Generation, Image-to-Text, Speech-to-Text...), Inference Providers (Deep Infra, Together AI, GMI Cloud, CoreWeave...) e Publisher (NVIDIA, Meta, Mistral AI, Google, Qwen...).
- **Modelli con l'etichetta "Free Endpoint"** che si leggono: `magistral-small-2506` (Mistral AI, ragionamento, tag coding), `gemma-3n-e4b-it` (Google, per dispositivi con poche risorse), `mistral-nemotron`, `minimax-m2.7` (MiniMax: "230B-parameter text-to-text AI model excelling in coding, reasoning, and office tasks"; è il modello cinese di coding del video). `magpie-tts-flow` (text-to-speech) ha sia "Free Endpoint" sia "Deprecated".
- Altri modelli visti, solo da scaricare ("Downloadable"): `riva-translate-1.6b` (traduzioni in 36 lingue), `llama-3.2-nemoretriever-500m-rerank-v2`, Boltz-2. Si intravedono anche `nemotron-3-super-120b-a12b`, `gemma-4-31b-it` e `mistral-small-4-119b-2603`, ma l'etichetta non si legge.
- **Pagina "Self-Hosted"** (URL che inizia con `build.nvidia.com/minimaxai/minimax-m2.7/deploy`), ambiente "Linux with Docker". Il testo dice di scaricare e far girare il microservizio **NVIDIA NIM** di quel modello, quindi "self-hosted" vuol dire eseguirlo sulla tua macchina con Docker.
  - Step 1 "Generate API Key": bottone "Get API Key".
  - Step 2 "Pull and Run the NIM": login al registry `nvcr.io` con username `$oauthtoken` e la chiave come password, poi `export NGC_API_KEY=<PASTE_API_KEY_HERE>`, `export LOCAL_NIM_CACHE=~/.cache/nim`, `mkdir -p "$LOCAL_NIM_CACHE"`, `chmod ... "$LOCAL_NIM_CACHE"` e un `docker run ...`, tagliato e non leggibile.
  - Banner: per la produzione NVIDIA propone una prova di 90 giorni di NVIDIA AI Enterprise.
- Da verificare: far girare un modello da 230B in locale richiede GPU molto potenti. Bisogna capire se la chiave gratuita vale anche per l'API ospitata ("Free Endpoint") senza Docker.
- Video: https://www.tiktok.com/@ai_swarm_solution/video/7633796181012811030

%% Sezione aggiunta da AI: video del 2026-12-20 %%
- Uso pratico della chiave gratuita NVIDIA: Nemotron 3 Ultra come agente di coding dentro OpenCode: [[Claude (strumenti)#NVIDIA Nemotron 3 Ultra dentro OpenCode, gratis (video @learntec.ai)]]
