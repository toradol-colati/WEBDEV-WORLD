---
evergreen: true
---
see also ([[70 AI per lo sviluppo/Claude|Claude]])
- Security Guidance by Anthropic ([[70 AI per lo sviluppo/Claude|Claude]])

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC Sicurezza]]
- [[prompts for cybersecurity]]: prompt di audit
- [[cybersecurity certs]]: certificazioni

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 12 repo GitHub per mettere in sicurezza un'app (post @data_science_geek_learning)
Carosello Instagram del 2026-11-13: [link](https://www.instagram.com/p/Dfsaf2Dyaod/). Idea: il codice scritto in fretta dall'AI va controllato prima di andare in produzione; questi repo servono per audit del codice, ricerca di vulnerabilità, scansione dei segreti e sicurezza delle app con AI.

- **Strix**: tester di sicurezza automatico (già citato in [[Claude skills and plugins]])
- **Cloudflare Security Audit**
- **Trivy**: scanner di vulnerabilità
- **Nuclei**: scanner di vulnerabilità
- **TruffleHog**: trova segreti (chiavi, token) nel codice
- **NVIDIA SkillSpector**
- **Semgrep**: analisi statica del codice
- **OpenAI Codex Security**
- **ClamAV**: antivirus
- **Claude Code Security Review**
- **BLA (Blind LLM Agents)**
- **Microsoft PyRIT**: red teaming di sistemi AI

Da verificare:
- Nomi esatti, owner e link dei repo: il post dice che i link sono nei commenti, che non ho. Non li ho aggiunti per non inventarli.
- Le stelle mostrate nel post (Strix 75.243, Cloudflare Security Audit 71.491, Trivy 39.285, Nuclei 32.852, TruffleHog 29.267, NVIDIA SkillSpector 25.770, Semgrep 17.635, OpenAI Codex Security 12.777, ClamAV 7.548, Claude Code Security Review 6.866, BLA 5.507, PyRIT 4.803) sembrano gonfiate per alcuni repo.
- Le descrizioni brevi qui sopra sono mie: il post mostra solo i nomi.

> [!quote]- Testo del post
> 12 GITHUB REPOS TO SECURE YOUR APP — # Repository / Stars: 1 Strix 75,243 · 2 Cloudflare Security Audit 71,491 · 3 Trivy 39,285 · 4 Nuclei 32,852 · 5 TruffleHog 29,267 · 6 NVIDIA SkillSpector 25,770 · 7 Semgrep 17,635 · 8 OpenAI Codex Security 12,777 · 9 ClamAV 7,548 · 10 Claude Code Security Review 6,866 · 11 BLA (Blind LLM Agents) 5,507 · 12 Microsoft PyRIT 4,803. Search completed! Found 12 repositories.
>
> Didascalia: "🚨 Worried about the 2,000 lines of code your AI wrote last night and pushed into production? AI can write code fast. But can it write secure code? Here are 12 GitHub repositories to help audit code, detect vulnerabilities, scan secrets and secure your AI-powered applications. 🛡️ 👇 Repository names, descriptions & links in the comments. 💾 Save this for your next project!"

> [!warning] Nota dell'AI
> Le descrizioni brevi accanto a Trivy, Nuclei, TruffleHog, Semgrep, ClamAV e PyRIT e il commento "sembrano gonfiate" sulle stelle li ho aggiunti io, non sono nel post. Il post mostra solo nomi e stelle.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Controllare le skill prima di installarle (video @semplice.ai)
Le skill scaricate da GitHub possono contenere codice malevolo che ruba dati o chiavi API (girano con i permessi dell'agente). Secondo il video NVIDIA ha pubblicato una skill che controlla le skill: la installi e la dai a Claude insieme a un prompt e alla skill che vorresti installare; lei analizza ogni skill installata cercando malware o tentativi di attacco.
- Nell'audio il nome suona come "skillspack": molto probabilmente è **NVIDIA SkillSpector**, già nella lista dei 12 repo qui sopra.
- Vedi anche l'avviso "Review skills before use; they run with full agent permissions" in [[Claude skills and plugins]].
- Da verificare: nome esatto e repo della skill (non mostrati nel video); il prompt viene mandato solo a chi commenta "SICURO".
- Video: https://www.instagram.com/reel/Dej_R1XoUzb/

> [!quote]- Trascrizione
> ti hackereranno il tuo cloud se non cominci appunto a salvaguardare le skill che installi la guitar ma grazie a dio Nvidia ci ha pensato per noi quindi abbiamo una nuova skill che si chiama skillspack che potete indirettamente andare a trovare su guitar che vi permetterà di salvaguardare e di controllare tutte le skill che scaricate affinché non ci siano appunto delle introduzioni malevole di intento per hackerarvi il sistema date in pasto questo prompt al vostro cloud insieme appunto alla skill che installereste e osserverà, guarderà ogni skill che avete installato per vedere se ci sono malware o possibili sistemi di hackeraggio all'interno di quelle skill che appunto vogliono rubarvi i dati o addirittura le chiavi app prego

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Cloudflare security-audit-skill (video @waitwhatdidyoudo)
Scenario del video: app fatta in vibe coding, online da sei ore, e qualcuno scarica tutti gli utenti (email, telefoni) perché l'endpoint degli utenti non controlla chi fa la richiesta. L'agente che ha scritto il codice non trova da solo i propri buchi.
- **security-audit-skill** di **Cloudflare**: open source, licenza MIT, si installa con una riga. È la skill da cui è partito il loro sistema interno di bug hunting (è il "Cloudflare Security Audit" della lista dei 12 repo qui sopra).
- Uso: punti l'agente sul repo e scrivi `security audit this codebase`.
- Come lavora: mappa l'app, manda agenti separati su ogni input, poi un altro agente prova a smentire ogni finding prima di riportarlo (meno falsi positivi).
- Secondo le note di Cloudflare un singolo giro trova circa la metà di quello che trovano più giri: lanciala più volte e prima di ogni lancio.
- Da verificare: comando di installazione e link al repo (mandati solo a chi commenta "AUDIT").
- Video: https://www.instagram.com/reel/De9bqWtoARc/

> [!quote]- Trascrizione
> Claude, someone's downloading every user we have! Every user? Emails, phone numbers, all of it! We've been live six hours! The user's endpoint doesn't check who's asking. You wrote the user's endpoint! You said just make it work. It works really well. Lock it down and find whatever else you missed! I'm not great at checking my own homework. But Cloudflare just open-sourced the skill that started their own bug-hunting system. Free! Cloudflare. For free. MIT license. One line to install. What does it actually do? Maps the app, sends hunters after every input, then a different agent tries to prove each finding wrong. And? Four confirmed. Including the one that's live right now. Patch that first! Done! Want me to run it again? Why again? Their own notes say one run finds about half. Run it before every launch.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Cloudflare Security Audit, secondo video (video @riccardo.belli)
Stessa skill della sezione sopra; dettagli in più:
- È la skill che Cloudflare usa per attaccare il proprio codice; secondo il video il loro sistema ha trovato più di 7.000 problemi di sicurezza.
- Gli agenti cercano dai login al database fino al **prompt injection**, se l'app usa l'AI.
- Alla fine arrivano solo i problemi veri, con il punto esatto del codice.
- Consiglio: non mettere online un'app fatta con l'AI prima di averla usata.
- Da verificare: il numero 7.000 è del creator.
- Video: https://www.tiktok.com/@riccardo.belli/video/7702769650538417430

> [!quote]- Trascrizione
> Non mettere online un'app fatta con le AI fino a che non hai usato questa skill di Cloudflare. È la skill che Cloudflare usa per attaccare il proprio codice. Questo sistema costruito da Cloudflare ha trovato più di 7000 problemi di sicurezza da sistemare. E adesso l'hanno regalata a tutti. Ti basta installarla su Cloudcode e lei si fa una mappa di tutta la tua app, poi manda una squadra di agenti AI a caccia, dai login al database fino al prompt injection, se la tua app usa le AI e ogni problema che trovano passa ad un agente che ha un solo compito, dimostrare che non esiste. Così alla fine ti arrivano solo i problemi veri, con il punto esatto del codice dove stanno.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### BLA (Blind LLM Agents): proteggere la build dai cloni fatti con l'AI (video @piperbailey991)
È il BLA della lista dei 12 repo sopra. Problema: un agente AI legge la build pubblicata (se hai detto a Claude di saltare la pulizia, i file escono leggibili) e ricostruisce l'app per farne un clone a metà prezzo.
- Repo: **qybaihe/bla** su GitHub, licenza MIT, gratis.
- Cosa fa: semina esche (decoy) nella build, consuma il budget di analisi dell'agente che copia e lo manda su piste false ("blinds the copier" → exhaust → hallucinate).
- Prima di ogni rilascio:
  1. `npx bla-agents harden .` nella root del progetto
  2. rifai la build e controlla che l'app funzioni esattamente come prima
  3. pubblica la build "hardened", mai quella grezza
- Secondo la loro tabella di red-team, l'agente di reverse engineering fallisce su 12 tipi di file.
- Limite dichiarato: strumenti come Ghidra e Frida non sono ancora stati testati; è un rallentamento per i copiatori AI, non una cassaforte.
- Da verificare: nome del pacchetto npm e del repo presi dalla didascalia; controllare il README prima di usarlo.
- Video: https://www.instagram.com/reel/DfaTZHlh-k0/

> [!quote]- Trascrizione
> Claude, someone cloned our whole app last night! Cloned? Our screens, our features, and half the price! It went live this morning! An AI pulled our app apart, file by file. Everything we shipped, it read. You're the one who built it! You told me to ship fast and skip the tidy up. So I left it very easy to read. Fix it before they clone the next one! I can't beat a copy bot by myself. But there's a free shield trending on GitHub right now. B-L-A. Free! Free. Against AI. MIT license. One command to run it. So what does it do? It plants decoys, wears out the bot's budget, and leaves it chasing things that don't exist. And? They tested 12 kinds of files. The bot failed on every one. Push that version now! Done! Your customers won't see any difference. Does it stop everything? Even their notes say a few tools haven't been tested. Protect every build before you launch. Protect every build before you launch. [segue audio senza senso]

%% Sezione aggiunta da AI: video del 2026-12-17 %%
- 5 prompt per far provare a Claude Code gli attacchi più comuni sulle app vibe-coded (utenti di prova Mario/Giulia, IDOR, chiave Supabase, file pubblici, dati in eccesso): [[prompts for cybersecurity#5 prompt per testare se un'app vibe-coded è sicura (video @lucadidomenicostudio)]]

%% Sezione aggiunta da AI: video del 2026-12-17 %%
- Claude Security, plugin ufficiale Anthropic per cercare vulnerabilità (scan del codebase, delle modifiche, patch da approvare): [[Claude skills and plugins#Top 5 plugin da installare in Claude: OmniRoute, Superpowers, Caveman, Claude Code Setup, Claude Security (post @techvyro)]]
