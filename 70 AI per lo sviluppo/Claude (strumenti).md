---
evergreen: true
---
# skills, plugins and MCPs
[[Claude skills and plugins]]

# project structure
[[Claude project structure]]


---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC AI tooling]]
- [[Antigravity plugins]]: plugin per Antigravity
- [[VScode]]: VS Code
- [[repos]]: repo per Claude e GitHub
- [[MCPs]]: server MCP
- [[helpful github skills]]: trucchi per le repo
- [[AI-related projects]]: idee di progetti AI

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### Claude Fable 5.1 (video @automizza, 2026-09-02)
Il video ha solo musica e niente frame salvati: tutto viene dalla descrizione.
- Modello più potente di Claude, sopra Opus; "stesso modello di Mythos 5.1 ma disponibile a tutti", in Claude.ai, Claude Code e API.
- Usi: task lunghi in autonomia (ti dice quando è bloccato); in Claude Code trova la causa dei bug invece della pezza; Cowork per file, documenti e report senza codice; Claude in Chrome per navigare e compilare form; Excel e PowerPoint; @Claude su Slack.
- API: `claude-fable-5-1`, contesto 1M token, output fino a 128K.
- Da verificare: benchmark (55,8% su Terminal-Bench 4.0, 77,9% su OSWorld 2.0), prezzo "uguale a Fable 5", cache read −75%, "fino al 45% in meno sui task agentici", e il rapporto con "Mythos 5.1". Possibile che oggi ci sia già un modello più recente.
- Video: https://www.tiktok.com/@automizza/video/7680942810563874080

> [!quote]- Trascrizione
> (solo musica, nessun contenuto parlato)

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### Code Mode di Claude Code (video @edhillai)
Code Mode è una modalità sperimentale di Claude Code, spenta di default (annunciata da @ClaudeDevs su X): invece di chiamare i tool uno alla volta e leggere tutto l'output, Claude scrive un piccolo script che concatena più comandi (es. `rg`, edit, `npm test`, `git diff --stat`) e restituisce solo le righe che servono. Legge meno token e lavora più veloce.
- Funziona solo nel terminale, non nell'app desktop.
- Si attiva incollando "una riga" nel terminale e confermando una volta; poi conviene dargli un lavoro grosso (es. la stessa correzione in 50 file).
- `Ctrl+O` mostra lo script che Claude ha scritto.
- Da verificare: la riga di attivazione non si vede nei frame salvati. Il dato "da 150.000 a 2.000 token" viene dall'articolo Anthropic Engineering "Code execution with MCP" (4 nov 2025), non da una misura di Code Mode.
- Video: https://www.instagram.com/reel/DgPjR2LhINm/

> [!quote]- Trascrizione
> Claude Code has a new mode called Code Mode and it's switched off by default. Normally Claude uses its tools one by one and reads every line that comes back. But in Code Mode Claude writes a small script instead. It runs many commands at once and sends back only the lines Claude needs. So it reads less and works faster. Anthropics engineers use this trick to cut one agent from 150,000 tokens to 2,000. But it only runs in the terminal, not in the desktop app. So paste this one line in your terminal and say yes once. Then give it a big job, like the same fix in 50 files. Press Ctrl O to see the script Claude wrote.

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### PhoneBox: un vecchio Android come pannello di controllo (video @frames.explains, 2026-11-28)
App gratuita e open source (di Ersin Koç, più di 7.000 stelle su GitHub) che trasforma un vecchio telefono Android in un pannello di controllo per il computer.
- Oltre 120 widget e 30 pagine pronte: tasti scorciatoia (Terminal, VS Code, Browser, Files, Task Manager...), timer per la concentrazione, calendario, musica, chiusura delle app che rallentano il computer.
- Con Claude Code: il telefono vibra quando una sessione finisce; attivando un'impostazione puoi premere Allow o Deny sulle richieste di permesso dal telefono. Mostra anche il limite di utilizzo di Claude e quando si azzera.
- Windows, Mac e Linux; Android 5 o successivo; via USB o Wi-Fi (abbinamento con QR code, stessa rete o entrambi su Tailscale, senza adb).
- Non è sul Play Store: si scarica dalla pagina GitHub. Sul computer gira un piccolo programma di supporto, su Windows non ancora firmato (Windows può avvisarti).
- Da verificare: link esatto della repo (era solo nei DM del creator); Claude Code richiede un piano Claude a pagamento.
- Video: https://www.instagram.com/reel/DgQf9EcoOE5/

> [!quote]- Trascrizione
> What the fuck are developers doing with old phones next to their keyboards? Putting those little fuckers back to work! A free GitHub app called Phonebox, with more than 7,000 stars, turns that shitty little Android phone into a dope-ass control panel for your computer. You get over 120 widgets and 30 ready-made pages, shortcut keys, a focus timer, your calendar, your music, and even the ability to kill apps slowing your shit down directly from your phone. Picture Claude Code grinding on a long task while you fuck around and scroll reels. The little fucker will buzz when it's done. Flip one setting, and when Claude asks permission, you tap allow or deny like a bouncer the size of a fucking Pop-Tart. You can even see your Claude usage limit, and when the hell it resets. Windows, Mac, or Linux. Android 5 or newer. USB or Wi-Fi. The catch? It's not on the Play Store. So dig that fucker out of your drawer, follow me, and comment Phonebox, and I'll send you the fucking link.

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### Claude come mentore critico, non "yes machine" (video @nowyouknow_ai)
Di default Claude tende a essere accomodante: conferma le tue idee e il tuo modo di porre la domanda anche quando è sbagliato. Si cambia una volta per tutte nelle impostazioni.
- Claude → Settings → General → Personal Preferences: incolla un'istruzione che gli dice di comportarsi da mentore rigoroso: mettere in dubbio le tue assunzioni, segnalare ragionamenti deboli, proporre alternative migliori.
- Vale per tutte le chat nuove. Non cambi il modello, cambi cosa ottimizza.
- Da verificare: il testo esatto del prompt era nella slide 3 del carosello, che non è stata salvata (solo musica, nessun frame). Tutto viene dalla descrizione.
- Video: https://www.tiktok.com/@nowyouknow_ai/video/7622323909911760141

> [!quote]- Trascrizione
> (solo musica, nessun contenuto parlato)

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### Advisor Strategy: Opus consiglia, Sonnet esegue (video @dario.fontanel)
Modalità di Anthropic ("Build cost-effective agents with the advisor strategy") che combina due modelli: Sonnet o Haiku fanno il lavoro dall'inizio alla fine (executor: chiamano i tool, leggono i risultati, iterano); quando hanno un dubbio chiamano Opus come advisor con un tool call. Opus legge lo stesso contesto condiviso (conversazione, tool, storia) e risponde con un consiglio.
- Più evoluta di "Opus Plan" (Opus in plan mode per pianificare, Sonnet per eseguire), perché qui i due modelli comunicano durante il lavoro.
- Utile per spendere meno token o quando stai finendo i limiti di utilizzo di Claude Code.
- Da verificare: i numeri degli esperimenti di Anthropic citati nel video (+2,7% di performance e quasi −12% di costo per task rispetto a solo Sonnet); come si attiva in Claude Code (non mostrato).
- Dai frame (pagina Anthropic): è un "advisor tool" sulla Claude Platform, attivabile con "una riga" nella chiamata API. Tabella, Sonnet 4.6 (medium effort) da solo → con Opus 4.6 advisor: BrowseComp 58,1% → 60,4% (costo $7,00 → $6,13); Terminal-Bench 2.0 59,6% → 63,4% (costo $0,94 → $0,88). Funziona anche con Haiku come executor. Resta da verificare la riga esatta e l'uso dentro Claude Code.
- Video: https://www.tiktok.com/@dario.fontanel/video/7628297124970614038

> [!quote]- Trascrizione
> Antropic ha appena rilasciato The Advisor Strategy, una nuova modalità che combina Opus e Sonet per estrarre il massimo da entrambi i modelli. Se vi ricordate dai video precedenti avevamo guardato la modalità Opus Plan che era uscita un po' in sordina e permetteva di utilizzare Opus 4.6 in plan mode per pianificare il lavoro e poi utilizzare Sonet per eseguire il piano. La nuova Advisor Strategy però è un po' più sofisticata perché permette la comunicazione tra entrambi i modelli attraverso un contesto condiviso, il che significa che Opus diventa l'Advisor, quindi è il modello che viene utilizzato per pianificare e per rispondere a dubbi e domande eventuali che l'esecutore, in questo caso Sonet o Aiku, potrebbero avere. Queste domande e dubbi vengono scritte nel contesto condiviso che poi Opus legge e a cui poi Opus può rispondere e negli esperimenti che hanno fatto hanno visto come utilizzare Opus come Advisor e Sonet come esecutore abbia portato ad un incremento di performance del 2.7% e una riduzione dei costi per il task di quasi il 12% rispetto a utilizzare solamente Sonet. E quindi questa modalità ci torna utile in tutti quei casi in cui vogliamo ridurre i token utilizzati o magari stiamo per finire i limiti di utilizzo in clock code e ci permette di ottenere performance migliori che otterremo utilizzando solamente Sonet ma ad un costo più basso.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Quale modello per quale compito (video @donimas)
Metafora della cucina: non mandi lo chef a tagliare le carote, quindi non far rinominare variabili al modello più caro. Scegli il modello in base al compito, non alla marca.
- **Chef (Fable 5.1 / GPT-6 Astra, $10 per 1M token in input)**: pianificare una feature (gli errori qui costano di più), security audit.
- **Sous chef (Opus 5.5 / GPT-6.1 Sol)**: UI e frontend (Opus effort medium, Sol xhigh); auth e pagamenti ("mai economico", effort extra high); bug che nessuno trova (effort massimo).
- **Cuoco di linea (Sonnet 5.5)**: costruire la feature; scrivere test con effort basso.
- **Aiuto cuoco (Haiku 5.5 / GPT-6 Luna)**: cercare nel codebase, rename, boilerplate ("40 volte più economico").
- **Code review**: falla fare a un modello diverso da quello che ha scritto il codice (nel frame: Opus 5.5 high / GPT-6.1 Sol xhigh).
- Da verificare: le corrispondenze modello-ruolo non tornano sempre. La didascalia dice "Sonnet/Sol for building", ma nei frame Sol sta con Opus; per i test l'audio dice "line cook" (Sonnet), mentre il frame mostra "USE Haiku 5.5 / GPT-6 Luna, low". Prezzi ($10, $4, $2 per 1M in) da controllare sui listini. La "full menu" con il setup per Claude Code e Codex è solo su commento "ROUTER".
- Video: https://www.instagram.com/reel/DfhdW3cMmOD/

> [!quote]- Trascrizione
> You wouldn't send the head chef to chop carrots. So why is your top AI model renaming variables? Here's which model should cook what. Planning a feature? Head chef. Mistakes here cost the most. Building it? The line cook is enough. UI and front end? Sous Chef. Authentication and payments? Never cheap. Sous Chef again. Extra high. Searching the code base. Renames. Boiler plate? Prep cook. 40 times cheaper. Tests? Line cook. Low heat. A bug nobody can find? Sous Chef. Maximum heat. Security audit? The best you have. Code review? A different cook tastes the dish. Pick the cook by the order, not by the brand. Comment router for the full menu.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Elephant Goldfish Model: piano rivisto da agenti senza memoria (video @dariofontanel.ai)
Un metodo per far scrivere codice migliore all'AI. Secondo il video l'ha reso open source Google, e migliaia dei suoi ingegneri lo usano ogni giorno. Prima si scrive e si rivede il piano, e solo dopo il codice.
- **Elefante**: l'agente che conosce tutto il progetto. Con lui scrivi il piano di lavoro (es. `piano.md` con Obiettivo, Passi, Test) senza ancora scrivere codice.
- **Pesci rossi (goldfish)**: agenti senza memoria delle chat passate (contesto 0). Rileggono il piano da zero e cercano lacune e punti ciechi. Un modello "fresco" guarda in modo imparziale il lavoro di un altro.
- **Noi**: approviamo il piano. Il codice si scrive solo dopo l'approvazione.
- Flusso: piano → revisione → codice. Gli esempi di problemi trovati nei frame sono "caso ordine vuoto", "retry senza limite" e "test mancanti".
- Stessa idea del "code review fatto da un altro cuoco" nella sezione sopra.
- Da verificare: che sia davvero un progetto Google open source, e il nome e il link del repo (nel video non ci sono, solo DM su commento "codice").
- Video: https://www.instagram.com/reel/DfcxrD_gTmD/

> [!quote]- Trascrizione
> Google ha reso open source il loro modo per far scrivere codice migliore all'AI. Il tool si chiama Elephant Goldfish Model. È un tool open source e a detta di Google migliaia dei suoi ingegneri lo usano ogni giorno. Funziona con tre ruoli, l'elefante, i pesci rossi, i goldfish e poi noi stessi. L'elefante corrisponde alla gente che conosce tutto il progetto. Con lui andiamo a scrivere il piano di lavoro senza però sviluppare il codice. I pesci rossi poi sono degli agenti che non hanno memoria delle chat passate e quindi vanno a rileggere il piano da zero e vanno a cercare poi quali possono essere le lacune e i punti ciechi. E questo ci aiuta perché un modello nuovo può dare uno sguardo imparziale all'operato di un altro modello. Così i problemi emergono subito e possiamo correggerli in anticipo e andare a scrivere il codice poi solo quando il piano è stato approvato. Se ti interessa provarlo commenta con codice e te lo mando in DM.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Claude Code iceberg: 30 funzionalità in 5 livelli (video @duckstreak)
Una checklist di cosa offre Claude Code, dalla base all'avanzato. Utile per capire cosa si sta ancora ignorando.
- **Tip**: CLAUDE.md (letto a ogni sessione), `/init` (scrive il CLAUDE.md), Plan mode, `/clear`, `/compact`, `/model`.
- **Shallows**: `/rewind` (torna a un checkpoint), `/resume`, Skills (istruzioni caricate quando servono), MCP, Auto mode (un classificatore controlla le azioni), Auto memory (note di Claude per ogni repo).
- **Deep**: Hooks (eventi del ciclo di vita), Subagents (contesto proprio), Plugins (pacchetti di skill, hook e altro), Rules (istruzioni per percorso), Output styles, Status line.
- **Dark**: Worktrees (copie parallele della repo), Non-interactive mode (`-p`, per script e CI), Sandboxing (isolamento a livello di sistema operativo), PreToolUse hooks (bloccano una chiamata a un tool), Bare mode (`--bare`, avvio minimo per gli script), Channels (inviano eventi alla sessione, research preview).
- **Abyss**: Agent teams (sessioni con un capo, experimental), Dynamic workflows (subagent in grande quantità), Agent SDK (Claude Code come libreria), Claude in GitHub Actions (`@claude` in una PR, vedi [[Git e CI-CD]]), il tuo MCP server, il tuo plugin marketplace.
- Dalla descrizione: "Slash commands are now Commands."
- Da verificare: grafia del flag `--bare`, cosa sono esattamente Channels e Dynamic workflows, stato di Agent teams e Channels. Il video annuncia una "parte due".
- Video: https://www.instagram.com/reel/DfrsB6_tL6L/

> [!quote]- Trascrizione
> The Cloud Code Icebird. How deep do you get? The tip. Cloud.md slash init plan mode slash clear slash compact slash model. Shallows slash rewind slash resume skills MCP auto mode auto memory. Deep hooks subagents plugins rules output styles status line. Dark work trees non-interactive mode sandboxing pre-tool use hooks bare mode channels. Only six left and the light's gone. Ready for the abyss? Agent teams dynamic workflows the agent SDK. Cloud in GitHub Actions, your own MCP server, your own plugin marketplace. 30 of 30. You're at the bottom of the iceberg. Next, Cloud Code Icebird, part two.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Mods di Claude Code: 3 usi (video @peterloveai)
I "mods" sono una novità di Claude Code che modifica Claude Code stesso. Per crearne uno basta descriverlo a Claude, che lo costruisce da solo, senza saper programmare (esempio a schermo: "Build me a mod that shows what my agents are doing.").
1. **Sessioni che si parlano**: una sessione di Claude Code può mandare messaggi a un'altra. Per esempio la sessione A pianifica, la B costruisce, e si passano il lavoro avanti e indietro.
2. **Interfaccia personalizzata**: una dashboard dentro Claude Code che mostra cosa stanno facendo gli agenti, le informazioni del progetto o il tuo "second brain".
3. **Compiti facili a un modello più economico**: un mod può intercettare certe richieste e mandarle in automatico a un altro modello, così non consumano i limiti. Esempi a schermo: "Fix a typo", "Rename these files", "Tidy up my notes" vanno a Haiku ($) invece che a Opus ($$$). È la stessa idea di "Quale modello per quale compito" e di "Advisor Strategy" qui sopra.
- Da verificare: come si attivano e si installano i mods (non è mostrato nel video) e se il routing verso un altro modello funziona davvero come descritto.
- Video: https://www.instagram.com/reel/DeM6qHpNGRa/

> [!quote]- Trascrizione
> Peter, Claude just dropped mods, and apparently we've been using Claude Code wrong. Yep, I found three things you can do with them that are actually crazy. Okay, give me the good ones. First, you can make different Claude Code sessions talk to each other. Wait, Claude can talk to Claude? Exactly. One session can plan while another builds. Then they can pass work between them. Okay, what's number two? You can actually customize Claude Code's interface. Like what? You can build a dashboard right inside Claude Code, showing what your agents are doing, project info, even your second brain. And number three? You can send the easy stuff to a cheaper model. So Claude doesn't have to waste my expensive limits on simple tasks? Exactly. A mod can route certain requests to another model automatically. That's actually useful. And here's the crazy part. What? You can literally describe the mod you want to Claude, and Claude can build it for you. So I can create mods without knowing how to code them? Pretty much. Okay, I need to try this. Follow for more Claude Code tricks.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
- Prompt per avere idee meno scontate da qualsiasi LLM (mode collapse, 5 idee sotto il 10% di probabilità): [[prompts#Verbalized Sampling: idee meno scontate dall'AI (video @aitrasparente)]]

### Claude Code o OpenCode? (video @simorizzo_ai)
- **Claude Code**: agente da terminale ufficiale di Anthropic; pianifica il lavoro, lo divide in passi ed esegue azioni (non è un semplice chatbot).
- **OpenCode** (opencode.ai): stessa idea, ma open source e non legato a un solo fornitore di modelli. Meglio se vuoi personalizzare il setup e cambiare modello.
- Dal sito (a schermo): modelli gratuiti inclusi o qualsiasi modello di qualsiasi provider (75+ provider tramite Models.dev, anche modelli locali); login con **Claude Pro/Max** o con **ChatGPT Plus/Pro**; **multi-session** (più agenti in parallelo sullo stesso progetto); **share links** di una sessione per riferimento o debug; carica da solo gli LSP giusti; disponibile da terminale, come app desktop (beta su macOS, Windows, Linux) e nell'IDE.
- Installazione (a schermo): `curl -fsSL https://opencode.ai/install | bash` (anche npm, bun, brew, paru).
- Da verificare: "78.000 stelle su GitHub" (dato del gennaio 2026); se il login con l'abbonamento Claude Pro/Max è ancora permesso da Anthropic per tool di terze parti.
- Video: https://www.instagram.com/reel/DTsVf1njRrD/

> [!quote]- Trascrizione
> Se sviluppi applicazioni con i coding agent sicuramente conoscerai CloudCode, che è la più popolare fra gli sviluppatori. Ma adesso abbiamo questa nuova applicazione che si chiama OpenCode, completamente gratuita, che è diventata super virale su tutti i social media. E questo è il modo migliore e più semplice per distinguere i due strumenti. CloudCode è uno strumento da terminale rilasciato ufficialmente da Antropic e costruito per essere un coding agent, in grado di pianificare il lavoro, strutturarlo in step e di eseguire azioni. Quindi non è un semplice chatbot che ti dà solamente la risposta. OpenCode è la stessa idea, solamente che è completamente open source e non sei limitato all'utilizzo di un solo brand per modello AI. Quindi se vuoi customizzare il tuo setup e fare switch fra i vari modelli AI, è la soluzione migliore. Questa è la pagina web ufficiale di OpenSource AI Coding Agent, hanno più di 78.000 stelle su GitHub, completamente open source. Puoi lanciare agenti in parallelo sullo stesso progetto, quindi multi-session. Puoi condividere il link della sessione per fare dei bug. Puoi collegarci l'account CloudPro, chatGPT Plus Pro, per usare l'assistente, oppure qualsiasi modello. Ci sono più di 75 large language model providers e lo puoi utilizzare per qualsiasi code editor. Fammi sapere se lo conoscevi e se vuoi un video specifico nel quale lo provo. Seguimi per rimanere ragionato sul mondo AI. Ciao!

%% Sezione aggiunta da AI: ripasso del 2026-12-19 %%
### Dettagli in più dal video (@simorizzo_ai)
- Interfaccia di OpenCode a schermo: prompt di esempio "add a new field for signups that validates that they are 18 years old"; sotto, l'agente **Build** con il modello **Claude Opus 4.5** e la voce **OpenCode Zen**; scorciatoie `tab` = switch agent, `ctrl+p` = commands.
- In fondo alla pagina del sito: "over 70,000 GitHub stars, 500 contributors, and over 7,000 commits" (testo in parte sfocato).
- Da verificare: cosa sia esattamente OpenCode Zen (nel video si vede solo il nome accanto al modello).
- Video: https://www.instagram.com/reel/DTsVf1njRrD/

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal video (@edhillai)
Per la sezione "Code Mode di Claude Code" qui sopra.
- Testo del post di @ClaudeDevs su X a schermo: "Check out Code Mode, a new, experimental way for Claude Code to work with tools. Claude writes scripts that chain your tools together in sophisticated ways, and it can answer you while long[-running work is] still going" (la fine è coperta dal riquadro, si legge solo in parte). Quindi Claude può risponderti mentre i lavori lunghi girano ancora.
- Il riquadro "Code Mode" ha il badge **experimental**; nel prompt di Claude Code compare l'etichetta "⚡ Code Mode".
- Esempio di script a schermo: `const files = await $\`rg -l "function retryPolicy" src\`.te…` (troncato), che lancia insieme `rg -l "retryPolicy" src`, `edit src/net/retry.ts`, `npm test -- retryPolicy`, `git diff --stat`. Prompt di esempio: "Change maxAttempts to…".
- La riga di attivazione non compare neanche nei nuovi fotogrammi.
- Video: https://www.instagram.com/reel/DgPjR2LhINm/

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal video (@frames.explains)
Per la sezione "PhoneBox" qui sopra.
- Pagina di scorciatoie mostrata sul telefono: Terminal, VS Code, Browser, Files, Spotify, Discord, Snip, Task Manager, Mute, Screen Off, Lock, Settings.
- Abbinamento via Wi-Fi ("Pair a phone over Wi-Fi", senza cavo USB, opzioni sviluppatore o adb; telefono e computer sulla stessa rete o entrambi su Tailscale):
  1. Scansiona il primo QR per scaricare l'app PhoneBox (Android chiede una volta il permesso di installare app dal browser).
  2. Scansiona il secondo QR con la fotocamera, apri il link e scegli PhoneBox; il telefono chiede di confermare un codice (nell'esempio `AB12 CD34`) che scade dopo pochi minuti.
- Video: https://www.instagram.com/reel/DgQf9EcoOE5/

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Testo completo delle slide (@nowyouknow_ai)
Per la sezione "Claude come mentore critico, non yes machine" qui sopra: ecco il prompt che mancava (slide 3).
1. "Your Claude is too *agreeable*."
2. "Here's how to fix it. Go to Settings. Find Personal Preferences. Paste the prompt on the next slide. Save." Percorso: `Claude → Settings → General → Personal Preferences`.
3. "COPY THIS. PASTE IT. SAVE.":
   ```
   Act as a rigorous, honest mentor. Do not default to agreement. Identify weaknesses, blind spots, and flawed assumptions. Challenge ideas when needed. Be direct and clear, not harsh. Prioritize helping me improve over being agreeable. When you critique something, explain why and suggest a better alternative.
   ```
   Sotto: "Applies to every chat. Change anytime."
4. "The default isn't honest. It's pleasant." It validates weak ideas. Smooths over gaps. Confirms your frame, even when your frame is wrong. That's not a bug. Helpful, in AI terms, usually means agreeable.
5. "You're not changing the model." You're changing what it's optimizing for. By default: pleasant and helpful. With the instruction: rigorous and honest. Same model. Different frame. Every response changes.
6. "What that looks like in practice" (Same question. Different frame.): prima "Great plan. Here's how to build on it."; dopo "Here's the assumption that breaks under pressure, and the fix."
7. "AI tone shapes your thinking." If it always agrees, you stop testing your ideas. You get confident in thinking that hasn't been challenged. That's not clarity. That's comfort. A tool that nods isn't a thinking partner. It's a mirror.
8. "Don't ask: is this good? Train it to ask: what am I missing?" Better prompts help once. Better defaults compound.
- Post: https://www.tiktok.com/@nowyouknow_ai/video/7622323909911760141

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Testo completo delle slide (@automizza)
Completa "Claude Fable 5.1 (video @automizza, 2026-09-02)" qui sopra: non era un video ma uno slideshow TikTok, e prima le slide non si vedevano. Nell'estrazione nuova ci sono 9 immagini: la slide "#06" (Excel + PowerPoint, citata nella didascalia) non c'è. Post: https://www.tiktok.com/@automizza/video/7680942810563874080
1. Copertina: "Claude Fable 5.1, cosa puoi farci davvero. Uscito oggi."
2. **#01 Fable 5.1**: il modello più potente di Claude, sopra Opus, "lo stesso modello di Mythos 5.1, ma disponibile a tutti". Nel terminale finto: rilasciato l'1 settembre 2026, "Mythos-class · above Opus · generally available"; `/status` → contesto 1.000.000 token, output massimo 128.000 token, effort **high** di default in Claude Code, knowledge fino a giugno 2026; model id `"claude-fable-5-1"` su `api.anthropic.com/v1/messages`; disponibile su Claude.ai, Claude Code, API, **AWS Bedrock, Google Cloud, Microsoft Foundry**.
3. **#02 Task lunghi**: va molto più avanti prima di chiederti qualcosa e ti dice quando è bloccato invece di andare a tentoni; "lo lanci la sera, la mattina trovi il lavoro fatto". Esempio (dichiarato come esempio): `/run "costruisci il prototipo completo"` → ricerca 41 min, proposta di design 12 min, implementazione 38 file in 2h 06m, verifica in 3 giri tutti verdi, 0 domande, report in `./output/walkthrough.md`; sessione di 3h 22m senza supervisione, "1 blocker flagged early".
4. **#03 Claude Code**: gli deleghi task interi dal terminale; trova la causa dei bug invece di metterci una pezza. Primo su Terminal-Bench 4.0 con **55,8%** (Opus 5: **52,3%**). Esempio: "il checkout crasha 1 volta su 1.000, trova la causa" → legge log e core dump, disassembla la libreria vendor, causa: race condition nella vendor lib, patch + test di regressione, 212 test passati.
5. **#04 Cowork**: l'app desktop per chi non programma (file, documenti, report); effort **Medium** di default, più veloce e costa meno. Esempio: riassumere 14 contratti in `./clienti/`, report mensile in `.docx`, confronto di 3 preventivi in `.xlsx`, bozza email per lead freddi; skill usate: `docx`, `xlsx`, `brand-voice`.
6. **#05 Chrome**: Claude in Chrome naviga e agisce sui siti (moduli, confronti, ricerche); **77,9%** su OSWorld 2.0 (test sull'uso del computer). Esempio: "@claude trova i 5 fornitori più economici" → apre 12 tab, legge listini e spedizioni, compila 5 richieste di preventivo, tabella di confronto pronta.
7. **#07 @Claude su Slack**: tagghi @Claude in un canale e gli passi il task, tutto il team vede cosa fa ("multiplayer", zero ping-pong di screenshot). Esempio in `#marketing`: "prepara 5 hook per il lancio", poi un collega chiede "adatta il #2 per LinkedIn".
8. **#08 API e costi**: `claude-fable-5-1`, stesso prezzo di Fable 5: input **10 $/M token**, output **50 $/M token**, cache read **0,25 $/M** (prima 1,00 $, cioè −75%). Carico tipico circa 25% più economico, carichi agentici fino a circa 45% in meno. Livelli di effort: `low · medium · high · xhigh · max`; "low/medium ≈ qualità di Fable 5, molto più economico".
9. Chiusura: commenta "FABLE" per la guida gratis (`@automizza.it`).
- Da verificare: tutti i numeri (benchmark, prezzi, sconti) sono del post, senza fonte; i task negli esempi sono dimostrativi.

%% Sezione aggiunta da AI: video del 2026-12-20 %%
### Elephant Goldfish, di nuovo (video @simonestavolo.ai)
Stesso metodo della sezione "Elephant Goldfish Model" qui sopra, raccontato da un altro creator. Cosa aggiunge:
- Qui viene chiamato **plugin** gratuito reso open source da Google, che "funziona meglio con due agenti" (elefante e pesci rossi).
- Esempio a schermo: l'elefante scrive `docs/designs/webhooks.md` ("Consegna dei webhook": inviare e poi segnare come inviato, tenere gli eventi in coda, rilasciarli tutti in una volta). Cinque goldfish lo rileggono e trovano i punti ciechi che l'elefante, "per me è a posto", non vedeva.
- Confronto a schermo: senza piano verificato "le consegne si perdono" e "ora invia due volte"; con il piano verificato servono meno ore e meno token.
- Claude inizia a costruire solo quando approvi il piano finale.
- Da verificare: ancora nessun nome di repo né link (guida solo su commento "ELEFANTE"); che sia davvero di Google e usato da "migliaia di ingegneri".
- Video: https://www.instagram.com/reel/DhIZpjlx4CX/

> [!quote]- Trascrizione
> Google ha appena reso open source un plugin gratuito che impedisce alla tua AI di scrivere codice pieno di bug. E pare che migliaia di ingegneri di Google lo usino già ogni giorno. Si chiama Elephant Goldfish e funziona meglio con due agenti. Gli dai un compito e l'agente elefante che sa tutto il tuo progetto ti scrive un piano completo. Poi un gruppo di agenti pesce rosso, da qui Goldfish, senza alcun contesto di quel progetto mette il piano sotto stress. Lo smontano e trovano ogni lacuna e ogni punto cieco che l'elefante ha trascurato. Ed è proprio questo il punto perché è quasi impossibile accorgersi dei propri errori. Ma un paio di occhi nuovi li vede subito. Sarebbe come chiedere un secondo parere prima dell'operazione. E solo quando approvi il piano finale, Cloud inizia a costruire. Così il piano viene messo alla prova prima che venga scritta una sola riga di codice. Facendoti risparmiare ore e migliaia di token ogni giorno. Se vuoi la guida step by step per partire, seguimi e commenta qua sotto con Elefante e ti mando tutti i link nei DM.

%% Sezione aggiunta da AI: video del 2026-12-20 %%
### NVIDIA Nemotron 3 Ultra dentro OpenCode, gratis (video @learntec.ai)
Un modello aperto di NVIDIA da usare come agente di coding gratuito, alternativa a Claude Code e Codex. Si usa dentro **OpenCode** (vedi "Claude Code o OpenCode?" qui sopra).
- Setup in 4 passi: apri il terminale → installa OpenCode → aggiungi la tua API key gratuita di NVIDIA → scegli **Nemotron 3 Ultra**.
- Il modello gira sui server NVIDIA, quindi non serve un PC potente. L'accesso gratuito ha dei limiti ed è pensato per test e studio (dalla didascalia).
- Secondo il video: contesto fino a **1 milione di token**; fino a **5 volte più veloce** degli altri modelli aperti della sua classe ("NVIDIA says"); pianifica il lavoro, scrive il codice, lancia i test e corregge i bug da solo; da un solo prompt fa una landing page 3D.
- La chiave gratuita NVIDIA è quella di build.nvidia.com: vedi [[list of APIs#Chiavi API gratuite per LLM su NVIDIA (video @ai_swarm_solution)]].
- Da verificare: nome esatto del modello in OpenCode e su build.nvidia.com (non è detto che sia il `nemotron-3-super-120b-a12b` già visto in [[list of APIs]]); i numeri (1M token, 5×) sono di NVIDIA o del creator; limiti dell'accesso gratuito. "Claude Code e Codex uccisi" è clickbait. Guida solo su commento "ULTRA".
- Video: https://www.instagram.com/reel/DhK2faiuwSr/

> [!quote]- Trascrizione
> Cloud Code and Codex just got killed by NVIDIA! It's called NemoTron 3 Ultra. It's open and it's free to start. It can hold 1 million tokens at once. And NVIDIA says it runs up to 5 times faster than other open models in its class. But here's the crazy part. You type one prompt, it plans the job, writes the code, runs the tests, and fixes its own bugs. And you get a full 3D landing page! Setup is just 4 steps. Open your terminal, install open code, add your free NVIDIA key, pick NemoTron. Hit follow and comment ultra and I'll send you the full setup.

%% Sezione aggiunta da AI: video del 2026-12-23 %%
### Limiti di Claude sulla ricerca AI e safeguard "invisibile" (video @simonerizzo98, 2026-12-23)
Notizia commentata (con molta opinione) su un articolo di Anthropic: Claude aiuterà sempre meno chi lo usa per costruire o addestrare altri modelli AI. Utile da sapere se un progetto tocca pipeline di training.
- Dal testo a schermo (articolo Anthropic, "Overview"): "We're expanding safeguards on the use of Claude for AI research. Starting with our next Opus model, we will block research on pretraining". Da Claude Fable 5.2 hanno anche cambiato l'addestramento dei modelli pubblici per rallentare quanto migliorano nella ricerca e sviluppo di LLM, per non andare molto oltre **Claude Opus 5.5** in quest'area.
- Motivo citato: "AI is becoming better at finding algorithms that make AI more powerful [...] they're hard to keep under wraps"; non vogliono aiutare modelli pericolosi senza safeguard né governi autoritari "such as China's".
- Ammissione a schermo: "We don't train Claude to sabotage work [...]. in June, we launched a safeguard that weakened Claude's responses without telling users when it affected their requests". Poi l'hanno cambiato per passare in modo visibile a un modello precedente ("triggering the safeguard invisibly was the wrong choice").
- In pratica, secondo il creator: se Claude dà risposte vaghe o sbagliate su training, pulizia dati o ottimizzazione di inference engine, può essere un safeguard; meglio passare subito a un altro modello. La sua tesi: nel 2027 conviene puntare sui modelli AI in locale/open weight (vedi "NVIDIA Nemotron 3 Ultra dentro OpenCode" qui sopra).
- Da verificare: titolo e link dell'articolo Anthropic (non mostrati); cosa rientra esattamente in "research on pretraining"; le affermazioni del creator su sicurezza informatica, chimica/biologia, KYC e una "proposta di legge" con multe per chi scarica modelli open weight (nessuna fonte nel video).
- Video: https://www.tiktok.com/@6904575544281596929/video/7722534630934449447

> [!quote]- Trascrizione
> Sai che non mi sta piacendo la piega che ha preso Antropic con i nuovi modelli AI? Se ne esce con questo nuovo articolo e censurano e castrano ancora di più tutti i loro nuovi modelli. E lo dicono proprio chiaramente, ti bloccano se fai ricerca sul pre-training. Quindi se utilizzi i loro modelli per addestrare altri modelli di intelligenza artificiale o per migliorare gli algoritmi, soprattutto nella fase di pre-training dei large language model, ti bloccano. Non solo nella sicurezza informatica non mi aiutano a difendere i miei sistemi. Non solo nella chimica e nella biologia sono tutti censurati. Non solo se vado ad ottimizzare sistemi operativi, chip, inference engine, anche stanno cercando adesso di bloccare questa parte qua. E adesso neanche posso fare ricerca in ambito AI per addestrare altri modelli. E lo dicono chiaramente, l'AI sta diventando talmente brava a scoprire algoritmi che rendono l'AI stessa più potente che quando uno di questi algoritmi viene scoperto è difficile da tenere segreto, intrappolato. E quindi stiamo assistendo alla privatizzazione dell'intelligenza vera e propria. Stanno censurando questi modelli e solo poche persone hanno accesso alla vena intelligenza che hanno questi modelli AI. Poi dicono ovviamente non vogliamo aiutare i cinesi per chiudere il gap rispetto ai nostri modelli. E poi ti ricordi in un video io dissi che Claude stava sabotando i progetti AI degli utenti? Cioè se tu stavi sviluppando un progetto AI e utilizzavi Claude ti prendeva in giro e ti sabotava il progetto. Cioè tu gli chiedevi di fare una cosa, perdeva tempo, ti consumava un sacco di crediti e poi ti sbagliava le pipeline di training, ti sbagliava la pulizia dei dati, ti sbagliava tutto. Beh lo hanno ammesso, questa è la cosa peggiore. No ma noi non addestriamo Claude a sabotare il tuo lavoro. Delle persone hanno sospettato questa cosa ed è in parte nostra colpa. Eh chissà perché. E lo dicono abbiamo lanciato un programma che indeboleva le risposte di Claude senza dirglielo agli utenti. Quindi tu gli chiedi di fare una cosa, ti risponde un modello schifoso che ti dice una super cazzola, ti fa perdere solamente tempo, invece di dirti no non posso fare questa cosa. Perché se mi dice che non lo può fare io passo direttamente un altro modello AI magari cinese sbloccato e risolverò il problema senza perdere tempo né soldi. Quindi alla luce dei sabotaggi, alla luce della nuova censura, alla luce del KYC e della proposta di legge dove dobbiamo pagare delle multe e vogliono prendere tutti i dati se scarichiamo un modello openweight, lo riconfermo, il futuro del 2027 sarà nei modelli AI in locale, basta pagare questi abbonamenti, dobbiamo diventare padroni dei nostri modelli AI. Soprattutto per evitare queste censure che i nostri dati vadano a loro. Fammi sapere ancora un commento qua sotto cosa ne pensi se conoscevi questa notizia e buone feste e buon Natale. Ciao!

