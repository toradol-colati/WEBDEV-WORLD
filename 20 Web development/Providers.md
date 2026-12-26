---
evergreen: true
---

# backend providers
see also [[on backend]]
- Supabase
- Firestore
- Convex (uses typescript)
- railway
- fly.io
- koyeb
- Pocketbase (github repo)
- Appwrite (github repo)
# frontend providers
### free
- Cloudflare Pages
-  Render
- Firebase Hosting
- coolify (da github)
- dify (github repo)
#### a pagamento oltre una soglia
- netlify
- heroku
- vercel
# full-stack services
- deno deploy
- surge
- replit
- Openship (github repo) is a self-hosted deployment platform
# cloud
- glitch
- supabase
- pythonanywhere
- Appwrite (github repo)
# auth providers
- Better Auth
- Appwrite (github repo)

# payments
- Polar (github repo)
- Appwrite (github repo)

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC Web]]
- [[multi-OS tech stack]]: Supabase e RevenueCat per le app
- [[list of APIs]]: Clerk e altri servizi
- [[booking]]: cal.com self-hosted
- [[make backups]]: backup dei database gestiti
- [[on backend]]: concetti di backend

> [!warning] Da verificare (nota aggiunta da AI)
> Alcune voci sono in una categoria non precisa o superate: Firestore è un database, non un provider di hosting; Dify è una piattaforma per app LLM, non hosting frontend; Coolify è un PaaS self-hosted (backend e frontend); Render fa anche backend; Heroku non ha più un piano gratuito; Glitch ha chiuso l'hosting dei progetti nel 2025 (da verificare sul loro sito).

%% Sezione aggiunta da AI: post del 2026-12-17 %%
### 6 repo GitHub open-source (post @replace.so)
Openship, Polar, PocketBase e Appwrite erano già nella lista sopra; qui le descrizioni dalle slide. Screenize e DeepDiagram sono nuovi.
- **Openship** (github.com/oblien/openship, ~12k stelle): piattaforma di deploy self-hosted che fa build, deploy, routing e sicurezza delle app con CI/CD, da desktop, web o CLI. "Deploy anything. Own everything."
- **Polar** (github.com/polarsource/polar, ~10k stelle): "the billing stack for the intelligence era"; per far pagare software AI con usage billing, abbonamenti, crediti, metering, checkout, tasse e pagamenti.
- **PocketBase** (github.com/pocketbase/pocketbase, ~61k stelle): backend open-source in Go in un solo file, con database SQLite integrato, sottoscrizioni realtime, gestione utenti e file, dashboard admin.
- **Appwrite** (github.com/appwrite/appwrite, ~57k stelle): backend open-source per app web, mobile e AI: autenticazione, database, storage, functions, realtime, API e hosting.
- **Screenize** (github.com/syi0808/screenize, ~600 stelle): registratore dello schermo open-source per macOS che aggiunge da solo zoom ed effetti al cursore; poi si modifica su una timeline e si esporta. Alternativa gratis ai tool a pagamento per le demo.
- **DeepDiagram** (github.com/LingyiChen-AI/DeepDiagram, ~900 stelle): trasforma testo e input multimodali in mappe mentali, diagrammi, grafici e infografiche, con modifica ed export assistiti dall'AI.
- Da verificare: gli URL dei repo sono letti dalla barra del browser negli screenshot (piccoli); stelle a settembre 2026.
- Post: https://www.instagram.com/p/Ddj6zP4gKi6/

> [!quote]- Testo delle slide
> 6 Github repos so good they shouldn't be free. A hand-picked list of free open-source Github repositories worth trying.
> Openship ★ 12,389. Openship is a self-hosted deployment platform that builds, deploys, routes, and secures apps with CI/CD through desktop, web, or CLI interfaces. (Deploy anything. Own everything.)
> Polar ★ 10,273. Meet Polar. The billing stack for the intelligence era. Polar helps AI startups monetize software with usage billing, subscriptions, credits, pricing models, metering, checkout, tax, and payment support.
> Pocketbase ★ 61,119. PocketBase is an open-source Go backend that bundles an embedded SQLite database, realtime subscriptions, user and file management, an admin dashboard, and.
> Appwrite ★ 57,424. The open-source cloud for agents & devs. Appwrite is an open-source backend platform for web, mobile, and AI apps, combining authentication, databases, storage, functions, realtime, APIs, and hosting.
> Screenize ★ 605. Screenize is an open-source macOS recorder that automatically adds zooms and cursor effects, then lets users edit recordings on a timeline and export them. (Record your screen. Let auto-zoom do the rest.)
> DeepDiagram ★ 930. DeepDiagram turns natural-language and multimodal inputs into interactive mind maps, diagrams, charts, and infographics with AI-assisted editing and export. (Natural Language Powered Intelligent Diagram Generator)
> Follow for more useful open-source finds.
> Didascalia: "6 Github repos so good they should NOT be free at all 🫣 #opensource #github"

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 15 piattaforme di hosting gratuite (post @web_development_wizard)
Quasi tutte sono già sopra. Nuova: **GitHub Pages** per i siti statici. Utile l'etichetta per tipo di progetto:
- Static: GitHub Pages, Cloudflare Pages, Surge
- Frontend: Vercel, Netlify
- Full stack: Render · Web app: Firebase Hosting · Backend: Railway, Supabase
- App: Fly.io, Glitch · Cloud app: Koyeb · Edge: Deno Deploy · Progetti: Replit · Python: PythonAnywhere
- Controlla sempre i limiti del piano gratuito prima del deploy.
- Da verificare: Glitch secondo questa nota ha chiuso l'hosting nel 2025; Vercel e Netlify diventano a pagamento oltre una soglia.
- Post: https://www.instagram.com/p/Dd_Vn_wNy6u/

> [!quote]- Testo della slide
> 15 FREE HOSTING PLATFORMS — Vercel (Frontend), Netlify (Frontend), GitHub Pages (Static), Cloudflare Pages (Static), Render (Full Stack), Firebase Hosting (Web Apps), Railway (Backend), Fly.io (Apps), Koyeb (Cloud Apps), Deno Deploy (Edge), Surge (Static), Replit (Projects), Glitch (Apps), Supabase (Backend), PythonAnywhere (Python). Check free limits before deploying.
>
> Didascalia: "Free hosting can take your project from localhost to live without spending a dollar. 🚀🌐 These 15 platforms give developers options for hosting frontend projects, static sites, backend apps, APIs, and even full-stack projects. From Vercel and Netlify to GitHub Pages, Render, Railway, Supabase, and more — there's an option for almost every type of project. Just remember: free plans have different limits, so always check the current pricing and usage restrictions before deploying. Which hosting platform do you use most? 👇 Save this list for your next project 🔖"

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Stack gratis per lanciare una startup a 0 $/mese (video @peterstewiestartup)
Un servizio per ogni livello, tutti con un piano gratuito, finché il business non giustifica una spesa ("non ti serve un'infrastruttura per 10 milioni di utenti quando ne hai 10").
- **Frontend: Cloudflare Pages**. Colleghi il repo GitHub e ogni push fa build e deploy; rete globale di Cloudflare, domini personalizzati, SSL automatico.
- **Backend e database: Convex**. Funzioni e query scritte dentro l'app, al posto di API + database + WebSocket. È reattivo: quando i dati cambiano lo schermo si aggiorna da solo (`useQuery(api.tasks.list, { boardId })`). Adatto a dashboard, app collaborative, notifiche, tempo reale.
- **Auth: Better Auth**. Open source (MIT), gira dentro la tua app e gli utenti restano nel tuo database. Email e password, social login, sessioni, 2FA, organizzazioni, plugin; nessun costo per utente.
- **Analytics: PostHog**. Funnel (dove la gente abbandona), session replay, feature flag, esperimenti, error tracking. Vedi [[Google Analytics]].
- **Storage: Cloudflare R2**. Compatibile con S3, quindi funzionano quasi tutti gli strumenti S3; nessun costo di egress (download dei file).
- Dalla descrizione: Cloudflare ora consiglia Workers per i progetti nuovi (anche l'hosting statico su Workers è gratis).
- Da verificare (dalla descrizione del post): Cloudflare Pages banda statica illimitata e 500 build/mese; Convex 1 milione di chiamate/mese; PostHog 1 milione di eventi e 5.000 registrazioni/mese; "10 TB di video al mese ≈ 912 $ di banda su S3, 0 $ su R2".
- Video: https://www.instagram.com/reel/DeHYCIpColc/

> [!quote]- Trascrizione
> Here are five tools you can use to deploy your startup almost completely for free. Not just a landing page, a real product. Front-end, back-end, authentication, analytics and file storage. Most of what you need to launch. First, Cloudflare pages for your front-end, the part your users see. Connect your GitHub repository and every push builds and deploys your site by itself. It runs on Cloudflare's global network so it loads fast everywhere. You get custom domains, automatic SSL and a very generous free tier. Enough for a landing page, a dashboard or a SaaS front-end. Second, Convex for your back-end and database. That is the brain of your app, where data and logic live. Normally, you wire together an API, a database, web sockets and a lot of glue code. Convex gives you all of that in one place. You write your functions and queries directly inside your app. And it is reactive. When the data changes, the screen updates by itself. Great for dashboards, collaborative apps, notifications and anything real-time. And it has a free plan. Third, better auth for authentication. Sign up, log in and everything around it. Most auth tools are a service you rent and your users live on their platform. Better auth is open source and it runs inside your own application. Email and password, social login, sessions, two-factor authentication, even organizations. Need more? Add it with plugins. So your users stay in your database. You keep control and it costs nothing. Fourth, PostHog for product analytics. Once people use your product, you need to know what they are actually doing. Where do they drop off? Which features do they use? Do they finish onboarding? Why are they cancelling? PostHog answers that. Funnels show where people leave. Session replay lets you watch a real user move through your app. Feature flags turn on a feature for only some users. Plus experiments and error tracking. All in one platform with a generous free tier. And finally, Cloudflare R2 for file storage. Images, videos, documents, user uploads, backups. It speaks the same language as Amazon S3. So most S3 tools work with it. But the big advantage is egress. Many cloud providers charge you when people download your files. R2 does not. A big deal if you serve lots of images or video. So your free startup stack looks like this. Cloudflare pages for the front end, convex for the back end and database. Better auth for authentication. PostHog for analytics and R2 for storage. Enough to build, launch, measure and serve real users without a giant cloud bill. You do not need infrastructure for 10 million users when you have 10. Ship the product. Get users. Get revenue. Then pay for infrastructure when the business earns the right to need it.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Perché lasciare Supabase per Convex (video @tobi.the.og)
Opinione personale (dice di non essere sponsorizzato).
- **Contro Supabase**: per passare a Pro un progetto devi passare a Pro anche tutti gli altri; i progetti gratuiti vengono messi in pausa dopo 7 giorni di inattività (scomodo per idee in prova o senza ancora utenti).
- **Pro Convex** (già nella lista in cima): scritto in TypeScript, quindi errori in compilazione se usi un campo che non esiste nel database; tempo reale nativo, web e app mobile si aggiornano insieme; free tier generoso e progetti mai in pausa; si può fare **self-hosting**, quindi meno rischio di vendor lock-in.
- Dalla descrizione, non provati da lui: **Neon**, **InstantDB**, o Postgres self-hosted, a seconda del caso.
- Da verificare: le regole di prezzo di Supabase (l'upgrade "tutti insieme" e la pausa dopo 7 giorni) e il free tier di Convex oggi. La coda ripetuta "So that's not what I'm doing" della trascrizione è un errore di trascrizione, tagliata qui sotto.
- Video: https://www.instagram.com/reel/DWfJSeKAa9N/

> [!quote]- Trascrizione
> I've stopped using Supabase in all of my projects, and here's why you might want to as well. The first issue I have with Supabase is their pricing model. You see, they do this weird thing where if you want to upgrade one project from free to pro, you have to upgrade all the others as well. And honestly, this is really weird. I don't know why they do this. The other issue is one that everybody is familiar with, where they pause your projects after seven days of inactivity. This is super annoying if you're testing out new ideas, or you're still trying to get distribution and traction for your product. So the big question is, what am I using now? I've actually switched to Convex, and I'm not sponsored, by the way. These are all my own opinions. They don't even know how I'm making this video. One of the things I like about Convex is that it's actually written in TypeScript, so you get compile time errors if you try and reference a field that is not in your database. And that saves you from pushing a ton of bugs into production. Another thing I love about Convex is it has real time from the ground up. You don't have to do anything extra. It's just that fast. This is especially nice when you have both a web app and a mobile app. Both of them are updated instantaneously. Convex also has a generous free tier, and they never pause your project. So I'm able to tinker and play around with ideas all I want. One big concern that I originally had was vendor lock-in, because your entire backend is basically outsourced to Convex. But I recently found out you can actually self-host Convex, which is amazing. So honestly, I don't really see any downsides for now, but I'll keep you guys updated as things change.

### Quanto costa lanciare una startup con l'AI: circa 21 $/mese (video @tommyunchain)
Uno stack con un servizio per ogni pezzo, quasi tutto gratis:
- Coding: **Claude** 20 $/mese · Codice: **GitHub** gratis · **Cloudflare** gratis · Hosting: **Vercel** gratis · Dominio: **Namecheap** 12 $/anno · Errori: **Sentry** gratis · Auth: **Clerk** gratis · Database: **Supabase** gratis · Pagamenti: **Stripe** 2,9% a transazione.
- Totale dichiarato: 21 $/mese (più le commissioni Stripe).
- Da verificare: "ursell" nella trascrizione dovrebbe essere Vercel (frame non letti per quella voce); il ruolo di Cloudflare non è detto (DNS/CDN?); i limiti dei piani gratuiti; Stripe di solito aggiunge una quota fissa per transazione oltre al 2,9%.
- Video: https://www.instagram.com/reel/DVba1Q-DLl3/

> [!quote]- Trascrizione
> cloud $20 per month github free cloudflare free ursell free namecheap $12 per year sentry free clerk free superbase free strike 2.9% per transaction total $21 per month

> [!warning] Correzione (AI, stesso giorno)
> Sopra ho scritto "frame non letti per quella voce": è sbagliato. Ho letto tutti e quattro i frame salvati e mostrano solo Coding: Claude (20 $/mese), Domain: Namecheap, Authentication: Clerk (Free), Payments: Stripe (2,9% a transazione). Le etichette Codice, Hosting, Errori e Database sono mie, non a schermo; "Vercel" resta da verificare.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
- GitHub Pages passo per passo, con deploy automatico da GitHub Actions a ogni push: [[Git e CI-CD#Deploy automatico di un sito statico su GitHub Pages (video @didof.dev)]]
