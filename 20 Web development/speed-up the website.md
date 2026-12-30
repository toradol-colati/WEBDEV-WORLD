---
evergreen: true
---
same as [[speed-up the app]]

1️⃣ Database indexing → stop scanning the whole table, jump straight to the rows you need  
2️⃣ Image optimization → compress + serve WebP for way faster loads  
3️⃣ Lazy loading → load content only as users scroll, so the first screen appears instantly  
4️⃣ Streaming → show AI responses word by word instead of a blank screen  
5️⃣ Pagination → serve data in small pages, not 10,000 rows at once  

- utilize caching, or pre-render public pages that do not need fresh data each visit
- semantic caching

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC Web]]
- [[SEO best practices]]: Core Web Vitals e velocità contano per il ranking
- [[on backend]]: indexing e caching

> [!info] Contenuto duplicato
> Le 5 tecniche numerate sono identiche a quelle in [[speed-up the app]].

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Squoosh e Lighthouse prima del lancio (video @buildwithnico)
- Immagini sopra 1 MB rallentano molto il sito: convertile in WebP con **Squoosh** (https://squoosh.app), gratis e fatto da Google. Lavora tutto nel browser, le immagini non vengono caricate da nessuna parte. Nell'esempio: da 1,4 MB a 80 KB.
- Lazy loading: non caricare i dati finché non servono (es. immagini dal database caricate mentre l'utente scorre).
- Bonus: F12 → tab **Lighthouse** → voto di Google su performance, accessibilità, best practice e SEO. Poi esporta il report in Claude Code e fatti dare un piano per sistemare i problemi.
- Video: https://www.instagram.com/reel/Da0ExHUO_0i/

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal video (@goatengineerhq)
Riferito alla sezione "Semantic caching per le chiamate LLM" sopra.
- Codice di partenza a schermo, senza cache: `def answer(question): return llm(question)`, con il commento "$0.03 and ~2.4 s, every single time"; in quel momento il contatore dice "burning $1,499 / hr".
- Il problema con tre server, nel codice: `out = llm(q)  # ×3, same second`, cioè "three servers, one new question, three bills".
- Codice del fail open quando l'indice è giù:

```python
def answer(q):
    v = embed(q)
    try:
        hit = index.nearest(v)
    except IndexDown:
        hit = None  # fail open, never fail closed
    ...
```

- Durante il guasto il contatore sale a 42 $/min ("fail open · $2,520 / hr") e la latenza p50 torna a ~2,3 s: si paga di più, ma il servizio resta su.
- Video: https://www.instagram.com/reel/DdeBYGHMxPw/

> [!quote]- Trascrizione
> Never launch your app without these three things. Number one is image compression. If your images are over one megabyte, they're slowing down your website a lot. Convert them to WebP. Just go to this website. It's free and made by Google. Plus, your images don't get uploaded anywhere. It all happens in the browser. Number two is lazy loading. The iron rule is never load your data until it's actually needed. For example, if you have a database full with images and the user scrolls down, just load them as the user scrolls down. One bonus, press F12 in your browser, click the Lighthouse tab and let Google grade your website for performance, accessibility, best practices and SEO. Then export the results into cloud code and let it give you a plan to fix any issues. I hope this helps and follow for more.

> [!warning] Correzione (AI, ripasso del 2026-12-20)
> Più sopra, tra la sezione di @buildwithnico e questa trascrizione, è finita per errore una copia di "Dettagli in più dal video (@goatengineerhq)": è un doppione di quella uguale in fondo alla nota. Si può cancellare; la trascrizione qui sopra è quella di @buildwithnico.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Semantic caching per le chiamate LLM, da uno a tanti server (video @goatengineerhq)
Spiega il "semantic caching" citato sopra: stessa domanda posta 1.400 volte al minuto ("what's your refund policy?"), ogni chiamata al modello costa ~0,03 $ e ~2,4 s.
- **Cache a match esatto** (chiave = la stringa): solo ~12% di hit, perché nessuno scrive la domanda due volte uguale.
- **Match per significato**: fai l'embedding della domanda, cerca la più vicina nell'indice e, sopra una soglia di similarità (nel video coseno ≥ 0.92), restituisci la risposta salvata. ~71% di hit, p50 da 2,9 s a ~40 ms.
- **Più server**: se ognuno ha la sua cache, la stessa domanda manca su tutti e paghi tre volte (hit al 31%). Soluzione: un **indice vettoriale condiviso**, così quello che impara un server lo sanno tutti (di nuovo 71%).
- **Cache stampede**: una domanda nuova arriva su tre server nello stesso secondo e tutti chiamano il modello. Soluzione: **single-flight**, lock sulla domanda, un server chiama e gli altri aspettano la sua risposta.
- **Indice giù**: *fail open, never fail closed* (se l'indice non risponde vai dritto al modello), poi promuovi la replica.
- Risultato dichiarato: da 42 $/min a 12 $/min, e aggiungere server smette di aggiungere costi.

```python
def answer(question):
    v = embed(question)
    hit = index.nearest(v)
    if hit.score >= 0.92:
        return hit.answer
    out = llm(question); index.add(v, out)
    return out
```

- Da verificare: i numeri (hit rate, costi) sono un esempio del creator.
- Video: https://www.instagram.com/reel/DdeBYGHMxPw/

> [!quote]- Trascrizione
> Thank you.
> (video senza parlato: contenuto preso dalla didascalia e dai frame)

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 5 motivi per cui un'app vibe-coded è lenta (video @haydenschmitty e @ai.with.ni)
Due video con quasi lo stesso copione: cinque cose che Claude di solito dimentica e che puoi chiedergli di sistemare. Il secondo aggiunge come controllarle.
1. **JSON non compresso**: le risposte del backend viaggiano senza compressione. Controlla `Content-Encoding` nel tab Network di DevTools e chiedi a Claude di attivarla.
2. **Scritture sul database una riga alla volta**: a 1 utente non si nota, a 1000 l'app è lentissima. Raggruppa gli insert correlati in un unico batch ("5 → 1").
3. **Un singolo collo di bottiglia**: apri il network waterfall e scomponi il round trip negli eventi di rete. Se una chiamata (auth, API, pagamenti, DB) prende il 90% del tempo, sistema prima quella.
4. **La UI aspetta il backend a ogni click**: mostra subito le modifiche reversibili (optimistic UI) e annullale se la richiesta fallisce. Vedi anche [[AI crap to avoid]].
5. **HTML ricostruito per ogni visitatore**: metti in cache o pre-renderizza le pagine pubbliche che non hanno bisogno di dati freschi ("render once, serve many").
- Da verificare: i prompt pronti sono promessi solo su commento, non sono nel video.
- Video: https://www.instagram.com/reel/DZ3PQxzoUEr/ e https://www.instagram.com/reel/Dd6OEhJSPss/

> [!quote]- Trascrizione (@haydenschmitty)
> If Claude writes all of your code, your app is painfully slow and you don't even realize it yet. So here are the five things it probably forgot to do. Don't worry, all of these are vibe-codable changes, you just needed to know to ask for them. Number one, your JSON is going over the wire uncompressed, which just makes everybody wait longer for everything your backend server responds with. Number two, your app is writing new rows to your database one at a time, which increases overhead for no reason. This isn't something that you would notice at one user, but at a thousand users, your app would feel like molasses. Number three, you have a single dependency bottleneck. To identify this, you can audit your roundtrip latency and break it down into specific network events. If one action is taking 90% of the roundtrip time, that is your bottleneck. Number four, every single action the user takes waits on the response from the backend before updating anything in the user interface. Number five, your frontend web server is rebuilding HTML for every visitor that loads up the site. And if you want to fix these issues, with copy-pastable prompts you can drop directly into Claude Code, like the video and comment links and I will send them over to you directly. Okay. Let's do it. Let's do it. (ripetuto molte volte, rumore della trascrizione)

> [!quote]- Trascrizione (@ai.with.ni)
> If Claude writes all of your code, your app is probably painfully slow and you don't even realize it yet. So here are the five things it probably forgot to do. Number one, if your big JSON responses aren't compressed, every request sends extra bytes. Check content and coding in the network tab and ask Claude to fix it. Number two, if your app is writing row by row to the database, each database round trip is adding overhead. Batch-related inserts when you can. Number three, open a network waterfall. If one call is dominating the entire round trip, that's your bottleneck. Fix that dependency before tweaking everything else. Number four, if every click waits for the backend, the app will feel stuck. Show reversible changes immediately, then roll them back if the request fails. And lastly, utilize caching. You don't need to rebuild every identical HTML for each visitor. And these are all vibe-codable changes, so let me know in the comments and I can send you the exact prompt to use.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Le 5 tecniche numerate in cima: la fonte (video @peterstewiestartup)
Le cinque righe 1️⃣-5️⃣ in cima alla nota (e in [[speed-up the app]]) sono la didascalia di questo video. Cosa aggiunge:
- **Indici del database**: metti l'indice sulle colonne che cerchi e filtri di più.
- **Immagini**: nel video PNG 4,2 MB contro WebP 380 KB.
- **Lazy loading**: le immagini visibili si caricano subito, quelle sotto la piega solo quando ci scorri.
- **Streaming**: anche le risposte lunghe "sembrano" veloci perché il testo appare a pezzi.
- **Paginazione**: nell'esempio 10 righe per pagina invece di 10.000 tutte insieme.
- Da verificare: "senza indici l'app può andare in crash già a 40 utenti" è un'affermazione del video senza fonte; i 5 prompt sono solo su commento "FAST".
- Video: https://www.instagram.com/reel/DZ-ZIcQieiH/

> [!quote]- Trascrizione
> Peter, your Vibe Coded app is slow. Five prompts and I'll fix it. Pay attention. Alright Stewie, I'm listening. What's first? Number one, database indexing. Without it, your app can start crashing at just 40 users. An index lets the database jump straight to the rows you need instead of scanning the whole table. So I should index the columns I search and filter on the most? Exactly. Number two, image optimization. Compress your images and serve modern formats like WebP. Smaller files mean your pages load far faster. Makes sense. Smaller images, quicker load times for everyone. Number three, lazy loading. Don't load the entire page at once. Load images and content only when the user scrolls down to them. So the first screen loads instantly and the rest comes in as you go? Precisely. Number four, streaming. If your app uses AI, stream the response word by word so users see it appear instead of staring at a blank screen. Right. The answer shows up bit by bit so it feels fast even on long replies. Now you're learning. Number five, pagination. Don't load 10,000 rows at once. Serve them in smaller pages, on demand to keep your app light. So that's index, optimize images, lazy load, stream and paginate. That's the checklist. Well done, Peter. Follow for more tips and comment fast and I'll send you all five prompts.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Lo "scaling cliff": 10 utenti ok, 1.000 utenti crash (video @mattmurphyai)
Il codice generato dall'AI è ottimizzato per "funziona", non per "funziona su larga scala": una query da 50 ms con 100 righe diventa 30 secondi con 100.000 righe; una chiamata API a ogni caricamento di pagina va bene con 10 utenti, non con 1.000. Le quattro cose da avere prima del lancio:
- **Query con indici**: query mirate, non "select di tutto", che restano veloci mentre i dati crescono (vedi punto 1 in cima).
- **Strategia di caching chiara**: calcola una volta, metti in cache, servi veloce.
- **Lavori pesanti in asincrono**: email e report in una coda (queue) in background, l'utente non aspetta.
- **Load test prima del lancio**: traffico simulato per trovare i punti di rottura prima degli utenti. Vedi [[Testing]].
- Da verificare: i numeri (50 ms → 30 s) sono un esempio del video; l'autore lavora per un'agenzia (The Code Faction) che vende questi stress test. La coda ripetuta "No." della trascrizione è un errore, tagliata qui sotto.
- Video: https://www.instagram.com/reel/DXwtOTDA-gx/

> [!quote]- Trascrizione
> 10 users, everything's fine. 100 users, things are slowing down around here. 1,000 users, everything crashes to the ground. This is the scaling cliff, and Vibe-coded apps hit it real hard. Here's why. AI-generated code optimizes for works, not for works at scale. That database query that takes 50 milliseconds with 100 rows takes 30 seconds with 100,000 rows. And that API call you can make on every page load? Fine with 10 users. Death spiral with 1,000. The code isn't wrong, it just wasn't designed to scale. And here's what production-ready scaling looks like in a Vibe-coded app. Database queries with proper indexing. Not select from everything, but targeted queries that stay fast as data grows. A clear caching strategy. Don't compute the same thing 1,000 times over. Compute it once. Cache it once. Serve it fast. Async processing for heavy operations. Don't make users wait while you send emails or generate reports. Cue it up. Process it in the background. And load testing before launch. Not we'll see what happens, but actual simulated traffic. Find the cliffs before your new users do. When we finish a Vibe-coded project at Faction, we stress test for scale. Because launch day surprises are the most expensive kind. What's the most users your app has handled at once? Was it smooth? Did it hit a cliff? Have you crashed? Maybe, maybe not. Tell me below.

> [!warning] Correzione (AI, stesso giorno)
> Sopra ho scritto che l'agenzia si chiama "The Code Faction": non è sicuro. Nell'audio dice solo "at Faction"; "The code" nel frame è un sottotitolo sopra il logo della maglietta.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Video nel sito: Cloudflare Stream invece della cartella public (video @itstundeanthony)
- Mettere un video (es. `hero.mp4`) nella cartella `public` dell'app React/Next.js è il modo peggiore: viene servito da un solo server d'origine, ovunque sia il visitatore.
- Meglio caricarlo su **Cloudflare Stream** e incorporarlo con il codice che ti dà: lo serve da server vicini all'utente e abbassa da solo la qualità se la connessione è lenta.
- Nel video il punteggio Performance (Lighthouse) passa da 61 a 85.
- Utile anche comprimere prima i file: nel file picker del video i "hero" vanno da 4,7 MB a 54,6 MB.
- Da verificare: lo snippet esatto di embed non si vede nei frame; Cloudflare Stream è a pagamento (prezzi per minuti salvati e visti), confrontarlo con alternative.
- Video: https://www.instagram.com/reel/DXcAb9ZAqmj/

> [!quote]- Trascrizione
> This is the worst way to add videos to your React app. You put it in the public folder and then you reference it like this. If I check the page loading speed, you'll see it's a 61 out of 100. If you want your website to load faster, use this instead. So first go to cloudflare.com, upload your video there and then copy this and add the video to your website like this instead. And now when I check the page loading score, you'll see it's increased to an 85 out of 100.

> [!warning] Correzione (AI, stesso giorno)
> Due frasi sopra non vengono dal video: il consiglio di "comprimere prima i file" è una mia deduzione dal file picker, e "Cloudflare Stream è a pagamento (prezzi per minuti salvati e visti)" è una mia conoscenza, non detta nel video. Da controllare sul sito di Cloudflare. Anche il nome "Stream" è dalla descrizione: a schermo si vede solo una dashboard "Live and on-demand video streaming".

%% Sezione aggiunta da AI: ripasso del 2026-12-19 %%
### Dettagli in più dal video (@buildwithnico)
Riferito alla sezione "Squoosh e Lighthouse prima del lancio" sopra.
- In Squoosh l'immagine si confronta prima/dopo con un cursore che divide a metà la foto (zoom fino a oltre 300%); nel pannello a destra "Edit" ci sono gli interruttori **Resize** e **Reduce palette**, poi la sezione **Compress**. Si carica con "Drop OR Paste" e c'è un pulsante **Install** (si installa come app).
- Report Lighthouse a schermo (fatto proprio su squoosh.app, dal tab Lighthouse dei DevTools accanto a Elements, Console, Sources, Network, Performance, Memory, Application, Security): punteggi 99 / 86 / 77 / 100 per le quattro categorie; metriche **First Contentful Paint** 1,5 s, **Largest Contentful Paint** 1,5 s, **Total Blocking Time** 100 ms, **Cumulative Layout Shift** 0, **Speed Index** 1,5 s. Sotto: pulsante **View Treemap**, la filmstrip del caricamento, filtri "Show audits relevant to: All / FCP / LCP / TBT" e la sezione **Insights** (es. "Network dependency tree").
- Video: https://www.instagram.com/reel/Da0ExHUO_0i/

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal video (@goatengineerhq)
Riferito alla sezione "Semantic caching per le chiamate LLM" sopra.
- Codice di partenza a schermo, senza cache: `def answer(question): return llm(question)`, con il commento "$0.03 and ~2.4 s, every single time"; in quel momento il contatore dice "burning $1,499 / hr".
- Il problema con tre server, nel codice: `out = llm(q)  # ×3, same second`, cioè "three servers, one new question, three bills".
- Codice del fail open quando l'indice è giù:

```python
def answer(q):
    v = embed(q)
    try:
        hit = index.nearest(v)
    except IndexDown:
        hit = None  # fail open, never fail closed
    ...
```

- Durante il guasto il contatore sale a 42 $/min ("fail open · $2,520 / hr") e la latenza p50 torna a ~2,3 s: si paga di più, ma il servizio resta su.
- Video: https://www.instagram.com/reel/DdeBYGHMxPw/

%% Sezione aggiunta da AI: video del 2026-12-23 %%
### 5 prompt per un'app vibe-coded più veloce (video @deepakautomates)
"L'app non è lenta per colpa di Claude: è lenta perché non gli hai mai chiesto di essere veloce." Cinque richieste da incollare a Claude:
1. **N+1 query**: trova e sistema ogni N+1, così una pagina fa 1 chiamata al database invece di 100 (vedi [[AI crap to avoid#N+1 query spiegate bene (video @minutelet, n. 2 di "10 cose che rompono la tua app a 1.000 utenti")]]).
2. **Indici**: aggiungi un indice a ogni colonna su cui cerchi e ordini.
3. **Cache**: metti in cache i dati che cambiano di rado, come impostazioni e menu.
4. **Lazy loading**: carica solo quando servono tutte le immagini sotto la piega.
5. **Optimistic UI**: aggiorna lo schermo prima che il server risponda, e torna indietro se la richiesta fallisce. È quella che fa sembrare l'app "istantanea".
- Da verificare: i prompt "copy-paste ready" sono solo su commento; il video dà solo i titoli (riportati sopra, uguali alla didascalia).
- Video: https://www.instagram.com/reel/DhSDPUMpvdd/

> [!quote]- Trascrizione
> Your vibe-coded app isn't slow because of Claude. It's slow because you never asked it to be fast. Paste these five prompts. One, find every N plus one query and fix it so a page makes one database call instead of 100. Two, add indexes to every column you search and sort by. Three, cache the data that rarely changes, like settings and menus. Four, lazy load every image below the fold. And five, the one that makes it feel instant. Optimistic UI. Update the screen before the server even answers and roll back if it fails. Follow and comment fast, and I'll send you all five copy-paste ready.

%% Sezione aggiunta da AI: video del 2026-12-30 %%
### Il prompt unico "il mio sito vibe-coded è lento" (video @ud.builds)
Un solo prompt da incollare a Claude, lato frontend (il video è un'animazione con il tempo di caricamento che scende da ~13 s a 2,5 s, obiettivo di Google):
1. Converti le immagini in **WebP**.
2. Ridimensionale alla misura in cui sono mostrate (nel video: immagine larga 4000 px).
3. **Lazy load** di tutto sotto la piega, ma mai dell'immagine grande in alto.
4. Sostituisci le **GIF con video**.
5. Dai a ogni immagine **width e height**, così niente "salta" (layout shift).
6. Usa meno font (nel video: 14 font).
7. Mostra il testo mentre i font caricano.
8. Elimina gli script che non usi.
9. Carica per ultima la chat bubble ("Need help?").
10. Dividi il JavaScript così ogni pagina riceve solo il suo (nel video: `app.js` da 2,1 MB).
11. Carica le liste lunghe poche righe alla volta.
12. Comprimi il codice.
13. Metti in cache ciò che non cambia mai.
14. Metti tutto su una **CDN**.
15. Poi testa su **PageSpeed Insights**: l'elemento più grande sullo schermo deve comparire entro **2,5 secondi** (LCP, "Google's target: 2.5 s or less").
- Da verificare: i tempi del contatore (13 s → 7,3 s → 3,9 s → 2,5 s) sono un'animazione d'esempio, non una misura reale.
- Video: https://www.instagram.com/reel/Dhki4cetslJ/

> [!quote]- Trascrizione
> Hey, Claude, my vibe-coded website takes forever to load. Turn my images into WebP. Shrink them to the size they're shown. Lazy load everything below the fold, but never the big one on top. Swap my GIFs for video. Give every image a width and a height so nothing jumps. Use fewer fonts. Show the text while they load. Delete the scripts I don't use. Load the chat bubble last. Split the JavaScript so each page only gets its own. Load long lists a few rows at a time. Compress the code. Cache whatever never changes. Put it all on a CDN. Then test it on PageSpeed Insights. The biggest thing on screen should show up in two and a half seconds. And make no mistakes.
