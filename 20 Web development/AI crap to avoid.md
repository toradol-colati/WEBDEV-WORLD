---
evergreen: true
---
- harsh gradients
- lucide icons
- pure white background
- rainbow coloring
- drop shadows
- 3 feature cards in a row
- emojis
- liquid glass
- em dashes
- inter/geist/space grotesk
- colored left stripe
- bento grids
- terminal window
- "it's not x, it's y"
- checkmark bullets
- 3 pricing tiers
- no real product demos
- soft corner radius
- purple and black palette
- no skeleton loaders
- radial orbs
- dot grids
- sparkle icons
- animated arrows
- no TOS
- no privacy policy
- hover animations
- neon colors
- basic pastel colors 

- n+1 queries  --> use a join
- missing indexes  --> add an index
- SELECT *  --> where + limit
- no pagination  --> page it
- blocking main threads. --> async + workers

## do this instead:
- Skeleton Loaders: Replace generic loading spinners with animated gray placeholder boxes that mimic your UI layout to drastically reduce perceived load times.  
* Aggressive Caching: Cache fetched data locally so returning to pages or reloading doesn't trigger redundant network requests and slow down your app.  
* Optimistic Rendering: Instantly update the UI on user actions (like toggling a button or submitting a form) before the server response confirms it, making the app feel instantaneous.  
* Helpful Tooltips: Attach clean hover tooltips to all icon-only buttons so users aren't left guessing what cryptic symbols actually do.  
* Seamless State Sync: Combine these patterns to eliminate layout shifts, flashing loaders, and sluggish responsiveness, giving your app a truly legitimate finish.

- "strong logo location" (top-left instead of top-center)
- "provide hierarchy"
- "don't use placeholder as label"
- "primary CTA should always standout"
- "don't use letter spacing unnecessarily"
- "error messages attached to the specific place it belongs" (rather than consensing them at the bottom)
- "card prices instead of radio buttons"

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC Web]]
- [[some designs]]: catalogo degli stili visivi
- [[palettes]]: palette alternative al viola/nero
- [[design with AI]]: strumenti per un design meno generico
- [[on backend]]: N+1, indici, SELECT *, paginazione
- [[speed-up the website]]: stesse tecniche di performance
- [[privacy policy]]: "no privacy policy"
- [[terms and conditions]]: "no TOS"
- [[selling]]: prezzi a card e piani tariffari

> [!warning] Da verificare (nota aggiunta da AI)
> La nota mescola tre cose diverse: estetica tipica dei siti fatti con AI, errori di database e regole UX. Alcune voci sono gusti personali dell'autore del reel (hover animations, drop shadows, soft corner radius) e contraddicono strumenti salvati in [[design with AI]] (Lottie, gsap, transitions.dev).

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### Checklist legale prima di pubblicare un sito fatto con l'AI (video @datapizza)
L'AI scrive quello che le chiedi, non quello che chiede la legge. Questa lista serve a chiederle le cose giuste. Vedi anche [[GDPR e cookie]], [[privacy policy]], [[Google Analytics]].
1. **Font in casa**: Claude Code spesso carica i font dai server di Google, e così l'IP di ogni visitatore finisce a Google senza consenso. Chiedi all'AI di scaricare i font e servirli dal tuo dominio. Stessa cosa per mappe e video incorporati: farli partire solo dopo un clic o dopo il consenso.
2. **Privacy policy tua, non copiata**: chi sei, quali dati raccogli, perché, per quanto tempo li tieni, come l'utente può chiederne la cancellazione.
3. **Banner dei cookie fatto bene**: analytics, pixel e tracciamento partono solo dopo il "sì"; il banner si deve poter chiudere con la X senza accettare, e allora restano solo i cookie tecnici.
4. **Partita IVA in homepage** se il sito è di un'attività, anche se online non vendi niente (il footer va bene).
5. **Form leggeri**: nel modulo di contatto chiedi solo i dati che ti servono davvero.
6. **Controllo finale**: chiedi all'AI di elencare tutte le richieste che la pagina fa verso altri domini prima del consenso; tutto quello che compare va tolto o messo dietro al banner. A mano: sito in incognito, F12, tab "Network", ricarica la pagina.

Prompt da usare prima di pubblicare:
```
Elencami tutte le richieste che questa pagina fa verso altri domini prima che l'utente accetti i cookie.
```

- Da verificare: la sentenza del tribunale di Monaco del 2022 sui Google Fonts (nella trascrizione l'importo è detto sia 100 sia 200 euro); la sanzione di 250-2000 euro per la partita IVA mancante. Il video stesso dice che non è una consulenza legale.
- Video: https://www.tiktok.com/@datapizza/video/7716636621126241558

> [!quote]- Trascrizione
> Hai fatto il sito con l'AI. Funziona, è bello, sei pronto a metterlo online. Peccato che probabilmente stia già violando la legge. In che senso? Beh, i problemi sono sostanzialmente quattro. Il primo riguarda i font. CloudCode spesso li carica direttamente dai server di Google, e così l'indirizzo IP di ogni visitatore finisce a Google senza che nessuno l'abbia autorizzato. Nel 2022 un tribunale di Monaco ha condannato un sito a pagare 100 euro di danni e un visitatore proprio per questo. E attenzione, 200 euro erano per una sola persona, e con il GDPR in teoria ogni visitatore può chiederli. Se il tuo sito l'ha scritto CloudCode, è facile che quel problema ce l'abbia anche tu. Perché l'AI scrive quello che le chiedi tu, non quello che chiede la legge. La soluzione è semplice, chiedi a CloudCode di scaricare i font e di caricarli dal tuo sito. Il secondo problema è la privacy policy. Se manca o l'hai copiata da un altro sito, non descrivi i dati che raccogli tu. E il GDPR mette questa violazione nella fascia di sanzioni più alta. Poi c'è il banner dei cookie. Se Google Analytics parte appena si apre la pagina, prima che l'utente accetti, stai raccogliendo dati senza consenso. Per il garante della privacy, i cookie non tecnici si attivano solo dopo il sì, e il banner si deve poter chiudere senza accettare. Infine c'è la partita IVA. Sul sito di un'attività deve stare sempre in on-page, anche se online non vendi niente. Se manca, la sanzione va da 250 a 2000 euro. Prima di pubblicare, chiedi a CloudCode di elencarti tutte le richieste che quella pagina fa verso altri domini prima che l'utente accetti i cookie. Tutto quello che compare nella lista va tolto oppure messo dietro al consenso. Salva questo video per il prossimo sito che lanci.

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### 5 motivi per cui un'app vibe-coded è lenta in produzione (video @bytefeed6)
Probabilmente è la fonte della lista "n+1 queries ... blocking main threads" qui sopra. L'AI scrive codice che funziona, non codice veloce.
1. **N+1 query**: ciclo su 100 utenti e prendo i post di ognuno = 101 query. Usa una join o raggruppa gli ID in una sola query.
2. **Indici mancanti**: un milione di righe senza indice su `email` = ogni login scansiona tutta la tabella. Una riga di SQL per aggiungere l'indice.
3. **`SELECT *`**: volevi un utente e ne carichi 10.000. Usa `WHERE` e `LIMIT`, chiedi solo quello che serve.
4. **Niente paginazione**: l'API restituisce 50.000 righe e il browser muore. 20 alla volta.
5. **Main thread bloccato**: JavaScript è single-thread; il lavoro pesante va in funzioni async o Web Worker.
- Regola finale: prima fai il profiling, poi ottimizzi, poi pubblichi. Vedi anche [[speed-up the website]] e [[Database]].
- Da verificare: i numeri del video (12 secondi, "mille volte più veloce") sono esempi, non misure.
- Video: https://www.tiktok.com/@bytefeed6/video/7632860977616129310

> [!quote]- Trascrizione
> Your vibe-coded app works. Demo was great. Then it hit production. And now it takes 12 seconds to load. What happened? AI writes code that runs. It does not write code that runs fast. Here are the five reasons your app is slow. Number one. N plus one queries. Loop over 100 users. Fetch each user's posts. That's 101 database queries. For one page load. Use a join. Batch the IDs. One query. Number two. Missing indexes. A million rows. No index on email. Every login scans the entire table. Add an index. One line of SQL. A thousand times faster. Number three. Select star. You wanted one user. You loaded 10,000 into memory. Use a where clause. Use limit. Ask for what you actually need. Number four. No pagination. Your API returns 50,000 rows. The browser tries to render all of them. Tab dies. Page it. 20 at a time. Number five. Blocking the main thread. JavaScript is single-threaded. Heavy work freezes the UI. Spinning beach ball. Angry users. Move it off. Async functions. Web workers. Anything but the main thread. Working code is the floor. Fast code is the goal. Profile first. Then optimize. Then ship. Make it work. Make it fast. Shift.

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### Iceberg: vibe coding vs app in produzione (video @jeffmacai)
Il video è solo un'immagine: sopra l'acqua gli strumenti di vibe coding (Lovable, Claude, ChatGPT...), sotto tutto quello che serve a un'app vera. Utile come checklist di cose che l'AI non fa da sola. Elenco a schermo:
- Infrastruttura: Kubernetes, Docker, S3, FTP, Cloud, Serverless, Lambda, containerizzazione, staging, deployments, CI/CD (vedi [[Git e CI-CD]])
- Dati: database, DynamoDB, database embedded, sharding, partitioning, caching
- Comunicazione: WebSocket, RPC, SQS, Kafka/RabbitMQ, long/short polling, proxy, load balancer
- Affidabilità e sicurezza: firewall, encryption, rate limiting, error logging, availability, throughput, QPS, ottimizzazione
- Lavoro in team: git/GitHub, cherry pick
- Altro a schermo: TensorFlow, PyCharm
- Video: https://www.tiktok.com/@jeffmacai/video/7635386972801862919

> [!quote]- Trascrizione
> What vibe coding means to you and what vibe coding means to people who are successful. Stop being an ignorant dick. If it was as easy as everyone says it is on social media, we all would be solo billionaires.

%% Sezione aggiunta da AI: video del 2026-10-20 %%
### N+1 query spiegate bene (video @minutelet, n. 2 di "10 cose che rompono la tua app a 1.000 utenti")
- Se l'app è lenta non serve un database più grande: spesso è una N+1 query, cioè 1 query per la lista + 1 query per ogni riga.
- Esempio: pagina ordini con 500 ordini e il nome del cliente chiesto ordine per ordine = 501 viaggi al database. Se il DB è in un'altra città e ogni viaggio costa 20 ms, la pagina impiega 10 secondi. In locale, con 10 ordini di test, non te ne accorgi.
- Fix: un solo viaggio, una query con join (ordini e clienti insieme).
- Prompt da dare all'AI: "find every N plus 1 query in my app, and fix it with a join".
- Video: https://www.instagram.com/reel/DeukQOYseNV/

> [!quote]- Trascrizione
> Your app isn't ready for 1,000 users. Here are 10 things that will expose it. Number 2. N plus 1 queries. Your app got slow, so you upgraded your database. It's still slow. You don't need a bigger database. You have an N plus 1 query. By N plus 1, I mean one query to get a list, and then one more query for every row in that list. Your orders page asks the database for 500 orders. One query. Then, for each customer's name, the code asks the database again, once per order. One query for the list, plus 500 for the names. 501 trips to your database. For one page. It's like driving to the store for every item on your grocery list. 500 items, 500 trips. The store is fast. The driving is what's killing you. On your laptop, with 10 test orders, nobody notices. In production, you have 500 orders, and your database is in another city. Every trip costs 20 milliseconds. Your page takes 10 seconds. The fix is one trip. One query with a join. By join, I mean asking for orders and customers together, so the database sends back one list, names included. So, ask your AI, find every N plus 1 query in my app, and fix it with a join. Because your app isn't slow because your database is small. It's slow because it keeps driving to the store. Number three is next. The bug your customers found before you did.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 5 ritocchi per far sembrare professionale un'app vibe-coded (video @phineas.ferb.tech)
È la fonte della lista "do this instead" più sopra (skeleton loader, caching, optimistic rendering, tooltip).
- **Skeleton loader** al posto degli spinner: barre grigie che mostrano il layout prima che arrivino i dati.
- **Caching**: i dati si caricano una volta e restano, invece di ricaricare ogni pagina.
- **Optimistic rendering**: se un'azione riesce quasi sempre (circa il 99%), aggiorna subito l'interfaccia e conferma col server in background.
- **Tooltip** sui pulsanti con sola icona.
- Insieme fanno il "professional polish": piccoli dettagli che si sommano in un'app di cui la gente si fida. Vedi anche [[speed-up the website]].
- Video: https://www.instagram.com/reel/Dd9cFBzNmOB/

> [!quote]- Trascrizione
> Ferb, your vibe-coded app looks like a hackathon project. Here are five things that make it feel professional. It works, mostly. What do I need to fix? First, use skeleton loaders. Stop with the loading spinners. Use grey placeholder bars. It's what real apps do to show the layout before data arrives. Okay, what's next? Second, implement caching. If your app reloads every page, it feels like dial-up. Cache your data so it loads once and stays. Third, optimistic rendering. If a button action works 99% of the time, update the UI instantly. Don't make users wait for the server. And the last two. Add tooltips for icon buttons so users actually know what they're clicking on. And combine all these to stop your app from embarrassing you. Five changes and it's legit. Exactly. Comment app for the full guide straight to your DMS.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### 30 motivi per cui il tuo sito sembra fatto con l'AI (video @aj.on.ai)
Fonte della lista in cima alla nota ("harsh gradients … basic pastel colors"). Il titolo a schermo dice di darla a Claude o ChatGPT come checklist.
- Unica voce del video che manca nella lista: **fake testimonials** (testimonianze finte).
- Nell'audio "loose side icons" sono le Lucide icons e "radio orbs" sono i radial orbs.
- L'autore dice di averle spiegate in fretta; versione lunga solo su richiesta in DM.
- Da verificare: come già scritto sopra, diverse voci sono gusti personali (hover animations, drop shadows, soft corner radius, font Inter/Geist).
- Video: https://www.instagram.com/reel/DcEJDHBTyPY/

> [!quote]- Trascrizione
> Harsh gradients, loose side icons, pure white background, rainbow coloring, drop shadow on everything, three feature cards in a row, emojis, liquid glass, m-dashes, using inter, geist, or space grotesque fonts, this colored stripe, fake testimonials, bento grids, terminal window, it's not X, it's Y, checkmark bullets, three pricing tiers, no real product demos, soft corner radius, purple and black, no skeleton loaders, radio orbs, dot grids, sparkle icons, animated arrows, no TOS, no privacy policy, hover animations for everything, neon colors, and basic pastel colors. Drop a follow if this helped.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Checklist prima di mettere online un'app vibe-coded (video @technerd_stewie)
Da ripetere prima di ogni lancio. Parte legale e sicurezza si sovrappongono alla checklist di @datapizza qui sopra e a [[other basic concepts]].
1. **Legale**: privacy policy, termini e condizioni, banner dei cookie (soprattutto se ti rivolgi all'UE). Vedi [[privacy policy]], [[terms and conditions]], [[GDPR e cookie]].
2. **Marketing e notifiche**: se raccogli email, l'utente deve dare il consenso (opt-in), non darlo per scontato.
3. **Auth e sicurezza**: prova registrazione, login, verifica email, reset password; rate limiting contro il brute force (quasi tutti lo saltano).
4. **Form**: prova ogni form e ogni invio del sito, cliccandoli tutti.
5. **Pagamenti**: prova tutto il flusso, anche i pagamenti falliti; upgrade, downgrade e disdetta dell'abbonamento devono funzionare.
6. **SEO**: invia il sito a Google Search Console e controlla le basi SEO di sito, landing page e blog; una SPA React potrebbe non essere letta dai motori di ricerca. Vedi [[Google Search Console]], [[SEO best practices]].
7. **Supporto**: un'email di contatto (provala) e, bonus, un pulsante per segnalare bug nella dashboard: all'inizio il feedback è tutto.
- Da verificare: la checklist completa è solo su commento "LIST"; nei frame si vedono solo le voci "Signup / login flow tested", "Payment flow (success + fail)" e "Subscription lifecycle: Upgrade".
- Video: https://www.instagram.com/reel/DX9P--EDFez/

> [!quote]- Trascrizione
> Peter, I just finished vibe-coding my app, but how do I make sure it does not completely break the moment real users start using it? Easy, little guy. Run through this checklist. Legal first, privacy policy, terms and conditions, and cookie consent, especially if you are targeting EU users. Legal sorted? What about the actual app? Off and security. Test sign-up, log-in, email verification, password reset, and off. And make sure you have rate-limiting in place to block brute-force attacks. Most vibe-coders definitely skip rate-limiting. What about payments? Test the full payment flow including failed payments, and make sure subscription upgrade, downgrade, and cancel all actually work. And marketing? Submit your site to Google Search Console, and check your SEO basics. Website, landing pages, blogs, make sure all of it is actually optimized. Last one? Add a contact email and a bug report option so users can actually reach you when something breaks. Comment list, and I'll send you the full checklist.

%% Sezione aggiunta da AI: ripasso del 2026-12-19 %%
### Dettagli in più dal video (@aj.on.ai)
Riferito ai "30 motivi per cui il tuo sito sembra fatto con l'AI". Accanto alla lista il video mostra piccoli esempi di ciascun difetto:
- **Rainbow coloring**: una griglia di card "Every color. All at once." con ogni card di un colore diverso (rosa, arancio, giallo, verde, azzurro, viola).
- **Colored left stripe**: box "Good to know" con callout "Pro tip", "Note" e "Heads up", ognuno con una striscia colorata a sinistra.
- **Soft corner radius**: esempio "Soft everything", border-radius da 24px "on literally every element" (riquadri da 24px, 34px, 46px e bottoni "Rounded" / "Rounder").
- **Hover animations**: esempio "Try hovering anything": ogni singolo elemento risponde all'hover con un transform tipo `translateY(...)` e `scale(1.05)`.
- Sul video il titolo completo è "30 reasons your site looks vibecoded (give this to claude/chatgpt)", con le voci numerate nello stesso ordine della lista in cima alla nota.
- Video: https://www.instagram.com/reel/DcEJDHBTyPY/

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal video (@minutelet)
Riferito alla sezione "N+1 query spiegate bene" sopra. Il codice sbagliato mostrato a schermo (file `orders-page.ts`):

```ts
const orders = await db.query(
  "SELECT * FROM orders")

for (const order of orders) {
  order.name = await db.query(
    "SELECT name FROM customers",
    order.customerId)
}
```

- Il ciclo `for` fa una query per ogni ordine: il contatore a schermo sale a 223 query mentre gira; il cronometro della "orders page" segna 1.4s già all'inizio.
- Il fix (una sola query con join tra `orders` e `customers`) è solo detto a voce, il codice corretto non si vede.
- Video: https://www.instagram.com/reel/DeukQOYseNV/

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Testo completo delle slide (@twebmaster.ro)
Probabilmente è la fonte della lista "strong logo location ... card prices instead of radio buttons" in cima alla nota. Il carosello è "Do's and Dont's of UI Design, Part-6" di Vamshi (@uxwithvamshi), ripubblicato da @twebmaster.ro. Ogni slide ha solo un titolo e due bozzetti, Don't a sinistra e Do a destra; manca la slide 9, che in cima non c'è.
1. Copertina: due liste di prodotti con i bottoni "Try" e "Buy". Don't: Try e Buy uguali (tutti e due pieni, o tutti e due vuoti). Do: Buy pieno e Try a contorno, oppure solo testo.
2. **Strong Logo Location**. Don't: logo al centro sopra il menu. Do: logo in alto a sinistra, menu sulla stessa riga.
3. **Provide Hierarchy**. Don't: modulo "Account Info" con tutti i campi in fila (First Name, Last Name, Email, Current Password, Enter New Password, Re-Enter New Password). Do: gli stessi campi divisi in due gruppi con titolo, "Personal Information" e "Change Password".
4. **Don't use Placeholder as Label**. Don't: campo con dentro solo "Enter Email". Do: etichetta "Email" sopra il campo ed esempio `example@gmail.com` dentro.
5. **Primary CTA should always stand out**: stessi bozzetti della copertina.
6. **Don't use Letter Spacing unnecessarily**: lo stesso paragrafo "UI Design / Lorem Ipsum..." con le lettere spaziate (Don't) e con la spaziatura normale (Do).
7. **Error Messages**. Don't: tutti i messaggi di errore in fondo, sotto il bottone. Do: ogni errore sotto il suo campo.
8. **Radio button VS Card**. Esempio "Macbook": 256GB $1,299, 512GB $1,499, 1TB $1,899, 2TB $2,299. Don't: lista di radio button. Do: quattro card cliccabili, con quella scelta (1TB) evidenziata da un bordo.
9. **Email Address**. Don't: campo email spezzato in due ("Address" @ "mail.com"). Do: un solo campo "Email" (esempio `Jhon@mail.com`).
- Post: https://www.tiktok.com/@twebmaster.ro/video/7617414336495013142

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal video (@bytefeed6)
Per la sezione "5 motivi per cui un'app vibe-coded è lenta in produzione" qui sopra. Il video è un'animazione intitolata "Why your vibe coded app is slow", con la lista "5 SLOWNESS SINS": N+1 queries, missing indexes, SELECT *, no pagination, blocking main thread.
- **Indice mancante**, la query lenta a schermo: `SELECT * FROM users WHERE email = ?` su una tabella `users` da 1 milione di righe. Il contatore "rows scanned" sale durante l'animazione (nel fotogramma è a 324K) per trovare un solo utente.
- **WHERE + LIMIT**, la query giusta a schermo: `SELECT name, email FROM users WHERE id = 42 LIMIT 1`. Risposta: 1 riga, 200 byte ("user 42: Alice, alice@x.com").
- **Async + workers**: il main thread resta libero ("responsive!") e il lavoro pesante viene diviso in chunk su Worker 1, 2 e 3.
- Video: https://www.tiktok.com/@bytefeed6/video/7632860977616129310

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal video (@datapizza)
Riferito alla checklist legale prima di pubblicare (font, privacy policy, banner cookie, partita IVA).
- I 4 problemi a schermo, in ordine: 01 Font, 02 Privacy policy, 03 Banner cookie, 04 Partita IVA.
- Google Fonts: la grafica a schermo dice "**100 € × ogni visitatore**", quindi l'importo della sentenza di Monaco è 100 euro a persona (nella trascrizione compare anche "200", probabilmente un errore di pronuncia).
- Partita IVA mancante in homepage: a schermo la fonte è "Sanzione amministrativa · **art. 11, c. 1, D.Lgs. 471/1997**", da 250 a 2.000 €.
- Video: https://www.tiktok.com/@datapizza/video/7716636621126241558

%% Sezione aggiunta da AI: video del 2026-12-23 %%
- 10 cose che un utente normale fa e che rompono un'app vibe-coded (doppio tap su "paga", foto HEIC da iPhone, niente "elimina account"...): [[Testing#10 modi in cui un utente normale rompe un'app vibe-coded (video @ryannaghib)]]

%% Sezione aggiunta da AI: video del 2026-12-29 %%
### 16 prompt per rendere un'app vibe-coded pronta per la produzione (video @tokens.per.second)
Sedici prompt da dare a Claude **uno alla volta**: se li incolli tutti insieme non riesci a controllare cosa ha cambiato. Divisi in quattro gruppi (testo esatto dalla didascalia):
- **Make it fast** (vedi [[speed-up the website]])
  1. Find my slowest database queries and add the right indexes
  2. Cache the pages that rarely change
  3. Compress my images and serve a smaller size on phones
  4. Load long lists page by page
- **Make it safe** (vedi [[prompts for cybersecurity]], [[other basic concepts]])
  5. Move every API key to the server, so none are left in the frontend code
  6. Check on the server that a user owns a record before you show it or change it
  7. Limit login attempts
  8. Validate every input on the server
- **Survive real users**
  9. Add an idempotency key, so a double tap on pay charges once
  10. Send emails from a background job
  11. Put a timeout on every call to an outside API
  12. Retry failed calls, wait longer each time, then stop
- **Let me sleep**
  13. Back up the database every night and test that the restore works (vedi [[make backups]])
  14. Write tests for sign-up and payment (vedi [[Testing]])
  15. Alert me when errors jump
  16. Give me one command that rolls back to the last version
- Se non hai tempo per tutti, l'autore parte da **5, 6 e 13**: una chiave trapelata o un database perso non si possono rimediare.
- Nel video ogni prompt ha una schermata con titolo (es. "Hide your API keys", "Emails in background", "Roll back") e numero su 16.
- Video: https://www.instagram.com/reel/DhdafA-yVo-/

> [!quote]- Trascrizione
> Make your Vibe Coded app production ready! 16 prompts. And the last one saves you at 2 a.m. First, make it fast. Add indexes for my slowest queries so the database stops reading every row. Cache the pages that rarely change so they open right away. Compress my images so phones don't wait. Load long lists page by page, not all at once. Now, make it safe. Move my API keys to the server so nobody can copy them from the browser. Check who owns every record so users can't open each other's data. Limit login attempts so bots can't keep guessing. Check every input on the server because the browser can be faked. Now, make it survive real users. Charge once, even if they tap pay twice. Send emails in the background so nobody waits. Put a timeout on every outside API so one slow service can't freeze you. Retry failed calls and wait a bit longer each time. And now, make it let you sleep. Back up the database every night and test the restore. Write tests for signup and payment. Alert me when errors jump. And 16, roll back to the last version with one command. 2 a.m. Broken deploy. One line. Back to bed. All 16 are in the caption. Which one is your app missing? Comment the number and send this to a friend who vibe codes.
