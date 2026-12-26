---
evergreen: true
---
1. Add or improve JSON-LD structured data  
So AI tools understand what each page is about.  
  
2. Replace messy divs with semantic HTML  
So agents can read your site structure properly.  
  
3. Create an llms.txt file  
So AI agents know what your site does, who it helps, and which pages matter most.

4. Add a "preferred sources" badge to the website
    This makes it so people can literally have you appear more in AI Overviews, AI Mode, Top Stories, and Google Discover.   
    (1) Google Search Central - Help your readers find your site through preferred sources in Google Search --> (2) Paste the documentation into your favorite AI. It’s gonna tell you exactly what to do. You can customize the look of these buttons --> (3) If enough people click this button, it functions as a global ranking signal - your site does better for everybody.

5. Subdomain just for reviews (brandnamereviews.com)
    Put all of your reviews  on this website, list them all out, write everything, all of the reviews that you would want people to see.  
    When people are doing due diligence on your business, ChatGPT goes to Google, searches your business name and the word reviews. This website comes up, ChatGPT sees all the reviews you shared on your reviews website.    
    Only make sure you link to your reviews site from your own website. You need that link to get it showing on Google so that ChatGPT will find it.

6. FAQ section (optimized !!!)

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC Web]]
- [[SEO best practices]]: badge preferred sources e schema markup
- [[Google Business Profile]]: recensioni e profili aziendali

> [!info] Contenuto duplicato
> Il punto 4 (badge "preferred sources") è identico a quello in [[SEO best practices]].

> [!warning] Da verificare (nota aggiunta da AI)
> Punto 5: "brandnamereviews.com" è un dominio separato, non un sottodominio. Pubblicare recensioni scelte da te su un sito tuo per influenzare le AI può violare le linee guida di Google sulle recensioni autoreferenziali e, in UE, le norme sulle recensioni (direttiva Omnibus). Da valutare con cautela.

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### AEO, GEO e "Search Everywhere Optimization" (video @aclas.io)
La gente chiede direttamente a ChatGPT, Gemini e Perplexity invece di cliccare 10 link: per farsi citare servono due strategie.
- **AEO (Answer Engine Optimization)**: una sezione FAQ che risponde esattamente alle domande dei clienti (es. ristorante: "siete adatti a una cena romantica?", indirizzo preciso, prezzo medio scritto nella pagina). L'AI estrae quelle risposte. Vedi il punto 6 (FAQ) qui sopra.
- **GEO (Generative Engine Optimization)**: articoli aggiornati all'anno in corso con dati reali (es. commercialista: costi del notaio, tempi, errori comuni per aprire una s.r.l.). Perplexity confronta molte fonti e cita quelle utili.
- **Search Everywhere Optimization**: non solo Google, ma essere la risposta migliore ovunque il cliente cerca (AI, social, TikTok).
- Da verificare: il "tool gratuito" di analisi citato a fine video (si ottiene commentando "Geo", nome non mostrato).
- Video: https://www.tiktok.com/@aclas.io/video/7627153513319042322

> [!quote]- Trascrizione
> Il tuo sito esce su Google ma le AI non ti citano mai? Se hai un'attività nel 2026, ecco come farci trovare online ora. Vedi, pensa ora come cerchi le cose. Non vai più su Google dove clicchi i 10 link e leggi tutto. Chiedi direttamente, c'è GPT, Gemini, e ha perplexity e vuoi la risposta in 5 secondi. E questo è il nuovo problema. E si può risolvere con due strategie nel 2026 che sono diventate indispensabili. Soprattutto se hai un'attività. La AIO e la GEO. La AEO è la Answer Engine Optimization. Vedi, se chiedi a Gemini Live qual è il miglior ristorante romantico a Milano Centro, Gemini non ti dà una lista di link. Ti dà una risposta, un nome, una descrizione, un motivo. E perché trova proprio quel ristorante? Perché nel loro sito hanno una sezione Fuck You che risponde esattamente a quella domanda. Siete adatti per una cena romantica? E il motore trova una risposta chiara. Dove si trova il locale? E si trova l'indirizzo preciso. Qual è il prezzo medio? Il dato è direttamente dentro la pagina. La AI legge quelle risposte, le estrae e le usa. La GEO invece è la Generative Engine Optimization. Ad esempio, se hai un commercialista a Milano che segue le startup, allora qualcuno va su Perplexity e chiede come aprire un SRL in Italia nel 2026, costi, tempi e passaggi. E Perplexity non apre un sito solo. Le legge 20 li confronta tutti e costruisce una risposta nuova, scritta da zero, che sintetizza tutto. Ora, se il tuo sito ha un articolo aggiornato a 2026, con i costi reali del notaio, i tempi effettivi, gli errori più comuni, allora Perplexity lo legge e in fondo la risposta scrive La Fronte. Studio Rossi, Milano. E il cliente vede quella citazione e arriva da te, convinto che sei già autorevole. Ultimamente sto parlando con un amico SEO expert e mi ha detto una bella cosa. BDAs, la SEO tradizionale non basta più. C'è però una evoluzione da semplice SEO, Search Engine Optimization, Search Everywhere Optimization. Ovunque. Quindi non puoi più ragionare solo con i motori di ricerca. Perché la gente cerca ovunque. Con le AI, con i social, addirittura con TikTok. Ora, se abbiamo un'attività, non dobbiamo più pensare a come stare solo su Google, ma come divento la miglior risposta ovunque il mio cliente mi stia cercando. Everywhere. E se vuoi vedere come hai messo il tuo brand online oggi, ho un tool gratuito per te che lo analizza in pochissimi secondi. Scrivi Geo qui sotto e ti mando il link diretto. Bye!

%% Sezione aggiunta da AI: video del 2026-12-16 %%
- [[SEO best practices]]: come scrivere il JSON-LD del punto 1 (video @didof.dev)

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### Cloudflare "Search for Agents" (video @dario.fontanel)
Funzione di Cloudflare (in beta) che rende il sito ricercabile dagli agenti AI, invece di costringerli ad aprire le pagine una per una. Simile nello scopo a `llms.txt` (punto 3).
- Richiede un dominio già collegato a Cloudflare.
- Cloudflare trova le pagine tramite sitemap e link (entro certi limiti), crea un indice dei contenuti e aggiunge alle risposte HTML le istruzioni per gli agenti su come fare una ricerca.
- L'agente legge le istruzioni, manda una richiesta e riceve solo i contenuti pertinenti.
- Supporta GET e anche **QUERY**, il nuovo metodo HTTP che manda la ricerca nel corpo della richiesta invece che nell'URL, senza modificare dati sul server.
- Attenzione: indicizza solo contenuti che vuoi rendere ricercabili pubblicamente.
- Guida: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
- Da verificare: limiti e costi della beta.
- Video: https://www.tiktok.com/@dario.fontanel/video/7714835338610396438

> [!quote]- Trascrizione
> Rendi il tuo sito ricercabile da agenti AI con questo tool di Cloudflare. Search for Agents è una nuovissima funzionalità di Cloudflare che permette agli agenti AI di fare ricerche all'interno del tuo sito. Senza questa funzione, infatti, un agente AI per trovare un'informazione doveva aprire tutte le pagine e leggerne il contenuto, andando anche a leggere poi del contenuto che non serve. Con questa opzione attivata, invece, Cloudflare scansiona tutte le pagine del sito, crea poi un indice dei contenuti e aggiunge poi al codice delle pagine delle istruzioni per gli agenti. In questo modo, quando un agente finisce sul tuo sito, può leggere le istruzioni, eseguire una ricerca ed ottenere così i risultati pertinenti, senza dover visitare il sito pagina per pagina. Oltre alle classiche richieste GET, supporta anche Query, il nuovo metodo HTTP che permette di inviare la ricerca nel corpo della richiesta, invece che nell'URL, senza modificare i dati sul server. Se ti interessa una guida per il setup, guarda in descrizione. Grazie.

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### GEO: dalle parole chiave alle domande (video @orazio.timettonline)
La gente non clicca più i link ma fa domande all'AI: un sito fermo alle vecchie parole chiave non è ottimizzato per la GEO. L'AI cerca dati strutturati (vedi punto 1, JSON-LD).
- **Diventa la "fonte zero"**: l'AI cita chi dà risposte definitive e uniche. Niente guide generiche: tabelle, grafici originali, dati freschi, esperienze interattive (es. un tour nel sito).
- **Linguaggio naturale**: non "idraulico Roma" ma "chi è l'idraulico vicino a me che ripara caldaia a condensazione oggi". Metti queste frasi in una sezione FAQ (vedi la sezione AEO qui sopra).
- **Riprova sociale fuori dal sito**: social, forum, giornali. Basta che citino il nome dell'azienda, anche senza link.
- Strumento citato: "TM Presence Analysis" nella sezione "T-Met Lab" del sito del creator, gratis, per vedere come Gemini, Perplexity, ChatGPT leggono il tuo sito.
- Da verificare: indirizzo esatto del sito del tool (la trascrizione dice "www.dottimettorani.com", probabilmente storpiato) e che sia davvero gratuito.
- Video: https://www.tiktok.com/@orazio.timettonline/video/7614441574889458966

> [!quote]- Trascrizione
> Il modo in cui cercavi prima su Google è ufficialmente morto. La gente ormai non clicca più sul link ma fa delle domande e l'intelligenza artificiale risponde. Se il tuo sito web è rimasto alle vecchie parole chiave non è ottimizzato per la Geo. La ID Google non legge le tue belle pagine descrittive, ma cerca dati strutturati. Se il tuo sito web non ha un'architettura tecnica, che spiega ai robot esattamente chi sei, cosa risolvi e cosa fai per il cliente, i siti web che dominano oggi sono quelli che parlano la lingua delle macchine. Ma come sempre cosa devi fare tu? Punto numero uno diventa la fonte zero. Google oggi cita soltanto chi dà risposte definitive e uniche. Smetti di fare guida generica e inizia a creare cibo per intelligenza artificiale. Tabelle generative, grafici originali, inserisci un tour all'interno del tuo sito web, crea un'esperienza per l'utente. La ID ha fame di dati freschi. Se tu gli ridai ti userà come fonte ufficiale. Punto numero due, ottimizza il tutto per linguaggio naturale. La gente ha smesso di scrivere l'idraulico Roma su Google, ma chiede chi è l'idraulico vicino a me che ripara caldaia a condensazione oggi. Se il tuo sito web non contiene queste frasi specifiche e dirette, Google purtroppo non ti troverà mai. Quindi il mio consiglio per te è inserisci subito delle facca all'interno del tuo sito web. Queste sono una calamita per l'intelligenza artificiale. Punto numero tre, la riprova sociale. Google oggi guarda se parlano bene di te anche fuori dal tuo sito web. Social forum, testate giornalistiche. Se il tuo sito dice che sei bravo ma il resto del web tace, Google non si fida e non ti consiglia. E no, non serve più mettere per forza il link, ma basta soltanto il nome della tua azienda. L'intelligenza artificiale, capisce. Se vuoi scoprire come Gemini, Perplexi, Dicato, GBT, tutte le intelligenze artificiali vedono realmente il tuo sito web, puoi andare su www.dottimettorani.com nella sezione T-Met Lab ed eseguire una TM Presence Analisi. Da lì potrai vedere con gli occhi dell'intelligenza artificiale come vede e che cosa capisce di te e del tuo sito web l'intelligenza artificiale. E questo per te sarà totalmente gratis, te lo regaliamo noi. Il tuo sito web è pronto all'era della geo oppure ancora bloccato nel passato? Per ulteriori aggiornamenti su mondo Google e siti web, seguimi.

%% Sezione aggiunta da AI: post del 2026-12-17 %%
- Ramo "AI search" della mappa SEO di @lawrenceaiseo (crawler AI senza JavaScript, dove l'AI legge nella pagina, niente markup speciale): in [[SEO best practices]]

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Sito "nome azienda + reviews" (video @edward.builds)
È la fonte del punto 5 qui sopra: il testo del punto è la descrizione del video, parola per parola.
- Compra il dominio `<nomeazienda>reviews` e mettici tutte le recensioni che vuoi far vedere.
- Quando qualcuno fa due diligence, ChatGPT cerca su Google "<nome azienda> reviews" e trova quel sito.
- Linka il sito delle recensioni dal tuo sito principale, altrimenti Google non lo mostra e ChatGPT non lo trova.
- Da verificare: vedi l'avviso sul punto 5 (recensioni autoreferenziali, direttiva Omnibus).
- Video: https://www.instagram.com/reel/DYYgTGDPBrB/

> [!quote]- Trascrizione
> If you have any type of business, buy a domain name, your business name plus the word reviews, your business name reviews. Put all of your reviews on this website. List them all out, write everything, all of the reviews that you would want people to see. When people are doing due diligence on your business, ChatGPT goes to Google, searches your business name and the word reviews. This website comes up, ChatGPT sees all the reviews you shared on your reviews website. This is something that people are doing right now. Only make sure you link to your review site from your own website. You need that link to get it showing on Google so that ChatGPT will find it.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Badge "Add to Preferred Sources" (video @edward.builds)
È la fonte del punto 4 qui sopra (e della riga uguale in [[SEO best practices]]): il testo del punto è la descrizione del video.
- Il bottone a schermo si chiama "Add to Preferred Sources" (con il logo di Google).
- Fa comparire di più il sito in AI Overviews, AI Mode, Top Stories e Google Discover per chi lo aggiunge.
- Come si fa: prendi la pagina di Google Search Central "Help your readers find your site through preferred sources in Google Search", incollala nella tua AI e segui le istruzioni. All'autore sono bastati 5 minuti; l'aspetto del bottone si può personalizzare.
- A schermo un titolo di Search Engine Journal: "Google's Preferred Sources Is Now A Global SEO Signal".
- Da verificare: che sia davvero un segnale di ranking globale (per tutti gli utenti) e non solo per chi aggiunge il sito.
- Video: https://www.instagram.com/reel/DceiK3UM9aI/

> [!quote]- Trascrizione
> What is something in SEO nobody knows to do? Add a preferred sources badge to your website. This makes it so people can literally have you appear more in AI overviews, AI mode, top stories, Google discover. It is a new feature from Google that everybody is sleeping on. It's super, super easy to add to a website. You can take the documentation, paste the documentation into your favorite AI. It's going to tell you exactly what to do. I did this in five minutes. It's so easy and you can customize the look of these buttons. And if enough people click this button, it functions as a global ranking signal. Your site does better for everybody.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
- Parere contrario sul punto 3 (`llms.txt` in fascia F, "tempo perso"): [[SEO best practices#Tier list delle tattiche SEO 2026 (video @seo.with.advik)]]

### 3 prompt per un sito pronto per gli agenti AI: la fonte (video @peterstewiestartup)
I punti 1-3 in cima alla nota sono la descrizione di questo video. Cosa aggiunge:
- **Prompt 1**: chiedi al tuo tool di coding AI di aggiungere o migliorare il blocco **JSON-LD** su ogni pagina importante ("un cartellino col nome per i robot").
- **Prompt 2**: sostituire i `div` disordinati con **HTML semantico**: `article` per gli articoli, `nav` per la navigazione. "Gli agenti leggono la struttura, non solo le parole."
- **Prompt 3**: creare un file di testo `llms.txt` nella root: cosa fa il sito, per chi è, quali pagine contano. Non è uno standard ufficiale, ma molti siti lo usano.
- Il video stesso dice che non garantisce di essere raccomandati dalle AI; i prompt completi sono solo su commento "OPTIMIZE".
- Video: https://www.instagram.com/reel/DX-WB67CDiG/

> [!quote]- Trascrizione
> Yo, the internet was built for humans, but soon most visitors to your site won't be people. They'll be AI agents. And if your site isn't ready for them, AI tools won't understand it. Site it or recommend it. Here are three prompts to fix that. Prompt one. Ask your AI coding tool to add or improve the JSON-LD block on every important page. This helps AI agents understand exactly what each page is about. So basically, you're giving your website a name tag for robots. Exactly. The clearer your structured data is, the easier it is for AI systems to understand your site and potentially recommend it in answers. Prompt two. Tell your coding tool to replace messy divs with proper semantic HTML. If it's an article, use the article tag. If it's navigation, use nav. AI agents read structure, not just words. Okay, so clean structure makes the site easier for AI to read? Exactly. Better structure means better understanding. And better understanding means a better chance your site gets cited or recommended. Prompt three. Create a plain text file called llms.txt in your root directory. It tells AI agents what your site does, who it's for, and which pages matter most. Is that even official? Not officially, but tons of serious websites already use it. Think of it like a map for AI agents crawling your site. So if I want ChatGPT, Claude, Perplexity, and other AI tools to understand and recommend my site, I need to make it agent-readable? Exactly. That's three prompts to make your site AI agent-ready. Comment, optimize, and I'll DM you all three. Follow so you don't miss the next one. Thank you.

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal video (@orazio.timettonline)
Per la sezione "GEO: dalle parole chiave alle domande" qui sopra.
- Il sito del creator, letto nella barra degli indirizzi, è **timettonline.com**: risolve il dubbio sull'indirizzo ("dottimettorani.com" nella trascrizione era storpiato).
- Sullo stesso sito c'è la scheda **TM-Analisi**: "Un'intelligenza artificiale spia la concorrenza per te: analizza nuovi post social, campagne pubblicitarie attive, articoli blog, lanci prodotti e strategie in tempo reale. Ricevi un report PDF con le loro mosse recenti e raccomandazioni precise su come…" (il resto è coperto dai sottotitoli). Quindi è un monitoraggio dei concorrenti, non il test di presenza sulle AI.
- Sotto si vede solo il titolo della scheda **TM-Presence** (lo strumento citato a voce); la sua descrizione non è nei fotogrammi.
- Video: https://www.tiktok.com/@orazio.timettonline/video/7614441574889458966

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal video (@aclas.io)
Per la sezione "AEO, GEO e Search Everywhere Optimization" qui sopra. Come esempio di FAQ che l'AI riesce a leggere, il video mostra la pagina del **Biscotto di San Pellegrino Bigio** (sito bigio.info). Ogni domanda è un titolo, con sotto una risposta breve e concreta:
- "Dove posso acquistare il Biscotto di San Pellegrino Bigio": in pasticceria, nei negozi e supermercati di Bergamo e provincia, più la sezione "Rivenditori" del sito.
- "Quali sono gli ingredienti principali del Biscotto Bigio": dati precisi (ogni frollino pesa circa 11 g, circa 48 kcal) e la lista degli ingredienti.
- "Qual è la storia del Biscotto di San Pellegrino Bigio": la storia del marchio in un paragrafo.
- Le risposte sono tagliate a destra nell'inquadratura: si leggono solo in parte.
- Video: https://www.tiktok.com/@aclas.io/video/7627153513319042322

%% Sezione aggiunta da AI: video del 2026-12-22 %%
### SEO vs AEO vs GEO in un'immagine (video @qa_map)
Stessa domanda ("best marketing agency in London"), tre modi di farsi trovare. Utile come schema da mostrare a un cliente:
- **SEO** (Search Engine Optimization), "you're in the list": sei tra i link di Google.
- **AEO** (Answer Engine Optimization), "you get the answer": sei nominato nell'AI Overview di Google, con la scheda del sito.
- **GEO** (Generative Engine Optimization), "AI mentions you": un assistente (nell'esempio Claude) ti raccomanda per nome, con stelle e link al sito.
- Niente consigli pratici nel video: per il "come" vedi le sezioni AEO e GEO qui sopra.
- Video: https://www.instagram.com/reel/DhGSgq3SItq/

> [!quote]- Trascrizione
> Intro Intro Intro Intro Intro Intro
>
> (Il video è senza parlato: è un'animazione con tre colonne SEO, AEO, GEO. Descrizione: "SEO gets you listed. AEO gets you answered. GEO gets you recommended by AI.")
