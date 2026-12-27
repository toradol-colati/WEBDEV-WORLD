---
autore: ai
stato: non-verificato
creato: 2026-12-19
aggiornato: 2026-12-27
versione: 4
evergreen: true
tags: [guida, webdev, checklist, algoritmo]
---

# Guida al progetto webdev

Un prodotto digitale regge se chi lo apre capisce in pochi secondi a cosa serve, può fare l'unica azione che conta senza perdersi, e il prodotto resta sicuro, legale, veloce e trovabile anche quando gli utenti diventano mille. Questa guida raccoglie le regole per arrivarci: impostazione, costruzione con l'AI, controlli prima del lancio, lancio. Vale per siti, webapp, app, loghi, video e gli altri prodotti di webdev. Le richieste del cliente o del committente, le linee guida della piattaforma (App Store, Google Play) e la legge prevalgono sempre su queste indicazioni generali.

Costruita leggendo le note del vault, comprese le trascrizioni dei video salvati fino al 19 dicembre 2026. Ogni regola rimanda alla nota da cui viene. Le note del vault non sono verificate: quello che resta da confermare è segnato con \[da verificare\]; i fatti controllati sulle fonti ufficiali sono segnati con "(verificato il 19/12/2026)" e le fonti sono nella sezione 6. Numeri, prezzi e piani gratuiti dei servizi vanno sempre ricontrollati sul sito ufficiale prima di usarli.

> [!tip] Come usarla con Claude Code
> - Allegala alla prima richiesta di un progetto nuovo, oppure scrivi nel `CLAUDE.md` del progetto: "Segui la guida in `/Users/umbertotoraldo/dev/WEBDEV-WORLD/04 Guida generale webdev.md`: applica l'algoritmo della sezione 4, non saltare i controlli del passo 7 e chiedimi conferma prima di ogni azione irreversibile (regola 12)".
> - I link tra doppie parentesi quadre, come `[[Providers]]`, sono note di questo vault, nella cartella `/Users/umbertotoraldo/dev/WEBDEV-WORLD`. Claude le apre quando gli serve il dettaglio (comandi, prompt completi, nomi dei repo); se non può leggerle, segue la regola così come è scritta qui.
> - Le voci \[da verificare\] si controllano sul sito o sul repo ufficiale prima di usarle.

## 1. Il progetto passo per passo

### 1.1 La richiesta del cliente

- Si parte da una richiesta reale. Lo scopo è dare in fretta un prodotto di qualità a più clienti possibile, riusando basi e moduli già pronti.
- **Cosa** costruire lo decide [[05 Albero decisionale webdev]]: obiettivo, dove essere presente, funzioni, interfaccia, evergreen. Questa guida spiega **come** costruirlo.
- Claude compila da solo le risposte che trova sul sito, sulla scheda Google e sui social del cliente, poi fa al massimo 5 domande tutte insieme.
- Il risultato è `docs/SCHEDA-PROGETTO.md`, approvata prima di scrivere codice.
- Se il prodotto è tuo e l'idea va ancora messa alla prova, vedi la sezione 8.

### 1.2 Obiettivo: una frase, un utente, un'azione

- Ogni prodotto ha un obiettivo scritto in una frase: per chi è, quale problema risolve, quale unica azione deve compiere l'utente (prenotare, comprare, iscriversi, contattare). È l'equivalente della domanda di ricerca: tutto il resto si giudica su questa frase.
- Usare la stessa frase identica nel PRD, nella homepage, nel meta title, nella descrizione per lo store e nel post di lancio. La ripetizione qui è voluta: evita che ogni pezzo racconti un prodotto diverso.
- Una schermata, un'azione principale. I siti di Apple, Tesla e Airbnb sono essenziali per guidare verso una sola azione: ogni bottone in più fa "lavorare" il cliente ([[A-B test e conversioni#Siti puliti come Apple, Tesla, Airbnb (video @orazio.timettonline)]]).
- Blink test: mostrare il sito a un estraneo per 5 secondi. Se non sa dire cosa vendi e perché comprare da te, il sito va rifatto (stessa fonte).
- La CTA principale (il bottone dell'azione che conta) deve sempre risaltare ([[AI crap to avoid]], regole UX).
- Esempi:
  - un obiettivo chiaro: outbid.lol, una regola sola capibile in 5 secondi ("paghi e sali in classifica, chi paga di più è primo") ([[launching#Il playbook di lancio di outbid.lol (video @lucadidomenicostudio)]]);
  - un obiettivo chiaro: Airbnb, appena entri c'è solo la barra di ricerca;
  - un obiettivo per un gestionale di prenotazioni: "il cliente prenota un taglio dal telefono in meno di un minuto, il barbiere vede l'agenda del giorno";
  - da evitare: una homepage con tre bottoni equivalenti ("Scopri", "Prenota", "Iscriviti alla newsletter") e un carosello, senza dire quale azione conta;
  - da evitare: un obiettivo che è una lista di funzioni ("login, chat, dashboard, pagamenti, blog") senza dire quale problema risolvono.

### 1.3 Documenti prima del codice

- L'agente lavora bene quanto il contesto che gli dai. Prima di programmare, preparare i file guida in una cartella `docs/` ([[Claude project structure#Gli 8 documenti prima del vibe coding (video @mikenwo.ai)]]):
  1. `PRD.md`: scopo, percorso dell'utente, specifiche delle funzioni;
  2. `DESIGN_SYSTEM.md`: token UI, palette, regole di layout, stili dei componenti;
  3. `ARCHITECTURE.md`: stack, flusso dei dati, confini del sistema;
  4. `AGENTS.md`: regole e vincoli per l'assistente;
  5. `DATABASE.md`, 6. `SECURITY.md`, 7. `CODE_STYLE.md`, 8. `TESTING.md` (di questi quattro il video mostra solo i nomi \[da verificare\]).
- Per un sito vetrina bastano i primi quattro (regola di questa guida). Per qualunque prodotto con utenti, login o pagamenti servono anche `DATABASE.md` e `SECURITY.md`.
- In `CODE_STYLE.md`: formattazione e controlli automatici (Prettier, ESLint) ([[VScode#6 estensioni VS Code da avere (post @web_development_legend)]]) e i principi SOLID, che Claude Code non applica se non glielo chiedi ([[coding-design patterns#SOLID spiegato con una cucina (video @neuroespresso)]]).
- Su un progetto nuovo, il primo comando utile è il plugin Claude Code Setup di Anthropic: legge il codice e consiglia skill, hook, subagent e server MCP adatti ([[Claude skills and plugins#Claude Code Setup: quali skill, hook e MCP installare (video @aistewie)]]).
- Il piano si scrive e si fa rivedere prima del codice (Plan mode di Claude Code per la prima stesura). Elephant Goldfish: l'agente che conosce il progetto scrive `piano.md` (obiettivo, passi, test), agenti senza memoria lo rileggono da zero e cercano i buchi, tu approvi, poi si programma ([[Claude (strumenti)#Elephant Goldfish Model: piano rivisto da agenti senza memoria (video @dariofontanel.ai)]], provenienza Google \[da verificare\]).
- Lo stesso ciclo, già pronto: Agent Skills di Addy Osmani, `/spec` → `/plan` → `/build` → `/test` → `/review` → `/ship`; il piano vive in file, quindi una sessione nuova riparte da dove eri ([[Claude skills and plugins#5 punti ciechi di Claude Code e i plugin che li coprono (video @modawallabs_)]]).
- Se il progetto esiste già (anche fatto da altri o in vibe coding), prima farsi fare la mappa: sub-agent che esplorano il codice e restituiscono un diagramma; per ogni blocco, responsabilità, input e output ([[Claude project structure#Fare la mappa di un'app vibe-coded (video @webdevivanov)]]). La mappa diventa `ARCHITECTURE.md`.
- Esempi:
  - `ARCHITECTURE.md` con sezioni System Overview, Tech Stack, Project Structure, Data Flow, Scalability (esempio a schermo nel video degli 8 documenti);
  - da evitare: "fammi un'app per prenotare dal barbiere" come unico prompt, senza PRD né design system. L'agente sceglierà da solo stack, colori e struttura dei dati, e ogni sessione li sceglierà diversi.

### 1.4 Scelta dello stack

- Lo stack si sceglie partendo dalle domande sul prodotto: serve un login? ci sono dati degli utenti? serve il tempo reale? serve lo store? chi lo manterrà?
- Partire dal minimo gratuito e pagare solo quando il business lo giustifica: "non ti serve un'infrastruttura per 10 milioni di utenti quando ne hai 10" ([[Providers#Stack gratis per lanciare una startup a 0 $/mese (video @peterstewiestartup)]]).
- Stack di riferimento presenti nel vault (limiti dei piani gratuiti \[da verificare\]):
  - sito statico (per i clienti usare Cloudflare: GitHub Pages esclude i siti di attività commerciali, verificato il 27/12/2026): GitHub Pages con deploy automatico da GitHub Actions a ogni push ([[Git e CI-CD#Deploy automatico di un sito statico su GitHub Pages (video @didof.dev)]]), oppure Cloudflare Pages o Workers. Pages resta supportato e Workers ha più funzioni (verificato il 19/12/2026); la descrizione di un video dice che Cloudflare consiglia Workers per i progetti nuovi \[da verificare\];
  - webapp a costo quasi zero: Cloudflare Pages + Convex (backend reattivo) + Better Auth + PostHog + Cloudflare R2 ([[Providers]]);
  - variante "classica" (il piano gratuito di Vercel vale solo per uso non commerciale, verificato il 27/12/2026): Vercel + Supabase + Clerk + Sentry + Stripe, circa 21 $/mese con l'abbonamento a Claude ([[Providers#Quanto costa lanciare una startup con l'AI: circa 21 $/mese (video @tommyunchain)]]);
  - app iOS + Android: React Native (con Expo) + Supabase + RevenueCat + PostHog ([[multi-OS tech stack#Lo stack per un'app iOS + Android (video @peterstewiestartup)]]);
  - servizi pronti al posto di pezzi di backend scritti a mano: Clerk, Algolia, Resend (SendGrid ha tolto il piano gratuito nel 2025, verificato il 27/12/2026), Cloudinary ([[list of APIs#API che sostituiscono intere funzioni del backend (post @coding_cosmos)]]).
- Per le app: nativo (Swift, Kotlin) se servono prestazioni massime o funzioni native profonde; React Native + Expo o Flutter per una sola codebase; PWA se lo store non serve ([[Scelta della tecnologia per app]]).
- Prototipi da mostrare in giornata: Lovable, Google AI Studio (Firebase Studio chiude il 22/3/2027, verificato il 27/12/2026). Vanno bene per progetti piccoli e veloci; per un prodotto vero controllare prima se il codice si può esportare ([[Vibe coding da browser (Lovable, Firebase Studio, AI Studio)]]).
- Non far reinventare all'AI i componenti di base: scegliere a inizio progetto una libreria di primitive (Radix UI o Base UI) e creare il design system su ui.shadcn.com ([[Primitives]]). Un dropdown fatto bene richiede collision detection, chiusura col clic fuori e accessibilità.
- Esempi:
  - un sito vetrina per un'attività locale: statico, nessun database, nessun login;
  - da evitare: Kubernetes, microservizi e un database distribuito per una landing page con un form di contatto;
  - da evitare: una SPA (app a pagina singola che costruisce i contenuti nel browser) in React solo lato client per un sito che deve farsi trovare. I crawler di ChatGPT, Claude e Perplexity leggono solo l'HTML grezzo e non eseguono JavaScript ([[SEO best practices#Mappa SEO: 7 rami, ogni compito è una domanda (post @lawrenceaiseo)]]; verificato il 19/12/2026 sullo studio Vercel di dicembre 2024, dove Gemini, tramite Googlebot, e AppleBot invece eseguono JavaScript).

### 1.5 Design: niente aspetto "fatto con l'AI"

- Il design si decide una volta per tutte, nel `DESIGN_SYSTEM.md` o in un `DESIGN.md`. File pronti: getdesign.md, awesome-design-md ([[design with AI#9 siti di design per chi fa vibe coding (post @phanik.ig)]]).
- Dare a Claude un gusto, con skill e plugin: Frontend Design di Anthropic, Impeccable, taste-skill, UI/UX Pro Max, make-interfaces-feel-better, Hallmark ([[design with AI]], [[Claude skills and plugins#10 repo GitHub da usare con Claude (post @web_development_legend)]]). Prima di installarle, controllarle (regola 11).
- Fargli vedere quello che costruisce: Playwright e Chrome DevTools MCP per screenshot, console e rete; Figma MCP se c'è un file Figma ([[design with AI#Setup per siti "da professionista" con Claude (video @simonestavolo.ai)]]).
- Colori: due colori tranquilli e un accento forte che dice all'occhio dove andare ([[palettes#Due colori tranquilli + un colore forte (video @niki.aroca)]]). Palette pronte in [[palettes]]; stili da proporre al cliente in [[some designs]].
- Regole UX sempre valide ([[AI crap to avoid]]): logo in alto a sinistra; gerarchia chiara; la CTA principale risalta; niente spaziatura tra lettere inutile; prezzi su card invece che su radio button. Per etichette, errori e tooltip vedi 1.6.
- La finitura che fa sembrare un prodotto professionale: skeleton loader (sagome grigie del layout mentre arrivano i dati) al posto degli spinner, cache dei dati, optimistic UI (l'interfaccia si aggiorna subito e il server conferma dopo) ([[AI crap to avoid#5 ritocchi per far sembrare professionale un'app vibe-coded (video @phineas.ferb.tech)]]).
- I 30 segnali di un sito "fatto con l'AI" sono una checklist di controllo da usare con giudizio ([[AI crap to avoid#30 motivi per cui il tuo sito sembra fatto con l'AI (video @aj.on.ai)]]): viola e nero, gradienti aggressivi, tre card in fila, tre piani di prezzo, emoji, font Inter/Geist/Space Grotesk, bento grid, orb radiali, icone scintilla. Alcune voci sono gusti dell'autore e contraddicono strumenti salvati nel vault (animazioni hover, ombre) \[da verificare\]. La regola che resta: ogni scelta deve essere voluta.
- Esempi:
  - da evitare: sfondo bianco puro, gradiente viola, tre card con emoji e "Get started" in tre punti diversi della stessa pagina;
  - da evitare: uno spinner che gira per due secondi su una lista che si poteva mostrare subito come skeleton.

### 1.6 Testi e contenuti

- Il titolo della homepage dice la frase dell'obiettivo (1.2) con le parole del cliente.
- Ogni pagina risponde alla sua domanda nella prima frase; ogni H2 può essere una domanda con la risposta subito sotto; ogni sezione deve reggersi da sola, perché motori di ricerca e assistenti AI citano pezzi singoli ([[SEO best practices#Mappa SEO: 7 rami, ogni compito è una domanda (post @lawrenceaiseo)]]).
- Contenuto originale: cosa dice questa pagina che nessun'altra dice? Niente pagine sottili o duplicate, una pagina per ogni intento di ricerca ([[SEO best practices]]).
- La pagina "Chi siamo" vende: risponde a "cosa c'è per me?" (quante persone hai aiutato e come) e lascia stare la storia dell'azienda ([[SEO best practices#La pagina "Chi siamo" deve vendere (video @orazio.timettonline)]]). Persone vere al posto delle foto stock, e una sezione "anti-vetrina" con il problema iniziale e come l'hai risolto ([[SEO best practices#Google premia l'"experience": metterci la faccia (video @orazio.timettonline)]]).
- Microcopy ([[AI crap to avoid]]): etichette vere sopra i campi, mai il solo placeholder al loro posto; messaggi d'errore accanto al campo sbagliato, non raccolti in fondo; tooltip su ogni bottone con sola icona.
- Niente tic della scrittura AI: trattini lunghi, formule "non è X, è Y", tutto in gruppi di tre, parole gonfiate. Humanizer li toglie ([[Claude skills and plugins#7 repo GitHub da installare per Claude (post @pranathi.rai)]], [[AI crap to avoid]]).
- Esempi:
  - da evitare: "20 anni di esperienza, azienda leader del settore" come apertura del Chi siamo (è l'esempio negativo del video);
  - da evitare: un campo con dentro solo "Inserisci email" e nessuna etichetta;
  - da evitare: un errore "Controlla i campi" in fondo al form invece del messaggio sotto il campo sbagliato.

### 1.7 Dati, backend e prestazioni

- Il codice generato dall'AI punta a "funziona"; "funziona con mille utenti" va chiesto e controllato a parte. Una query da 50 ms con 100 righe può diventarne una da 30 secondi con 100.000 ([[speed-up the website#Lo "scaling cliff": 10 utenti ok, 1.000 utenti crash (video @mattmurphyai)]], numeri di esempio).
- Le cinque cause classiche di lentezza e la loro cura ([[AI crap to avoid#5 motivi per cui un'app vibe-coded è lenta in produzione (video @bytefeed6)]]):
  - query N+1 → una join, o gli ID raggruppati in una query;
  - indici mancanti → indice sui campi usati per cercare (email, user_id), solo su quelli ad alto traffico;
  - `SELECT *` → `WHERE` e `LIMIT`, solo i campi che servono;
  - niente paginazione → 20 righe alla volta;
  - main thread bloccato → lavoro pesante in async o in Web Worker.
- Prima di lanciare: cache esplicita, lavori pesanti (email, report) in una coda in background, load test con traffico simulato ([[speed-up the website]]).
- Immagini sopra 1 MB in WebP con Squoosh, lazy loading, pagine pubbliche pre-renderizzate; streaming delle risposte AI parola per parola ([[speed-up the website]]).
- Video nel sito: su un servizio di streaming come Cloudflare Stream (a pagamento), che li serve da server vicini all'utente, invece che dalla cartella `public` ([[speed-up the website#Video nel sito: Cloudflare Stream invece della cartella public (video @itstundeanthony)]]).
- Misurare prima di ottimizzare: Lighthouse (F12 → Lighthouse), poi dare il report a Claude e farsi fare un piano ([[speed-up the website#Squoosh e Lighthouse prima del lancio (video @buildwithnico)]]). Ordine: prima il profiling, poi l'ottimizzazione, poi la pubblicazione.
- Backup del database prima di ogni migrazione ([[make backups]]).
- Esempio: una pagina ordini con 500 ordini e il nome del cliente chiesto ordine per ordine fa 501 viaggi al database; con 20 ms a viaggio la pagina impiega 10 secondi. In locale, con 10 ordini di prova, nessuno se ne accorge ([[AI crap to avoid#N+1 query spiegate bene (video @minutelet, n. 2 di "10 cose che rompono la tua app a 1.000 utenti")]]).

### 1.8 Errori garantiti per costruzione

- I problemi più gravi sono quelli che il modo di costruire produce comunque, qualunque cosa faccia il resto del codice: una schermata brutta si vede subito, questi restano nascosti. Per ogni scelta chiedersi: questo problema comparirebbe anche se tutto il resto fosse perfetto?
- Chiavi segrete nel codice che gira nel browser (la chiave di servizio del database, la chiave segreta dei pagamenti, le chiavi dei modelli AI): chiunque le copia ([[other basic concepts#I 3 livelli di sicurezza di un'app vibe-coded (video @buildwithnico)]]). La chiave pubblica di Supabase o Firebase invece è fatta per stare nel browser: con lei il rischio è un database senza regole di accesso ([[prompts for cybersecurity#5 prompt per testare se un'app vibe-coded è sicura (video @lucadidomenicostudio)]]).
- Paywall o permessi controllati solo nel browser: si sbloccano dai DevTools in due secondi. Prezzi e permessi si decidono sul server ([[other basic concepts]]: "set prices server-side", "enforce permission server-side").
- Row-level security (RLS: ogni utente vede solo le sue righe del database) spenta: ogni utente può leggere i dati degli altri, anche con un'interfaccia perfetta.
- Dati in eccesso nelle risposte: la pagina mostra solo il nome, ma la risposta dell'API contiene anche email, telefono e indirizzo, leggibili da chiunque apra la console (stessa fonte dei 5 prompt).
- Font caricati dai server di Google, mappe e video incorporati che partono subito: l'IP del visitatore esce prima di qualunque consenso, anche con un banner dei cookie perfetto ([[AI crap to avoid#Checklist legale prima di pubblicare un sito fatto con l'AI (video @datapizza)]]).
- Contenuto generato solo da JavaScript lato client: i crawler AI non lo vedono, anche con una SEO on-page perfetta (1.4).
- Query N+1 provate su 10 righe: il test passa per costruzione, il problema esiste solo con dati veri.
- Email di marketing dal dominio principale: se finiscono nello spam, ci finiscono anche le email transazionali (conferma dell'iscrizione, reset della password), perché partono dallo stesso dominio ([[buy a second domain for marketing#Spam rate al 4,5% sul dominio principale (video @roee.tsur)]]). Google chiede di tenere lo spam rate sotto lo 0,1% e di non arrivare mai allo 0,3% (verificato il 19/12/2026).
- Se tutto funziona al primo colpo e la demo è perfetta, sospettare per primi questi punti, come nell'analisi dati si sospetta il leakage quando un modello è quasi perfetto.

### 1.9 Sicurezza

- Tre livelli: evitare il primo, fare sempre il secondo e il terzo ([[other basic concepts#I 3 livelli di sicurezza di un'app vibe-coded (video @buildwithnico)]]):
  - livello 1, da evitare: chiavi segrete nel client, RLS spenta, paywall nel browser;
  - livello 2: segreti nelle variabili d'ambiente sul server, RLS su ogni tabella, paywall controllato dal server;
  - livello 3: rate limit su signup, login e chiamate AI; tetto di spesa sulle chiavi API; Cloudflare Turnstile contro i bot nella registrazione; audit prima del lancio.
- Il minimo assoluto, per qualunque prodotto con utenti: autenticazione, rate limiting, row-level security, validazione lato server ([[other basic concepts#4 controlli di sicurezza minimi prima del lancio (video @jordan_kodes)]]).
- Le domande prima di ogni deploy ([[other basic concepts#Le domande prima del deploy (video @sayed.developer)]]): da loggato vedo i dati di un altro? i link di reset password scadono? gli input sono sanificati? l'API risponde solo al mio dominio? c'è il rate limiting? c'è una schermata per ogni errore? ci sono indici e log? posso tornare indietro subito?
- Checklist lunga in [[other basic concepts]] (HSTS, CSRF, CORS, cookie sicuri, `.env` fuori da GitHub, webhook di pagamento verificati, upload in whitelist, niente token in localStorage).
- Far provare gli attacchi invece di chiedere una revisione: utenti di prova, ID in sequenza, chiave pubblica, file caricati, dati in eccesso ([[prompts for cybersecurity#5 prompt per testare se un'app vibe-coded è sicura (video @lucadidomenicostudio)]]).
- Lanciare sempre `/security-review` di Claude Code prima di pubblicare; plugin utili: Security Guidance di Anthropic, Claude Security, Strix per il pentest automatico ([[Claude skills and plugins]], [[AI for cybersecurity]]).
- L'API rifiuta i formati che non usa (per esempio XML se lavora solo in JSON) ([[XML injection#La tua API rifiuta l'XML? (video @deployedunsafe)]]).
- Password sempre hashate, mai criptate; 2FA dove possibile ([[zero-knowledge passwords]]).
- Esempi:
  - un test d'attacco: "Crea due utenti di prova, Mario e Giulia. Accedi come Giulia e prova a leggere, modificare e cancellare i dati di Mario." Se ci riesce, il problema è serio;
  - da evitare: indirizzi come `/ordini/124` dove, cambiando il numero in 125, si vede l'ordine di un altro utente (IDOR);
  - da evitare: link alle fatture caricate che si aprono anche senza login.

### 1.10 Legale, privacy e accessibilità

- L'AI scrive quello che le chiedi, non quello che chiede la legge ([[AI crap to avoid#Checklist legale prima di pubblicare un sito fatto con l'AI (video @datapizza)]]). Questa sezione riassume note e verifiche: per un cliente o un'attività vera la fa controllare un professionista.
- Per ogni sito: privacy policy scritta per il tuo trattamento, non copiata; termini e condizioni per ogni servizio ([[privacy policy]], [[terms and conditions]], [[documents]]).
- Cookie: analytics, pixel e tracciamento partono solo dopo il sì; rifiutare deve essere facile quanto accettare ([[GDPR e cookie]], \[da verificare\]). Dalle linee guida del Garante del 10 giugno 2021 (verificato il 19/12/2026): la X chiude il banner senza dare il consenso, lo scrolling non vale come consenso, il banner si ripropone solo dopo almeno 6 mesi o se cambiano le condizioni.
- Font serviti dal tuo dominio; mappe e video esterni solo dopo un clic o dopo il consenso.
- Partita IVA in homepage (va bene il footer) se il sito è di un'attività, anche se non vende online: è l'art. 35 del DPR 633/1972, con sanzione da 258,23 a 2.065,83 euro (verificato il 19/12/2026).
- Form con i soli dati necessari; consenso esplicito (opt-in) per le email di marketing ([[AI crap to avoid#Checklist prima di mettere online un'app vibe-coded (video @technerd_stewie)]]).
- Accordi sul trattamento dei dati (DPA) con i fornitori che trattano dati per te: hosting, database, email, analytics ([[GDPR e cookie]]).
- Accessibilità ([[Accessibilità (WCAG ed EAA)]]): l'European Accessibility Act si applica dal 28 giugno 2025 (in Italia D.Lgs. 82/2022) a servizi come e-commerce, banche, trasporti, e-book e comunicazioni elettroniche. Sono escluse le microimprese che forniscono servizi, cioè con meno di 10 dipendenti e fatturato annuo fino a 2 milioni di euro (verificato il 19/12/2026). AgID ha annunciato l'11 marzo 2026 le linee guida sull'accessibilità dei servizi (contenuto \[da verificare\]: la pagina non si è aperta). Anche dove l'obbligo non scatta, le basi costano poco e aiutano la SEO: HTML semantico, testi alternativi, contrasto, navigazione da tastiera, focus visibile. Per chi fa siti per clienti è anche un servizio vendibile.
- Controllo finale, da chiedere a Claude:

```
Elencami tutte le richieste che questa pagina fa verso altri domini prima che l'utente accetti i cookie.
```

  Tutto quello che compare va tolto o messo dietro al consenso. A mano: finestra in incognito, F12, tab Network, ricarica.
- Esempi:
  - da evitare: `fonts.googleapis.com` nella lista delle richieste partite prima del consenso;
  - da evitare: una privacy policy copiata da un altro sito, che descrive dati che tu non raccogli e tace su quelli che raccogli.

### 1.11 Test, rilascio e costi

- Provare a mano tutto ciò che un utente può toccare: ogni form, registrazione, login, verifica email, reset password; pagamenti, compreso quello fallito; upgrade, downgrade e disdetta dell'abbonamento ([[AI crap to avoid#Checklist prima di mettere online un'app vibe-coded (video @technerd_stewie)]]).
- Test automatici: unit (Vitest, Jest, pytest), end-to-end (Playwright), load test ([[Testing]]). Se Claude dice "i test li aggiungo dopo", non accettarlo (è il punto di Agent Skills, 1.3).
- Il deploy si scrive come codice: CI a ogni push (installazione, lint, test, build, scansione delle vulnerabilità con `npm audit`), poi staging, poi produzione ([[Git e CI-CD#CI/CD spiegato: pipeline, delivery vs deployment, canary (video @rick.theengineer)]]). Se un passo fallisce, il merge è bloccato.
- Avere un modo per tornare indietro prima di averne bisogno: blue-green (due ambienti identici, il traffico passa dal vecchio al nuovo e può tornare indietro) o canary (5% → 25% → 50% → 100% degli utenti, rollback appena sale l'error rate).
- Monitoraggio: health check, error rate e latenza, più Sentry per gli errori ([[Git e CI-CD]], [[Providers]]). Un deploy può riuscire con l'app comunque rotta.
- Cloud a consumo: prima del deploy, avvisi di spesa, budget, controllo del free tier, CDN, retention dei log, cache delle query costose ([[Costi cloud e limiti di spesa]]). Su AWS gli avvisi di budget avvisano e basta; oggi esistono anche gli spend limit per progetto, che al limite mettono in pausa le risorse. Richiedono un piano a pagamento, valgono per al massimo 10 progetti, e se un progetto resta in pausa 90 giorni AWS ne cancella i dati (verificato il 19/12/2026; su questo punto la nota del vault, che dice che un tetto vero non esiste, è superata).
- Mai cancellare risorse cloud (volumi, IP) su consiglio dell'AI senza controllare che non servano: non si torna indietro (regola 12).
- Esempi:
  - da evitare: deploy a mano via SSH (pull, install, build, restart) dimenticando la migrazione del database: il sito va giù con un 502 (dal video sul CI/CD);
  - da evitare: prendere "il server è partito" come prova che il rilascio è riuscito.

### 1.12 SEO e visibilità

- Priorità, dalla tier list salvata ([[SEO best practices#Tier list delle tattiche SEO 2026 (video @seo.with.advik)]], parere personale \[da verificare\]): prima crawling e indicizzazione (se Google non indicizza la pagina, nient'altro conta) e link interni; poi versione mobile; poi schema markup; poi velocità; sitemap e HTTPS si fanno sempre ma muovono poco.
- Ogni compito SEO risponde a una domanda, e la domanda resta valida quando la checklist invecchia ([[SEO best practices#Mappa SEO: 7 rami, ogni compito è una domanda (post @lawrenceaiseo)]]): la pagina risponde alla domanda nella prima frase? un crawler riesce a leggerla? cosa dice che nessun'altra pagina dice? chi altro dice che esistiamo? cosa abbiamo cambiato, e cosa si è mosso per quello?
- La checklist di base è in cima a [[SEO best practices]]: un solo H1, meta title (50-60 caratteri) e description, alt text, canonical, og:image, favicon, robots.txt, sitemap.xml, URL puliti, breadcrumb, niente pagine orfane, autore ed E-E-A-T (esperienza, competenza, autorevolezza, affidabilità: i segnali con cui Google valuta chi scrive).
- Visibilità nelle AI: JSON-LD sulle pagine importanti e HTML semantico ([[AIO best practices]]). Per Google, `llms.txt` non serve: Google Search non lo usa, e per AI Overviews e AI Mode non servono file né markup speciali; i dati strutturati restano utili per i rich result (documentazione Google aggiornata al 2 dicembre 2026, verificato il 19/12/2026). Per altri servizi può servire, ma non è una priorità.
- Il giorno del lancio: Google Search Console e Bing Webmaster Tools ([[Google Search Console]], [[SEO best practices#10 cose da fare dopo il lancio del sito (video @adarianedge)]]). Per un'attività locale: Google Business Profile e gli altri profili (Apple, Bing, Yelp) con indirizzo, telefono e orari identici ovunque ([[Google Business Profile]]).
- Una pagina 404 curata, veloce e pensata per il telefono, trattiene l'utente invece di fargli chiudere la tab ([[custom 404 pages#Pagine 404 creative e mobile-first (video @devpunks)]]).
- Esempi:
  - da evitare: impression che crescono e clic fermi in Search Console senza sapere perché;
  - da evitare: backlink comprati da siti che non ti porterebbero mai un cliente. Per la mappa SEO un backlink vale se porterebbe clienti anche senza motori di ricerca.

### 1.13 Lancio e misura

- Il lancio si prepara come il prodotto: luogo, ora, pubblico, contenuto. Esempio outbid.lol: un tweet alle 23 ora europea (pomeriggio negli USA), pubblico già interessato, ogni traguardo ripostato, numeri reali visibili sul sito ([[launching#Il playbook di lancio di outbid.lol (video @lucadidomenicostudio)]], numeri \[da verificare\]).
- Dove lanciare: la lista di PlacesToPostYourStartup ([[launching]]).
- Una sola metrica dice se il mese è andato bene; scrivere cosa ti aspetti prima di cambiare qualcosa ([[SEO best practices#Mappa SEO: 7 rami, ogni compito è una domanda (post @lawrenceaiseo)]]). È l'ipotesi del progetto scientifico: un cambiamento senza previsione scritta non insegna niente.
- Analytics: PostHog (funnel, session replay), GA4 con Consent Mode v2 ([[GDPR e cookie]]) oppure Plausible, senza cookie ([[Google Analytics]]). A/B test sui dettagli che contano, come il formato del prezzo e il colore del badge sconto ([[A-B test e conversioni]], numeri \[da verificare\]).
- Pubblicità a pagamento: ROAS = ricavi dalle ads ÷ spesa. Misura un rapporto e lascia fuori consegna, personale, rimborsi e commissioni; a 1,0 hai solo riavuto i soldi spesi. Non confrontare account con finestre di attribuzione diverse ([[Metriche delle campagne ads]]).
- Email di marketing: dominio separato ([[buy a second domain for marketing]]), opt-in e disiscrizione con un clic, che Google richiede per le email di marketing a chi ne invia molte (verificato il 19/12/2026).
- Supporto dal primo giorno: un'email di contatto provata e un pulsante per segnalare bug. All'inizio il feedback è tutto ([[AI crap to avoid#Checklist prima di mettere online un'app vibe-coded (video @technerd_stewie)]]).
- Video di lancio senza video team: sezione 2.5.
- Esempi:
  - da evitare: chiamare "profittevole" una campagna con ROAS 1,0;
  - da evitare: cambiare titolo, prezzo e immagine insieme e non sapere quale dei tre ha mosso i numeri.

## 2. Regole per tipo di prodotto

Le regole della sezione 1 valgono per tutti. Qui ci sono solo le aggiunte specifiche.

### 2.1 Sito vetrina e landing page

- Statico se i contenuti cambiano poco; nessun database se non serve ([[Git e CI-CD]], [[Providers]]).
- Una pagina, un'azione: blink test, micro-sì (piccoli passi prima della richiesta grossa), spazio bianco attorno all'offerta principale ([[A-B test e conversioni]]).
- Testi e Chi siamo: sezione 1.6.
- Prima di pubblicare, le 20 cose da chiedere a Claude ([[SEO best practices#20 cose da dire a Claude prima di lanciare il sito (video @dimarussu_)]]): privacy, terms, CTA chiara, FAQ, robots, sitemap, 404, alt text, analytics, meta, anteprime social, favicon, canonical, cookie, mobile, accessibilità, form provati, link rotti, prestazioni.
- Per un'attività locale: mappa personalizzata (Snazzy Maps, mapcn) caricata solo dopo il consenso ([[Snazzy Maps (mappe personalizzate)]]).

### 2.2 Webapp e SaaS

- Tutta la sezione 1.9 è obbligatoria: login, dati degli utenti e pagamenti sono i punti dove si perde tutto.
- Auth e pagamenti con servizi collaudati: Clerk o Better Auth; Stripe; Polar o Autumn (\[da verificare\] che sia un servizio di pagamenti) come fonte di verità del paywall ([[Providers]], [[other basic concepts#I 3 livelli di sicurezza di un'app vibe-coded (video @buildwithnico)]]). Non scriverli da zero è una regola di questa guida: sono le parti dove un errore costa di più.
- Abbonamenti: il server decide chi ha pagato; il webhook di pagamento va verificato; prezzi decisi sul server.
- Funzioni AI dentro l'app: rate limit e tetto di spesa per utente ("cap AI usage"), difese contro la prompt injection ([[other basic concepts]]); semantic caching per non pagare due volte la stessa risposta ([[speed-up the website]]).
- Tempo reale o collaborazione: un backend reattivo come Convex al posto di API e WebSocket scritti a mano ([[Providers]]).

### 2.3 App mobile

- Una codebase per iOS e Android con React Native + Expo, salvo motivi precisi per il nativo ([[Scelta della tecnologia per app]], [[Pubblicazione sugli store#Dall'idea all'App Store con Claude Code (video @daniel.cross.ai)]]).
- Flusso: MVP → funzioni che fanno tornare l'utente → prova in Chrome e sul telefono con il QR di Expo → testi e screenshot per lo store → revisione Apple.
- Expo Skills contiene anche la lista di Expo su cosa fa sembrare un'app fatta con l'AI ([[Claude skills and plugins#7 repo GitHub da installare per Claude (post @pranathi.rai)]]).
- Abbonamenti in-app con RevenueCat ([[Acquisti in-app e abbonamenti]]).
- Prima della revisione: TestFlight e test chiusi su Android, etichette privacy e sezione sicurezza dei dati, linee guida Apple ([[Pubblicazione sugli store]], [[apple design guidelines]]).
- Mettere a budget i costi fissi: Apple Developer Program 99 $ all'anno, registrazione su Google Play 25 $ una tantum (verificato il 19/12/2026), sito ed email obbligatori, servizio di invio email, abbonamento AI. Un video stima circa 874 €/anno esclusi database e costi che crescono con gli utenti \[da verificare\].

### 2.4 Logo e identità visiva

- Un logo solo non basta: serve un sistema di quattro versioni ([[4+3 logos]]):
  - primary ("face"): quello che la gente deve riconoscere subito;
  - secondary ("flex"): più semplice, si adatta a layout diversi;
  - simplified ("fit"): per spazi piccoli, dove conta la chiarezza;
  - submark ("stamp"): il segno più compatto (la "D" di Disney, la doppia C di Chanel).
- Sempre in SVG. Strumenti: Quiver con il suo server MCP ([[MCPs#Quiver: SVG fatti bene per loghi, icone e illustrazioni (video @lucadidomenicostudio)]]).
- Processo con logo-design-skill ([[4+3 logos#logo-design-skill nel dettaglio (video @tunestechtips)]]): 8-12 concept di una riga, i 3 migliori costruiti in SVG, ognuno testato a 16 px (favicon), in un solo colore e accanto ai concorrenti, poi un checkpoint in cui scegli tu, poi il kit (app icon, favicon, versioni nero, bianco e mono, brand guidelines).
- Test in mockup e su sfondi diversi con symbol.space \[da verificare\]; studio sui classici (Vignelli, Albers, Ruder) su library.obys.agency.
- Palette del brand con la regola dei due colori tranquilli più un accento ([[palettes]]).
- Extra, solo dopo il sistema base: logo 3D animato con 3dsvg.design ([[3D logo]]), logo animato come foto profilo Gmail ([[4+3 logos#Logo animato come foto profilo Gmail (video @chriscusack_)]], effetto sulle aperture \[da verificare\]).
- Da evitare: un logo pieno di dettagli che a 16 px diventa una macchia, o che funziona solo a colori.

### 2.5 Video

- Un video, un messaggio, come un grafico: cosa deve capire chi guarda in 10 secondi?
- Video in una landing page: in alto, con uno script che ha lo stesso obiettivo del testo della pagina; conta cosa dici, il 4K non serve ([[SEO best practices#Video nelle landing page come fattore di ranking (video @orazio.timettonline)]]; che sia un fattore di ranking \[da verificare\]).
- Video prodotto senza video team ([[design with AI#Video di lancio del software in 10 minuti, tool gratuiti (video @adrien.ninet)]]): Raylight (template con i tuoi screenshot), Shotbase (registrazione schermo con zoom automatici), AutoAE (animazioni descritte a parole, a crediti \[da verificare\]).
- Video costruiti dal codice con Claude: Remotion (video in React: motion graphics, demo, grafici animati), HyperFrames (HTML → MP4), ffmpeg per tagliare e convertire, Higgsfield MCP per generare clip da un prompt ([[Claude skills and plugins]], [[MCPs#Higgsfield MCP in Claude (video @dario.fontanel, 2026-04-30)]]).
- Skill per video esplicativi animati (/stick-figure, /graph, /map-route) ([[Claude skills and plugins#6 skill gratis per fare video animati (video @riccardo.belli)]], repo \[da verificare\]).
- Effetti sonori: Openverse per gli audio liberi, Real SFX e Earshot per metterli o crearli ([[Claude skills and plugins#Effetti sonori per i video fatti con Claude: Openverse, Real SFX, Earshot (video @riccardo.belli)]], repo \[da verificare\]).
- Video dentro un sito: servito in streaming (1.7).

### 2.6 3D, animazioni e grafica

- Animazioni solo dove portano informazione o guidano l'occhio, come il colore in un grafico. Strumenti: Spline (3D), Rive (2D), Lottie (icone), GSAP skills (scroll e parallasse), transitions.dev ([[design with AI]]).
- Modelli 3D da foto con Nano Banana e Meshy; Blender pilotato da Claude con Blender Skills ([[Modelli 3D da foto (Nano Banana e Meshy)]], [[Claude skills and plugins]]).
- Da evitare: il 3D come decorazione. Pesa, rallenta il primo caricamento e spesso non dice niente.

### 2.7 dApp e Web3

- L'area del vault è ancora uno scheletro: prima di ogni scelta, verificare sulla documentazione ufficiale ([[MOC Blockchain]]).
- Smart contract: librerie testate (OpenZeppelin), test e fuzzing (Foundry), analisi statica (Slither), audit esterno prima del lancio; contratti aggiornabili (proxy) solo se servono ([[Sicurezza degli smart contract]]). Un contratto pubblicato non si corregge come un sito.
- Regolamentazione UE (MiCA, DAC8) da controllare se il prodotto tocca cripto-attività ([[Regolamentazione crypto UE (MiCA e DAC8)]]).

## 3. Lavorare con Claude: 14 regole

1. **Documenti prima del codice.** PRD, design system e architettura stanno in file, non nella chat (1.3).
   - Esempio: una sessione nuova legge `docs/PRD.md` e riparte con gli stessi colori, lo stesso stack e lo stesso obiettivo.
2. **Piano rivisto da occhi freschi.** Il piano si scrive in Plan mode e si fa rileggere da un agente senza memoria del progetto prima di scrivere codice ([[Claude (strumenti)]], Elephant Goldfish).
   - Esempio: nei frame del video la revisione trova "caso ordine vuoto", "retry senza limite" e "test mancanti" prima che diventino bug.
3. **Le quattro regole di Karpathy nel `CLAUDE.md`.** Pensare prima di programmare (dichiarare le ipotesi, chiedere se non è chiaro); prima la semplicità (il minimo codice che risolve il problema); modifiche chirurgiche (ogni riga cambiata si riconduce alla richiesta, il codice morto si segnala e non si cancella); esecuzione guidata da obiettivi verificabili, come i test ([[Claude project structure#CLAUDE.md con le regole di Karpathy contro le modifiche fuori richiesta (video @waitwhatdidyoudo)]]). Repo `forrestchang/andrej-karpathy-skills`, licenza MIT, installabile come plugin o con un `curl` (verificato il 19/12/2026).
   - Da evitare: chiedere di correggere un refuso e ricevere una PR con 200 file, React aggiornato e i commenti di licenza cancellati (l'esempio del video).
4. **Meno codice.** Ponytail e caveman: un date picker passa da 400 righe a 23 secondo il video \[da verificare\]. Meno codice vuol dire meno bug e meno token ([[Claude skills and plugins]]).
5. **Il modello giusto per il compito.** Il modello più capace per pianificare e per gli audit di sicurezza; un modello forte con effort alto, mai quello economico, per interfaccia, auth e pagamenti; un modello medio per costruire; il più economico per cercare nel codice e rinominare ([[Claude (strumenti)#Quale modello per quale compito (video @donimas)]], prezzi e abbinamenti \[da verificare\]).
6. **La review la fa un altro.** Il codice si fa rivedere da un modello diverso da quello che l'ha scritto (stessa fonte); Security Guidance fa la stessa cosa per la sicurezza.
7. **Contro il degrado del contesto, handoff.** Prima di chiudere una sessione lunga, `handoff.md` con obiettivo, stato, file attivi, modifiche, tentativi falliti, prossimi passi; poi sessione nuova ([[Claude project structure#Context rot: handoff.md invece di /compact (video @joestoltelive)]]).
   - Quando: se ti allontani per ore, o se Claude ripete sempre lo stesso errore.
8. **Non reinventare.** Primitive (shadcn), servizi pronti (auth, email, pagamenti, ricerca), skill esistenti da cercare con find-skills e skills.sh prima di farle scrivere ([[Primitives]], [[list of APIs]], [[Claude skills and plugins]]).
9. **Documentazione aggiornata.** Context7 dà a Claude la documentazione attuale delle librerie che usi, così non programma su versioni vecchie ([[Claude skills and plugins#5 plugin per far programmare Claude Code come un senior (video @nick_saraev)]]).
10. **Fargli vedere e provare il risultato.** Chrome DevTools MCP e Playwright: Claude vede console, rete e screenshot invece di tirare a indovinare (1.5). Reticle apre l'app vera quando l'agente dice di aver finito e indica le righe da correggere ([[Claude skills and plugins#5 repo per non far rovinare il progetto all'agente (video @aistewie)]], repo \[da verificare\]).
11. **Controllare le skill prima di installarle.** Una skill gira con i permessi dell'agente: SkillSpector di NVIDIA o una lettura del repo prima di installarla ([[AI for cybersecurity#Controllare le skill prima di installarle (video @semplice.ai)]]).
12. **Le azioni irreversibili le approvi tu.** Deploy in produzione (con la continuous delivery un umano clicca "deploy"), cancellazione di risorse cloud o di dati, email a utenti veri, pubblicazione sugli store, acquisti: Claude prepara e chiede, tu confermi ([[Git e CI-CD]], [[Costi cloud e limiti di spesa]]). I checkpoint di Claude Code (`/rewind`) riportano indietro solo i file modificati dagli strumenti di modifica di Claude: un file cambiato solo da un comando nel terminale, le modifiche di molti subagent, un deploy o un'email già partita restano come sono. Per il codice la rete di sicurezza vera è Git (verificato il 19/12/2026 sulla documentazione di Claude Code).
13. **Mentore, non yes machine.** Claude deve contraddirti quando sbagli; per le decisioni grosse, council o giuria (sezione 8).
14. **Le cifre dei video si verificano.** Prezzi, piani gratuiti, stelle su GitHub, percentuali di conversione e comandi d'installazione presi da un reel sono indizi. Si controllano sul sito o sul repo ufficiale prima di usarli.
   - Esempio: la nota sui costi cloud diceva che su AWS un tetto di spesa vero non esiste; la verifica del 19/12/2026 ha trovato gli spend limit per progetto (1.11).

## 4. Quale strada prendere: un algoritmo

**Dal 27/12/2026 i passi 0-2 li fa [[05 Albero decisionale webdev]]**, più completo; se i due dicono cose diverse, vale l'albero. Da qui servono i passi 3-10.

Schema costruito sulle note del vault. I passi 0-3 decidono cosa costruire e come; i passi 4-6 come costruirlo con l'AI; il passo 7 è un cancello: se una risposta è "no", non si pubblica. Il passo 10 raccoglie i casi che lo schema non copre.

```
0. obiettivo = una frase: utente + problema + UNA azione        (1.2)
   si ricava dalla richiesta del cliente: rami 0 e 1 di "05 Albero decisionale webdev"  (1.1)

1. che prodotto è?
     sito vetrina / landing   → 2.1
     webapp / SaaS            → 2.2
     app mobile               → 2.3
     logo / identità          → 2.4  (poi torna qui se serve un sito)
     video                    → 2.5
     3D / animazione          → 2.6
     dApp / Web3              → 2.7

2. stack                                                      (1.4)
     prototipo da mostrare in giornata → Lovable / Google AI Studio (solo prototipi)
     contenuti che cambiano poco, niente login → statico (Astro su Cloudflare)
     utenti + dati:
        scelta normale                       → Convex + Better Auth
        report SQL, dati già in Postgres     → Supabase
     pagamenti → Stripe; paywall deciso dal server (Polar / Autumn)
     app: serve lo store?
        no                              → PWA
        sì, funzioni native profonde    → nativo (Swift / Kotlin)
        sì, altrimenti                  → React Native + Expo (+ RevenueCat)
     deve farsi trovare su Google o dalle AI? → HTML renderizzato lato server o statico, non SPA solo client

3. documenti in docs/                                          (1.3)
     sempre:                     PRD, DESIGN_SYSTEM, ARCHITECTURE, AGENTS
     se ci sono utenti o dati:   + DATABASE, SECURITY
     CLAUDE.md:                  regole di Karpathy + CODE_STYLE (SOLID, Prettier, ESLint)
     progetto nuovo:             plugin Claude Code Setup
     se il codice esiste già:    prima la mappa (sub-agent + diagramma)

4. piano (Plan mode) → revisione da agente senza memoria → tua approvazione → codice   (1.3, regola 2)

5. design e testi                                              (1.5, 1.6)
     primitive (shadcn) + DESIGN.md + skill di gusto
     controllo: 30 segnali "fatto con l'AI" + regole UX + skeleton / optimistic UI
     testi: obiettivo nel titolo, risposta nella prima frase, etichette, errori, niente tic AI

6. per ogni funzione: spec → build → test → review da un altro modello     (regole 3-6, 9, 10)
     documentazione delle librerie da Context7
     sessione lunga o errori ripetuti → handoff.md e sessione nuova

7. CANCELLO prima del lancio (tutte sì, altrimenti non si pubblica)
     errori per costruzione? chiavi segrete nel client, paywall nel browser,
        RLS spenta, dati in eccesso nelle risposte, font/mappe esterni,
        contenuto solo in JS                                          (1.8)
     utenti o dati? → auth, rate limit, RLS, validazione server,
        /security-review, attacchi provati (utenti di prova, IDOR)    (1.9)
     pubblico UE o attività? → privacy, terms, cookie (X = rifiuto), P.IVA,
        font locali, opt-in email, accessibilità (EAA se non microimpresa);
        richieste esterne prima del consenso = 0                       (1.10)
     pagamenti? → flusso intero provato, anche il fallito; webhook verificato   (2.2)
     cloud a consumo? → avvisi e limiti di spesa                     (1.11)
     prestazioni → Lighthouse, immagini WebP, N+1, indici, paginazione;
        load test se attesi più di qualche decina di utenti insieme    (1.7)
     ogni form, login, reset e link provati a mano                   (1.11)
     SEO base + Search Console + Bing                                (1.12)
     rollback pronto + monitoraggio + backup del DB                  (1.11, 1.7)

8. deploy: push → CI (lint, test, build, scan) → staging → tua approvazione → produzione   (1.11, regola 12)

9. lancio e misura                                             (1.13)
     un luogo, un'ora, un pubblico; una metrica; previsione scritta prima di ogni modifica
     supporto e segnalazione bug attivi dal primo giorno

10. casi fuori schema: vedi sotto
```

**Passo 0. La frase.** Se la frase contiene "e" più di una volta, probabilmente sono due prodotti. Si sceglie il primo.

**Passo 2. Stack.** In caso di dubbio vince la soluzione con meno pezzi da mantenere. Un servizio pronto con un piano gratuito batte un pezzo scritto a mano finché il costo non giustifica il contrario.

**Passo 7. Il cancello.** Ogni voce è un modo concreto in cui un prodotto finisce male: dati rubati, multa, bolletta, sito che crolla, Google che non lo vede. Claude le passa una per una e salva in `docs/LANCIO.md` una tabella con tre colonne: voce, sì o no, prova (file, comando o screenshot). Una voce senza prova conta come "no". Le voci che non riguardano il prodotto (per esempio i pagamenti in un sito vetrina) si segnano "non serve", con il motivo.

**Passo 10. Casi che lo schema non copre**

- **Progetto per un cliente.** Prima del codice: preventivo, proprietà del codice, manutenzione e tempi di risposta per iscritto. Nel vault l'argomento è ancora da aggiungere ([[MOC Business]]): chiedere a un professionista. Per mostrare l'anteprima prima di pubblicare basta il port forwarding di VS Code, che genera un link condivisibile ([[share localhost (in VS Code)]]).
- **App già fatta in vibe coding, da sistemare.** Mappa (1.3) → passo 7 dall'inizio → correzioni una zona alla volta, con modifiche chirurgiche.
- **Prototipo da buttare.** Si può saltare il passo 3 tranne il PRD, ma non il passo 7 se il prototipo raccoglie dati di persone vere.
- **Contenuti e pagine generati in massa.** Contenuto originale, niente pagine sottili o duplicate, una pagina per ogni intento di ricerca (1.6).
- **Sito multilingua.** Non coperto nel vault (i18n è tra gli argomenti da aggiungere in [[MOC Web]]).
- **Email transazionali.** Dominio con SPF, DKIM e DMARC; marketing su dominio separato. Google chiede SPF, DKIM e DMARC a chi invia circa 5.000 email al giorno o più a indirizzi Gmail (verificato il 19/12/2026); il vault non copre ancora la configurazione.
- **Prodotti con AI generativa dentro.** Tetto di spesa per utente, rate limit, prompt injection, streaming delle risposte, semantic cache (2.2, 1.7); per il RAG vedi [[Struttura di un progetto RAG]].

## 5. Checklist finale

- Obiettivo: una frase, un utente, un'azione; la stessa frase in PRD, homepage, store e lancio.
- Documenti: PRD, design system, architettura, regole per l'agente; database e sicurezza se ci sono utenti.
- Stack: il minimo che serve; servizi pronti per auth, pagamenti, email; niente SPA solo client se serve la SEO.
- Design: primitive, design system, nessun segnale "AI" non voluto, regole UX, skeleton.
- Testi: risposta nella prima frase, Chi siamo che vende, etichette ed errori al posto giusto, niente tic AI.
- Dati e prestazioni: niente N+1, indici sulle query principali, paginazione, cache, immagini WebP, Lighthouse.
- Sicurezza: segreti sul server, RLS, validazione e permessi sul server, nessun dato in eccesso nelle risposte, rate limit, `/security-review`, attacchi provati.
- Legale: privacy, terms, cookie corretti, font locali, P.IVA, opt-in, accessibilità; zero richieste esterne prima del consenso.
- Test e rilascio: ogni flusso provato a mano, test automatici, CI, staging, rollback, monitoraggio, limiti di spesa, backup.
- Visibilità: SEO base, Search Console, Bing, profili locali se serve.
- Lancio: dove, quando, per chi; una metrica; supporto attivo.
- Logo: quattro versioni in SVG, testate a 16 px e in un colore. Video: un messaggio, streaming se nel sito.

## 6. Fonti e letture

Fonti nel vault (tutte con `stato: non-verificato` o con riquadri "Da verificare"):

- Impostazione e, per i prodotti tuoi, validazione: [[prompts]], [[launching]], [[Break-even analysis]], [[A-B test e conversioni]], [[03 Evergreen]] (sezione "Consulenza e mentorship").
- Lavoro con Claude: [[Claude project structure]], [[Claude (strumenti)]], [[Claude skills and plugins]], [[Antigravity plugins]], [[VScode]], [[coding-design patterns]], [[Vibe coding da browser (Lovable, Firebase Studio, AI Studio)]], [[share localhost (in VS Code)]].
- Stack e servizi: [[Providers]], [[Primitives]], [[list of APIs]], [[Scelta della tecnologia per app]], [[multi-OS tech stack]], [[Pubblicazione sugli store]].
- Design e testi: [[design with AI]], [[AI crap to avoid]], [[palettes]], [[some designs]], [[4+3 logos]], [[3D logo]].
- Prestazioni e backend: [[speed-up the website]], [[speed-up the app]], [[on backend]], [[Database]], [[make backups]].
- Sicurezza: [[other basic concepts]], [[prompts for cybersecurity]], [[AI for cybersecurity]], [[zero-knowledge passwords]], [[XML injection]], [[Sicurezza degli smart contract]].
- Legale: [[GDPR e cookie]], [[privacy policy]], [[terms and conditions]], [[documents]], [[Accessibilità (WCAG ed EAA)]].
- Rilascio e costi: [[Testing]], [[Git e CI-CD]], [[Costi cloud e limiti di spesa]].
- Visibilità e lancio: [[SEO best practices]], [[AIO best practices]], [[Google Search Console]], [[Google Analytics]], [[Google Business Profile]], [[custom 404 pages]], [[Metriche delle campagne ads]], [[buy a second domain for marketing]].
- Video registrati e scartati: [[02 Registro video]].

Verifiche online del 19 dicembre 2026 (i fatti segnati "verificato il 19/12/2026"):

- Google Search Central, "AI features and your website" (aggiornata al 2 dicembre 2026): https://developers.google.com/search/docs/appearance/ai-features
- Vercel, "The rise of the AI crawler" (17 dicembre 2024): https://vercel.com/blog/the-rise-of-the-ai-crawler
- Regole di Karpathy, README del repo: https://raw.githubusercontent.com/multica-ai/andrej-karpathy-skills/HEAD/README.md (repo originale `forrestchang/andrej-karpathy-skills`)
- AWS, spend limit per progetto: https://docs.aws.amazon.com/accounts/latest/reference/create-spend-limit.html
- Partita IVA sul sito e sanzioni: https://fiscomania.com/indicazioni-obbligatorie-siti-web
- European Accessibility Act in Italia ed esclusione delle microimprese: https://www.altroconsumo.it/hi-tech/internet-telefono/news/accessibilita-prodotti-servizi
- AgID, linee guida EAA sui servizi (notizia dell'11 marzo 2026; trovata in ricerca, la pagina non si è aperta): https://www.agid.gov.it/it/notizie/european-accessibility-act-eaa-pubblicate-le-linee-guida-agid-sullaccessibilita-dei-servizi
- Garante privacy, linee guida cookie del 10 giugno 2021 (riassunto iubenda): https://www.iubenda.com/it/help/31253-cookie-italia-linee-guida-garante-privacy/
- Google, regole per chi invia email a Gmail: https://support.google.com/mail/answer/14229414
- Cloudflare, migrazione da Pages a Workers: https://developers.cloudflare.com/workers/static-assets/migrate-from-pages/
- Costi degli account sviluppatore (Apple 99 $ all'anno, Google Play 25 $ una tantum; articolo aggiornato al 17 dicembre 2025): https://passion.io/blog/99-apple-vs-25-google-play-choosing-your-app-submission-path
- Claude Code, checkpoint e limiti di `/rewind`: https://code.claude.com/docs/it/checkpointing

Per approfondire, fuori dal vault:

- WCAG 2.2, W3C: https://www.w3.org/TR/WCAG22/
- OWASP Top 10: https://owasp.org/www-project-top-ten/
- Google Search Central, documentazione SEO: https://developers.google.com/search/docs
- web.dev, Core Web Vitals: https://web.dev/articles/vitals
- Apple App Store Review Guidelines: https://developer.apple.com/app-store/review/guidelines/
- Garante privacy: https://www.garanteprivacy.it/

Lacune del vault emerse scrivendo questa guida: contratti e preventivi per clienti, siti multilingua, configurazione delle email transazionali (SPF, DKIM, DMARC), fondamenti frontend (rendering SSR e SSG), Web3 oltre lo scheletro.

## 7. Revisioni

- v1, 19/12/2026: prima stesura dalle note del vault.
- v2, 19/12/2026, primo giro di valutazione e correzione: rimandi alle fonti corretti; fatti verificati online (regole di Karpathy, spend limit AWS, partita IVA, EAA e microimprese, crawler AI e JavaScript, `llms.txt`, cookie, Gmail, costi degli store); tolte le formule "non è X, è Y"; nuova sezione 1.6 sui testi (le sezioni successive scalano di un numero); regole per Claude da 12 a 14, con esempi; esempi "da evitare" in tutte le sezioni della parte 1; percorso del vault per Claude Code.
- v3, 19/12/2026, secondo giro di valutazione e correzione: corretti un errore di grammatica, una contraddizione sui documenti del sito vetrina (tre o quattro) e un rimando sbagliato nell'algoritmo; spiegate al primo uso le sigle (CTA, SPA, RLS, E-E-A-T, skeleton, optimistic UI, blue-green); segnate \[da verificare\] tre affermazioni rimaste senza conferma (rifiuto facile quanto il consenso, contenuto delle linee guida AgID, Autumn); verificati i costi degli store e i limiti di `/rewind`; il passo 7 ora salva la tabella dei controlli in `docs/LANCIO.md`.
- v4, 27/12/2026: la guida parte dalla richiesta del cliente. La validazione dell'idea, che era la sezione 1.1, è spostata per intero nella sezione 8. I passi 0-2 dell'algoritmo rimandano a [[05 Albero decisionale webdev]]. Aggiornati i servizi non più adatti ai siti dei clienti (GitHub Pages, Vercel gratuito, SendGrid, Firebase Studio).

## 8. Appendice: mettere alla prova un'idea, solo per prodotti tuoi

Nei lavori per i clienti questa parte si salta.

- Con l'AI si costruisce in fretta, quindi il rischio più grosso è costruire in fretta la cosa sbagliata. Nella lista salvata la prima causa di fallimento delle startup è scalare troppo presto, la seconda è che nessuno ha bisogno del prodotto ([[launching#Le 20 ragioni per cui le startup falliscono (post @therevenuecoaches)]], percentuali \[da verificare\]).
- Prima di scrivere codice, mettere alla prova l'idea: il problema è reale? chi sono i concorrenti veri? chi sono i primi 10 clienti? I prompt alla Paul Graham sono in [[prompts]].
- Fare un premortem: dire a Claude che il piano è già fallito, farsi scrivere l'autopsia e poi i segnali d'allarme da controllare settimana per settimana ([[prompts#Premortem: 5 prompt per far fallire il piano prima di lanciarlo (post @quentin_aimarketing)]]).
- Per un giudizio esterno usare una giuria al posto di un solo parere: LLM Council (5 consiglieri), /jury (12 agenti), Council of High Intelligence ([[Claude skills and plugins]], sezione "Consulenza e mentorship" di [[03 Evergreen]]).
- Messaggio, prezzo e annuncio si possono provare su una folla di clienti simulati prima che su quelli veri: MiroFish e MatrAIx ([[launching]], [[A-B test e conversioni#MatrAIx: A/B test su 8 miliardi di persone sintetiche (video @datapizza)]], affidabilità delle simulazioni \[da verificare\]). Servono come primo filtro; la prova vera restano i clienti.
- Arrivare per secondi può essere un vantaggio: un mercato affollato vuol dire domanda già validata e punti deboli dei concorrenti già visibili ([[launching#Arrivare tardi non è uno svantaggio (post @startupstealth)]]).
- Prima di fissare un prezzo, calcolare il punto di pareggio: unità di pareggio = costi fissi ÷ (prezzo − costo variabile per unità). Errore comune: mettere il fatturato al posto del margine nella formula ([[Break-even analysis]]).
- Impostare Claude come mentore critico, una volta per tutte nelle preferenze personali, perché di default tende a darti ragione ([[Claude (strumenti)#Claude come mentore critico, non "yes machine" (video @nowyouknow_ai)]]).
- Esempi:
  - un premortem: "Sono passati sei mesi da oggi e questo piano è fallito del tutto. Scrivi l'autopsia: le 7 cause più probabili, in ordine" (prompt completo, in inglese, nella nota);
  - da evitare: chiedere a Claude "è un buon piano?" e prendere il sì come una validazione. Chiesto così, Claude cerca motivi per dire di sì.

---
Indice: [[01 Home]]
