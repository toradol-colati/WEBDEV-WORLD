---
evergreen: true
---
# extensions
- Ritwick Dey "Live Server" to launcha local dev server that refreshes the browser at every saving

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC AI tooling]]
- [[share localhost (in VS Code)]]: condividere una porta locale

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 6 estensioni VS Code da avere (post @web_development_legend)
Live Server c'è già sopra. Le altre:
- **Prettier** (Prettier – Code Formatter): formatta il codice in uno stile pulito e uniforme.
- **ESLint** (Microsoft): trova problemi nel codice e impone regole di stile mentre scrivi (JavaScript).
- **GitLens** (GitKraken): storia Git, blame e autore di ogni riga dentro VS Code.
- **Error Lens** (Alexander): mostra errori e warning accanto alla riga che li causa.
- **Path Intellisense** (Christian Kohler): completa nomi di file e percorsi negli import.
- Da verificare: nella slide 4 la sesta estensione è intitolata per errore "Error Lens", ma è Path Intellisense. Voti e download sono quelli delle slide.
- Post: https://www.instagram.com/p/Ddwag3UgG8e/

> [!quote]- Testo delle slide
> 1. STOP CODING WITHOUT THESE VS CODE EXTENSIONS
> 2. 01. Prettier — Prettier – Code Formatter (Prettier) 4.5 ★ (445) — Automatically formats your code into a clean, consistent style — best for: Consistent formatting. 02. ESLint — ESLint (Microsoft) 4.5 ★ (228) — Finds code issues and enforces consistent coding standards while you write — best for: Cleaner JavaScript
> 3. 03. GitLens — GitLens — Git supercharged (GitKraken) 4.9, 8.9M — Shows Git history, blame details, and code authorship directly inside VS Code. — best for: Understanding code changes. 04. Error Lens — Error Lens (Alexander) 4.7, 4.6M — Displays errors and warnings beside the affected code, so problems are visible immediately. — best for: Faster debugging
> 4. 05. Live Server — Live Server (Ritwick Dey) 4.6 (1.6K) — Launches a local development server and refreshes the browser automatically whenever you save. — best for: faster HTML/CSS preview. 06. Error Lens — Path Intellisense (Christian Kohler) 4.7 (802) — Autocomplates Filenames and directory paths, making import faster and reducing typing mistakes. — best for: Accurate file imports
> 5. IF YOU LIKE CODING EDUCATION CONTENT, THIS PAGE IS FOR YOU
>
> Didascalia: "⚡ Stop using VS Code without these extensions. The right extensions can save time, clean up your code, improve debugging, track Git changes, speed up imports, and make development much smoother. This list includes useful tools like Prettier, ESLint, GitLens, Error Lens, Live Server, and Path Intellisense."

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### indent-rainbow: indentazione colorata (video @devanddesigns)
- Estensione **indent-rainbow** (autore oderwat, ~11,7 M download a schermo): colora ogni livello di indentazione con un colore diverso, così il codice annidato si legge meglio e gli errori di indentazione (in Python) saltano all'occhio.
- Nel video: un file Python con `else:` indentato male dà `SyntaxError: invalid syntax`; con l'estensione attiva il blocco sbagliato si vede subito.
- Il video non ha parlato (solo musica): il contenuto è da descrizione e frame.
- Video: https://www.instagram.com/reel/DVoXVIxDrZ5/

### Files2Prompt: copiare più file per un LLM (video @rammcodes_)
- Estensione **Files2Prompt** (Thomas McKanna, identificatore `thomas-mckanna.files2prompt`): scegli i file da un albero con le spunte e li copi tutti insieme in formato XML, pronti da incollare in ChatGPT o Claude.
- Rispetta il `.gitignore`; si può incollare la risposta dell'AI di nuovo nei file. Scorciatoia di copia (a schermo): Ctrl+C su Windows/Linux, Cmd+C su macOS.
- Utile per chat AI fuori dall'editor; con Claude Code o Copilot dentro l'editor serve meno.
- Il video non ha parlato (solo musica): il contenuto è da descrizione e frame.
- Video: https://www.instagram.com/reel/DWg_OyCiJR0/

### GitHub Copilot gratis con GitHub Education (video @officialadityadesai)
- **GitHub Education**: per gli studenti, accesso gratuito a Copilot (in VS Code) con modelli di punta.
- Passi: profilo GitHub → **Settings → Billing and licensing → Education benefits → Start an application**. Serve un'email scolastica/universitaria; arriva una mail "Welcome to GitHub Education" e si riscatta l'offerta. Poi in VS Code installi **GitHub Copilot Chat** e usi Copilot (anche la CLI).
- Da verificare: i modelli inclusi (l'audio dice Opus 4.6, Gemini 3 e GPT 5.3, la descrizione GPT 4.2) e i "2.150 $ di abbonamenti gratis"; se l'offerta è ancora attiva e cosa include oggi.
- Da verificare (idoneità): il video consiglia di "farsi prestare" una email `.edu` da un parente. Il programma è per chi è davvero studente: usare l'email di un altro viola i termini e può costare il blocco dell'account. Bubi può fare domanda con la propria email universitaria, se ce l'ha.
- Video: https://www.instagram.com/reel/DV18ARRk4v-/

> [!quote]- Trascrizione
> GitHub is giving away Cod Pro for completely free and almost anyone can get it in a couple minutes. It's called GitHub Education and you can use Opus 4.6, Gemini 3 and GPT 5.3 with all the features. First, go to your GitHub profile. Go to Settings, Billings and Licensing, Education Benefits and click Start an Application. All you need is an email ending with .edu and if you don't have one, just ask for a member for one. In a couple minutes, you'll get a welcome email and all you do is redeem the offer. Now, go to VS Code, download to GitHub, Copilot Chat and click Copilot CLR. And boom, you can now build whatever you want without paying for a $30 per month subscription. Comment the word to GitHub and I'll send you the full guide immediately.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Generare l'albero dei file del progetto (video @rammcodes_)
- Un'estensione VS Code genera la struttura delle cartelle del progetto in più formati (JSON, SVG, Markdown o ASCII), con o senza icone: clic destro nella sidebar dei file e la genera subito.
- Nel video il risultato è un file Markdown "# File Tree: books" con data, percorso radice e albero ASCII (`├──`, `└──`); cartelle come `node_modules/` e `.vscode/` sono segnate "auto-hidden".
- Utile per documentare la struttura, per il README, per condividerla col team, e anche da dare a un agente AI come mappa del progetto (vedi [[Claude project structure]]).
- Da verificare: il nome dell'estensione non si vede (nella ricerca del marketplace è digitato solo "filetr"); cercare "file tree" nel marketplace. Il video è senza parlato (la trascrizione "Use split collegiate" è rumore): contenuto da descrizione e frame.
- Video: https://www.instagram.com/reel/DUGcD1siI2B/
