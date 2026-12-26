---
evergreen: true
---
- GSD (Get Shit Done): stop overwhelming AI with huge tasks
- Ralph Loop: iterates coding attempts to refine and improve the final code generated
- PONYTAIL: writes only the necessary amount of code
- Coderabbit: an autonomous code reviewer

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC AI tooling]]
- [[Claude skills and plugins]]: plugin per Claude

> [!info] Contenuto duplicato
> PONYTAIL è anche in [[Claude skills and plugins]].

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 3 funzioni di Antigravity poco usate (carosello @web_pros)
1. **Agent Skills**: invece di ripetere ogni volta le stesse istruzioni, le trasformi in skill riutilizzabili del progetto ("teach once, reuse everywhere"). Nello screenshot: Next.js Expert, UI/UX Implementer, Database Specialist, Code Reviewer, Deployment Expert.
2. **Rules + Agent Manager**: scrivi una volta le regole del progetto (architettura, coding standard, naming, vincoli "non fare mai X") che gli agenti seguono sempre; poi dall'Agent Manager dai compiti separati a più agenti in parallelo (es. frontend, backend, testing, documentazione) invece di farli fare in fila a uno solo.
3. **Verifica nel browser**: fai implementare la UI all'agente, poi gli fai aprire il sito in esecuzione e controllare cosa si vede davvero. Ciclo build → open → inspect → iterate: "il codice non è ciò che vede l'utente".
- Da verificare: un commento sotto il post dice che queste opzioni non si trovano né nell'IDE né nell'app di Antigravity; controlla i nomi dei menu nella versione attuale.
- Post: https://www.instagram.com/p/Dd1MIkwFK__/

> [!quote]- Testo delle slide
> 3 Antigravity secrets you might not use. For vibe coders.
> Secret 01: Agent Skills. Give your agent reusable capabilities. Instead of repeating the same instructions every time, turn them into reusable, project-specific skills. Teach once. Reuse everywhere.
> Secret 02: Rules + Parallel Agents. Encode your project rules once, then let multiple agents work on separate tasks. Project rules: architecture, coding standards, naming conventions and 'never do X' constraints. Agent Manager: delegate separate tasks to multiple agents instead of making one agent handle everything sequentially.
> Secret 03: Don't trust the code. Check the screen. Let the agent implement the UI, open the running site, inspect what it actually sees, and iterate. 01 Build, 02 Open, 03 Inspect, 04 Iterate. Code ≠ what the user sees.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Antigravity Awesome Skills: oltre 1.272 skill (video @uptodivyansh)
Video-meme ("POV: stavi per dormire, poi hai trovato il repo"); il contenuto è nello schermo:
- **Antigravity Awesome Skills**: raccolta curata di 1.272+ skill agentiche universali per assistenti di coding: Claude Code, Gemini CLI, Codex CLI, Antigravity IDE, GitHub Copilot, Cursor, OpenCode, Adal. Playbook per pianificazione, coding, debugging, test, security review, infrastruttura, product thinking. ~21.000 stelle a schermo.
- Una skill è un piccolo file markdown che insegna all'agente un compito specifico (es. il "Deployment Protocol" dell'azienda, la sintassi di AWS CloudFormation).
- **Installazione** (a schermo): `npx antigravity-awesome-skills` (di default in `~/.gemini/antigravity/skills`, con `--path` per altre cartelle); verifica con `test -d ~/.gemini/antigravity/skills && echo "Skills installed in ~/.gemini/antigravity/skills"`. Poi gli "Starter Packs" in `docs/users/bundles.md` per il proprio ruolo.
- Da verificare: proprietario del repo su GitHub (il link è solo su commento "Repo"); numero di skill e versione (a schermo sia V7.1.0 sia V6.10.0); controllare le skill prima di installarle, vedi [[AI for cybersecurity#Controllare le skill prima di installarle (video @semplice.ai)]].
- Video: https://www.instagram.com/reel/DVlh3DVkR8G/
- Trascrizione: niente di parlato (solo "Oh").

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Testo completo delle slide (@web_pros)
Dagli screenshot del carosello sui 3 segreti di Antigravity, cose che il testo sopra non riporta:
- **Slide 3, Project Rules**: le categorie di regole nel menu sono Coding Standards, Architecture Guidelines, File Structure, Naming Conventions, Security Rules, Never Do (più "Add Rule"). Esempio di Coding Standards a schermo:
  - Write clean, maintainable and modular code
  - Use TypeScript for all new files
  - Follow existing project patterns
  - Prefer server components over client components
  - Add proper error handling
  - Keep functions small and focused
- **Slide 3, Agent Manager**: Frontend Agent (Build and implement UI components), Backend Agent (Build APIs and database logic), Testing Agent (Write and run tests), Documentation Agent (Update documentation), ognuno con il suo stato (Running, Working, Idle).
- **Slide 4**: nel terminale dell'esempio l'agente lancia `npm run dev` (Next.js su `http://localhost:3000`) e poi "Open in browser" per controllare la pagina.
- Post: https://www.instagram.com/p/Dd1MIkwFK__/
