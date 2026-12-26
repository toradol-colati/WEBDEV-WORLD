---
evergreen: true
---
- replace "github" with "gitdiagram" in the URL of a repo to get the diagram of the full repo
- replace "github" with "explaingithub" in the URL to access a chatbot to analyze verbally the repo
- ...with "gitreverse"...turns a repo into structure AI context
- ...with "gitingest"...turns a repo into AI-ready context

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC AI tooling]]
- [[helpful github repos]]: repo utili
- [[repos]]: Code Wiki e simili

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 4 trucchi negli URL di GitHub (video @peterfinds.ai)
Stessi quattro trucchi già scritti sopra; in ogni URL di un repo si cambia una sola parola:
- `github.com` → **ExplainGitHub** (explaingithub.com): chat che spiega come funziona il codebase.
- → **GitReverse**: trasforma il codebase in un prompt strutturato per qualsiasi AI.
- → **GitDiagram** (gitdiagram.com): mappa visiva di come si collegano i file.
- → **GitIngest**: riassunto del progetto e contenuto dei file in un unico documento.
- Video: https://www.instagram.com/reel/DeKSsodOeIt/

> [!quote]- Trascrizione
> Holy crap, Stewie. Look at these four insane GitHub URL tricks that save hours of work. Precisely, Peter. By simply replacing one word in any repository URL, you can instantly chat with the code, turn it into AI prompts, map files visually, or compile everything in seconds. All right, I'm sold. Tell me the four tricks right now. First, replace GitHub with Explain GitHub to open a chat interface that breaks down how the entire code base works. What's the second one? Second, swap GitHub with Git Reverse to turn the whole code base into a structured prompt for any AI. And number three. Third, change GitHub to Git Diagram to instantly map out how every single file connects visually. What about the final one? Fourth, replace GitHub with Git Ingest to compile project summaries and file contents into one clean document. Explain GitHub, Git Reverse, Git Diagram, and Git Ingest. Just one word change each. Try these out on your next project. Save this video for later and follow for more elite developer hacks.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### GitDiagram e GitIngest dal vivo (video @codewithtoushif)
Due dei trucchi sopra, mostrati su un repo piccolo (HTML, JS, CSS):
- **GitDiagram** (`github.com` → `gitdiagram.com`): disegna il diagramma del progetto (a schermo: browser runtime, `index.html` che carica `script.js` e `style.css`, DOM). Bottoni "Regenerate Diagram", "Export Diagram", zoom; dal menu anche API Key e Private Repos.
- **GitIngest** (`gitingest.com`): Summary (repo, commit, file analizzati), Directory Structure e Files Content, con "Copy all" e "Download" da incollare in un'AI. Ha anche estensione Chrome, pacchetto Python e un `/llms.txt`.
- Da verificare: le altre "GitHub tricks" sono solo su commento.
- Video: https://www.instagram.com/reel/DdWnJFXjFmM/

> [!quote]- Trascrizione
> If you replace GitHub with Git Diagram in a GitHub URL and hit Enter, it creates a visual diagram of your project, making the files and connections easier to understand. And if you replace GitHub with Git Ingest, it generates the project summary, directory structure, and file contents in one place, ready to give to AI for better code-based context. And trust me, I have a GitHub Tricks like this. Comment GitHub Tricks, and I'll send them via DM.

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal video (@peterfinds.ai)
Riferito ai "4 trucchi negli URL di GitHub": nei frame si vede l'esempio concreto.
- URL digitati: `https://ExplainGitHub.com/chaseai-yt/claudex-loop` e `gitdiagram.com/chaseai-yt/claudex-loop`: basta cambiare il dominio, il percorso `utente/repo` resta uguale.
- Il repo di esempio è **chaseai-yt/claudex-loop**: ha le cartelle `.claude-plugin` e `.codex-plugin`, e i commit parlano di "Claudex Route skill" e di "bidirectional Claude/Codex planning and verified…" (testo tagliato); un commit dice "rebrand: crucible → claudex-loop". Sembra un plugin che fa pianificare e verificare a vicenda Claude Code e Codex, ma il video non lo spiega.
- Da verificare: cosa fa davvero claudex-loop (solo intravisto, nessuna spiegazione).
- Video: https://www.instagram.com/reel/DeKSsodOeIt/

%% Sezione aggiunta da AI: video del 2026-12-26 %%
### Show My Code: video e mappa del tuo codebase (post @felipe.sf.insider)
Una skill per agenti AI che trasforma un codebase in un video che lo spiega e in una mappa visiva di come funziona l'app. Simile a GitDiagram, ma pensata per chi fa vibe coding e vuole capire cosa ha costruito.
- Come funziona (dalla didascalia): 1) colleghi il repo GitHub o il codebase locale; 2) un agente AI usa la skill e analizza file, dipendenze, API e struttura del database; 3) genera un video narrato che spiega il codice in inglese semplice; 4) costruisce un grafo interattivo dell'architettura; 5) clicchi su un componente per vedere cosa fa e cosa dipende da lui.
- Slide 1 (unica, finta pagina web "Show My Code"): sottotitolo "A skill that turns any codebase into an explainer video and a visual map of how your app works"; link "Install skill", "Watch demo", "Explore graph". A sinistra "Explainer video" su `checkout.ts` (`async function checkout() { await chargeCard(); await saveOrder() }`) con il sottotitolo "Charge the card before saving the order."; a destra "Codebase graph": Checkout UI → Checkout API → Payments e Orders → Database.
- Il link non c'è: lo manda in DM a chi commenta "CODE".
- Da verificare: che la skill esista davvero e dove (nessun repo né sito mostrato; l'immagine sembra un mockup), con quali agenti funziona, se è gratis.
- Post: https://www.instagram.com/p/DhKADquBE03/
- Vedi anche: [[Claude skills and plugins]]

> [!quote]- Testo del post
> Slide 1: Show My Code. A skill that turns any codebase into an explainer video and a visual map of how your app works. Install skill · Watch demo · Explore graph. Explainer video (checkout.ts: async function checkout() { await chargeCard() await saveOrder() } → "Charge the card before saving the order.", 0:18 / 1:24). Codebase graph: Checkout UI → Checkout API → Payments, Orders → Database.
> Didascalia: Comment "CODE" and I'll send it to you. Finally understand what your vibe coding. Understand what you build in minutes. Show My Code is a skill that turns any codebase into a visual explanation of what you built. Here's how it works: 1. Connect your GitHub repo or local codebase. 2. An AI agent uses the skill and analyzes your files, dependencies, APIs and database structure. 3. Generates a narrated video explaining your code in plain English. 4. Builds an interactive architecture graph showing how everything connects. 5. Click on any component to understand what it does and what depends on it. Understand, debug and improve the software you build without having to read thousands of lines of code. #startups #tech #ai #vibecoding #sanfrancisco
