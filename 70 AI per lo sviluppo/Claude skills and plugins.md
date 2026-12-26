---
evergreen: true
---
### first of all:
anthropics / claude-plugins-official (is the official anthropic claude code setup); run the command, scans the codebase and provides the best setup.
### and also this need particular attention:
affaan-m / ECC (on github) is the full claude setup of the guy who won the anthropic hackathon

- "Find Skills" just type what you're building and searches for anything (skills, etc.) useful

- elder-plinius / CL4R1T4S (github repo that leaked Fable 5's system prompt)

- Graphify = turns any folder of code or docs into a queryable knowledge graph which would theoretically permit to spend 70x less tokens
- DeusData / codebase-memory-mcp (MCP server that indexes the repo into a knowledge graph)
- caveman (permits claude to write same functions but less code)
- ponytail (also to reduce code)

- UI/UX pro max = contains 50+ styles, 161 palettes, 57 font pairings; to pair with 21st.dev for premium 3d animated components ([[design with AI]])
- impeccable.style (gives claude a real design vocabulary) ([[design with AI]])
- transitions.dev (crafted UI animations) ([[design with AI]])
- greesock / gsap-skills (for scroll, pinnin, timeline and parallax) ([[design with AI]])
- jakubkrehel / make-interfaces-feel-better (for tiny details like shadows, spacing, hover states) ([[design with AI]])

 - ClaudeMem: Gives Claude persistent memory across sessions so it never forgets your project context.  
- Headroom: Trims bloat from your context window to stretch your tokens further.  

- Chrome DevTools MCP, from Google's Chrome Team

- SVG logos via Quiver, that uses "Arrow" AI (trained for this purpose), it also has an MCP server useful for AI

- ole lehmann "llm council" (has 5 advisors, contrarian, first principles thinker, expansionist, outsider, executor)
- "/jury split the bill" activates a jury of 12 agents that review the idea

- Strix is an automated security tester ([[AI for cybersecurity]])
- Security Guidance by Anthropic ([[AI for cybersecurity]])
- always launch a claude code /security-review ([[prompts for cybersecurity]])

- Frontend Design, also by Anthropic ([[design with AI]])
- logo-design-skill (turns claude into a logo designer) ([[4+3 logos]])

- Claude Ads (claude-ads.app - Terminal / /ads audit) ([[ads AIs]])
    /ads audit
    /ads google
    /ads meta
    /ads budget
    /ads creative
    /ads plan <type>
    /ads competitor

- kepano / obsidian-skills (github repo) so that Claude writes and link notes automatically

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC AI tooling]]
- [[Antigravity plugins]]: PONYTAIL anche lì
- [[prompts]]: LLM council anche lì
- [[MCPs]]: server MCP

> [!info] Contenuto duplicato
> Presenti anche altrove: Claude Ads in [[ads AIs]]; Quiver e Chrome DevTools MCP in [[MCPs]] e [[4+3 logos]]; i plugin di design in [[design with AI]]; LLM council e /jury in [[prompts]]; PONYTAIL in [[Antigravity plugins]].

> [!warning] Da verificare (nota aggiunta da AI)
> L'affermazione che una repo contenga il system prompt "leakato" di un modello viene da un social e non è verificata.

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### Council of High Intelligence (video @riccardo.belli)
Simile a "llm council" e "/jury" qui sopra: un consiglio di 18 "menti" discute e vota una tua decisione dentro Claude Code.
- Open source, funziona in Claude Code e in Codex.
- 18 modi di ragionare (a schermo): Aristotele, Socrate, Sun Tzu, Ada Lovelace, Marco Aurelio, Machiavelli, Lao Tzu, Richard Feynman, Linus Torvalds, Miyamoto Musashi, Alan Watts, Andrej Karpathy, Ilya Sutskever, Daniel Kahneman, Donella Meadows, Charlie Munger, Nassim Taleb, Dieter Rams.
- Funzionamento: ognuno analizza la domanda da solo, poi si criticano a vicenda in forma anonima (così nessuno si accoda al nome più famoso), poi votano. Passa con i 2/3; altrimenti riporta il disaccordo. Un "presidente" che non ha votato scrive il verdetto con punti aperti e prossimi passi.
- Esempio di domanda: "È il momento giusto per lanciare il mio prodotto o dovrei aspettare tre mesi?"
- Da verificare: nome esatto della repo GitHub e comando di installazione (non mostrati nel video).
- Video: https://www.tiktok.com/@riccardo.belli/video/7718726301930016022

> [!quote]- Trascrizione
> Questo tool mette Socrate, Sun Tzu, Finemain e Charlie Munger a discutere la tua decisione dentro CloudCode. Si chiama Council of High Intelligence. È open source e funziona sia dentro CloudCode che dentro Codex. Dentro ci sono 18 modi di ragionare, da filosofi, strateghi e scienziati. Da Aristotele fino a Machiavelli. Gli puoi fare domande come ad esempio È il momento giusto per lanciare il mio prodotto o dovrei aspettare tre mesi? Prima ognuno la analizza da solo, senza vedere gli altri. Poi si attaccano a vicenda in forma anonima, così nessuno si accoda al nome più famoso. E alla fine votano. Se due terzi sono d'accordo, la decisione passa. Se no, ti riporta il disaccordo, invece di diventare quindi un consenso. E il presidente che non ha partecipato ti scrive il verdetto. Con i punti aperti e i prossimi passi da fare.

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### Tutor "spietato" di Jane Street (video @michelecottiai)
Un unico file reso open source da Jane Street che trasforma Claude in un tutor per imparare qualsiasi materia (esempio a schermo: trading di opzioni, diviso in call e put, prezzo di un'opzione, volatilità, strategie e rischio, greche). Utile anche per lo studio in [[MOC Finanza]] e [[MOC Certificazioni]].
- Divide la materia in sotto-abilità e misura il tuo livello di partenza (voto da 0 a 5).
- Una domanda alla volta, senza darti la risposta; se sbagli, fa una domanda più stretta finché trovi l'errore da solo.
- Se rispondi giusto ti contraddice e devi difendere il ragionamento.
- Per salire di livello devi passare la prova due volte, una a memoria; a metà sessione ripropone concetti vecchi e, se sbagli, ti abbassa il livello.
- Finisce quando sai fare ogni sotto-abilità da solo e superi l'esame finale.
- Da verificare: nome della repo, comando di installazione e che sia davvero di Jane Street (link e guida solo nei DM del creator).
- Video: https://www.tiktok.com/@michelecottiai/video/7712441381070933281

> [!quote]- Trascrizione
> Jane Street, uno dei giganti del trading quantitativo, ha appena reso open source il sistema con cui allenarsi davvero con Claude. È gratis, ma quasi tutti lo molleranno dopo 10 minuti. Ecco perché. È un unico file che trasforma Claude in un tutor spietato, fatto per farti imparare davvero qualsiasi cosa. Puoi dirgli, insegnami il trading di opzioni. Lui divide la materia in sottoabilità, misura il tuo livello di partenza e ti dà un voto da 0 a 5. Poi comincia l'interrogatorio. Una domanda alla volta e la risposta non te la dà. Se sbagli, scava con una domanda più stretta, finché l'errore non lo trovi da solo. Se rispondi giusto, ti contraddice e ti costringe a difendere il tuo ragionamento sotto pressione. Per salire di livello devi superare la prova due volte, e una a memoria. A metà sessione ti tende pure un agguato con i concetti vecchi, e se ne sbagli uno, ti abbassa il livello. Finisci solo quando fai ogni sottoabilità da solo e superi l'esame finale. Ed è così che ci si allena davvero. Clicca il pulsante qui sotto e scrivimi risorsa in chat.

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### 6 skill gratis per fare video animati (video @riccardo.belli)
Skill di Claude Code che producono video/reel animati finiti sul tuo computer:
- `/zach-d-films`: trasforma una domanda in un cartone animato 3D che la spiega.
- `/minimalistic-graphics`: spiega una frase con linee semplici, un puntino che si muove e una riga di testo.
- `/stick-figure`: la tua idea diventa un cartone con omini stilizzati.
- `/breakdown`: il prodotto si "apre" e mostra i pezzi che ha dentro.
- `/map-route`: dati due luoghi, mappa 3D con il percorso animato.
- `/graph`: con i tuoi numeri, un grafico che si disegna da solo.
- Da verificare: repo o fonte da cui installarle (non mostrata nel video).
- Video: https://www.tiktok.com/@riccardo.belli/video/7716128714379021590

> [!quote]- Trascrizione
> Se scrivi slash ZackDfilms in CloudCode, ti trasforma una domanda in un cartone animato 3D che la spiega. Se scrivi slash MinimalisticGraphics, ti spiega una frase con linee semplici, un puntino che si muove e una riga di testo. Se scrivi slash StickFigure, la tua idea diventa un cartone con nomini stilizzati. Se scrivi slash Breakdown, il tuo prodotto si apre in un'animazione e ti fa vedere i pezzi che ci sono dentro. Se scrivi slash MapRoute e gli dai due luoghi, ti fa una mappa 3D con il percorso animato fra i due. E se scrivi slash Graph con i tuoi numeri, ti fa un grafico che si disegna da solo sullo schermo. Sono 6 skill gratis di CloudCode che fanno questi video finiti sul tuo computer.

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### Plugin per modelli 3D con Claude Code e Blender (video @federico_anastasi)
Plugin gratuito per Claude Code con il metodo usato per creare gli asset 3D di un gioco (tute, caschi, zaini). Chiedere direttamente un modello 3D dà "due cubi in croce" e correggerlo a parole brucia token: il 3D va fatto per ultimo.
- Metodo: 1) parti da un oggetto reale come riferimento e descrivilo bene; 2) progetto con misure reali e disegni 2D, modificabili passo passo con pochi token; 3) Claude scrive uno script Python per Blender a partire dai disegni 2D, lo esegue e controlla il risultato (ogni pezzo deve avere una funzione); 4) texture sopra, altrimenti sembra plastica; 5) i vestiti si cuciono da un cartamodello e la simulazione li fa cadere sul personaggio.
- Prima dei dettagli il gioco deve essere divertente: testa subito una versione grezza ma giocabile.
- Modelli usati: Opus per gli asset 3D, Sonnet per il codice; Fable aiuta ma non serve.
- Pensato per giochi su Unreal Engine o web; le regole sui modelli 3D valgono anche fuori dai giochi. Dentro ci sono link a risorse per corpi, vestiti, animazioni e texture.
- Si installa "in due comandi" dal GitHub del creator.
- Da verificare: nome della repo e comandi di installazione (non mostrati nel video).
- Video: https://www.tiktok.com/@federico_anastasi/video/7717627618538900758

> [!quote]- Trascrizione
> Sto costruendo un gioco con Cloud Code e in tanti mi avete chiesto come faccio i modelli 3D. Queste tute, i caschi e gli zaini li ha fatti Cloud e il metodo che ho utilizzato per realizzarli l'ho messo dentro a un plugin gratuito. Se ci avete provato lo sapete, gli chiedete di fare un modello 3D e vi realizza due cubi in croce fatti male. Allora lo correggete a parole, fallo più così, fallo più colì e a ogni giro bruciate token ma viene sempre peggio. Il problema è partire direttamente dal 3D. Nel mio metodo questo è l'ultimo step. Il primo passo è partire da un oggetto reale come riferimento e descriverlo accuratamente. Una forma totalmente inventata di cui neanche voi sapete bene qual è lo scopo viene male. Il secondo è il progetto con le misure reali da cui Cloud può partire e disegnare le versioni in 2D che possono essere modificate passo dopo passo senza sprecare migliaia di token. Infine il modello non viene scolpito ma Cloud scrive uno script in Python per Blender a partire dai progetti in 2D. Lo costruisce e poi lo controlla. Ogni pezzo deve avere la sua funzione. Dopodiché si applicano sopra le texture perché un blocco liscio monocolore sembra fatto di plastica, non da realismo. I vestiti si cusciano da un cartamodello come quelli veri e la simulazione li fa cadere sul corpo del personaggio. Ma prima di aggiungere tutti questi dettagli il gioco deve essere divertente. Quindi si va subito a testare una versione non rifinita ma giocabile finché non diventa divertente. Poi dopo si aggiungono i dettagli. Per realizzare gli asset 3D utilizzo Opus mentre per il codice Sonnet. Fable aiuta sì ma non è assolutamente necessario. Il plugin è pensato per un gioco costruito su Unreal oppure per un gioco sul web. Ma le regole sui modelli 3D valgono anche se non volete fare un gioco. Dentro troverete vari link per gli oggetti comuni che servono come corpi, vestiti, animazioni e texture. Lo trovate sul mio GitHub e potete installarlo in due comandi. E tu che cosa ci faresti? Ciao ciao!

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### find-skills e skills.sh (video @itsbrunob)
Dettagli su "Find Skills" (già citato sopra): è la prima skill da installare, perché trova e installa tutte le altre.
- **skills.sh**: directory aperta di skill per agenti AI ("The Open Agent Skills Ecosystem"), con classifica. In cima (a schermo): `find-skills` (vercel-labs/skills), `vercel-react-best-practices` e `web-design-guidelines` (vercel-labs/agent-skills), `remotion-best-practices`.
- Si installa con `npx skills ...`: copi il comando dalla pagina della skill e lo incolli nel terminale. Sorgente di find-skills: https://github.com/vercel-labs/skills.git
- Durante l'installazione sceglie: agente (Claude Code, ma supporta 39 agenti), scope "Project", metodo "Symlink (Recommended)". La skill finisce in `./.agents/skills/find-skills` con symlink per Claude Code.
- Dopo, senza riavviare Claude Code, basta chiedere: "installa una skill per documenti Word (DocX), cercala con la skill" e la trova e la installa da sola.
- Il programma avvisa: "Review skills before use; they run with full agent permissions."
- Video: https://www.tiktok.com/@itsbrunob/video/7607083058382048534

> [!quote]- Trascrizione
> Passiamo ora all'installazione delle skills su Cloud Code. Molto semplice. Sono delle skill che diamo a Cloud Code per essere esperto in qualcosa di specifico. In skills.sh, il sito web, riusciamo a trovare una marea di skills già pronte. Poi possiamo anche passare a crearcelet da noi. Primo step, prima skill che secondo me è importantissima da installare è proprio Find Skills. Clicchiamo su Find Skills, andiamo qui, in questo programma qua, in questo comando qui, andiamo su Copy e lo incolliamo in una nuova istanza di VSL. Quindi andiamo sempre su più, avviamo VSL e incolliamo quello che abbiamo copiato prima. Andiamo su Invio. Vuoi procedere? Sì. Si sta copiando la repository. Mettiamolo pure su Progetto. Simlink va benissimo. E andiamo su Yes. Yes ancora. Bene, abbiamo installato la nostra prima skill. Torniamo su Cloud Code. E da qui possiamo chiedere già, senza dover riavviare Cloud Code o altro, di cercarci una skill per generare PDF e DocX, documenti in Word. installa una skill per documenti in Word. DocX, cercala con la skill. Vediamo se la trova. Andiamo in via. Eccolo qui. Ha già avviato la skill, la ricerca delle skill. Benissimo, si sta installando. On in via. An Nuit. [... "An Nuit" ripetuto decine di volte: errore della trascrizione sulla musica finale]

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### Installare una skill facendolo fare a Claude (video @gianma.ai)
Alternativa manuale a find-skills: scarichi il file `SKILL.md` della skill che ti interessa (nel video: "researcher"), lo trascini in Claude Code e scrivi: "Voglio che tu mi crei una skill per Claude. Prima però studia tutta la documentazione e poi aggiungila come skill chiamata researcher." Claude la crea da solo e poi la richiami per nome.
- Da verificare: da dove scaricare la skill "researcher" (non mostrato). Prima di installare un file scaricato, leggilo: le skill girano con i permessi dell'agente.
- Dai frame: il `SKILL.md` "researcher" era in una cartella Google Drive del creator ("Claude Skills / researcher"). Prompt a schermo in inglese: "I want you to create a new claude [skill] ... [read the] skill documentation first. Then insert this as a new skill called "res[earcher]"". Claude l'ha salvata in `~/.claude/skills/researching/SKILL.md` (skill "Deep Researcher": ricerca con web search e più fonti, poi sintesi con fonti) e si richiama con `/researching [argomento]` in qualsiasi progetto.
- Video: https://www.tiktok.com/@gianma.ai/video/7629341712560688406

> [!quote]- Trascrizione
> Ecco come poter installare le skill di Cloud Code in 60 secondi. Per prima cosa trovo una skill che vuoi andare ad installare. In questo caso io prenderò come riferimento la skill researcher. A questo punto dovrei scaricare il file skill.md. E il modo più semplice per installarlo è far fare il lavoro direttamente a Cloud. Trascina poi il file della skill all'interno e scrivili esattamente questo. Voglio che tu mi crei una skill per Cloud. Prima però studia tutta la documentazione e poi aggiungila come skill chiamata researcher. Ed ecco qui che Cloud Code farà direttamente il lavoro al posto tuo senza che tu debba fare nulla. Ed ecco qui fatto che la skill è stata creata. Ora ad esempio potrai richiamare questa skill che abbiamo installato in schiamare searching. Che renderà il tuo Cloud Code 10 volte più potente. Mi raccomando se ti è piaciuto il video metti like e salvalo.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
- [[AI for cybersecurity]]: una skill di NVIDIA (probabilmente SkillSpector) per controllare che le skill scaricate non contengano malware
- [[SEO best practices]]: claude-seo, plugin con 19 agenti per l'audit SEO (`/seo audit`)

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 5 skill da installare subito in Claude Code (video @igol.ai)
Quattro sono già sopra (ponytail, Strix, ClaudeMem, il setup ufficiale di Anthropic); nuova è Agent Reach.
- **Ponytail**: fa scrivere a Claude solo il codice che serve ("Half the code"), meno lavoro da controllare.
- **Strix**: attacca la tua app come un hacker, trova le falle e aiuta a correggerle ("Continuous Security On Every Deploy", pentest autonomo). Vedi [[AI for cybersecurity]].
- **Claude Mem**: memoria tra le sessioni, recupera il contesto dei progetti.
- **Agent Reach** (`github.com/Panniantong/agent-reach`): fa leggere e cercare all'agente Twitter/X, Reddit, YouTube, GitHub, Bilibili, XiaoHongShu, anche contenuti dietro login. "One CLI, zero API fees". Vedi anche [[web scraping]].
- **Claude Code Setup** (ufficiale Anthropic): analizza il progetto e consiglia skill, hook, subagent e server MCP adatti.
- Da verificare: i link sono solo nei DM ("CLAUDE"); per Agent Reach il nome del repo è letto dallo schermo. Leggere i contenuti dietro login può violare i termini dei siti.
- Video: https://www.instagram.com/reel/DedzAz_j4iB/

> [!quote]- Trascrizione
> Non usare Cloud Code senza queste 5 skill installate. La prima è Ponytail, spinge Cloud a scrivere solo il codice che serve, senza andare a complicare quella che potrebbe essere una soluzione semplice. Così eviti soluzioni lunghe e riduci il lavoro da controllare. La seconda è Strix, attacca la tua app come farebbe un hacker, cerca delle falle e poi ti aiuta a correggerle. La terza è Cloud Mem, dà a Cloud una memoria tra le sessioni e recupera il contesto dei tuoi progetti, così non devi ripartire tutte le volte da zero. Agent Rich, permette al tuo agent di cercare e leggere contenuti da piattaforme come YouTube, X, Reddit e molte altre, anche quelle protette da login. E infine c'è Cloud Code Setup, quella ufficiale di Antropic. Analizza il tuo progetto e ti consiglia skill, hook, subagent o server MCP adatti esattamente a quello che stai costruendo. Vuoi provarle tutte? Commenta Cloud e ti mando il link in direct.

%% Sezione aggiunta da AI: video del 2026-10-14 %%
### 7 repo GitHub da installare per Claude (post @pranathi.rai)
- **Hyperframes** (github.com/heygen-com/hyperframes): descrivi un video a Claude, lui lo costruisce in HTML e restituisce un vero MP4.
- **Scrollcraft** (github.com/nateherkai/scroll-craft): motore di scroll + regole di design; Claude controlla il proprio scroll e sistema il layout.
- **Open SEO** (github.com/every-app/open-seo): dati reali di keyword, ranking e backlink; paghi solo quello che usi (vedi anche [[SEO best practices]]).
- **Google Workspace CLI** (github.com/googleworkspace/cli): Claude lavora in Drive, Gmail, Calendar, Docs e Sheets da riga di comando, con qualsiasi agente; skill già pronte incluse (il connettore integrato invece è solo desktop e copre poco).
- **Humanizer** (github.com/blader/humanizer): toglie dai testi i segni di scrittura AI ("not this, but that", elenchi sempre da tre, parole gonfiate); basato sulla guida degli editor di Wikipedia per riconoscere i testi AI.
- **Agent Skills** (github.com/addyosmani/agent-skills): pianificazione in tre comandi, `/spec` (scrive la specifica prima del codice), `/plan` (divide in task piccoli), `/build` (un pezzo alla volta, ciascuno verificato); il piano sta in file, quindi una sessione nuova riprende da dove eri.
- **Expo Skills** (github.com/expo/skills): dall'idea a un'app vera sull'iPhone, funziona anche da Windows; include la lista di Expo di cosa fa sembrare un'app "fatta con AI". Nomina le Expo skills nel prompt per caricarle.
- Post: https://www.instagram.com/p/DeeaXaAiPGa/

> [!quote]- Testo delle slide
> 7 GitHub repos worth installing for Claude. · REPO 1 Hyperframes: describe a video to Claude, it builds it from HTML and outputs a real MP4 — https://github.com/heygen-com/hyperframes · REPO 2 Scrollcraft: a real scroll engine plus design rules; checks its own scroll and fixes layout — https://github.com/nateherkai/scroll-craft · REPO 3 Open SEO: real keyword, ranking and backlink data; pay only for what you use — https://github.com/every-app/open-seo · REPO 4 Google Workspace CLI: lets Claude work in Drive, Gmail, Calendar, Docs and Sheets. Built-in connector: desktop app only, partial coverage. This CLI: any agent, covers Drive, Gmail, Calendar, Docs and Sheets. Ready-made skills are included — https://github.com/googleworkspace/cli · REPO 5 Humanizer (Copywriting): removes the AI tells from your copy. It strips out: "Not this, but that" setups; everything in groups of three; over-the-top hype words. Built on the guide Wikipedia editors use to spot AI writing — https://github.com/blader/humanizer · REPO 6 Agent Skills (Project planning): /spec writes the spec before any code; /plan breaks it into small tasks; /build does one slice at a time, each checked. The plan lives in files, so a fresh session picks up where you left off — https://github.com/addyosmani/agent-skills · REPO 7 Expo Skills (Build real apps with AI): idea to a real app on your iPhone; works even if you're on Windows; includes Expo's own list of what makes an app look AI-built. Name the Expo skills in your prompt so they load — https://github.com/expo/skills
> Didascalia: Comment "Repos" below and I'll send you the repo links.

%% Sezione aggiunta da AI: video del 2026-10-14 %%
### 5 repo per non far rovinare il progetto all'agente (video @aistewie)
- **SkillSpector** (NVIDIA): scanner da puntare su una skill prima di installarla, così non fa trapelare le API key (vedi [[AI for cybersecurity]]).
- **Reticle**: quando l'agente dice di aver finito, apre la tua app vera, la testa e ti dà le righe esatte da correggere.
- **Chisel**: evita che l'agente divaghi o costruisca cose non richieste; sui task di codice usa meno della metà dei token.
- **UI Skills**: le regole dei design engineer per spaziature, motion e accessibilità, così l'app non sembra il solito sito fatto con AI.
- **Anti-Slop**: regole sul codice che rifiutano in automatico i pattern pigri tipici dell'AI.
- Da verificare: stelle dichiarate (SkillSpector oltre 18.000, UI Skills oltre 9.000) e il risparmio di token di Chisel; i link dei repo non sono nel video.
- Video: https://www.instagram.com/reel/Dee4YDBt2Tn/

> [!quote]- Trascrizione
> Stewie, my AI agent is writing code, but how do I stop it from ruining my project? Peter, don't let your AI agent write another line of code until you've installed these five free GitHub repos. Wait, what are they? The first is Skill Spectre, NVIDIA's own scanner with over 18,000 stars. You just pointed at any skill before you install it, so nothing you add ever quietly leaks your API keys. What about testing? The second is Reticle. When your agent says it's done, Reticle will open your real app, test it, and hand you the exact lines to fix so you never ship a broken feature. Man, my agent always rambles and wastes tokens, though. The third is Chisel. It stops your agent rambling and building stuff you never asked for. And on coding tasks, it spends less than half the tokens, so you stop paying for fill-ins. What about the design? The fourth is UI Skills, with over 9,000 stars. It gives your agent the playbook real design engineers use for spacing, motion, and accessibility, so your app stops looking like every other AI-built website. Is there anything to stop sloppy code? And finally, Anti-Slop. It's a set of code rules that automatically reject the lazy patterns AI loves to write, so sloppy code never even makes it into your project. So if you guys want all five, just comment repose down below, and I'll send you the link.

%% Sezione aggiunta da AI: video del 2026-10-15 %%
### 5 plugin per far programmare Claude Code come un senior (video @nick_saraev)
- **Agent Skills**: 24 skill di un ex director di Google che coprono tutto il ciclo di sviluppo e si attivano da sole nella fase giusta (probabilmente lo stesso addyosmani/agent-skills qui sopra).
- **Context7** (github.com/upstash/context7; nell'audio "Hunt Tech 7"): documentazione aggiornata delle librerie che usi, così Claude non programma su versioni vecchie.
- **Graphify**: trasforma il codice in un knowledge graph di file e funzioni, così Claude non rilegge tutto ogni volta.
- **21st MCP** (21st.dev): oltre 10.000 componenti UI professionali, da aggiungere con un comando (vedi [[design with AI]]).
- **Strix**: attacca la tua app come un hacker per trovare e correggere le vulnerabilità.
- Video: https://www.instagram.com/reel/DehO64bvSkV/

> [!quote]- Trascrizione
> If you want your Claude code to code like a real senior dev, then you need to install these five free plugins. The first is called Agent Skills. It's a pack of 24 skills built by a former director at Google, which covers your entire dev cycle and activates the right skill at each stage of coding, all on its own. The second is called Hunt Tech 7, which gives Claude the latest docs for whatever libraries and tools you're using, so you'll never have to code against outdated versions again. The third is Graphify, which turns your entire code base into a knowledge graph, linking every file and function together so Claude doesn't need to reread everything again and again. The fourth is 21stmcp, which gives Claude access to over 10,000 professional UI components that you can add straight in your project with just one command. And the fifth is Strix, which attacks your vibe-coded app just like a real hacker to find and fix any security vulnerabilities you might have left behind. So if you want to try all of these, just comment Claude down below and I'll DM you the link directly.

%% Sezione aggiunta da AI: video del 2026-10-23 %%
### 42 add-on per Claude Code organizzati come un team (post @charliehills)
Claude Code è il "CEO", con 5 reparti. Lista presa da 60 giorni di log del creator (tra parentesi le chiamate, quando indicate). Consiglio: non installarli tutti, parti dal reparto che ti serve e provane uno su un lavoro vero.
- **Build & Test** (8): Superpowers (pianifica tutto prima di scrivere codice), gstack (workflow dev completo in un'installazione), graphify (progetto → knowledge graph), GitHub CLI (PR e rilasci, 85), Vercel (sito online con un comando, 14), Playwright (browser vero che testa, 47), Codex (seconda revisione di OpenAI, 36), Claude HUD (barra di stato live della sessione).
- **Design & Animate** (9): Figma (Claude legge e modifica i file Figma, 35), ui-ux-pro-max (spaziature, gerarchia, stati), impeccable (un solo linguaggio di design), taste-skill (elimina l'output generico), emil-design-eng (i dettagli UI che danno finitura), HyperFrames (HTML → video, per agenti), Remotion (video da codice React, 33), ffmpeg (taglia, unisce, converte video, 232), Higgsfield (video da un prompt, 19).
- **Research & Sell** (8): Perplexity (risposte con fonti dal web), Claude in Chrome (naviga e clicca nel tuo Chrome, 92), Firecrawl (sito → testo pulito), Apify (scraping di social e dati), last30days (cosa si è detto negli ultimi 30 giorni), Gemini (guarda un video e dice cosa contiene, 21), humanizer (toglie i segni di scrittura AI), Metricool (programma i post su tutti i canali, 21).
- **Make the Posts** (8): GPT Image (37), Nano Banana (modifica immagini con una frase, 73), ElevenLabs (voiceover, 18), Puppeteer (HTML → grafiche, 171), Google Drive (83), Granola (note delle call), Whisper (registrazioni → trascrizione, 81), Python (dati e PDF, 504).
- **Run the Office** (9): Notion (242, il più usato), Gmail (44), Google Calendar (18), Slack, Zapier (azioni in altre app), caveman (risposte corte per risparmiare token), find-skills (trova la skill giusta), Node.js (340), Ollama (modelli open in locale, 15).
- Collegati: Firecrawl e Apify anche in [[web scraping]]; i tool di design in [[design with AI]].
- Post: https://www.instagram.com/p/De2kpfnCFeH/

> [!quote]- Testo delle slide
> 42 Things to Install in Claude — 42 add-ons, organised like a real team. One CEO, five departments. CEO: Claude Code. BUILD 8 add-ons · DESIGN 9 · GROW 8 · MAKE 8 · RUN 9.
> Dept 1 Build & Test — Plan it, ship it, then break it before anyone else does: 01 Superpowers (Lead Planner) plans the whole job before it writes code · 02 gstack (Dev Lead) a full dev workflow, in one install · 03 graphify (Code Cartographer) maps your project into a knowledge graph · 04 GitHub CLI (Release Manager) opens pull requests and ships code, 85 calls · 05 Vercel (Launch Engineer) puts a site live with one command, 14 calls · 06 Playwright (Test Pilot) drives a real browser and tests what it sees, 47 calls · 07 Codex (Second Reviewer) OpenAI's reviewer, a real second opinion, 36 calls · 08 Claude HUD (Session Monitor) a live status bar for every session.
> Dept 2 Design & Animate — Stop it looking AI-made, then turn one prompt into video: 09 Figma (Design Partner) Claude reads and edits your real Figma files, 35 calls · 10 ui-ux-pro-max (UX Lead) real spacing, hierarchy and states · 11 impeccable (Style Guardian) one design language across your setup · 12 taste-skill (Taste Maker) kills generic, samey output · 13 emil-design-eng (Detail Designer) the small UI details that feel finished · 14 HyperFrames (Motion Builder) write HTML, render video, built for agents · 15 Remotion (Video Engineer) makes video from React code, 33 calls · 16 ffmpeg (Video Editor) cuts, joins and converts any video, 232 calls · 17 Higgsfield (B-roll Director) generates video from one prompt, 19 calls.
> Dept 3 Research & Sell — Eyes on the whole web, then copy that sounds like you: 18 Perplexity (Fact Finder) cited answers from the live web · 19 Claude in Chrome (Web Assistant) browses and clicks in your own Chrome, 92 calls · 20 Firecrawl (Site Reader) turns any website into clean text · 21 Apify (Data Scraper) scrapes socials and pulls the data · 22 last30days (Trend Spotter) what people said in the last 30 days · 23 Gemini (Video Analyst) watches a video and tells you what is in it, 21 calls · 24 humanizer (Copy Editor) strips the AI tells out of every draft · 25 Metricool (Scheduler) schedules your posts across every channel, 21 calls.
> Dept 4 Make the Posts — Images, voice and graphics, then the real files behind them: 26 GPT Image (Image Maker) generates images that lock the look first, 37 calls · 27 Nano Banana (Photo Retoucher) edits an image from one sentence, 73 calls · 28 ElevenLabs (Voice Artist) turns a script into a voiceover, 18 calls · 29 Puppeteer (Graphics Renderer) renders HTML into finished graphics, 171 calls · 30 Google Drive (Archivist) finds, reads and writes your Drive files, 83 calls · 31 Granola (Note Taker) your call notes, ready for Claude · 32 Whisper (Transcriber) turns any recording into a transcript, 81 calls · 33 Python (Data Analyst) reads the data and builds the PDFs, 504 calls.
> Dept 5 Run the Office — The admin nobody wants, plus the kit that tunes Claude Code itself: 34 Notion (Chief of Staff) briefs and calendar, read and written live, 242 calls · 35 Gmail (Inbox Manager) drafts your replies in the inbox, 44 calls · 36 Google Calendar (Diary Keeper) knows your week before you ask, 18 calls · 37 Slack (Team Messenger) posts the team updates for you · 38 Zapier (Integrations Lead) lets Claude run actions in other apps · 39 caveman (Token Saver) cuts replies short to save tokens · 40 find-skills (Talent Scout) finds the right skill for the job · 41 Node.js (Script Runner) runs the scripts on your Mac, 340 calls · 42 Ollama (Local Model Host) runs open models on your own Mac, 15 calls.
> 42 hires. Start with one. I'll send you every install step for all 42, with the command and the official link for each. Comment STACK and I'll send it over.
> Didascalia: I checked 60 days of my Claude Code logs. Then I organised the 42 add-ons I use like a real team. [...] Don't hire all 42 at once. Start with the department you need first and try one on a real job.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 8 skill di Claude per automatizzare i compiti ripetitivi (post @the.natasha.ai)
Nomi delle skill (cartella in `~/.claude/skills/<nome>`) e a cosa servono:
- **automation-master**: descrivi un compito ripetitivo in inglese semplice e Claude lo trasforma in un workflow riutilizzabile.
- **browser-automation**: Claude usa un browser: apre siti, fa login, clicca, compila form, estrae dati.
- **file-automation**: rinomina in blocco, ordina in cartelle, sposta o cancella file, converte formati.
- **data-analysis**: da CSV o Excel pulisce i dati, trova trend, fa grafici e un report.
- **research-agent**: cerca sul web, raccoglie fonti affidabili, restituisce un riassunto con punti chiave e link.
- **content-writer**: da note o ricerche a blog post, script, caption, newsletter "con la tua voce".
- **social-media**: post per piattaforma (Instagram, LinkedIn, X, YouTube) e piano di pubblicazione.
- **design-automation**: specifiche di design, palette, layout e brief coerenti col brand.
- Da verificare: le slide mostrano solo `mkdir -p ~/.claude/skills/<nome>`, che crea una cartella vuota; il file `SKILL.md` vero (e da quale repo prenderlo) è solo nella guida in DM ("Skills"). Sono nomi generici, potrebbero non esistere come skill pubbliche: per cercarle usa find-skills / skills.sh (vedi sopra).
- Post: https://www.instagram.com/p/DeJ9WfkkyBm/

> [!quote]- Testo delle slide
> Claude Skills: 8 Claude Skills to Automate Your Tasks.
> Skill 01 Automation Master (automation-master): Your command center for automation. Describe any boring, repetitive task in plain English and Claude turns it into a repeatable workflow you can run again and again — no scripting knowledge needed. Install: mkdir -p ~/.claude/skills/automation-master
> Skill 02 Browser Automation (browser-automation): Hands Claude a web browser. It can open websites, log in, click buttons, fill out forms, and pull data off pages for you. Install: mkdir -p ~/.claude/skills/browser-automation
> Skill 03 File Automation (file-automation): Tames messy folders. Claude can bulk-rename files, sort them into folders, move or delete them, and convert between formats. Install: mkdir -p ~/.claude/skills/file-automation
> Skill 04 Data Analysis (data-analysis): Hand Claude a CSV or Excel file and it cleans the data, finds the trends, builds charts, and writes up a clear report. Install: mkdir -p ~/.claude/skills/data-analysis
> Skill 05 Research Agent (research-agent): Give it a topic and Claude searches the web, gathers trustworthy sources, and hands back a clean summary with the key points and links. Install: mkdir -p ~/.claude/skills/research-agent
> Skill 06 Content Writer (content-writer): Turns raw research or notes into finished writing — blog posts, scripts, captions, newsletters — in your voice. Install: mkdir -p ~/.claude/skills/content-writer
> Skill 07 Social Media (social-media): Claude writes platform-specific posts — Instagram, LinkedIn, X, YouTube — and lays out a simple publishing plan. Install: mkdir -p ~/.claude/skills/social-media
> Skill 08 Design Automation (design-automation): Claude produces clear design specs and ready-to-use assets — color palettes, layouts, and briefs. Install: mkdir -p ~/.claude/skills/design-automation
> Comment "Skills" for the step-by-step install guide. I'll DM you a full setup guide for all 8 skills — the exact files & commands, step by step.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### codebase-memory-mcp nel dettaglio (carosello @fullstackparody)
Dettagli su **DeusData / codebase-memory-mcp**, già citato in cima alla nota.
- Indicizza il repo in un knowledge graph persistente: l'agente risponde a domande su struttura, dipendenze e catene di chiamate ("cosa chiama `createUser`?") senza rileggere i file.
- Esempio delle slide: una ricerca che costava 412.000 token leggendo file uno per uno scende a circa 3.400 con le query sul grafo (-99%).
- Parser con tree-sitter, 158 linguaggi, query sotto il millisecondo; il kernel Linux (28 milioni di righe) indicizzato in circa 3 minuti.
- Installazione con un comando: `curl -fsSL codebase-memory.dev/install.sh | sh`. Binario nativo, niente Docker né API key. Opzioni: `--index`, `--query`, `--server`, `--help`.
- Funziona con Claude Code, Cursor, Codex e oltre 40 altri agenti; 15 tool MCP, in memoria; licenza MIT.
- Da verificare: i numeri (99%, 43k stelle, sub-1ms) sono del creator; l'URL di installazione `codebase-memory.dev` va controllato sul repo GitHub prima di lanciare lo script.
- Post: https://www.instagram.com/p/Ddq_d1bDV_Z/

> [!quote]- Testo delle slide
> codebase-memory-mcp. 99% fewer tokens.
> The source: github.com/DeusData/codebase-memory-mcp. High-performance code intelligence MCP server. Indexes codebases into a persistent knowledge graph, average repo in milliseconds.
> What it is: code memory. It indexes your repo into a knowledge graph, so your agent answers questions about structure, dependencies and call chains without re-reading whole files. More info: 15 MCP tools, in-memory.
> The number: 99% fewer. A task that ate 412,000 tokens searching files one by one drops to about 3,400 tokens with graph queries. That is 99% of the context your agent stops burning. More info: 412k down to 3.4k.
> The speed: sub-1ms. It parses 158 languages with tree-sitter and answers in under a millisecond. It indexed the 28-million-line Linux kernel in about 3 minutes. More info: 158 languages, in-memory.
> Setup: one line. One line drops a native binary, no Docker and no API keys. It plugs into Claude Code, Cursor, Codex and more than 40 other agents. More info: 45 agent surfaces, MIT. (curl -fsSL codebase-memory.dev/install.sh | sh)
> Follow for more. @fullstackparody | coding + ai tools
> Didascalia: This MCP server cuts your AI agent's token usage by 99% on your codebase. codebase-memory-mcp indexes your repo into a knowledge graph, so your agent answers structural questions without re-reading files. A 412,000-token search becomes ~3,400. 158 languages, sub-1ms queries, one-line install, works with Claude Code and Cursor. MIT, 43k stars.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### gstack di Garry Tan: 23 specialisti come slash command (video @ashutoshwithclaude)
gstack (già citato sopra tra i "Build & Test") è il setup di Claude Code pubblicato su GitHub da Garry Tan, CEO di Y Combinator. Si installa una volta e vale in ogni progetto.
- Install: si incolla in Claude Code la riga di installazione del repo, niente codice da scrivere.
- 23 specialisti, ognuno è uno slash command: CEO review, engineering manager, senior designer, QA, release engineer.
- `/office-hours` (nel video "office hours"): 6 domande difficili sull'idea, ti dice se è debole.
- `/autoplan`: CEO review ("vale la pena costruirlo?"), design review ("la gente lo capisce?") ed eng review ("regge?") sul `plan.md`, prima di scrivere codice.
- QA: apre un browser vero, clicca nell'app e sistema i bug.
- `/ship`: lancia i test e apre la pull request.
- Consiglio: pianifica sempre prima. `/ship` senza piano spedisce solo i bug più in fretta.
- Da verificare: "137.000 stelle" e licenza MIT sono del creator; nomi esatti dei comandi (`/office-hours`, `/qa`) da controllare nel README.
- Video: https://www.instagram.com/reel/De4RF_Lx89J/

> [!quote]- Trascrizione
> Claude! I built my startup! Now I'm applying to Y Combinator! Who's on your team? You. Okay. The guy who runs Y Combinator built a team. Free. Watch. Step 1. Gary Tan, the CEO of Y Combinator, put his setup on GitHub, GStack, 137,000 stars. Open Claude code. Paste his install line. I do the rest. Do I need to code? No. You paste. Your specialty. Step 2. Now you have 23 specialists. Each one is a slash command. Start with office hours. It asks 6 hard questions about your idea. What if my idea is bad? It tells you. Politely. Unlike me. Step 3. Type auto plan. A CEO, a designer, and an engineering manager review your plan before anyone writes code. Nobody's ever reviewed my plans. We can tell. Step 4. Q&A opens a real browser, clicks through your app, and fixes the bugs. Ship runs the tests and opens the pull request. Install once. Works in every project. Okay. Skip the planning. Just ship. Then you ship bugs. Faster. Even Gary plans first. So I tell YC I have a team of 23. Don't mention they're all me.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Everything Claude Code (ECC) in numeri (video @rick_morty.tech)
È lo stesso affaan-m / ECC citato in cima alla nota. Dettagli dal video:
- Nome completo: **Everything Claude Code**; il README lo presenta come "The performance system for AI agent harnesses" (skill, memoria, security scanning, research-first development), licenza MIT.
- Secondo il video: 181 skill, 47 subagent, 79 comandi pronti. Tra le skill: security scanning, ottimizzazione della memoria, una che impara dalle sessioni passate.
- Funziona con Claude Code, Cursor, Codex, OpenCode e Gemini.
- L'autore l'ha rifinito per 10 mesi su prodotti veri e con questo setup ha vinto l'hackathon di Anthropic (startup fatta in 8 ore).
- Da verificare: i numeri (181 skill, 47 subagent, 79 comandi; a schermo "182K+ stars, 28K+ forks") sono del creator; link solo su commento ("setup").
- Video: https://www.instagram.com/reel/DZ79p3Usku-/

> [!quote]- Trascrizione
> Morty, the guy who won the Anthropic Hackathon, just open-sourced his entire Claude Code setup. It's called Everything Claude Code. He gave away his entire setup? Just like that? He used this exact setup to build a full startup in 8 hours and took the grand prize. A full startup in 8 hours? Rick, you must be drunk! That is not possible! I am stone-cold sober. It has 181 skills, 47 sub-agents, and 79 ready-made commands. It basically turns Claude into an entire team of developers. What do these skills actually do? One handles security scanning, another optimizes your memory usage, and one actually learns from your past sessions over time. Does it only work with Claude Code? Works across Claude Code, Cursor, Codex, OpenCode, and Gemini. And the author spent 10 months refining it on real product work before making it public. Comment setup, and I'll send you the link.

%% Sezione aggiunta da AI: ripasso del 2026-12-19 %%
### Dettagli in più dal video (@rick_morty.tech)
Dallo screenshot del README di ECC (testo piccolo: lettura in parte incerta):
- Sottotitolo: "skills, instincts, memory, security scanning, and research-first development — a complete system, **not a config pack**". Harness supportati a schermo: Claude Code, Codex, Cursor, OpenCode, Gemini, Zed(?), Trae.
- Alcune skill elencate: `context-budget`, `continuous-agent-loop`, `claude-api`, `autonomous-loops`, `mcp-server-patterns`, `ai-regression-testing`, `agent-eval`, `content-hash-cache-p…` (tagliato), `bun-runtime`.
- Alcuni agent elencati: `code-reviewer`, `code-architect`, `code-simplifier`, `gan-planner`, `gan-generator`, `gan-evaluator`.
- Badge: pacchetto npm `ecc-universal` (circa 4,2k download a settimana), una GitHub App (circa 150 installazioni), versione "ECC 2.0", licenza MIT; README tradotto in molte lingue.
- Da verificare: i numeri dei badge (a schermo stelle/fork diversi dalla riga "182K+ stars | 28K+ forks | 170+ contributors | 12+ language ecosystems") e i nomi esatti, da controllare sul repo.
- Video: https://www.instagram.com/reel/DZ79p3Usku-/

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Effetti sonori per i video fatti con Claude: Openverse, Real SFX, Earshot (video @riccardo.belli)
Claude monta bene video e motion graphics, ma gli effetti sonori sono scarsi. Tre strumenti gratuiti:
- **Openverse**: oltre 5 milioni di audio liberi da cercare e scaricare.
- **Real SFX**: skill che guarda il montaggio, trova i punti dove serve un suono e lo mette sul fotogramma esatto. A schermo: `/real-sfx motion-reel.mp4`.
- **Earshot**: se il suono giusto non esiste lo ricrea da zero in codice, oppure costruisce un kit di suoni per il progetto.
- Utile insieme a Hyperframes e alle "6 skill gratis per fare video animati" qui sopra.
- Da verificare: repo e installazione di Real SFX ed Earshot (non mostrati); se Openverse è openverse.org.
- Video: https://www.tiktok.com/@riccardo.belli/video/7707222691954035990

> [!quote]- Trascrizione
> Claude è diventato bravissimo a montare video e fare motion graphics, ma gli effetti sonori che ci mette fanno ancora schifo. Per sistemarlo ci sono tre tool gratuiti che mettono suoni professionali al punto giusto e al volume giusto, proprio come farebbe un montatore. Il primo è Open Verse, gli dà più di 5 milioni di audio liberi da scaricare e visionare. Il secondo è Real SFX, una skill che guarda il tuo montaggio, trova ogni momento dove è necessario mettere il suono e lo mette su quel fotogramma esatto. E per finire c'è Ear Shot, che se il suono giusto non esiste, lo ricrea da zero in codice o ti costruisce un kit di suoni intero per il tuo progetto.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### claude-video-effects: 51 effetti video con /effects (video @riccardo.belli)
Carichi il tuo video in Claude Code e scrivi `/effects <nome>`. In tutto 51 effetti gratis, con tracciamento del volto e livelli che passano dietro la testa. Esempi:
- `/effects glass-widgets`: pannelli di vetro che fluttuano intorno a te.
- `/effects orbit`: le copertine dei tuoi video ti girano intorno alla testa.
- `/effects todo`: una lista accanto a te che si spunta mentre parli.
- `/effects timeline`: timeline di montaggio con il cursore che si illumina.
- `/effects match-cut`: tagli veloci fra pagine di giornale con la stessa parola ferma al centro.
- `/effects apple-toggles`: gli interruttori dell'iPhone sotto la faccia.
- `/effects spotlight`: sfondo scuro, resti illuminato solo tu.
- Da verificare: repo o fonte della skill (non mostrati); grafia esatta dei nomi composti.
- Video: https://www.tiktok.com/@riccardo.belli/video/7716870885184982294

> [!quote]- Trascrizione
> Se carichi il tuo video in Cloud Code e scrivi slash effect glass widgets, ti metti dei pannelli di vetro che pialleggiano intorno a te. Se scrivi slash effects orbit, le copertine dei tuoi video ti girano intorno alla testa. Se scrivi slash effects to do, accanto a te compare una lista che si spunta mentre parli. Se scrivi slash effects timeline, ti aggiunge una timeline di montaggio con il cursore che si illumina. Se scrivi slash effects match cut, ti fa dei tagli veloci fra pagine di giornale. Con la stessa parola sempre ferma al centro. Se scrivi slash effects apple toggles, sotto la tua faccia compaiono gli interruttori dell'iPhone che si accendono. Se scrivi slash effects spotlight, lo sfoto diventa scuro e resti illuminato solo tu. In tutto sono 51 effetti gratis, con il tracciamento del volto e i livelli che passano dietro la tua testa.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Blender Skills: 94 skill per usare Claude Code come artista 3D (video @dario.fontanel)
Diverso dal plugin Blender di @federico_anastasi qui sopra.
- Repo: https://github.com/arjun988/blender-skills (licenza MIT; si copia la cartella delle skill nel progetto). Funziona anche con Cursor, Codex e Kiro.
- Blender resta aperto e un add-on (Blender MCP) lo collega a Claude Code.
- La skill **Blender Director** legge la richiesta, pianifica e passa il lavoro alle altre: personaggi, oggetti, ambientazioni, luci, materiali e texture, ottimizzazione ed export verso il motore di gioco.
- A schermo le skill `lighting`, `texture-workflow`, `asset-optimization`.
- Da verificare: il numero di skill (l'audio dice 92 e poi 94); quale add-on/MCP serve e come si installa.
- Video: https://www.tiktok.com/@dario.fontanel/video/7709404646456020246

> [!quote]- Trascrizione
> Ora puoi trasformare ClockCode in un artista 3D professionista con 92 skill gratuite. Ti basta utilizzare Blender Skills, 94 skill gratuite e open source che insegnano a ClockCode a lavorare come un artista 3D professionista. Ci basta avere Blender aperto con un add-on che lo collega, descriviamo cosa vogliamo e la skill Blender Director prende il controllo. Pianifica tutto il lavoro, costruisce personaggi, oggetti e ambientazione. Aggiunge poi luci e texture ottimizzando il tutto prima di esportarlo coordinando ogni passaggio.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 5 skill creative: Antialgorithm, Scrolltide AI Studio, Visualize, Claude Shorts, Sprite Stacking (video @nocode.joshua)
1. **Antialgorithm**: Claude scarta la sua prima idea, quella più media, e propone qualcosa che si distingue.
2. **AI Studio di Scrolltide**: descrivi il sito e Claude disegna una pagina animata allo scroll (scene che scorrono, linee che si disegnano da sole). Gratis, funziona anche nell'app Claude.
3. **Visualize**: da una riga ("explain how a jet engine works") crea un modello 3D in sezione da ruotare, con flusso d'aria animato e voce che spiega.
4. **Claude Shorts**: pacchetto gratuito; da un'idea di storia anima un corto 3D sul tuo computer, con voce fuori campo e sottotitoli, senza generazione video AI.
5. **Sprite Stacking**: da un'auto in pixel art disegnata da 4 lati crea uno sprite 3D che si può ruotare e guidare.
- Da verificare: link dei repo (non mostrati); a quale skill si riferiscono le "oltre 2.000 stelle in meno di un mese"; grafia esatta dei nomi.
- Video: https://www.tiktok.com/@nocode.joshua/video/7719625750252702996

> [!quote]- Trascrizione
> Here are five new Claude skills that are blowing up right now. Number one is anti-algorithm. Ask Claude for something and it will skip its first most average idea and give you something that actually stands out. Number two is Scrolltide's AI Studio skill. Describe your website and Claude designs a page that moves as you scroll. It'll have scenes that glide past and lines that draw themselves. It's completely free and it even works in the Claude app. Number three is the visualise skill. Type one line like explain how a jet engine works and Claude builds a 3D cutaway that you can spin around. It even has moving airflow and a voice that walks you through it. Number four is a free skill pack called Claude Shorts. Give Claude a story idea and it animates a full 3D cartoon short on your computer. And it even has voiceover and captions done for you. And it doesn't require any AI video generation involved. And number five is a fun one. It's called the Sprite Stackling Skill. Draw a tiny pixel art car from four sides and Claude stacks it into a 3D sprite that you can spin around and even drive. It already has over 2,000 GitHub stars in under a month. So if you want more Claude tips just like this, make sure you're following.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
- Skill Handoff di Matt Pocock (passare il contesto a una sessione nuova): [[Claude project structure#Skill Handoff di Matt Pocock (video @dario.fontanel)]]

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Top 5 plugin da installare in Claude: OmniRoute, Superpowers, Caveman, Claude Code Setup, Claude Security (post @techvyro)
Tre sono già sopra (Superpowers, caveman, il setup ufficiale di Anthropic); nuovi OmniRoute e Claude Security.
1. **OmniRoute**: un solo endpoint per 357 provider di AI (150+ con piano gratuito); quando Claude raggiunge il limite di utilizzo passa da solo al miglior modello successivo. "~1,62 miliardi di token gratis al mese" sommando i provider; nessuna API key per iniziare, zero configurazione.
2. **Superpowers**: "trasforma Claude in un team di sviluppo". Quando descrivi una feature: brainstorming (Claude fa domande finché la specifica è chiara), piano scritto "che un junior potrebbe seguire", subagent che eseguono ogni task e si controllano a vicenda, code review prima che tu veda l'output. Workflow a schermo: Brainstorm, Plan, Execute, Review, Test, Iterate, Deploy.
3. **Caveman** (repo JuliusBrussee/caveman a schermo): "-65% di token, stessa qualità" (100% → 35% dei token).
4. **Claude Code Setup**: plugin ufficiale Anthropic (anthropics/claude-plugins-official, `plugins/claude-code-setup`): legge il codebase e consiglia hook, skill, subagent e server MCP.
5. **Claude Security**: plugin ufficiale Anthropic (anthropics/claude-plugins-official, `plugins/claude-security`) che cerca vulnerabilità "prima di un hacker". Tre modalità: scan del codebase (intero o una parte), scan delle modifiche (branch, PR o singolo commit), proposta di patch (verificate da un gruppo di agenti). Niente viene applicato da solo: ogni patch la rivedi e approvi tu. Vedi [[AI for cybersecurity]].
- Da verificare: i numeri di OmniRoute (357 provider, 1,62 miliardi di token) e il -65% di Caveman sono del creator; il repo di OmniRoute non è mostrato; link solo su commento ("CLAUDE").
- Post: https://www.instagram.com/p/Dd_5QSiCSms/

> [!quote]- Testo delle slide
> Top 5 plugins to install in Claude. (Plug ins fuel productivity.)
> 5 installs. Completely different Claude. 01 OmniRoute: never hit a usage limit again · 02 Superpowers: Claude plans, builds, and reviews before you see it · 03 Caveman: same code, 65% fewer tokens · 04 Claude Code Setup: Anthropic's official project scanner · 05 Claude Security: Anthropic's official vulnerability hunter. You're one setup session away from a completely different workflow.
> Plugin 01 OmniRoute. One endpoint: 357 AI providers, 150+ with free tiers. When Claude hits its limit, OmniRoute switches to the next best model. ~1.62 billion free tokens per month, stacked across providers. No API key required to start. Zero config.
> Plugin 02 Superpowers turns Claude into a full dev team. Here's what happens the moment you describe a feature: 1 Brainstorming fires: Claude asks questions until the spec is clear. 2 It writes a plan a junior dev could follow. 3 Subagents execute each task and review each other's work. 4 Code review runs before you see the output.
> Plugin 03 Caveman cuts 65% of tokens. Quality stays flat. (Without Caveman: tokens used 100%; with Caveman: 35%; same quality.)
> Plugin 04 Claude Code Setup: it scans your project, recommends exactly what to add. This is an official Anthropic plugin. It reads your codebase and recommends: Hooks (automate repetitive Claude behaviors in your project), Skills (workflows built for what you're actually building), Sub-agents (parallel agents for the right tasks), MCP servers (tools Claude should be connected to).
> Plugin 05 Claude Security hunts vulnerabilities before a hacker does. Three modes. Pick one: Scan codebase (full repo or scoped section), Scan changes (current branch, PR, or a single commit), Suggest patches (findings turned into patch files, verified by a panel of agents before you see them). Nothing is auto-applied. Every patch is yours to review and approve.
> Didascalia: "WANT THE CLAUDE REPO? CHECK THIS OUT! If you're exploring AI agents, automation, and AI coding, this repo is worth checking out. [...] Comment "CLAUDE", I'll send you the repo directly in DM."

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal post (@techvyro)
- Dentro `plugins/claude-code-setup` (screenshot della slide 6) si vedono le cartelle `.claude-plugin`, `skills/claude-automation-recommen…` (nome tagliato a schermo, probabilmente `claude-automation-recommender`), `LICENSE` (Apache 2.0), `README.md` e un file `automation-recommender-example…`.
- Le fasi di Superpowers nello screenshot (slide 4), con la descrizione di ognuna: 1. Brainstorm, esplora le idee e fa domande; 2. Plan, crea un piano di implementazione dettagliato; 3. Execute, i subagent lavorano su ogni task; 4. Review, code review fatta dall'AI; 5. Test, esegue i test e controlla la qualità; 6. Iterate, rifinisce in base ai feedback; 7. Deploy, rilascia la feature.
- Claude Security (slide 7): è una skill (`SKILL.md`, 342 righe) con un menu iniziale "Front-desk menu": si sceglie 1, 2 o 3 (Scan codebase, Scan changes, Suggest patches).
- Post: https://www.instagram.com/p/Dd_5QSiCSms/

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### LLM Council di Ole Lehmann (video @ibraviz.ai)
Dettagli su "llm council" (già citato sopra). Chiedi a Claude se la tua idea è geniale e ti dà ragione; chiedi se è terribile e ti dà ragione lo stesso: meglio chiedere a un consiglio. Skill gratuita di Ole Lehmann basata sul metodo LLM Council di Andrej Karpathy.
- Si attiva scrivendo **"council this"**: Claude crea 5 consiglieri.
  1. **The Contrarian**: cerca cosa può uccidere l'idea.
  2. **The First Principles Thinker**: chiede se stai risolvendo il problema giusto.
  3. **The Expansionist**: trova il potenziale che ti sfugge.
  4. **The Outsider**: non sa niente di te ("zero context"), quindi vede le cose ovvie che hai smesso di notare.
  5. **The Executor**: gli interessa solo cosa fai dopo.
- Poi si rivedono le risposte a vicenda in forma anonima (nessuno fa favoritismi) e un **chairman** dà un verdetto unico e la prima cosa da fare.
- Usalo per le decisioni costose da sbagliare: cosa costruire, chi assumere, quanto far pagare.
- Da verificare: repo e installazione (solo su commento "COUNCIL").
- Video: https://www.instagram.com/reel/DeJ1Fp2suc7/

> [!quote]- Trascrizione
> Ask Claude if your idea is genius and it'll agree. Ask if it's terrible and it'll agree with that too. So stop asking one Claude. Ask a council. It's a free skill called LLM Council built by Ol Lehmann on Andre Carpathie's method. You type, Council this and Claude spins up 5 advisors. The contrarian hunts for what will kill your idea. The first principles thinker asks if you are even solving the right problem. The expansionist finds the upside you're missing. The outsider knows nothing about you so it catches what you stop noticing, and the executor only cares about what you actually do next. Then they review each other's answers anonymously so nobody plays favorites. And a chairman hands you one verdict and the one thing to do first. Use it on the calls that matter. What to build, who to hire, what to charge. Comment council and I'll send you the setup.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Jury: 12 agenti giudicano la tua idea di startup (video @bytes.explain)
Dettagli su "/jury" (già citato sopra, con l'esempio "split the bill"). Un solo file (`/jury`) trasforma Claude Code in un tribunale: 12 subagent in parallelo, ognuno con un ruolo.
- Ruoli dalla descrizione: investitore, primo cliente, ingegnere, designer, growth, finanza, avvocato, concorrente, supporto, l'amico scettico, un operatore "da due anni nel futuro". Nell'ultimo frame c'è anche "Customer 2".
- Fai il pitch una volta. Ogni giurato vota GUILTY o NOT GUILTY e indica la singola accusa più grave.
- Risultato: un tabellone del verdetto, le 3 accuse su cui concordano più giurati e la correzione che farebbe cambiare più voti, già riscritta come nuovo pitch.
- Rispondi "retry" e gli stessi 12 giudicano il pitch corretto. I due tabelloni vengono mostrati affiancati.
- Esempio: app per dividere il conto al ristorante, 9 colpevole ("nessuno paga per questo", "lo fa già l'app della banca"). Pitch corretto: per i viaggi di gruppo, facendo pagare l'organizzatore e non gli amici. Risultato: 9/12 non colpevole. In tutto circa 2 minuti.
- Da verificare: il file è solo nei DM (commento "JURY"). La descrizione dice 12 giurati ma ne elenca 11.
- Video: https://www.instagram.com/reel/DeNBULPNDQz/

> [!quote]- Trascrizione
> What happens when 12 clods judge your startup idea? One file turns clod code into a courtroom. 12 clods, each with a job. Investor, first customer, engineer, lawyer, even your competitor. You pitch once, they vote. Guilty or not guilty? Say you pitch an app that splits restaurant bills. Nine say guilty. Nobody pays for that, and the bank app already does it. But the jury also tells you why. So, you fix the pitch. Make it for group trips and charge the organizer, not the friends. Run it again. Nine, not guilty. Two minutes. No pitch meetings. One file. Comment jury, and I'll send it to you.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 5 punti ciechi di Claude Code e i plugin che li coprono (video @modawallabs_)
Tutti e cinque sono già citati sopra. Qui c'è cosa risolve ciascuno, secondo il video:
1. **Security Guidance** (Anthropic): niente controlla la sicurezza. Dopo ogni turno un secondo Claude "con occhi freschi" cerca falle di sicurezza e il primo le corregge. Vedi [[AI for cybersecurity]].
2. **Frontend Design** (Anthropic): Claude disegna come ogni app AI. Il plugin lo obbliga a scegliere una vera direzione di design, niente "gradienti viola e card con emoji". Vedi [[design with AI]].
3. **Agent Skills** di Addy Osmani: Claude salta i passaggi noiosi. Ciclo completo `/spec` → `/plan` → `/build` → `/test` → `/review` → `/ship`. Se Claude dice "i test li aggiungo dopo", la skill ribatte.
4. **Ponytail**: Claude scrive troppo. Esempio: un date picker passa da 400 righe a 23. In media circa metà del codice.
5. **Chrome DevTools MCP** (team Chrome di Google): Claude non vede la tua app. Con questo vede errori della console, richieste di rete e screenshot. Vedi [[MCPs]].
- Da verificare: i comandi di installazione sono nel commento fissato, non nel video. "400 → 23 righe" e "metà del codice" sono numeri del creator.
- Video: https://www.instagram.com/reel/DeRmssytHV_/

> [!quote]- Trascrizione
> Everyone says Claude code is ready out of the box. It's brilliant, but it has five blind spots. Nothing double checks its security. It designs like every AI app. It skips the boring steps, it overbuilds, and it can't see your app. Five plugins fix that. One, security guidance by Anthropic. After every turn, a second Claude with fresh eyes reviews it for security holes, and the first one fixes them. Two, front end design, also by Anthropic. It makes Claude commit to a real design direction, not purple gradients and emoji cards. Three, Addy Osmani's agent skills. Spec, plan, build, test, review, ship. And when Claude says, I'll add tests later, it argues back. Four, ponytail. Ask for a date picker. 400 lines becomes 23, about half the code on average. Five, and the biggest, Chrome DevTools MCP from Google's Chrome team. It finally lets Claude see your app. Console errors, network requests, screenshots. Every install command is in the pinned comment. Save this before your next build.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 5 tool da aggiungere a Claude Code (video @jake.gpt)
Tutti e cinque sono già citati sopra; qui c'è a cosa servono secondo il video.
1. **Claude Code Setup**: legge il codebase, capisce come lavori e consiglia hook, skill, subagent e integrazioni adatti al progetto.
2. **OmniRoute**: collega Claude Code a tanti provider AI; se un modello non è disponibile o è al limite, sposta la richiesta su un altro.
3. **FindSkills**: gli dici cosa vuoi costruire, cerca le skill più adatte e aiuta a installarle e configurarle nel progetto.
4. **Strix**: tester di sicurezza automatico, attacca l'app come farebbe un attaccante (a schermo: SQL injection, auth bypass, XSS). Vedi [[AI for cybersecurity]].
5. **Agent Reach**: dà all'agente accesso a LinkedIn, Instagram, X e Reddit senza costruire un'integrazione per ogni fonte. Vedi [[web scraping]].
- Da verificare: link e istruzioni solo su commento ("Cloud").
- Video: https://www.instagram.com/reel/Dd7wFDHhFre/

> [!quote]- Trascrizione
> If you're building with CloudCode, here are five tools you should add to your setup today. Number one is CloudCode Setup. It reviews your code base, figures out how you work, and recommends the hooks, skills, subagents, and integrations that actually belong in your project. Number two is OmniRoute. It connects CloudCode to a large network of AI providers. If one model becomes unavailable or reaches its limits, OmniRoute can move your request to another model so your work doesn't stop. Number three is FindSkills. Tell it what you're trying to build, and it searches a massive library for the most relevant skills, and it can help install and configure those skills right inside your project. Number four is Strix. Think of it as an automated security tester for your Vibe-coded application. It probes the app like an attacker would and helps uncover vulnerabilities before the user finds them. And number five is AgentReach. It gives your agent access to information across the internet, including platforms like LinkedIn, Instagram, X, and Reddit without requiring you to manually build a separate integration for every source. If you want the complete list and setup instructions, comment Cloud and I'll send everything directly to you.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Claude Code Setup: quali skill, hook e MCP installare (video @aistewie)
Plugin gratuito di Anthropic, già citato sopra. Si installa una volta, un solo comando scansiona tutto il codebase e consiglia le skill, gli hook, i subagent e i server MCP adatti al progetto. Se trova vulnerabilità di sicurezza consiglia anche dei subagent di review.
- Da verificare: il video non dice il nome del comando; "meno di 30 secondi" è del creator. Il comando "claude connect --plugin random" a schermo è una gag, non un comando vero.
- Video: https://www.instagram.com/reel/DduCV-uMeWx/

> [!quote]- Trascrizione
> Stewie, how does everyone using Claude Code magically know which skills to install? I'm out here collecting plugins like Pokemon cards. That's because most people are installing random skills instead of the right ones, Peter. Anthropic just fixed that. How, Stewie? What did they do? They released a free plugin called Claude Code Setup. You install it once, run a single command, and it scans your entire code base, Peter. Then it recommends the exact skills, hooks, subagents, and MCP servers specifically for your project. Wait, so if I'm building a web app... It'll suggest the exact MCP servers you need. If it finds security vulnerabilities, it'll even recommend review subagents to catch them. A plugin that actually reads the assignment before giving you the answers? One single command, Peter. Takes less than 30 seconds. Incredible, Stewie. I've spent longer deciding which font to use in VS Code. Stop wasting time, Peter. Comment for the guide.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Everything Claude Code: il setup del vincitore dell'hackathon Anthropic (video @phineas.ferb.tech)
Altro video su ECC (repo `affaan-m/everything-claude-code`, licenza MIT), già nella nota. Cose nuove rispetto alle sezioni sopra:
- Secondo il video: 181 skill, 47 subagent, 79 comandi pronti. Una skill fa scansione di sicurezza (**AgentShield**, dalla descrizione), una ottimizza l'uso della memoria, una impara dalle sessioni passate ("instincts", continuous learning).
- Funziona con Claude Code, Cursor, Codex, OpenCode, Gemini; nello screenshot del README anche Kiro e Trae.
- Nomi letti nello screenshot. Skill: context-budget, continuous-agent-loop, autonomous-loops, ai-regression-testing, agent-eval, bun-runtime. Agent: harness-optimizer, code-reviewer, code-architect, code-simplifier, gan-planner / gan-generator / gan-evaluator, e2e-runner, build-error-resolver, a11y-architect, database-reviewer.
- Da verificare: i numeri non tornano (181 nel video, 183 nello screenshot, "310 catalog"); "una startup in 8 ore" e "10 mesi di lavoro" sono marketing.
- Video: https://www.instagram.com/reel/DeH2ZYNSwsO/

> [!quote]- Trascrizione
> Ferb, the guy who won the Anthropic Hackathon, just open-sourced his entire Claude Code setup. It's called Everything Claude Code. He gave away his entire setup, just like that. He used this exact setup to build a full startup in 8 hours and took the grand prize. A full startup in 8 hours. Phineas, you must be drunk. That is not possible. I am stone-cold sober. It has 181 skills, 47 sub-agents, and 79 ready-made commands. It basically turns Claude into an entire team of developers. What do these skills actually do? One handles security scanning, another optimizes your memory usage, and one actually learns from your past sessions over time. Does it only work with Claude Code? Works across Claude Code, Cursor, Codex, OpenCode, and Gemini. And the author spent 10 months refining it on real product work before making it public. Comment, setup, and I'll send you the link.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Graphify + Obsidian: meno token con Claude Code (post @sebastianhardy_)
Graphify e `kepano/obsidian-skills` sono già nella nota; la novità è usarli insieme.
- **Graphify** (gratis su GitHub, graphify.com): scansiona il progetto una volta e ne fa una mappa; Claude risponde dalla mappa invece di rileggere tutti i file a ogni chat. Il codice viene analizzato sulla tua macchina.
- **Obsidian** (obsidian.md) come memoria per tutto il resto: note, documenti, contesto dei clienti, decisioni, in Markdown, anche offline.
- **kepano/obsidian-skills**: con queste skill Claude legge, scrive e collega da solo le note del vault (Obsidian CLI, Markdown, Bases, JSON Canvas); ogni sessione riparte da dove era finita la precedente.
- `graphify --obsidian`: Graphify scrive la sua mappa direttamente nel vault Obsidian, così codice e business stanno in un solo "cervello". Vedi anche [[Knowledge base personale per agenti AI]].
- Da verificare: "71.5x meno token" su un progetto di 52 file, 124K stelle, 8.2 milioni di download e l'elenco di aziende (Shopify, Microsoft, JPMorgan, Amex) sono numeri del post; il flag `--obsidian` va controllato. Il setup completo è solo su commento "GRAPHS".
- Post: https://www.instagram.com/p/DePUywkjHEz/

> [!quote]- Testo delle slide
> 1. YOU WILL NEVER RUN OUT OF TOKENS EVER AGAIN — Just use these 2 free tools.
> 2. Graphify, free on GitHub — One map of your project. Every new chat, Claude rereads every file before it answers you. Graphify scans the project once and turns it into a map Claude can walk. [GITHUB STARS 124K · BUILD COST 0 credits]
> 3. Token benchmark, 52-file project — 71.5x fewer tokens. Claude answered from the map instead of opening all 52 files. That's the gap between hitting your limit by noon and never seeing it.
> 4. graphify.com — Big teams already run it. Engineers at Shopify, Microsoft, JPMorgan and Amex already use it, and it has 8.2 million downloads. Your code gets parsed on your own machine.
> 5. obsidian.md — Then give it a memory. Graphify maps the code. Obsidian holds everything else: notes, docs, client context and every decision, as plain text Claude reads in seconds. [FORMAT Markdown · WORKS Offline]
> 6. Obsidian skills for Claude — Claude writes your notes. With the free Obsidian skills, Claude reads, writes and links notes in your vault on its own. Every session picks up where the last one stopped. [kepano/obsidian-skills — Agent skills for Obsidian. Teach your agent to use Obsidian CLI and open formats including Markdown, Bases, JSON Canvas. 49k Stars]
> 7. graphify --obsidian — Use them together. Graphify can drop its map straight into your Obsidian vault. One brain for your code and your business, and Claude stops paying to remember.
> 8. COMMENT "GRAPHS" FOR THE SETUP. I'll send you the exact setup for both tools and how to plug them into Claude Code in about ten minutes.
>
> Didascalia: "YOU WILL NEVER RUN OUT OF TOKENS EVER AGAIN. Just use these 2 free tools. / Comment «GRAPHS» and I'll send you the full setup. / Follow @sebastianhardy_ for the AI systems I use to run the business. #claudecode #claudeai #obsidian #graphify #aiautomation"

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### 5 plugin essenziali: OmniRoute, ClaudeMem, Headroom, Claude Code Setup, Task Observer (video @abhijayarora_)
È la fonte delle righe su ClaudeMem e Headroom in cima alla nota. I cinque:
1. **OmniRoute**: collega Claude Code a 200+ provider AI e cambia modello da solo quando arrivi al limite (molti token gratis). Repo a schermo: OmniRoute, release v3.8.51.
2. **ClaudeMem** (`claude-mem`): memoria persistente tra le sessioni, così non rispieghi ogni volta progetto, file e contesto. Nel README: "Persistent memory compression system built for Claude Code", licenza Apache 2.0.
3. **Headroom**: toglie il contesto inutile prima di mandarlo al modello: stessi risultati con meno token (a schermo una dashboard con "lifetime tokens saved 30.1M").
4. **Claude Code Setup**: scansiona il codebase e consiglia skill, hook, subagent e server MCP (già nella nota, video di @aistewie).
5. **Task Observer**: skill (`.claude/skills/task-observer`) che osserva come lavori e migliora di continuo i tuoi workflow.
- Da verificare: link solo su commento "CLAUDE"; owner dei repo non mostrati (tranne `thedotmack/claude-mem` nel grafico delle stelle, da confermare); "token gratis" di OmniRoute dipende dai piani gratuiti dei provider.
- Video: https://www.instagram.com/reel/Dd2SLpBPwfx/

> [!quote]- Trascrizione
> Don't use Cloud Code unless you've installed these five plugins. First is OmniRoute. It connects Cloud Code to 200 plus AI providers and automatically switches models when you hit a limit, giving you access to a huge pool of free tokens. Second is Cloud Mem. It gives Cloud Code memory across sessions so it remembers your projects, files, and context without you explaining everything again. Third is Hedroo. It removes unnecessary context before sending it to the model, helping you get the same results while using fewer tokens. Fourth is Cloud Code Setup. It scans your code bases and recommends the best skills, hooks, subagents, and MCP servers for your project. And fifth is Task Observer. It learns how you work and uses that to continuously improve your Cloud Code workflows. Want the link to all five? Comment Cloud and I'll send you all the links and my setup.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### OmniRoute: come installarlo, parte 1 (video @edoardo0107)
Installazione su Windows di OmniRoute, il gateway citato nelle sezioni sopra. Risolve il dubbio "repo non mostrato": a schermo è **github.com/diegosouzapw/OmniRoute** (licenza MIT), titolo "OmniRoute, The Free AI Gateway".
- Dal README a schermo: "Every AI tool → 360 providers, 150+ free, through one endpoint"; funziona con Claude Code, Codex, Cursor, Cline, Copilot, Antigravity, con fallback automatico; "Save 15-95% tokens" con la compressione (RTK + Caveman); "~1.62B free tokens / month" sommando i piani gratuiti.
- Passi: 1) scarica Node.js dal sito ufficiale (nodejs.org, "non ci fidiamo di nessun altro"); 2) apri PowerShell e incolla il comando di installazione dal README; 3) lancia `omniroute`; 4) quando il server parte, prendi l'indirizzo locale e la porta dal terminale e usa solo `http://localhost:<porta>`.
- È la parte 1: la configurazione dentro Claude Code arriva in un altro video.
- Da verificare: il comando esatto di installazione non si legge nei frame; la porta detta nel video ("2.0.1.2.8") dovrebbe essere 20128, da controllare nel terminale.
- Video: https://www.instagram.com/reel/Ddl5v2yqMSl/

> [!quote]- Trascrizione
> L'altro ieri ho fatto l'erone madonale di spiegarvi come avere infiniti i token per cloud code e nessuno ha già capito un cazzo, quindi ve lo rispiego. Questo è di ciò di cui stiamo parlando, Omnibut, Free Gateway, 1.6 miliardo token al mese. Follia, follia, completamente gratuiti al mese. Step 1, Node.js, letteralmente cerco Node.js, scarico Node.js dal sito di Node.js, non ci fidiamo di nessun altro, ok? Fantastico. Quindi GitHub Omnibut, potete anche aggiungerci uno zero se siete creativi come me a digitare con una mano sola perché avete il telefono dell'altra. Diego Suza Zap Omnibut. Qui vorremmo fare un... Ok, fantastico. Vogliamo questo codice qui. Powershell, powershell, pa... Non devi neanche scrivere powershell. Powershell, copy, incolli. Io ce l'ho già, quindi l'unica cosa che devo fare è fare il secondo comando, ok? Omni, route, qua non posso sbagliarlo perché sennò non è un comando. E aspettiamo che parta. Ok, ha finito. Adesso abbiamo un server. Scorriamo in su, troviamo solo la porta del server. 2.0.1.2.8 Local... Localhost, questa è la parte che ci interessa. 2.0.1.2.8 Poi chiaramente tutto il resto lo aggiunge lui, quindi io posso semplicemente tagliare tutta questa parte e scrivere solo l'http localhost, due punti, ta ta ta ta ta ta ta ta. Omni, route. Questo è quello che vogliamo. Grazie.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Le 5 skill da principiante a power user (post @tenfoldmarc)
Fonte delle righe su Graphify e UI/UX Pro Max in cima alla nota (il testo è lo stesso). Le cinque, con il comando a schermo:
1. **Graphify** (github.com/safishamsi/graphify): trasforma una cartella di codice o documenti in un knowledge graph interrogabile; "71.5x less tokens". Di' a Claude "install graphify from github", poi `/graphify` per scansionare i file.
2. **UI/UX Pro Max**: 50+ stili, 161 palette, 57 abbinamenti di font; da usare con l'MCP di **21st.dev** per componenti animati 3D. Comando `/ui-ux-pro-max`. Vedi [[design with AI]].
3. **Claude SEO**: audit completo del sito (SEO tecnica, meta tag, schema, velocità, ricerca AI, E-E-A-T, "19 sub-audits") e applica le correzioni. Comando `/seo-audit`. Vedi [[SEO best practices]].
4. **Remotion**: descrivi il video in inglese e Claude lo costruisce in React (motion graphics, grafici animati, demo di prodotto). Di' a Claude "install remotion skill".
5. **Google Workspace CLI**: Claude lavora su Gmail, Drive, Docs, Sheets e Calendar, con 100+ skill incluse; esempio `gws gmail reply`. Già citato più sopra nella nota.
- Da verificare: "91.000+ skill disponibili", "71.5x", "6M+ views, 25K installs" sono numeri del creator; i comandi esatti di installazione (per Claude SEO e Remotion il carosello dice solo cosa chiedere a Claude); le altre "5 bonus" sono solo su commento "SKILLS".
- Post: https://www.instagram.com/p/DXPmxh4mRJO/

> [!quote]- Testo delle slide
> 1: CLAUDE CODE. I TESTED 100+ CLAUDE CODE SKILLS. ONLY 5 MATTER. OUT OF 91,000+ AVAILABLE. THESE ARE THE ONLY ONES I ACTUALLY USE EVERY SINGLE DAY. ($ claude --list-skills → scanning 91,000+ skills... → filtering for daily use... ✓ 5 skills that actually matter)
> 2: SKILL 01. GRAPHIFY 71.5X LESS TOKENS. TURNS ANY FOLDER OF CODE OR DOCS INTO A QUERYABLE KNOWLEDGE GRAPH. GIVES CLAUDE INFINITE MEMORY. 71.5X LESS TOKENS. Tell Claude: $ install graphify from github → github.com/safishamsi/graphify → type /graphify to scan files ✓ infinite memory unlocked
> 3: SKILL 02. UI/UX PRO MAX $10K SITES. 50+ STYLES, 161 PALETTES, 57 FONT PAIRINGS. PAIR IT WITH 21ST.DEV FOR PREMIUM 3D ANIMATED COMPONENTS. Type this in Claude Code: $ /ui-ux-pro-max → design system loaded → pair with 21st.dev mcp ✓ studio-grade websites
> 4: SKILL 03. CLAUDE SEO AUTO-FIX. FULL SITE AUDIT — TECHNICAL SEO, META TAGS, SCHEMA, PAGE SPEED, AI SEARCH. THEN IT IMPLEMENTS THE FIXES FOR YOU. Type this in Claude Code: $ /seo-audit → running 19 sub-audits... → tech SEO + AI search + E-E-A-T ✓ fixes applied for you
> 5: SKILL 04. REMOTION CLAUDE EDITS VIDEOS. DESCRIBE YOUR VIDEO IN PLAIN ENGLISH. CLAUDE BUILDS IT WITH REACT. 6M+ VIEWS ON LAUNCH. 25K INSTALLS IN WEEK 1. Tell Claude: $ install remotion skill → motion graphics + data viz → product demos + intros ✓ viral-ready clips
> 6: SKILL 05. GOOGLE WORKSPACE CLI. CLAUDE CONTROLS YOUR GMAIL, DRIVE, DOCS, SHEETS, AND CALENDAR. 100+ BUILT-IN SKILLS. SAVES ME HOURS EVERY DAY. Type this in Claude Code: $ gws gmail reply → drafts in your voice → auto-sorts your drive ✓ hours back every week
> 7: FREE. WANT THE 5 I USE DAILY? COMMENT "SKILLS" BELOW AND I'LL SEND YOU THE FULL LIST — INCLUDING THE 5 BONUS SKILLS NOT ON THIS CAROUSEL. FOLLOW @TENFOLDMARC
> Didascalia: "These are the only 5 skills you need to go from beginner to power user. Comment "skills" and I'll send you those AND my 5 own I use daily."

%% Sezione aggiunta da AI: video del 2026-12-19 %%
### 10 repo GitHub da usare con Claude (post @web_development_legend)
Sei sono già nella nota (Ponytail, Graphify, last30days, Humanizer, Impeccable, taste-skill) o in [[web scraping]] (Scrapling). Il post aggiunge i nomi dei repo e quattro strumenti nuovi: REA, Hallmark, /taste e Diagram Design.
- **Ponytail** (`DietrichGebert/ponytail`): Claude smette di scrivere codice che non serve.
- **REA** (`morluto/rea`): ricostruisce come è fatta una funzionalità di qualsiasi app.
- **Hallmark** (`nutlope/hallmark`): pagine che non sembrano fatte con l'AI. Vedi [[design with AI]].
- **Graphify** (`Graphify-Labs/graphify`): mappa tutto il progetto, così Claude lo interroga invece di rileggerlo.
- **/last30days** (`mvanhorn/last30days-skill`): cosa si è detto questo mese su Reddit, X e YouTube.
- **/taste** (`sennlindesign/taste-skill`): "ruba" il gusto di design di un sito e spiega perché funziona.
- **Humanizer** (`blader/humanizer`): fa scrivere Claude come una persona.
- **Scrapling** (`D4Vinci/Scrapling`): dà a Claude un vero web scraper.
- **Impeccable** (`pbakaus/impeccable`): 24 comandi che sistemano i frontend dall'aspetto AI.
- **Diagram Design** (`cathrynlavery/diagram-design`): diagrammi puliti con il tuo brand.
- Da verificare: per Graphify il post indica `Graphify-Labs/graphify`, più sopra nella nota c'è `safishamsi/graphify`: va controllato quale sia quello giusto. Gli altri nomi dei repo sono letti dall'immagine.
- Post: https://www.instagram.com/p/DhEowzPIdQ2/

> [!quote]- Testo delle slide
> DON'T USE CLAUDE WITHOUT THESE 10 GITHUB REPOS · Ponytail: claude stops writing code you don't need (DietrichGebert/ponytail) · REA: Works out how any app's feature is built (morluto/rea) · Hallmark: Builds pages that don't look AI made (nutlope/hallmark) · Graphify: Maps your whole project for Claude to query (Graphify-Labs/graphify) · /last30days: What Reddit, X and YouTube said this month (mvanhorn/last30days-skill) · /taste: Steals any site's design taste, and why (sennlindesign/taste-skill) · Humanizer: Makes Claude's writing sound like a person (blader/humanizer) · Scrapling: Gives Claude a real web scraper (D4Vinci/Scrapling) · Impeccable: 24 commands that fix AI-looking frontends (pbakaus/impeccable) · Diagram Design: Clean diagrams in your own brand (cathrynlavery/diagram-design)
> Didascalia: "🔥 Using Claude for coding? These 10 GitHub repositories deserve a spot in your toolkit! From simplifying your code to improving frontend designs and researching information, these community-built tools can enhance your AI coding workflow. 💻 10 GitHub repos worth exploring: Ponytail: Reduce unnecessary code · REA: Understand how software features work · Hallmark: Create polished frontend designs · Graphify: Map and explore your codebase · /last30days: Research recent online discussions · /taste: Analyze website design principles · Humanizer: Improve AI-generated writing · Scrapling: Extract web data · Impeccable: Refine frontend designs · Diagram Design: Create professional diagrams. Choose the tools that fit your workflow, review their documentation, and experiment with them in your next project. 🚀 📌 Save this collection before your next Claude coding session! Follow @web_development_legend for more AI tools, GitHub repositories, and coding resources. #ClaudeAI #GitHub #AITools #Coding #WebDevelopment"

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal video (@edoardo0107)
Riferito alla sezione "OmniRoute: come installarlo, parte 1" sopra. Dai frame nuovi del README di `diegosouzapw/OmniRoute`:
- Contatori in alto: 357 AI providers, 150+ free tiers, ~1.62B free tokens/mo, 15-95% token savings, **19 routing strategies** (un sesto contatore è tagliato). La riga della compressione dice "RTK + Caveman, stacked compression"; sotto si legge, molto piccolo, "~89% avg on tool-heavy sessions" (lettura incerta).
- Da dove viene "~1.62B Free Tokens / Month": OmniRoute cataloga 489 voci free-tier su 35 "pool key" ricorrenti e somma il budget mensile dichiarato dei 17 pool, più cinque limiti per modello di Groq. Le quote che si aprono solo dopo una verifica d'identità regionale (oggi ModelScope) sono mostrate a parte e non entrano nel totale.
- Nella dashboard si vedono, tra gli OAuth Providers, Amazon Q, Antigravity, Claude Code, Cline; nel menu laterale anche "MITM Proxy" e "Webhooks".
- Tabella dei modi di installazione nel README (si legge solo in parte): una riga con `…stall nodejs && npx -y …`, "Runs on your phone, 24/7, no root"; una "Home Screen", cioè "Fullscreen, offline, installable from browser"; `…ute/opencode-provider`, "Native OpenCode integration"; un'estensione per Copilot, "Every OmniRoute model in the native Copilot Chat picker". Una riga parla di Apple Silicon (arm64).
- Video: https://www.instagram.com/reel/Ddl5v2yqMSl/

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal video (@aistewie)
Riferito alla sezione "5 repo per non far rovinare il progetto all'agente" sopra. Dai frame nuovi e dalla descrizione del video:
- **Anti-Slop** si usa come plugin di regole per **oxlint**: a schermo un file `oxlint.config.ts` con `"anti-slop/no-unknown-parameters": "error"` e `"anti-slop/no-unknown-returns": "error"`, e l'etichetta "18 of 18 rules". La descrizione lo chiama un filtro deterministico che rifiuta pattern di codice pigri, testo di riempimento gonfio e gradienti UI da cliché.
- **SkillSpector**: secondo la descrizione controlla skill e pacchetti per prompt injection, esfiltrazione di dati e API key esposte, prima dell'installazione.
- **Reticle**: "machine-native runtime perception tool": avvia e testa l'app in locale e restituisce log pass/fail con il punto esatto dell'errore (a schermo un pannello che clicca bottoni e trova elementi in una dashboard "Deployments").
- **Chisel**: "local project brain" scritto in **Rust**; struttura le spec e tiene traccia del ciclo di vita del lavoro, così l'agente non allucina codice ridondante.
- **UI Skills** è indicato nella descrizione come "UI Skills / UI-UX Pro Max" (spaziature, tipografia, layout responsive).
- Da verificare: owner dei repo non mostrati; il nome del plugin oxlint è letto dallo schermo.
- Video: https://www.instagram.com/reel/Dee4YDBt2Tn/

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Testo completo delle slide (@pranathi.rai)
Riferito alla sezione "7 repo GitHub da installare per Claude" sopra: il testo delle slide c'era già quasi tutto, mancavano questi dettagli.
3. **Open SEO**: "Real SEO data, not guesses"; oltre a keyword, ranking e backlink reali, "tells you the exact page and keyword to fix". Nota della slide: "Agencies use audits like this to win the monthly SEO retainer" (le agenzie usano audit così per vendere il canone SEO mensile).
4. **Google Workspace CLI**: dalla pagina GitHub mostrata, "one command-line tool for Drive, Gmail, Calendar, Sheets, Docs, Chat, Admin, and more. Dynamically built from Google Discovery Service. Includes AI agent skills." Link: developers.google.com/workspace. Topic visibili tra cui `gemini-cli-extension`, `rust`.
5. **Humanizer**: la pagina GitHub lo descrive come "agent skill that removes signs of AI-generated writing from text", licenza MIT, link skills.sh/blader/humanizer; ha cartelle `.claude-plugin` e `.cursor-plugin`. Stelle: ~56.8k (lettura incerta, testo molto piccolo).
6. **Agent Skills**: esempio a schermo di `spec.md` (Overview, Goals, Technical Approach: Next.js frontend, SQLite database, local file ingestion) e `tasks.md` con checklist (set up project structure, design database schema, build search functionality, create UI components, add file ingestion, implement tags, write tests, update documentation).
- Post: https://www.instagram.com/p/DeeaXaAiPGa/

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal video (@nick_saraev)
Riferito alla sezione "5 plugin per far programmare Claude Code come un senior" sopra.
- Stelle GitHub mostrate a schermo nella lista iniziale (nomi sfocati, ordine del video): 1. Agent Skills 106k, 2. Context7 62.9k, 3. Graphify 126k, 4. 21st MCP 6k, 5. Strix 68.2k.
- **Graphify**: l'URL a schermo è `github.com/Graphify-Labs/graphify` (conferma il dubbio annotato più sotto su `Graphify-Labs` vs `safishamsi`). Dal README visibile: filtro e ricerca sui nodi, "surprising connections", domande suggerite, "without re-reading your files"; integrazioni con Copilot "and 15+ more".
- **Strix**: pagina GitHub (immagine sfocata, lettura incerta) con descrizione "Open-source AI penetration testing tool to find and fix your app's vulnerabilities", sito strix.ai, ~7.6k fork; topic `agents`, `ai-hacking`, `ai-penetration-testing`, `ai-pentesting`. Vedi anche [[AI for cybersecurity]].
- Video: https://www.instagram.com/reel/DehO64bvSkV/

> [!warning] Correzione dell'AI
> Nel punto su Graphify qui sopra: il dubbio `Graphify-Labs` vs `safishamsi` è annotato **più sopra** in questa nota, non più sotto, e questo video non lo risolve: è solo una seconda fonte che mostra `Graphify-Labs/graphify`.

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal video (@michelecottiai)
Riferito alla sezione "Tutor "spietato" di Jane Street" sopra.
- Il repo è mostrato a schermo: `github.com/janestreet/agent_skills` (pubblico, branch `master`), cartella **`socratic-tutor`**. Questo risolve in parte il "da verificare" sul nome della repo; resta da controllare il comando di installazione.
- A schermo, la scheda dei progressi: ogni sotto-abilità ha un livello da 0 a 5 (esempio: call e put 3, prezzo di un'opzione 2, volatilità 3, greche 3, strategie e rischio 2) e l'"Esame finale" resta **bloccato** finché non le hai completate.
- Video: https://www.tiktok.com/@michelecottiai/video/7712441381070933281

### Dettagli in più dal video (@riccardo.belli)
Riferito alla sezione "6 skill gratis per fare video animati" sopra.
- L'output è un file video pronto sul computer (esempio a schermo: `passi.minimal.mp4`, "Pronto, 1080x1920", cioè formato verticale da reel).
- Negli esempi di `/breakdown` (vista esplosa di un telefono: vetro, schermo, telaio, scheda logica, batteria, retro) e di `/graph` (contatore follower che cresce da gennaio a settembre) compare la firma **artemnovitckii**: potrebbe essere l'autore delle skill, utile come pista per trovare il repo (da verificare).
- Video: https://www.tiktok.com/@riccardo.belli/video/7716128714379021590

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal video (@nocode.joshua)
Riferito alla sezione "5 skill creative" sopra. Risolve in parte il dubbio sulla grafia dei nomi.
- Grafia a schermo: **Antialgorithm** (tutto attaccato); la skill di Scrolltide si chiama **`scrolltide-ai-studio`**.
- `scrolltide-ai-studio`: "$0, Free skill. Works in Claude Code and the Claude app". Si carica dal pannello **Skills** con "+ Upload" (o trascinandola in "Drop a skill here") e poi si attiva con l'interruttore.
- Prompt di esempio a schermo (scheda Code dell'app Claude, modello Opus 5.5): con Antialgorithm "Design a poster for a music festival"; con Claude Shorts "Make a cartoon short: the first elevator brake" (il testo è tagliato a fine riga).
- Sprite Stacking: a schermo "14 flat slices. One 3D car.": lo sprite 3D si ottiene impilando 14 strati piatti in pixel art.
- Video: https://www.tiktok.com/@nocode.joshua/video/7719625750252702996

%% Sezione aggiunta da AI: video del 2026-12-20 %%
- Skill (senza nome) che trova i primi clienti dai post di chi si lamenta del problema, li verifica, dà un punteggio e prepara il messaggio: [[launching#Una skill di Claude che trova i primi clienti (video @theromanknox)]]

%% Sezione aggiunta da AI: video del 2026-12-23 %%
- App Store Preflight, plugin gratuito che controlla l'app iOS con oltre 1.700 regole Apple prima dell'invio, con un secondo Claude che verifica i problemi trovati: [[Pubblicazione sugli store#App Store Preflight: plugin Claude che controlla l'app prima dell'invio (video @motionreel.app)]]

%% Sezione aggiunta da AI: video del 2026-12-25 %%
### LinkedIn Agent Skill: plugin Claude Code per gestire LinkedIn (video @cookin.code)
Plugin gratuito per Claude Code con 11 skill, ognuna con un compito diverso sul profilo LinkedIn. Tu approvi tutto e incolli a mano, quindi non pubblica niente da solo.
- **`/li-profile`**: dà al profilo un punteggio su 100 (esempio a schermo: 41/100) e riscrive prima le parti più deboli (a schermo evidenziate: "About" generico e sezione "Featured" vuota).
- Una skill scrive i **post** usando formule di hook collaudate; un'altra scrive i **commenti** ai post degli altri.
- **`/li-reply`**: scrive le risposte ai commenti sotto i tuoi post.
- **`/li-human`** (Humanizer): toglie i trattini lunghi (em dash), l'"AI slop" e le parole tipiche dell'AI (a schermo: "crucial", "leveraged", "seamless", "Let's delve into it"). Simile a Humanizer, vedi sopra e [[AI crap to avoid]].
- Il link non è nel video: lo manda in DM a chi commenta "LINKEDIN".
- Video: https://www.instagram.com/reel/DhV0pQ1ipg1/

Da verificare: nome esatto e repo del plugin (non mostrati), elenco completo delle 11 skill (nel video se ne vedono 5), che sia davvero gratis.

> [!quote]- Trascrizione
> You can now automate your entire LinkedIn profile using this simple Claude Code plugin, and it's free. It's called the LinkedIn Agent Skill. It's 11 skills, each responsible for a different job. My favorite is the one that fixes your profile. It scores it out of 100, then rewrites the weakest parts first. Another skill writes your posts using proven hook formulas. Another writes your comments for other people's posts. And one even handles your replies. And if you're hesitant because you don't want your LinkedIn to look like AI, there's a skill for that too. It's called the humanizer. It strips out all the em dashes, all the AI slop, and all those obvious words AI loves to use. Follow and comment LinkedIn, and I'll send it over.

%% Sezione aggiunta da AI: video del 2026-12-26 %%
- **Show My Code**: skill che trasforma un codebase in un video che lo spiega e in un grafo interattivo dell'architettura. Dettagli in [[helpful github skills#Show My Code: video e mappa del tuo codebase (post @felipe.sf.insider)]]
