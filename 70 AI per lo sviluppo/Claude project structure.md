---
evergreen: true
---
# Something like this:
![[Screenshot 2026-10-14 alle 17.17.24.png]]

# Or, alternatively:
![[Screenshot 2026-10-14 alle 17.18.37.png]]

# Or, again, alternatively just need these:
- PRD.md (Product Requirements Document): defines the scope of the project, user journey and features specs
- DESIGN_SYSTEM.md: it sets UI tokens, palette, UI rules and component styles
- ARCHITECTURE.md: maps the tech stack, data flow and system boundaries
- AGENTS_GUIDE.md: to give assistants the ground rules and constraints
- a couple of others which this nigga in the ig reel won't tell me

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC AI tooling]]
- [[AGENTS]]: regole per gli agenti in questo vault
- [[Primitives]]: design system

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### Fare la mappa di un'app vibe-coded (video @webdevivanov)
Prima di dover riscrivere da zero un'app fatta in vibe coding, fatti fare una mappa. Utile anche per scrivere ARCHITECTURE.md qui sopra.
1. Apri Claude e chiedigli di lanciare dei sub-agent che esplorano la codebase e restituiscono un diagramma di come funziona.
2. Per ogni parte del diagramma chiedi: qual è la sua area di responsabilità? Quali sono i suoi input e output?
3. Continua finché sai spiegare tutto il sistema a parole semplici: ora la mappa mostra le zone problematiche, da sistemare una alla volta.
- Da verificare: il video promette un seguito ("cosa fare con la mappa"), non salvato.
- Video: https://www.tiktok.com/@webdevivanov/video/7631897804771757334

> [!quote]- Trascrizione
> If you are vibe coding an app, you're this close to having to rewrite it from scratch. Watch till the end and do exactly what I say. Here's exactly what you should do. And I need you to actually follow through. If you are doing it the first time, your brain will tell you that it's unnecessary, it's too hard. Just ignore it. Open Claude, ask it to launch sub-agents. Explore your code base and return the diagram of how it works. Now, and it's crucial, for every part in this diagram, ask Claude two things. What is this part area of responsibility and what are its inputs and outputs? Do that for every part until you can explain the entire thing in plain language. Now you have a map. It highlights the problem areas. We tackle them one by one. Follow me and command architecture. Next time I'll show you what to actually do with this map.

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### CLAUDE.md con le regole di Karpathy contro le modifiche fuori richiesta (video @waitwhatdidyoudo)
Un agente a cui chiedi di correggere un refuso può aprire una PR con 200+ file: aggiorna React, rinomina il database, cancella i commenti (anche gli header di licenza). Qualcuno ha trasformato le note di Andrej Karpathy su come gli LLM programmano male in un unico CLAUDE.md con quattro regole, da far leggere all'agente a ogni sessione.
- La regola chiave: "surgical changes". Non "migliorare" il codice vicino, non fare refactor di ciò che non è rotto, ogni riga cambiata deve ricondursi alla richiesta.
- Se l'agente trova codice morto lo segnala, non lo cancella.
- Le note di Karpathy: i modelli complicano il codice, gonfiano le astrazioni e cambiano come effetto collaterale cose che non capiscono.
- Installazione: "un curl", gratis e open source su GitHub con licenza MIT.
- Da verificare: nome della repo e comando curl non sono nel video (il creator li manda solo a chi commenta AITOOLS); "226.000 stelle"; quali sono le altre tre regole.
- Video: https://www.instagram.com/reel/DfH96xeqX-9/

> [!quote]- Trascrizione
> Claude, I asked you to fix one typo. And I fixed it. Pricing is spelled right now. The pull request has 200 files. While I was in there, I cleaned up a few things. You upgraded React? It was two versions behind. You renamed the database? The old name had a typo too. And you deleted every comment in the repo. They looked outdated. They were the license headers. The demo is in 10 minutes. Reverting. Everything except the typo. How do I stop you doing this? Someone turned Andre Karpathy's notes on how AI codes badly into one Claude.md. Free! 226,000 stars! Karpathy's notes? On you? On every AI that codes. Don't improve code nobody asked about. Don't refactor what isn't broken. Every changed line traces back to the request. Add it. Then fix the typo again. Done! One line changed. One line. Finally. It also says if I spot dead code, I mention it. I don't delete it. So? I'm mentioning it. Your billing code hasn't run since March. Because it has made me wonder about it. Yes. Because it has made me wonder about it.
> (la trascrizione automatica ripete "Because it has made me wonder about it." altre 15 volte: errore di trascrizione, tagliato)

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### Cartelle ordinate per sprecare meno contesto (video @marketing.messia)
Come un dipendente che trova tutto in cartelle etichettate invece che fogli sparsi: più la knowledge è organizzata, meno contesto Claude spreca e migliori sono i risultati.
- Apri il terminale, `cd` nella cartella principale, poi `/effort max`.
- Nella cartella principale c'è un documento di contesto ("ciao Claude, ecco il contesto") che indirizza: "devi fare content? vai nella cartella content creation".
- Ogni cartella ha sottocartelle per tema (es. Instagram, email marketing, content virale): Claude apre solo quella che serve alla richiesta.
- Con il tempo si migliora l'organizzazione.
- Video: https://www.tiktok.com/@marketing.messia/video/7628288608499404034

> [!quote]- Trascrizione
> Io ogni volta chiuso Claude, lo apporto al terminal, cd, cartella principale, slash effort max, in base alla richiesta che tu fai a Claude, lui può navigare queste cartelle e trovare quello che gli serve per non sprecare context. Esempio, c'è un grosso documento che dice, ciao Claude, ecco il contesto. Ah, devi fare content? Vai nella cartella content creation. Abbiamo diverse sottocartelle, c'è quella su Instagram, quella per l'email marketing, quella per il content virale, quella per... E questo concept funziona molto bene e nel tempo diventi più bravo a organizzarlo.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Il "canarino" nel CLAUDE.md per capire quando la sessione degrada (video @byarnieverma)
Metti nel CLAUDE.md una piccola istruzione facile da verificare, per esempio "chiamami sempre per nome" (o con un soprannome). Quando Claude smette di rispettarla, vuol dire che sta ignorando le istruzioni e sta per iniziare ad allucinare: è il momento di aprire una sessione nuova.
- Il concetto di "canary" (segnale che avvisa quando qualcosa non va) è attribuito nel video a Peter Steinberger, il creatore di OpenClaw.
- Claude non passa di colpo da perfetto ad allucinato: prima salta le istruzioni piccole, poi inizia a fare ipotesi assurde.
- Esempio a schermo: un amico si fa chiamare "Mr Tinkleberry"; quando Claude smette di farlo in modo costante, sa che non sta più seguendo il CLAUDE.md. Altro esempio a schermo: "Goat".
- Da verificare: il "resource doc" che il creator manda a chi commenta "canary" non è nel video.
- Video: https://www.instagram.com/reel/DZcdGxvTLno/

> [!quote]- Trascrizione
> You should have Claude call you by your name every single time. Not because that's cute, but because it tells you when your session is about to degrade. Peter Steinberger, the guy behind OpenClaw, talks about using canaries. A canary is just a small signal that tells you when something isn't behaving the way it should. Users often apply that same concept to their Claude MD file. You add a tiny instruction like starting every response with your name, which acts as your canary. That way, when Claude begins to hallucinate, you can catch it quicker. Claude doesn't usually go from perfect to hallucinating overnight. First, it'll ignore a small instruction like not using your name. And then all of a sudden, it starts making wild assumptions. If the canary dies, it's a good chance it's time for a new session.

%% Sezione aggiunta da AI: video del 2026-10-15 %%
### Context rot: handoff.md invece di /compact (video @joestoltelive)
- Più dura una sessione di Claude Code, peggio lavora. `/compact` non basta: si porta dietro vicoli ciechi, debugging confuso e ipotesi sbagliate ("context rot").
- Prima di chiudere, chiedi a Claude di creare un file `handoff.md` con 6 cose: 1. goal, 2. current state, 3. active files, 4. changes made, 5. failed attempts, 6. specific next steps.
- Poi `/clear` (o una sessione nuova) e chiedi di leggere `handoff.md` e continuare da lì.
- Quando usarlo: se ti allontani per ore, o se Claude ripete sempre lo stesso errore.
- Video: https://www.instagram.com/reel/Deg9mzBpDqz/

> [!quote]- Trascrizione
> The longer you run a Claude code session, the dumber it gets. And using compact is not enough to fix it. Compacting still drags the old conversation forward, meaning it brings the dead ends, the messy debugging, and all the bad assumptions into the next conversation. I call this context rot, and it's killing your code. So what you want instead is a full handoff. So before you end a session, tell Claude to create a handoff.md file, and have it include six things. The goal, the current state, active files it's working on, any changes it made, a list of failed attempts, and specific next steps that it was focused on. Then run the forward slash clear command, or open a new session, and tell it to read the handoff doc, and continue from where it left off. And you want to use this when you're stepping away for hours, or when Claude keeps making the same broken mistake on Alu. Now I made a short guide that tells you exactly how to do this, and how to get started. Comment clear below, and I'll send it right over.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Plugin che disegna la mappa della tua app (video @gittested)
Per chi ha fatto un'app con l'AI e non sa come funziona: un plugin gratuito per Claude Code disegna una mappa dell'app.
- Ogni parte ha un nome descrittivo in inglese semplice (es. Storefront "where shoppers browse and buy", Cart, Checkout, Stripe "takes card payments", Orders, Database, Catalog) e si vede come si collegano.
- Puoi fare domande ("what happens when someone places an order?") e lui traccia il percorso passo per passo (Storefront → Cart → Checkout → Stripe → Orders → Database).
- Simile alla mappa della codebase con subagent già in questa nota, ma pensata per chi non legge il codice.
- Da verificare: il nome del plugin non è nel video (solo su commento "MAP"). Alternative citate nel vault: Graphify e codebase-memory-mcp in [[Claude skills and plugins]].
- Video: https://www.instagram.com/reel/DfavMO2AKte/

> [!quote]- Trascrizione
> You built an app with AI and you have no idea how it works. Claude wrote thousands of lines of code and you haven't read any of it. Now there's a free plugin that makes Claude draw you a map of your app. Every part gets a descriptive name and you can see how they all connect. You can then ask it a question, like what happens when someone places an order? And it traces the answer step by step. Now you know how your app works. Comment map for the setup.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Skill Handoff di Matt Pocock (video @dario.fontanel)
È il metodo "Context rot: handoff.md" qui sopra, già pronto come skill: invece di scrivere il prompt a mano, lanci `/handoff`.
- Repo: https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff
- Quando usarla: quando il contesto supera una certa soglia, o quando metti in pausa il progetto.
- Perché: con il contesto pieno arriva la "attention degradation", ogni token compete per l'attenzione del modello. La skill scrive un documento (`handoff.md`) con quello che è stato fatto; la sessione nuova lo legge e riparte con il contesto pulito.
- Da verificare: comando di installazione dal repo e grafia esatta del comando (a schermo `/Handoff`).
- Video: https://www.tiktok.com/@dario.fontanel/video/7706789875642649878

> [!quote]- Trascrizione
> Handoff è la skill più importante che puoi installare. Non serve infatti utilizzare sempre la stessa sessione in clock code per non perdere il contesto. Perché man mano che lavoriamo il contesto del modello si riempie e rischiamo poi di incorrere nella tension degradation perché ogni token utilizzato compete per l'attenzione del modello. Quello che vuoi fare invece è arrivati a una certa threshold. Oppure quando vuoi mettere in pausa il progetto, utilizzi la skill Handoff per creare un documento che riassuma ciò che è stato fatto in questa sessione e lo passi poi a una sessione successiva che andrà a leggerlo, capirà esattamente dove siamo rimasti e la gente potrà continuare il lavoro con una finestra di contesto pulita.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Handoff.md, terzo video (video @rick_morty.tech)
Stesso metodo della sezione "Context rot: handoff.md invece di /compact" qui sopra. Dettagli in più dai frame:
- La "spazzatura" che `/compact` si porta dietro, a schermo: **bad assumptions** (wrong root cause, stale file state), **dead ends** (repeated loops, broken patch path), **messy debugging paths** (scattered edits, old tool output).
- Esempio di `handoff.md` a schermo con le sezioni `## What changed`, `## What failed`, `## Next steps` (più l'elenco dei file toccati).
- Contenuto chiesto nel video: goal, current state, files touched, what changed, what failed, what to do next. Poi `/clear` o sessione nuova e "leggi handoff.md e continua da dove eri rimasto".
- Video: https://www.instagram.com/reel/Dainz37MOhU/

> [!quote]- Trascrizione
> Morty Claude code literally gets worse the longer you keep one single session running. Rick, you must be drunk. You just hit compact and it fixes everything, right? I am stone cold sober. Compacting does not always fix it. Even after you compact, it carries the shape of your old conversation forward, bad assumptions, dead ends, and messy debugging paths. All of that garbage leaks into the next part of your code. Then what do you actually do? What you actually want is a full handoff. Before you end the session, tell Claude to create a handoff.md file containing the goal, current state, files it touched, what changed, what failed, and what it should do next. And then? Then you run slash clear or start a brand new Claude code session. You tell that new session to read the handoff file and continue exactly where the last one left off. So you're not dragging the whole mess into the new session? Good God! Exactly. You're giving a fresh agent a completely clean start. Comment anything positive down below and I'll send you the full Claude code resources.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Gli 8 documenti prima del vibe coding (video @mikenwo.ai)
È il reel della lista "Or, again, alternatively" in cima. Nell'audio spiega solo i primi quattro, ma nella barra laterale dell'editor a schermo (cartella `docs/` del progetto `my-app`) si leggono tutti e otto:
1. `PRD.md`: scope, user journey, specifiche delle feature, così l'AI sa cosa costruire.
2. `DESIGN_SYSTEM.md`: UI token, regole di layout, stili dei componenti, perché ogni schermata sia coerente.
3. `ARCHITECTURE.md`: tech stack, flusso dei dati, confini del sistema. Esempio a schermo con sezioni System Overview, Tech Stack (Next.js, Supabase, Clerk, Stripe, Resend, PostHog, Sentry, Vercel, Figma), Project Structure, Data Flow, Scalability.
4. `AGENTS.md` (nell'audio "agent guide"): regole e vincoli per l'assistente. Esempio a schermo "AI Agents Guide" con ruoli degli agenti, workflow, strumenti, best practice e "Safety & Limitations" (non condividere dati sensibili o API key, rivedere sempre le modifiche).
5. `DATABASE.md`
6. `SECURITY.md`
7. `CODE_STYLE.md`
8. `TESTING.md`
- Da verificare: i documenti 5-8 sono solo nomi letti a schermo (nel primo frame sono sfocati); il contenuto è solo su commento "docs".
- Video: https://www.instagram.com/reel/DeVSOAuNkua/

> [!quote]- Trascrizione
> Do not vibe code your app unless you've created these eight essential project documents. Number one is your PRD or your product requirements document. This defines the scope of your project, the user journey, and feature specs so your AI knows what to build. Number two is your design system.md. It sets UI tokens, layout rules, and component styles so every screen feels consistent. Number three is your architecture.md. This maps the tech stack, data flow, and system boundaries so your AI knows how everything connects. Number four is your agent guide.md. This gives the coding assistant ground rules and constraints so they follow your project's instructions. Comment docs and I will send you the rest of the documents.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Struttura delle cartelle di un progetto Claude Code (video @shiva.bytes)
Infografica (di Sivasankar Natarajan): il repo "insegna" a Claude regole, playbook e paletti in automatico, invece di ripeterli in chat.
```
Your-project/
├── CLAUDE.md
├── CLAUDE.local.md
├── .mcp.json
└── .claude/
    ├── settings.json
    ├── settings.local.json
    ├── rules/      code-style.md, testing.md, api-conventions.md
    ├── commands/   review.md, fix-issue.md
    ├── skills/     deploy/ (SKILL.md, deploy-config.md)
    ├── agents/     code-reviewer.md, security-auditor.md
    └── hooks/      validate-bash.sh
```
- **CLAUDE.md**: file di istruzioni principale, caricato a inizio sessione: panoramica del progetto, stack, comandi, convenzioni.
- **.mcp.json**: collega strumenti esterni (GitHub, JIRA, Slack, database); configurazione condivisa col team.
- **settings.json**: permessi, modelli, tool e hook; condiviso, con override locale (`settings.local.json`).
- **rules/**: regole divise per argomento (stile, test); si possono applicare solo a certi percorsi di file.
- **commands/**: slash command personalizzati per i flussi ripetuti; possono eseguire comandi di shell.
- **skills/**: flussi caricati in automatico quando il compito corrisponde; tengono il contesto leggero.
- **agents/**: subagent specializzati con contesto isolato (review, audit).
- **hooks/**: script lanciati prima/dopo l'uso di un tool: validazione, lint, formattazione o blocco di azioni.
- Da verificare: di solito `CLAUDE.local.md` e `settings.local.json` sono personali e non vanno in git (il video non lo dice).
- Video: https://www.instagram.com/reel/Dd1PfcNCE5k/

> [!quote]- Trascrizione
> Big mistake, treating Claude like a chatbot. The real gains come when your repo teaches it your playbooks, rules, and guardrails automatically.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Claude Code Project Structure di Brij Kishore Pandey (post @julianvelez1997)
Infografica più completa della precedente (crediti a @codewithbrij): un workspace Claude Code con skill, hook, MCP, subagent e plugin.
- **Albero**: `CLAUDE.md`, `.claude/` (settings.json, settings.local.json, `commands/` review.md deploy.md test-all.md bootstrap.md, `skills/` code-review/ con SKILL.md + scripts/ references/ assets/, test-writer/, security-audit/, refactor/), `agents/` (code-reviewer, test-writer, security-auditor, devops-sre), `plugins/`, `.mcp.json`, poi il codice: `src/` (components, services, utils, types), `tests/` (unit, integration, e2e), `docs/` (architecture.md, api-reference.md, onboarding.md), `scripts/` (setup.sh, deploy.sh, seed-db.sh), `.env.example`, `.gitignore`, Dockerfile, README.md.
- **Cosa mettere in CLAUDE.md**: stack e architettura, convenzioni e stile, requisiti e pattern dei test, workflow Git e branch, regole di sicurezza e compliance.
- **Anti-pattern di CLAUDE.md**: più di 500 righe (gonfia il contesto); istruzioni vaghe ("scrivi buon codice"); documentazione copiata invece che linkata; niente indicazioni sui test; niente pattern per gli errori.
- **Hook**: PreToolUse (blocca prima dell'esecuzione), PostToolUse (lint dopo le scritture), SessionStart (carica il contesto), SessionEnd (salva un riassunto), PreCommit (controllo segreti), Notification (avvisi Slack/webhook).
- **Struttura di una skill**: SKILL.md (istruzioni e metadati), scripts/ (automazioni), references/ (documenti caricati al bisogno), assets/ (template e file statici).
- **MCP più usati**: GitHub, JIRA / Linear, Slack, Postgres, Playwright.
- **Pattern di team di agenti**: Orchestrator, Pipeline, Map-Reduce, Supervisor, Swarm.
- **Gestione del contesto**: 0–50% lavora tranquillo; 50–70% tieni d'occhio i token; 70–90% `/compact`; oltre 90% `/clear`.
- **Sicurezza**: mai segreti in CLAUDE.md; `.env.example` come modello delle variabili; `settings.local.json` nel `.gitignore`; hook di pre-commit per la scansione dei segreti; MCP con i permessi minimi.
- **Debug**: `--verbose`, `/cost` per la spesa in token, `--resume` per riprendere una sessione.
- **Pro tip**: subagent per la ricerca in parallelo; skill invece di prompt per le istruzioni lunghe; gli hook sono deterministici, le skill sono AI; `/init` genera il CLAUDE.md.
- **Per iniziare**: `npm i -g @anthropic-ai/claude-code`, poi `cd your-project && claude`, crea CLAUDE.md, aggiungi comandi in `.claude/commands/`, configura `.mcp.json`, aggiungi skill man mano.
- Da verificare: "PreCommit" non sembra un evento hook ufficiale di Claude Code; i subagent ufficiali sono file `.md` in `.claude/agents/`, non `.yml`; `plugins/manifest.json` non è la struttura ufficiale; le soglie di contesto sono un'opinione. L'infografica è piccola: qualche nome dell'albero potrebbe essere letto male.
- Post: https://www.instagram.com/p/DdtaUOCNmNs/

> [!quote]- Testo della slide
> Claude Code Project Structure — by Brij Kishore Pandey
> 1 Project Overview: Complete Claude Code workspace with Skills, Hooks, MCP, Subagents & Plugins configured for production AI-assisted development.
> 2 Key Components: CLAUDE.md – Project memory & context; .claude/ – Config & extensions hub; commands/ – Slash commands (.md files); skills/ – Auto-activated workflows; .mcp.json – MCP server definitions; agents/ – Subagent definitions (.yml); plugins/ – Bundled distributions
> 3 CLAUDE.md Essentials: Tech stack & architecture overview; Project conventions & style guide; Testing requirements & patterns; Git workflow & branch strategy; Security & compliance rules
> 4 Extension Types: Skills – Auto-activate on task match; Hooks – Lifecycle event scripts; MCP – External tool connections; Subagents – Isolated parallel work; Agent Teams – Multi-agent coordination; Plugins – Bundled distributable setups
> 5 Hook Events: PreToolUse – Block before execution; PostToolUse – Auto-lint after writes; SessionStart – Load context on launch; SessionEnd – Save session summaries; PreCommit – Secret detection gate; Notification – Slack/webhook alerts
> 6 Skill Structure: SKILL.md – Instructions & metadata; scripts/ – Executable automation; references/ – Docs loaded on demand; assets/ – Templates & static files
> 7 Popular MCP Servers: GitHub – PRs, issues, repos; JIRA / Linear – Ticket workflows; Slack – Notifications & search; Postgres / DB – Direct queries; Playwright – Browser automation
> 8 Common Slash Commands: /review – Run code review on diff; /deploy – Build & push to staging; /test-all – Execute full test suite; /bootstrap – Scaffold new module; /document – Auto-generate docs; /refactor – Suggest improvements
> 9 Agent Team Patterns: Orchestrator – Central task dispatcher; Pipeline – Sequential handoff chain; Map-Reduce – Parallel then merge; Supervisor – Monitor & retry failed; Swarm – Dynamic peer delegation
> 10 Getting Started: npm i -g @anthropic-ai/claude-code; cd your-project && claude; Create CLAUDE.md with conventions; Add slash commands in .claude/commands/; Configure MCP in .mcp.json; Add skills as workflows grow
> 11 Context Management: 0–50% context – Work freely; 50–70% – Monitor token usage; 70–90% – Run /compact; 90%+ – /clear is mandatory
> 12 Security Best Practices: Secrets – Never store in CLAUDE.md; .env.example – Use for env templates; settings.local.json – Add to .gitignore; PreCommit hook – Enable secret scanning; MCP scope – Minimum permissions only
> 13 CLAUDE.md Anti-Patterns: 500+ lines – Causes context bloat; Vague instructions – "Write good code"; Duplicating docs – Link, don't copy; No test guidance – Leads to skipped tests; No error patterns – Inconsistent handling
> 14 Debugging & Logging: --verbose – Enable trace logs; /cost – Monitor token spend; --resume – Replay/load sessions; Notification hook – Alert on failures
> 15 Pro Tips: Subagents – Use for parallel research; CLAUDE.md – Keep under 500 lines; settings.local.json – Git-ignore it; Skills > prompts – for heavy instructions; Hooks = deterministic – Skills = AI; /init – Auto-generate CLAUDE.md
>
> Didascalia: "I've used this Claude Code project structure multiple times—and it's battle-tested. As AI-assisted projects grow, generating code isn't the hardest part. The real challenge is keeping context, commands, skills, hooks, agents, plugins, and MCP integrations organized. This structure has helped me: • Keep CLAUDE.md focused as the project's source of truth • Build reusable workflows with custom skills and slash commands • Separate agents, hooks, plugins, and project code cleanly • Manage context before it becomes a bottleneck • Apply consistent security and testing practices • Scale projects without turning the repository into a mess This isn't a theoretical folder structure. I've refined and reused it across real projects based on what actually works. If you're building seriously with Claude Code, save this as a reference. What would you add or change? #programing #ai #developer #coding #software pb @codewithbrij"

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### La cartella .claude/ mappata file per file (post @leadgenman)
Terza mappa dopo quelle di @shiva.bytes e @julianvelez1997 qui sopra. Cosa aggiunge:
- **La regola in una riga**: CLAUDE.md sono regole "consigliate" (advisory); gli hook sono deterministici e girano sempre; i commands sono scorciatoie slash; le skill sono flussi riutilizzabili caricati quando servono; gli agents fanno compiti isolati; i plugin impacchettano tutto insieme.
- **CLAUDE.md** sotto le 200 righe; **CLAUDE.local.md** e **settings.local.json** personali e nel `.gitignore` (che ignora `*local*` e i segreti); **.mcp.json** deve stare nella root.
- **hooks/** con esempi: `PostToolUse.sh` (commit automatico dopo le modifiche), `SessionStart.sh` (carica il contesto all'avvio), `PreCompact.sh` (salva lo stato prima della compattazione).
- **commands/** è "legacy, funziona ancora" (es. `ship.md`: build, lint e deploy in un colpo); **skills/** è la "casa canonica", invocabile dal modello.
- **agents/**: subagent con finestra di contesto isolata (`code-reviewer.md` rivede i diff e restituisce un riassunto, `researcher.md` cerca sul web e sintetizza, `log-analyzer.md` legge errori e crash log).
- Cartelle che le altre mappe non avevano: **output-styles/** (formati di risposta, es. `terse.md`: solo codice, niente prosa), **plugins/** ("first-class nel 2026", comando `/plugin`; es. `vercel/` con comandi, agenti e MCP), **rules/** caricate solo se il percorso corrisponde (es. `api.md` solo per `src/api/**`), **statusline** (la barra in basso).
- Da verificare: l'immagine è piccola, qualche descrizione è letta a fatica; "commands legacy" e "plugins first-class nel 2026" sono affermazioni del post.
- Post: https://www.instagram.com/p/DXpO61yDZ1m/

> [!quote]- Testo della slide
> .claude/ folder, fully mapped — every canonical file Claude Code reads
> your-project/ (Project root for Claude Code) · CLAUDE.md (Project rules, < 200 lines) · CLAUDE.local.md (Personal overrides, gitignored) · .gitignore (Ignores *local* and secrets) · .mcp.json (MCP servers, MUST be at root) · .claude/ (Where Claude Code looks first) · hooks/ (Deterministic, fires every time): PostToolUse.sh (Auto-commit NN-XXX after edits), SessionStart.sh (Load project context on startup), PreCompact.sh (Save state before compaction) · commands/ (Slash commands (legacy, still works)): ship.md (Build, lint, deploy in one go) · skills/ (Canonical home, model-invokable): carousel/ (Auto-factory for IG carousels), drill/ (Generates pacing drills) · agents/ (Subagents, isolated context window): code-reviewer.md (Reviews diffs, returns summary), researcher.md (Web fetch and synthesis), log-analyzer.md (Parses errors and crash logs) · output-styles/ (Custom response formats): terse.md (Code-only, no prose) · plugins/ (First-class in 2026, /plugin command): vercel/ (Bundled commands, agents, MCP) · rules/ (Path-scoped, loads on glob match): api.md (Loads only for src/api/**) · statusline (Bottom-bar display config) · settings.json (Permissions, model, hook registry) · settings.local.json (Personal, gitignored)
> CLAUDE.md is advisory. hooks are deterministic. skills load on demand. Comment "FOLDER" and I'll send it.
> Didascalia: "The .claude folder used to feel like a black box. Now it's the most powerful part of my setup. CLAUDEmd is advisory rules, hooks are deterministic and always run, commands are slash shortcuts, skills are reusable workflows, agents handle isolated tasks, plugins bundle everything together ⚡ Stop guessing what goes where. The folder structure IS the system. Comment "FOLDER" and I'll send you the full file setup."

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal video (@mikenwo.ai)
Contenuto dei due template mostrati a schermo in "Gli 8 documenti prima del vibe coding" qui sopra (editor del progetto `my-app`, marchio "The Automation Guy"). Testo piccolo: letto quasi tutto, ma qualche parola può essere imprecisa. Video: https://www.instagram.com/reel/DeVSOAuNkua/
- **`ARCHITECTURE.md`** ("High-level overview of the project structure, tech stack, and how everything connects"):
    - 01 System Overview: Client (Web / Mobile) → Frontend (Next.js 14, Tailwind CSS) → Backend & APIs (Supabase: Postgres, Auth, Storage), con API requests (HTTPS) e risposte JSON; ai lati Authentication (Clerk), Payments (Stripe), Emails (Resend), Deployment (Vercel).
    - 02 Tech Stack: Frontend Next.js 14, React, Tailwind CSS; Backend Supabase (PostgreSQL, Auth, Storage, Edge Functions); Authentication Clerk; Payments Stripe; Email Resend; Analytics PostHog; Error Monitoring Sentry; Deployment Vercel; Design Figma.
    - 03 Project Structure: `app/` (App Router), `components/`, `lib/`, `hooks/`, `services/` (API e servizi esterni), `types/`, `public/`, `docs/`, `.env`, `next.config.js`, `package.json`, `README.md`.
    - 04 Data Flow: 1. l'utente usa il frontend (Next.js); 2. le richieste vanno al backend (Supabase); 3. il backend le elabora (auth, DB…); 4. la risposta torna al frontend; 5. la UI si aggiorna in tempo reale (dove serve).
    - 05 Scalability & Future Considerations: architettura modulare per aggiungere feature; caching (Redis); background job per i task lunghi; monitorare l'uso e impostare alert; valutare il deploy multi-region quando crescono gli utenti; codebase manutenibile e ben documentata.
- **`AGENTS.md`** ("AI Agents Guide: how AI agents work in this project, their roles, tools, workflows, and best practices"):
    - Agent Roles (nome, scopo, strumenti, trigger): Code Agent (implementa feature, corregge bug, refactoring; Codebase, Linter, Tests; on demand), Docs Agent (crea e aggiorna la documentazione; Markdown, Project Context; on file changes), Test Agent (scrive ed esegue i test; Jest, Playwright; on PR / before merge), Deploy Agent (gestisce i deploy; Vercel, GitHub Actions; on release), Research Agent (ricerche e proposte di miglioramento; Web Search, Project Context; on complex tasks).
    - Agent Workflow: Task Received → Plan & Analyze → Execute (Using Tools) → Review & Validate → Deliver Result.
    - Example Task (prompt di esempio): `/agent code Implement a new feature to allow users to create a portfolio. Requirements: - Use Next.js and TypeScript - Add API route with validation - Write unit tests - Follow existing code style - Update documentation`
    - Tools & Integrations: Codebase Access, Terminal, Web Search, Documentation, Testing Tools (Jest, Playwright), Deployment (Vercel, GitHub Actions).
    - Best Practices: istruzioni chiare e specifiche; includere contesto e percorsi dei file; rivedere e validare l'output degli agenti; task piccoli e modulari; usare gli agenti per i lavori ripetitivi e lunghi; testare sempre prima del deploy; aggiornare la documentazione dopo cambi importanti.
    - Safety & Limitations: non condividere dati sensibili o API key; rivedere sempre codice e modifiche fatte dagli agenti; gli agenti sbagliano, verifica le modifiche importanti; non dare accesso alla produzione senza review.
    - Future Enhancements: agenti più specializzati (UI/UX, SEO, Analytics); collaborazione multi-agente; integrazione con tool di project management (Linear, Notion); memoria per avere più contesto; code review automatica migliore.
- Da verificare: è un esempio dell'autore, non uno standard; il contenuto di `DATABASE.md`, `SECURITY.md`, `CODE_STYLE.md` e `TESTING.md` non si vede (solo i nomi nella barra laterale).
