---
evergreen: true
---
- list of MCPs ([[helpful github repos]])
- SVG logos via Quiver, that uses "Arrow" AI (trained for this purpose), it also has an MCP server useful for AI ([[70 AI per lo sviluppo/Claude|Claude]], [[4+3 logos]])

- Chrome DevTools MCP, from Google's Chrome Team ([[Claude skills and plugins]])

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC Web]]
- [[Claude (strumenti)|Claude]]: indice degli strumenti AI

> [!info] Contenuto duplicato
> Quiver e Chrome DevTools MCP sono anche in [[Claude skills and plugins]].

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### 5 server MCP per Claude Code (video @nathanhodgson.ai, 2026-04-28)
Secondo il video, i cinque server MCP che servono davvero a chi usa Claude Code. I nomi delle repo vengono dai frame.
- **Perplexity MCP** (`ppl-ai/modelcontextprotocol`): Claude cerca su internet in tempo reale senza uscire dal flusso di lavoro.
- **Playwright MCP**: controllo completo del browser (compilare form, caricare file, testare web app).
- **Firecrawl MCP** (`firecrawl/firecrawl-mcp-server`, ufficiale): fa il crawl di un sito e carica tutto nella conversazione. Vedi anche [[web scraping]].
- **Glif MCP** (`glifxyz/glif-mcp-server`): collega Claude a centinaia di modelli per immagini e video e ottimizza il prompt per ognuno.
- **Chrome MCP** (`ChromeDevTools/chrome-devtools-mcp`, "Chrome DevTools for coding agents"): vede e usa quello che hai aperto in Chrome. Il video dice che è "già integrato in Claude Code". È lo stesso Chrome DevTools MCP già citato sopra.
- Da verificare: se Chrome MCP sia davvero già incluso in Claude Code o vada installato; prezzi e chiavi API richieste da Perplexity, Firecrawl e Glif.
- Video: https://www.tiktok.com/@nathanhodgson.ai/video/7633792972152163606

> [!quote]- Trascrizione
> If you use Claude code, these are the five MCP servers that you actually need. First is Perplexity MCP, that lets Claude search the entire internet in real time without ever leaving your workflow. Second is Playwrights, this gives Claude full browser control so it can fill in forms, upload videos and test web apps in seconds. Third is Firecrawl, this allows Claude to crawl any website and load everything straight into your conversation. Fourth is Glyph, it connects Claude to hundreds of image and video generation models and it automatically optimizes your prompt for each one. Number five is Chrome MCP, it's already built into Claude code and it allows it to see and interact with whatever you have open inside of Google Chrome.

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### Higgsfield MCP in Claude (video @dario.fontanel, 2026-04-30)
Higgsfield (generazione di immagini e video con AI) ha un server MCP ufficiale: aggiunto a Claude, puoi creare immagini e video direttamente dalla chat.
- In Claude: `+` → Connectors → Manage connectors → `+` → Add custom connector.
- Nome: Higgsfield; URL: `https://mcp.higgsfield.ai/mcp`. Poi abiliti l'accesso.
- Servizi disponibili: generazione di immagini e generazione di video.
- La pagina di Higgsfield mostra istruzioni anche per OpenClaw, Hermes e NemoClaw.
- Collegato a [[ads AIs]] (open-higgsfield per i video pubblicitari).
- Da verificare: se serve un account Higgsfield a pagamento e quanto costano le generazioni.
- Video: https://www.tiktok.com/@dario.fontanel/video/7634538594501266710

> [!quote]- Trascrizione
> Xfield ha appena rilasciato il nuovo NCP, il che significa che possiamo aggiungerlo in Cloud e creare immagini video direttamente da lì. Per farlo ci basta andare su Connectors e poi Manage Connectors, qui premiamo il più e poi Add Custom Connector. Ci basta poi copiare l'URL e aggiungerlo in questo campo. Abilitiamo l'accesso ed ecco il nuovo NCP aggiunto con tutti i servizi disponibili tra cui la generazione di immagini e la generazione di video.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### PostHog e Composio come connettori di Claude (video @tahasaqib_pathionai)
Lista di 5 connettori: Perplexity, Firecrawl e Playwright sono già sopra. Le due voci nuove:
- **PostHog**: Claude vede cosa fanno gli utenti sul sito, quante iscrizioni ci sono e quali errori incontrano (PostHog è già citato in [[Google Analytics]] come analytics).
- **Composio**: un solo connettore che raggiunge tante app (a schermo Gmail, Slack, Notion, Google Drive, GitHub, Figma, Canva, Discord), invece di configurarle una per una.
- Firecrawl, secondo il video, serve anche a recuperare i brand asset (colori) di un sito.
- Da verificare: come si installa l'MCP di Composio e quanto costa; se esiste un MCP ufficiale di PostHog. La guida è solo su commento ("CONNECT").
- Video: https://www.instagram.com/reel/DfcHQIqtmb_/

> [!quote]- Trascrizione
> Don't use Claude before adding these five connectors. 1. Perplexity. This gives Claude access to the most powerful research engine in the world. With perplexity, you get real-time data on any topic. 2. Firecrawl. This gives Claude eyes, so it can copy and scrape any website, pull brand assets, and do research on your competitor. 3. Playwright. This gives Claude its own browser. It can open pages, test out buttons, fill out forms, and even test out the things it just built. 4. Post-hog. Claude can actually now see what people are doing on your website, how many people sign up, and what kind of errors they are hit with. 5. Composio. A connector that reaches multiple apps, from Gmail to Slack and more, so you don't have to set up each separately. And if you want to test all of these connectors out with a full guide, comment connect, and I will send it over.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
- Esempio di custom connector (Ultimate Web Scraper) aggiunto all'app di Claude: [[web scraping#Ultimate Web Scraper come connettore di Claude (video @zoey.scrapes)]]

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Quiver: SVG fatti bene per loghi, icone e illustrazioni (video @lucadidomenicostudio)
Fonte della riga su Quiver in cima alla nota. Perché e come usarlo:
- Per foto realistiche va bene ChatGPT; per loghi, icone e illustrazioni meglio l'SVG: è codice, quindi Claude lo modifica quando vuoi (colori, scritte, adattamento al brand) senza rigenerarlo; resta nitido a ogni dimensione, pesa pochissimo e rende il sito più veloce.
- Claude e ChatGPT sono scarsi a disegnare SVG: Claude è generalista e "disegna alla cieca" senza vedere il risultato. Quiver usa **Arrow**, un modello addestrato solo sulla grafica vettoriale, che sceglie curve, punti e colori come un designer.
- C'è anche **Arrow Max** per disegni tecnici pieni di dettagli; puoi dare fino a 4 immagini di riferimento per copiare uno stile.
- Ha un **server MCP**: lo colleghi a Claude Code e scrivi "fammi il logo della mia app" o "crea le icone per questa pagina"; Claude le genera con Quiver e le mette nel progetto.
- Può anche trasformare un'immagine normale in vettoriale e animare un SVG esistente.
- Piano gratuito: circa 10 immagini a settimana.
- Vedi anche [[4+3 logos]] e [[design with AI]].
- Da verificare: limiti del piano gratuito e indirizzo del server MCP (il video non mostra il sito).
- Video: https://www.instagram.com/reel/DdrJDLoupRs/

> [!quote]- Trascrizione
> Se chiedi a Claude di disegnarti un'illustrazione per il tuo sito, ti genera questo. Se usi questo modello, ti esce questo. Di iSlop si parla tanto, ma nessuno parla degli SVG, cioè le immagini vettoriali che usi per le icone, i loghi e le illustrazioni del tuo sito. E lì Claude e CiaciPT sono davvero scarsi. Ma perché dovrei usare un SVG? Ti starai chiedendo. Non posso farmi generare direttamente un'immagine da CiaciPT? Perché un'immagine di CiaciPT è una foto, quindi la puoi usare solo così com'è. Mentre un SVG invece è codice, quindi Claude lo può modificare quando vuoi. Può cambiare il colore, togliere o aggiungere una scritta, adattarlo al tuo brand e non devi rigenerare ogni volta l'immagine da capo. In più, resta nitido a qualsiasi dimensione, pesa pochissimo e rende il tuo sito più veloce. Per le foto realistiche puoi usare CiaciPT, ma per loghi, icone e illustrazioni, SVG vince 100 volte su 100. Il modello che ho usato si chiama Quiver. Guarda qui, gli ho chiesto di disegnarmi la tecnica del front squat e lo stesso identico prompt l'ho dato a Claude. Guarda la differenza. Ma perché funziona così bene? Perché dentro c'è Arrow, un modello creato da un laboratorio che fa solo questo. Grafica vettoriale. CiaciPT e gli altri generatori di immagini ragionano a pixel, cioè a puntini colorati. Arrow invece scrive direttamente il codice e sceglie curve, punti, colori, esattamente come farebbe un designer. Anche Claude può scrivere SFG, ma è un modello generalista. Disegna quindi alla cieca senza vedere il risultato. Arrow è addestrato solo per questo. E c'è anche una versione Max, pensato proprio per disegni tecnici pieni di dettagli. Tipo questo. E puoi dargli anche fino a 4 immagini di riferimento per farti copiare uno stile. E no, non mi pagano. Non sanno nemmeno chi sono. L'ho scoperto e mi è piaciuto così tanto che te lo volevo condividere. Ma la parte bella è un'altra. Questo modello ha un server MCP, quindi lo colleghi a CloudCode e da lì in poi scrivi semplicemente «Fammi il logo della mia app» o crea le icone per questa pagina. E Claude le genera con Quiver e le mette direttamente nel tuo progetto. Puoi anche trasformare un'immagine normale in vettoriale. O animare un SVG che hai già. E la cosa migliore è che si può usare anche gratis. Il piano gratuito ti dà circa 10 immagini a settimana e quindi più che sufficiente per provarlo sul serio. Salva questo video e seguimi per altri contenuti. Ciao!

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal video (@dario.fontanel)
Riguarda la sezione "Higgsfield MCP in Claude" più sopra.
- Sul sito di Higgsfield la voce di menu è "MCP" (segnata "New"). Il passo 2 delle istruzioni dice: "Add a custom connector. Name it Higgsfield and paste the URL: `https://mcp.higgsfield.ai/mcp`". Ci sono schede per Claude, OpenClaw, Hermes e NemoClaw.
- In Claude il menu `+` mostra Add files or photos, Add to project, Skills, Connectors, Plugins, Research, Web search, Use style. Dentro Connectors ci sono Manage connectors, Add connector e Tool access ("Load tools when needed").
- Tool esposti dal connettore (in "Tool permissions"):
  - Interactive tools (6): `generate_image`, `generate_video`, `job_display`, `show_generations`, `show_marketing_studio`, `show_medias`
  - Read-only tools (4): `balance` (per vedere il credito); gli altri 3 sono fuori dall'inquadratura.
- Video: https://www.tiktok.com/@dario.fontanel/video/7634538594501266710

%% Sezione aggiunta da AI: video del 2026-12-20 %%
### Google Colab MCP: GPU NVIDIA del piano Gemini dentro Claude (video @ashutoshwithclaude)
- Secondo il video, il piano Gemini (abbonamento Google) include l'accesso alle GPU NVIDIA di **Google Colab** senza costi extra.
- In Colab: **Change runtime type** e scegli la GPU. A schermo: T4 16 GB, L4 24 GB, A100 40 GB, RTX PRO 6000 96 GB (quest'ultima "costa circa 8.000 $").
- Con il **Google Colab MCP** lo colleghi a Claude, Codex o Gemini, che lanciano il lavoro sulle macchine di Google invece che sul tuo portatile.
- Usi citati: far girare modelli AI privati, fare render 3D e animazioni, montare ed esportare video lunghi.
- Si paga in **compute units**: quando finiscono nel mese il lavoro si ferma ("Stopped"), niente addebiti extra (a schermo "$0.00 extra charges"). Vedi anche [[Costi cloud e limiti di spesa]].
- Da verificare: quale piano Gemini include Colab e quante compute units dà; se la RTX PRO 6000 96 GB è davvero disponibile senza Colab Pro/Pro+; nome e installazione esatti del Colab MCP (il video non li mostra, la guida è "commenta GPU").
- Video: https://www.instagram.com/reel/Dg2vGyIv-8Y/

> [!quote]- Trascrizione
> Claude, most people don't know this. The Gemini Plan comes with a 96GB NVIDIA GPU. And people are still sleeping on it. That card alone costs around $8,000. But it lives inside something you already have called Google Colab. So what do I get? A whole lineup of NVIDIA cards. From 16GB all the way to 96GB at no extra cost. And I can use it with you? Yes. With the Google Colab MCP, you plug it straight into Claude, Codex, or Gemini. To do what? Things like run private AI models, render beautiful 3D animations, or edit and export long videos without waiting all night on Google's machines. Not your actual laptop. So it's like a gym membership I'm already paying for? And never walked into. What if my credits run out? It just stops. No surprise, Bill. Comment GPU to get the full guide and set this up end-to-end.
