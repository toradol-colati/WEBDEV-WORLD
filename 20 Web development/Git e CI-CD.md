---
evergreen: true
autore: ai
stato: non-verificato
creato: 2026-10-16
tags: [web, git, devops]
---

# Git e CI/CD

Nota scheletro da completare.

## Da coprire
- Git: commit, branch, merge vs rebase, pull request
- Flusso di lavoro (es. trunk-based o feature branch)
- `.gitignore` e segreti: mai committare `.env` (vedi [[other basic concepts]])
- GitHub Actions: test e deploy automatici a ogni push
- Ambienti: sviluppo, staging, produzione, e variabili d'ambiente per ciascuno
- Preview deploy (Vercel, Netlify, Cloudflare Pages), vedi [[Providers]]

Questo vault stesso è versionato con Git (plugin Obsidian Git).

Indice: [[MOC Web]]

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### Video lunghi per imparare GitHub Actions, Docker, Kubernetes e Terraform (video @certgames.com)
Il video consiglia un corso YouTube per ognuno; i link sono nei commenti (non salvati). Dai frame si leggono i titoli:
- Docker: si vede solo il logo, titolo del corso non leggibile.
- "Learn Kubernetes", circa 5 ore e 53 minuti, con il logo di freeCodeCamp.
- "Terraform Tutorial on AWS", circa 36 minuti.
- "GitHub Actions BEGINNER to PRO!", circa 3 ore e 42 minuti.
- Da verificare: cercare i titoli su YouTube; il Docker non è identificabile. Docker è anche tra gli argomenti da aggiungere in [[MOC Fondamenti]].
- Video: https://www.tiktok.com/@certgames.com/video/7624528577614171423

> [!quote]- Trascrizione
> If you want to learn this, then watch this. If you want to learn this, then watch this. And if you want to learn this, then you absolutely need to watch this. But if you want to learn this, then you should watch this. And follow this if you want more videos like this.

%% Sezione aggiunta da AI: video del 2026-10-23 %%
### Git cheat sheet: dove lavorano i comandi (post @pre_placement_preparations)
- 5 aree: **Stash** (modifiche a metà messe da parte), **Working directory** (dove modifichi), **Staging area / index** (prepari il prossimo commit), **Local repository / HEAD** (commit salvati), **Remote repository / origin** (codice condiviso).
- Working → Staging: `git add`. Staging → Local: `git commit` (`git commit -a` salta lo staging). Local → Remote: `git push`.
- Remote → Local: `git fetch`. Remote → Working: `git pull` / `git merge` / `git rebase`. Remote → Working: `git clone`.
- Indietro: `git reset` (dallo staging), `git checkout HEAD` e `git checkout` (ripristinano i file), `git diff` (working vs staging), `git diff HEAD` (working vs ultimo commit).
- Stash: `git stash --all`, `git stash push`, `git stash list`, `git stash apply`, `git stash pop`, `git stash drop`, `git stash clear`.
- Post: https://www.instagram.com/p/De1wQKXScDY/

> [!quote]- Testo delle slide
> Git cheat sheet: where common commands work and how data flows. LOCAL: STASH (stack) · WORKING · STAGING (index) · REPOSITORY (HEAD) — REMOTE: REPOSITORY (origin). Comandi: git init, git clone, git stash --all, git stash push, git add, git commit, git push, git list [stash list], git reset, git stash apply, git commit -a, git stash pop, git pull / git merge / git rebase, git stash drop, git fetch, git clear [stash clear], git checkout HEAD, git checkout, git diff HEAD, git diff.
> Didascalia: Git commands make more sense when you understand what happens behind the scenes. Every git add, commit, push, pull, or reset moves or manages changes across different areas of Git. → Working Directory: Where you make changes to your code. → Staging Area: Where you prepare changes for the next commit. → Local Repository: Where committed changes are stored. → Remote Repository: Where you share and sync code with others. → Stash: Where you temporarily save unfinished changes. Understanding how these areas connect makes Git much easier to work with, especially when resolving conflicts or recovering changes.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### CI/CD spiegato: pipeline, delivery vs deployment, canary (video @rick.theengineer)
- Il problema: deploy a mano via SSH (pull, install, build, restart) → basta dimenticare un passo, per esempio la migrazione del database, e il sito va giù con un 502.
- **CI** risponde a "questo codice si può fare merge?". A ogni push la pipeline: install delle dipendenze → linter → unit e integration test → build → scan delle vulnerabilità (a schermo `npm audit --audit-level=high`). Se un passo fallisce la pipeline diventa rossa e il merge è bloccato.
- **CD** risponde a "si può rilasciare in sicurezza?". Il codice testato diventa un artefatto (spesso un'immagine Docker, pushata su un registry) → staging con altri controlli → produzione.
- **Continuous delivery**: in produzione ci va solo dopo che un umano clicca "deploy". **Continuous deployment**: se tutti i controlli passano va in produzione da solo.
- Sequenza a schermo: PUSH → INSTALL → LINT → TEST → BUILD → SCAN | IMAGE → STAGING → APPROVE → PROD, definita in `.github/workflows/ci-cd.yml` (trigger `on: push: branches: [main]` e `pull_request`, job `test` su `runs-on: ubuntu-latest`).
- Se va male in produzione: rolling deployment, blue-green, oppure **canary** (5% degli utenti → 25% → 50% → 100%, rollback appena sale l'error rate).
- Monitoring: non basta "il server è partito?", servono health check, error rate e latenza (a schermo una dashboard Grafana/Prometheus con requests/s, latenza P95, error rate, health checks). Un deploy può riuscire con l'app comunque rotta.
- Il punto vero non è la velocità: il deploy è scritto come codice, quindi ogni rilascio segue sempre gli stessi passi.
- Video: https://www.instagram.com/reel/DeCf1khst4y/

> [!quote]- Trascrizione
> CICD explained. Are you still uploading code to production by hand? You SSH into the server, pull the latest code, run some random commands, restart the app, and hope nothing breaks. That is risky, because a human has to remember every step. CICD automates that work, and it has two parts, continuous integration and continuous delivery, or continuous deployment. Let's start with CI. Imagine five developers working on the same app. One changes authentication, another payments, another the database. Everyone is pushing code constantly. Without automation, someone has to check everything by hand. Does it compile? Do the test pass? Did somebody break the build? Is the formatting correct? Are there security issues? That gets painful fast. So with CI, every push runs a pipeline automatically. It installs dependencies, runs the linner, runs unit tests and integration tests, builds the application, and maybe scans for vulnerabilities. If something fails, the pipeline turns red, and that code is not merged until it is fixed. So CI means integrate often and automatically verify nothing broke. Now comes CD. Once the code is tested, it needs to reach an environment. Staging, then production. The pipeline builds a release artifact, maybe a Docker image, and deploys it to staging, where more checks run. With continuous delivery, a human still approves production. Someone clicks deploy. Continuous deployment goes one step further. If all checks pass, it deploys straight to production. No human needed. Here is the full flow. You push code to GitHub, which triggers GitHub actions. The test pass. A Docker image is built and pushed to a registry. Staging is updated, and health checks pass. And with continuous deployment, the new version rolls out to production automatically. But CI CD is not just about speed. It is about making releases repeatable. The deployment is written as code, so the same steps run every time. What if something still goes wrong in production? A good pipeline supports rolling deployments, blue-green deployments, or Canary releases. With Canary, only 5% of users get the new version first. If error rates stay normal, go to 25%, then 50%, then 100%. If things break, you roll back. This is where monitoring matters. A deployment should not just ask, did the server start? Are health checks failing? Because a deployment can succeed while the app is still broken. So remember it like this. CI answers. Is this code safe to merge? PreCD answers. Can we safely release it? Together, they turn software delivery from a manual ritual into an automated pipeline. From code change, to tested software, to production.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
- Rollback con blue-green come ultima domanda della checklist prima del deploy: [[other basic concepts#Le domande prima del deploy (video @sayed.developer)]]

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Deploy automatico di un sito statico su GitHub Pages (video @didof.dev)
Ogni push su `main` mette online la nuova versione del sito, gratis. GitHub Pages è tra gli hosting gratuiti in [[Providers]].
1. Nel repo: **Settings → Pages → Build and deployment → Source**: scegli **GitHub Actions** invece di "Deploy from a branch".
2. Crea la cartella `.github/workflows/` (il nome deve essere esattamente questo); il file dentro può chiamarsi come vuoi, per esempio `deploy.yml`.
3. Il workflow parte al push su `main`, ha i permessi per Pages e usa il `GITHUB_TOKEN` che GitHub inietta da solo.
4. Un solo job `deploy` (environment `github-pages`, `runs-on: ubuntu-latest`) con questi step, come a schermo:
   - `actions/checkout@v4`
   - `actions/setup-node@v4` con `node-version: 20` e `cache: "npm"` (per Python, Go, Rust usi il setup del tuo linguaggio)
   - `npm ci` (come `npm install`, ma pensato per la CI)
   - `npm run build`
   - `actions/configure-pages@v4`
   - `actions/upload-pages-artifact@v3` con `path: "./dist"` (la cartella di build di Vite/Astro)
   - `actions/deploy-pages@v4`
5. Nel riquadro "About" del repo c'è una casella per usare l'indirizzo GitHub Pages come sito del progetto. A schermo, nelle impostazioni, anche "Custom domain" ed "Enforce HTTPS".
- Da verificare: il template completo è nel repo dell'autore citato nel video ("school item browser", nome non chiaro dall'audio); le versioni delle action vanno aggiornate.
- Video: https://www.instagram.com/reel/DVx9VFoAteN/

> [!quote]- Trascrizione
> Che puoi ammettere un sito online su GitHub Pages non ci vuole niente? Tu c'è la tua repo, vai su settings, poi vai qua sulla sinistra e ci sta Pages Assicurati solo che qua ci sia, invece che deploy da branch, GitHub Action Quindi qua avrai normalmente il tuo sito, questo è molto semplice, c'è un HTML e qui c'è diversi JavaScript Ma questa è la cartella che ti interessa, .githubworkflows Molto importante che si chiami così, eh, deve chiamarsi così I file che ci metti dentro li puoi chiamare come vuoi, però lo chiamiamo deploy.yaml E trovi i template già fatti, lo puoi prendere dalla mia repo, school item browser, che è il prossimo video vi toccio vedere Per vederla velocemente, gli dice attivati quando qualcuno puscia sul main, questi sono i permessi Poi hai bisogno del tuo GitHub token, ma non ti preoccupare, diciamo, le GitHub Action Proprio perché così è automaticamente iniettato nel contesto e tu devi semplicemente dargli del testo, non devi fare nient'altro Ripeto, valla a vedere, però sostanzialmente quello che fai poi è un unico job, che si chiama deploy, che ha diversi step Checkout, prende il codice, prepara node, ma solo perché questo è un progetto fatto con bit, quindi nell'ecosistema node Se lo stai facendo in Python, metterai il setup Python, go, rast, qualsiasi cosa C'ha il codice, c'ha un ambiente con node, è quello che ho anche definito la versione, li fai npm CI, che è come npm install, ma ha fatto CI A qual punto chiama npm run build, prende tutto il tuo source code, lo trasforma in una cartella, che è quella che effettivamente è il tuo sito, tutto ottimizzato, che vuoi esporre Io sto usando Astro, infatti me la chiama dist, e come vedi poi c'è un altro configure pages, upload page artifact, che è la dist sostanzialmente E infine chiama deploy pages Torna sulla tua repo, come vedi qua c'è l'ingranaggio e dovrebbe anche dirti lui con una checkbox, vuoi usare questo qua di GH page? Un modo semplice e veloce per farti un bel curriculum, comunque questo è per il prossimo video, come vedi posso scrivere, posso refreshare, ma questo non è local storage E' letteralmente un database SQLite che viene seguito all'interno del browser, lo vediamo nel prossimo video
