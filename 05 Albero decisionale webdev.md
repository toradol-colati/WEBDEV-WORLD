---
autore: ai
stato: non-verificato
evergreen: true
creata: 2026-12-27
---
# Albero decisionale webdev

Scopo: partire dalla richiesta di un cliente e arrivare il prima possibile a un prodotto di qualità, riusando gli stessi pezzi per il maggior numero di clienti. Il tronco sono le tue cinque voci. Qui si decide **cosa** costruire; **come** costruirlo passo per passo sta in [[04 Guida generale webdev]].

> [!tip] Versione da usare con il cliente
> La stessa cosa esiste come pagina interattiva: rispondi alle domande, i rami inutili spariscono e alla fine copi la scheda progetto per Claude Code. [Apri la pagina](https://claude.ai/artifact/6buCQNxdEcHrGmLF9616bs).

**Segni.** `◇` = aggiunta di Claude che nel vault non c'è, \[da verificare\] prima di fidarsi. "Verificato il" = controllato online in quella data, fonti in fondo. Un collegamento porta alla nota da cui viene la scelta.

## Come lo esegue Claude Code
```
1. Leggi la richiesta del cliente. Cerca da solo sito, scheda Google e social:
   compila tutte le risposte che riesci e segna quelle dedotte.
2. Settore già in tabella ("Partenze pronte")? Parti da quelle risposte.
3. Percorri i rami 0 → 5 in ordine. Apri un nodo solo se la sua condizione è vera.
   Chiedi solo ciò che non sai, al massimo 5 domande, tutte insieme.
4. Controlla l'elenco "Combinazioni da evitare".
5. Scrivi docs/SCHEDA-PROGETTO.md: risposte, base, moduli, pagine,
   evergreen accesi con casella da spuntare, cosa resta per la versione 2.
6. FERMATI: la persona approva scheda e direzione grafica (approvazione 1 di 2).
7. Copia la base, monta i moduli, poi costruisci solo ciò che è unico di questo cliente.
8. Esegui i controlli del ramo 5. Un controllo rosso blocca la pubblicazione.
9. FERMATI: la persona prova l'anteprima e approva la pubblicazione (approvazione 2 di 2).
10. Riporta nella base o nel modulo ciò che è venuto meglio.
```

## L'albero in un'occhiata
```mermaid
flowchart TD
  C["Richiesta del cliente"] --> R1{"1 Che risultato vuole?"}
  R1 -->|"farsi trovare, vendere,<br/>abbonamento, contenuti"| P["Pagine pubbliche"]
  R1 -->|"gestire, vedere i numeri"| G{"Esiste già un prodotto<br/>che fa l'80%?"}
  R1 -->|"automatizzare"| A["Gira da solo"]
  R1 -->|"logo, video, 3D, slide"| M["Solo ramo 4"]
  G -->|sì| GP["Si configura quello"]
  G -->|no| W["Webapp"]
  P --> D{"2 Servono notifiche ogni giorno,<br/>uso senza rete o sensori?"}
  W --> D
  D -->|no| WEB["Browser o PWA"]
  D -->|sì| ST{"Quanti clienti?"}
  ST -->|uno| ST1["App a nome del cliente"]
  ST -->|tanti| ST2["Un'app sola,<br/>si sceglie l'attività"]
  WEB --> F{"3 Senza questa funzione<br/>l'azione principale avviene?"}
  ST1 --> F
  ST2 --> F
  A --> F
  GP --> E
  F -->|sì| V2["Versione 2"]
  F -->|no| V1["Modulo già pronto<br/>o da costruire"]
  V1 --> B["Base tecnica"]
  B --> I{"4 Impressione nei<br/>primi 3 secondi?"}
  M --> I
  I --> DIR["Una direzione completa su 7"]
  DIR --> E{"5 Controlli evergreen<br/>tutti verdi?"}
  E -->|no| B
  E -->|sì| L["Online"]
```

## 0. Il cliente
Due domande che decidono quanto lavoro si riusa. Poi il settore precompila il resto.

### 0.1 Da cosa si parte
**Da cosa si parte?**

- **Da niente**
    - Si crea il progetto dalla BASE che esce dal ramo 3.99
    - Logo, testi e foto si producono nel ramo 4
- **Ha già un sito**
    - Firecrawl scarica testi, foto e colori del sito attuale, così il cliente non deve rimandarteli [[web scraping#Firecrawl dentro Claude Code (video @dario.fontanel)]]
    - `/seo audit <url>` sul sito attuale: punteggio e problemi da mostrare al cliente nella prima call [[SEO best practices#Claude SEO, terzo video (video @guglielmo.builds)]]
    - Elenco dei vecchi indirizzi e redirect 301 verso i nuovi, altrimenti si perde il posizionamento [[SEO best practices#15 cose da fare appena lanci un sito (video @seo.with.advik)]]
- **Ha già un'app o un gestionale da sistemare**
    - Prima la mappa: subagent che esplorano il codice, oppure Graphify; il risultato diventa `ARCHITECTURE.md` [[Claude project structure#Fare la mappa di un'app vibe-coded (video @webdevivanov)]]
    - Poi `/security-review` e i 5 attacchi di prova, prima di aggiungere funzioni [[prompts for cybersecurity#5 prompt per testare se un'app vibe-coded è sicura (video @lucadidomenicostudio)]]
    - Modifiche chirurgiche, una zona alla volta (regole di Karpathy) [[Claude project structure#CLAUDE.md con le regole di Karpathy contro le modifiche fuori richiesta (video @waitwhatdidyoudo)]]
    - Si riscrive da capo solo se il codice non si riesce a spiegare a parole dopo la mappa

### 0.2 Quanti clienti lo useranno
**Quanti clienti useranno questo stesso prodotto?**

- **Uno solo**
    - Un repo per cliente, copiato dalla BASE; dominio, hosting e account intestati al cliente ◇
    - Tutto ciò che cambia da un cliente all'altro sta in `cliente.config.ts` (sezione "Pezzi riutilizzabili")
- **Tanti clienti dello stesso settore**
    - Un solo codice per tutti (multi-tenant): ogni tabella ha `attivita_id` e ogni query lo controlla ◇
    - Tema, orari, listino e funzioni accese si leggono dalla configurazione dell'attività
    - Un cliente nuovo è una riga di configurazione: è la strada più veloce per allargare il bacino
    - → accende: Account e accesso, Pannello del titolare, Ruoli e permessi

## 1. Obiettivo del prodotto digitale
Si sceglie UN obiettivo principale. Se il cliente ne vuole due, il secondo diventa la versione 2.

```mermaid
flowchart LR
  Q1_1{"1.1 Che risultato vuole il cliente?"}
  Q1_2{"1.2 Come arrivano le persone?"}
  Q1_3{"1.3 Qual è l'unica azione che devono fare?"}
  Q1_4{"1.4 Cosa deve gestire?"}
  Q1_5{"1.5 Chi lo usa?"}
  Q1_6{"1.6 Esiste già un prodotto pronto che fa l'80%?"}
  Q1_7{"1.7 Quale lavoro va automatizzato?"}
  Q1_8{"1.8 Cosa vende?"}
  Q1_9{"1.9 Quale materiale?"}
  Q1_10{"1.10 Dove stanno oggi i numeri?"}
  Q1_1 --> O1["Trovare clienti nuovi"]
  O1 --> Q1_2
  O1 --> Q1_3
  Q1_1 --> O2["Esserci online, in modo curato"]
  O2 --> f_form(["3.8 Moduli e contatti"])
  Q1_1 --> O3["Gestire le attività di tutti i giorni"]
  O3 --> Q1_4
  O3 --> Q1_5
  O3 --> Q1_6
  O3 --> f_login(["3.1 Account e accesso"])
  Q1_1 --> O4["Automatizzare un lavoro ripetitivo"]
  O4 --> Q1_7
  O4 --> f_auto(["3.16 Lavori automatici"])
  Q1_1 --> O5["Vendere online"]
  O5 --> Q1_2
  O5 --> Q1_8
  O5 --> f_paga(["3.4 Pagamenti"])
  Q1_1 --> O6["Offrire un prodotto digitale in abbonamento"]
  O6 --> Q1_2
  O6 --> f_login
  O6 --> f_paga
  O6 --> f_abbon(["3.5 Abbonamenti e piani"])
  Q1_1 --> O7["Pubblicare contenuti o far crescere una community"]
  O7 --> Q1_2
  O7 --> f_cms(["3.7 Blog, pagine e contenuti"])
  Q1_1 --> O8["Capire i propri numeri"]
  O8 --> Q1_10
  O8 --> f_login
  O8 --> f_grafici(["3.14 Dashboard, grafici, report"])
  Q1_1 --> O9["Avere un assistente AI"]
  O9 --> f_ai(["3.15 AI dentro il prodotto"])
  Q1_1 --> O10["Avere materiale visivo: logo, video, 3D, slide"]
  O10 --> Q1_9
  Q1_1 --> O11["Usare blockchain, token o wallet"]
  O11 --> f_web3(["3.24 Wallet e smart contract"])
  Q1_2 --> O12["Cercano su Google o chiedono a un'AI, ovunque siano"]
  O12 --> f_cms
  Q1_2 --> O13["Da pubblicità a pagamento"]
  O13 --> f_form
  Q1_2 --> O14["Le contattiamo noi (email, LinkedIn)"]
  O14 --> f_email(["3.10 Email dal prodotto"])
  Q1_3 --> O15["Chiedere un preventivo"]
  O15 --> f_form
  Q1_3 --> O16["Prenotare"]
  O16 --> f_prenota(["3.3 Agenda e prenotazioni"])
  Q1_3 --> O17["Comprare"]
  O17 --> f_paga
  O17 --> f_catalogo(["3.6 Catalogo, carrello, ordini"])
  Q1_3 --> O18["Lasciare l'email"]
  O18 --> f_form
  O18 --> f_email
  Q1_4 --> O19["Appuntamenti e prenotazioni"]
  O19 --> f_prenota
  Q1_4 --> O20["Clienti e storico"]
  O20 --> f_cerca(["3.12 Ricerca e filtri"])
  O20 --> f_admin(["3.19 Pannello del titolare"])
  Q1_4 --> O21["Ordini e magazzino"]
  O21 --> f_catalogo
  O21 --> f_admin
  Q1_4 --> O22["Preventivi, fatture, documenti"]
  O22 --> f_doc(["3.20 Documenti: creare, firmare, leggere"])
  Q1_4 --> O23["Progetti e compiti"]
  O23 --> f_admin
  Q1_4 --> O24["Persone e turni"]
  O24 --> f_ruoli(["3.2 Ruoli e permessi"])
  Q1_5 --> O25["Titolare e collaboratori"]
  O25 --> f_ruoli
  Q1_5 --> O26["Anche i suoi clienti"]
  O26 --> f_ruoli
  O26 --> f_avvisi(["3.9 Avvisi e promemoria"])
  Q1_7 --> O27["Leggere fatture, contratti, scansioni"]
  O27 --> f_file(["3.11 File, foto, video"])
  O27 --> f_ai
  O27 --> f_doc
  Q1_7 --> O28["Rispondere sempre alle stesse domande"]
  O28 --> f_ai
  Q1_7 --> O29["Rispondere al telefono"]
  O29 --> f_prenota
  O29 --> f_ai
  Q1_7 --> O30["Raccogliere dati da siti"]
  O30 --> f_fuori(["3.17 Dati da fuori"])
  Q1_7 --> O31["Preparare report periodici"]
  O31 --> f_email
  O31 --> f_grafici
  O31 --> f_doc
  Q1_8 --> O32["Prodotti fisici"]
  O32 --> f_catalogo
  O32 --> f_avvisi
  Q1_8 --> O33["File, corsi, software"]
  O33 --> f_file
  Q1_8 --> O34["Servizi e appuntamenti"]
  O34 --> f_prenota
  Q1_8 --> O35["Prodotti di più venditori (marketplace)"]
  O35 --> f_login
  O35 --> f_ruoli
  O35 --> f_catalogo
  O35 --> f_sociale(["3.18 Chat, commenti, recensioni"])
  O35 --> f_admin
  Q1_10 --> O36["In Excel o CSV"]
  O36 --> f_file
  Q1_10 --> O37["In altri programmi (cassa, gestionale, ads)"]
  O37 --> f_auto
  O37 --> f_fuori
```

### 1.1 Che risultato vuole
**Che risultato vuole il cliente?**

- **Trovare clienti nuovi**
    - Pagine pubbliche con una sola azione per pagina [[A-B test e conversioni#Siti puliti come Apple, Tesla, Airbnb (video @orazio.timettonline)]]
    - Si va a 1.2 (come arrivano) e 1.3 (cosa devono fare)
    - → accende: pagine pubbliche
- **Esserci online, in modo curato**
    - Sito di 1-5 pagine: chi sei, cosa fai, dove, orari, contatto
    - Niente login, niente database, niente area riservata
    - Telefono, WhatsApp e indirizzo toccabili in cima a ogni pagina
    - → accende: pagine pubbliche, Moduli e contatti
- **Gestire le attività di tutti i giorni**
    - Un gestionale: la schermata iniziale mostra la giornata di oggi, il resto sta a un clic
    - Si va a 1.4, 1.5 e 1.6
    - → accende: Account e accesso
- **Automatizzare un lavoro ripetitivo**
    - Si parte dal lavoro fatto a mano: cosa entra, cosa esce, chi controlla
    - Si va a 1.7
    - → accende: Lavori automatici
- **Vendere online**
    - Si va a 1.8: cosa vende decide pagamenti, leggi e commissioni
    - → accende: pagine pubbliche, Pagamenti
- **Offrire un prodotto digitale in abbonamento**
    - Sito pubblico che spiega e vende, più webapp dietro login
    - Primo utente dentro il prodotto in meno di 2 minuti ◇
    - → accende: pagine pubbliche, webapp, Account e accesso, Pagamenti, Abbonamenti e piani, file, corsi, software
- **Pubblicare contenuti o far crescere una community**
    - Il cliente deve poter pubblicare da solo: serve il ramo contenuti
    - → accende: pagine pubbliche, Blog, pagine e contenuti
- **Capire i propri numeri**
    - Una dashboard che risponde a 3-5 domande scritte dal cliente, una per grafico ◇
    - Si va a 1.10
    - → accende: Dashboard, grafici, report, Account e accesso
- **Avere un assistente AI**
    - Si sceglie il livello più basso che basta: LLM, poi RAG, poi agente [[AI engineering (iceberg)#LLM → RAG → Agent → Agentic: ogni livello aggiunge una capacità (video @hackproduct)]]
    - → accende: AI dentro il prodotto
- **Avere materiale visivo: logo, video, 3D, slide**
    - Si salta il ramo 2 e il ramo 3: si va a 1.9 e poi al ramo 4
- **Usare blockchain, token o wallet**
    - Prima domanda da fare: un database normale basterebbe? Se sì, si usa quello ◇
    - Se serve davvero, si accende la funzione Web3 [[Fondamenti blockchain]]
    - → accende: pagine pubbliche, Wallet e smart contract

### 1.2 Come arrivano
**Come arrivano le persone? (anche più di una)**

*Si apre se: trovare clienti oppure vendere online oppure prodotto in abbonamento oppure contenuti o community.*

- **Cercano in zona ("barbiere vicino a me")**
    - Google Business Profile prima ancora del sito: categorie, servizi con descrizioni di 300-500 caratteri, foto, orari [[Google Business Profile#Trucco da 2 minuti per salire su Google Maps (post @heytony.agency)]]
    - Stessi nome, indirizzo e telefono su Apple Business Connect, Bing Places e directory [[Google Business Profile#Gli altri profili aziendali, perché servono (video @theecommguy)]]
    - Una pagina per servizio e una per zona servita, solo se hanno contenuto vero e diverso
    - Schema `LocalBusiness` [[SEO best practices#10 cose da fare dopo il lancio del sito (video @adarianedge)]]
    - → accende: Google Maps, Apple Maps, directory
- **Cercano su Google o chiedono a un'AI, ovunque siano**
    - findquestions.com: domande vere, una pagina per domanda [[SEO best practices#findquestions.com per la topical authority (post @heytony.agency)]]
    - Risposta nella prima frase, tabelle e dati propri: è ciò che le AI citano [[AIO best practices#GEO: dalle parole chiave alle domande (video @orazio.timettonline)]]
    - Link in uscita alle fonti autorevoli del settore [[SEO best practices#Seed Site Selection: avvicinarsi ai siti autorevoli (video @orazio.timettonline)]]
    - → accende: Blog, pagine e contenuti
- **Da pubblicità a pagamento**
    - Una landing per annuncio, stessa promessa e stesse parole dell'annuncio ◇
    - Eventi rimandati alla piattaforma: se si vende con le chiamate, l'evento è la chiamata prenotata [[Metriche delle campagne ads]]
    - Claude Ads (`/ads audit`, `/ads creative`) e i 36 formati di annuncio [[ads AIs]] [[ads formats]]
    - → accende: il banner per i cookie, Moduli e contatti
- **Dai social**
    - Pagina pensata per il telefono e per il browser interno di Instagram e TikTok ◇
    - `og:image` curata per ogni pagina; storia Instagram con lo stesso stile del sito [[ads formats#Storia Instagram più curata per un'attività (video @creativestoryideaswithbryan)]]
- **Le contattiamo noi (email, LinkedIn)**
    - Secondo dominio per le email commerciali, il principale resta pulito [[buy a second domain for marketing#Spam rate al 4,5% sul dominio principale (video @roee.tsur)]]
    - LinkedIn Agent Skill e skill trova-clienti [[Claude skills and plugins#LinkedIn Agent Skill: plugin Claude Code per gestire LinkedIn (video @cookin.code)]] [[launching#Una skill di Claude che trova i primi clienti (video @theromanknox)]]
    - Le email commerciali a persone fisiche richiedono il consenso prima dell'invio ◇
    - → accende: Email dal prodotto

### 1.3 Unica azione
**Qual è l'unica azione che devono fare?**

*Si apre se: trovare clienti.*

- **Chiamare o scrivere su WhatsApp**
    - Pulsante `tel:` e `wa.me` fisso in basso sul telefono, con orari visibili accanto ◇
    - Numero visibile senza scorrere [[SEO best practices#Comportamento post-click (video @orazio.timettonline)]]
- **Chiedere un preventivo**
    - Form di 3-5 campi; ogni campo in più va giustificato
    - → accende: Moduli e contatti
- **Prenotare**
    - La prenotazione si apre dalla prima schermata, senza creare un account
    - → accende: Agenda e prenotazioni
- **Comprare**
    - Prezzo tondo, costi di spedizione mostrati prima del pagamento [[selling]]
    - → accende: Pagamenti, Catalogo, carrello, ordini
- **Lasciare l'email**
    - Un campo, un regalo chiaro in cambio, consenso separato per il marketing
    - → accende: Moduli e contatti, Email dal prodotto

### 1.4 Cosa gestisce
**Cosa deve gestire? (anche più di una)**

*Si apre se: gestire attività.*

- **Appuntamenti e prenotazioni**
    - Vista giorno per operatore come schermata iniziale
    - → accende: Agenda e prenotazioni
- **Clienti e storico**
    - Scheda cliente: contatti, storico, note, prossimo appuntamento o scadenza
    - → accende: Pannello del titolare, Ricerca e filtri
- **Ordini e magazzino**
    - Stati dell'ordine fissi (ricevuto, pagato, in lavorazione, spedito, chiuso) e giacenza che cala in transazione ◇
    - → accende: Catalogo, carrello, ordini, Pannello del titolare
- **Preventivi, fatture, documenti**
    - PDF generati da un modello; per la fattura elettronica ci si collega a un servizio che parla con SDI ◇
    - → accende: Documenti: creare, firmare, leggere
- **Progetti e compiti**
    - Prima si prova OpenProject o AppFlowy; si costruisce solo se non bastano [[project management]]
    - → accende: Pannello del titolare
- **Persone e turni**
    - Orari ricorrenti più eccezioni (ferie, malattia) come due tabelle separate ◇
    - → accende: Ruoli e permessi

### 1.5 Chi lo usa
**Chi lo usa?**

*Si apre se: gestire attività.*

- **Solo il titolare**
    - Un accesso, nessun ruolo
    - Dal telefono in negozio: pulsanti grandi, una mano sola
    - → accende: webapp
- **Titolare e collaboratori**
    - Ruoli: titolare vede tutto, collaboratore vede il suo
    - → accende: webapp, Ruoli e permessi
- **Anche i suoi clienti**
    - Due facce: gestionale per lo staff, pagine semplici per i clienti finali
    - I clienti finali non scaricano niente alla prima volta
    - → accende: webapp, pagine pubbliche, Ruoli e permessi, Avvisi e promemoria

### 1.6 Esiste già pronto
**Esiste già un prodotto pronto che fa l'80%?**

*Si apre se: gestire attività.*

- **Sì: si configura quello**
    - Agenda: Cal.com. Progetti: OpenProject. Note e database: AppFlowy. PDF: Stirling PDF. Automazioni: n8n [[helpful github repos#10 repo open source che sostituiscono software a pagamento (post @hypertech)]]
    - Si vende configurazione, dati importati, formazione e assistenza [[helpful github repos#6 repo GitHub da trasformare in servizi per i clienti (carosello @jackroberts___)]]
    - Prima si legge la licenza: Cal.diy, la versione libera di Cal.com, è MIT ma senza team, workflow e accesso aziendale (verificato il 27/12/2026)
- **No, o il cliente ha un modo di lavorare suo**
    - Si costruisce dalla BASE-WEBAPP riusando i moduli già fatti per altri clienti

### 1.7 Quale lavoro
**Quale lavoro va automatizzato? (anche più di uno)**

*Si apre se: automatizzare.*

- **Passare dati da un'app all'altra**
    - n8n per i collegamenti; script su Cloudflare Workers se i passaggi sono pochi e fissi
    - Licenza n8n: puoi farti pagare per costruire e mantenere i flussi, non puoi vendere n8n ospitato da te ai clienti (verificato il 27/12/2026)
- **Leggere fatture, contratti, scansioni**
    - Unlimited-OCR in locale o OCR del modello, poi estrazione in JSON con schema fisso [[helpful github repos#baidu / Unlimited-OCR (video @riccardo_belli_contarini)]]
    - I casi incerti vanno a una persona, con il documento accanto [[AI-related projects#5 progetti da AI engineer, non chatbot (video @legitalgorithmswithpeter)]]
    - → accende: AI dentro il prodotto, File, foto, video, Documenti: creare, firmare, leggere
- **Rispondere sempre alle stesse domande**
    - Assistente sui documenti del cliente (RAG) con la fonte mostrata e passaggio a una persona [[Struttura di un progetto RAG]]
    - → accende: AI dentro il prodotto, rispondere sui documenti del cliente
- **Rispondere al telefono**
    - Receptionist vocale: capisce, guarda il calendario vero, prenota, conferma [[AI-related projects#5 progetti da AI engineer, non chatbot (video @legitalgorithmswithpeter)]]
    - All'inizio della chiamata dice di essere un'AI
    - → accende: AI dentro il prodotto, Agenda e prenotazioni
- **Raccogliere dati da siti**
    - Prima si cerca un'API ufficiale [[list of APIs]]; poi Firecrawl (pagine con JavaScript), crawl4AI o Scrapling (codice), Maxun (senza codice) [[web scraping]]
    - Si controllano termini del sito e dati personali prima di partire
    - → accende: Dati da fuori
- **Usare un sito al posto di una persona**
    - Playwright se i passi sono fissi; Browser Use se cambiano [[helpful github repos#10 repo che sostituiscono app in abbonamento (post @hypertech, settembre)]]
    - Conferma umana prima di pagare, inviare o cancellare
- **Preparare report periodici**
    - Lavoro programmato che legge i dati, compila il modello e manda il PDF [[Claude skills and plugins#8 skill di Claude per automatizzare i compiti ripetitivi (post @the.natasha.ai)]]
    - → accende: Dashboard, grafici, report, Email dal prodotto, Documenti: creare, firmare, leggere
- **Produrre post e grafiche**
    - HTML trasformato in immagini con Puppeteer, video con HyperFrames; pubblica una persona [[Claude skills and plugins#42 add-on per Claude Code organizzati come un team (post @charliehills)]]

### 1.8 Cosa vende
**Cosa vende?**

*Si apre se: vendere online.*

- **Prodotti fisici**
    - Spedizioni, resi, giacenze; Stripe o PayPal, mai il pagamento in-app degli store
    - → accende: Catalogo, carrello, ordini, Avvisi e promemoria
- **File, corsi, software**
    - Polar fa da venditore ufficiale e gestisce l'IVA nel mondo, 5% + 0,50 $ a vendita; Stripe costa meno ma l'IVA resta a carico del cliente (verificato il 27/12/2026)
    - Dentro un'app iOS o Android i contenuti digitali passano dal pagamento in-app [[Acquisti in-app e abbonamenti]]
    - → accende: File, foto, video
- **Servizi e appuntamenti**
    - Acconto alla prenotazione, saldo sul posto: riduce le assenze ◇
    - → accende: Agenda e prenotazioni
- **Prodotti di più venditori (marketplace)**
    - Stripe Connect per dividere gli incassi ◇
    - È il caso più costoso: prima si parte con un solo lato gestito a mano ◇
    - → accende: Catalogo, carrello, ordini, Account e accesso, Ruoli e permessi, Chat, commenti, recensioni, Pannello del titolare

### 1.9 Quale materiale
**Quale materiale? (anche più di uno)**

*Si apre se: solo materiale visivo.*

- **Logo e identità**
    - Si va a 4.10
- **Video**
    - Si va a 4.11
- **3D: prodotto, ambiente, logo**
    - Si va a 4.12
- **Presentazione o pitch**
    - Si va a 4.13
- **Foto e grafiche per social o annunci**
    - Si va a 4.14

### 1.10 Dove stanno i numeri
**Dove stanno oggi i numeri?**

*Si apre se: capire i numeri.*

- **In Excel o CSV**
    - Import guidato con anteprima e controllo delle colonne; stesso file caricato due volte non crea doppioni ◇
    - → accende: File, foto, video
- **In altri programmi (cassa, gestionale, ads)**
    - Si leggono con l'API del programma, una volta all'ora o al giorno
    - → accende: Dati da fuori, Lavori automatici
- **In un database già esistente**
    - Collegamento in sola lettura, mai query dirette dal browser

## 2. Dove essere presente
Le prove si fanno in ordine. Si parte dal posto più leggero che permette l'azione scelta: ogni posto in più è manutenzione.

```mermaid
flowchart LR
  Q2_1{"2.1 Dove lo apre chi lo usa?"}
  Q2_2{"2.2 Quale tecnologia per l'app?"}
  Q2_3{"2.3 A nome di chi si pubblica l'app?"}
  Q2_4{"2.4 Dove stanno i dati?"}
  Q2_1 --> O1["Browser, pagine pubbliche"]
  Q2_1 --> O2["Browser, dietro login"]
  Q2_1 --> O3["Icona sul telefono senza passare dagli store (PWA)"]
  Q2_1 --> O4["App Store e Google Play"]
  O4 --> Q2_2
  O4 --> Q2_3
  O4 --> f_login(["3.1 Account e accesso"])
  O4 --> f_avvisi(["3.9 Avvisi e promemoria"])
  Q2_1 --> O5["Programma per computer"]
  Q2_1 --> O6["Dentro WhatsApp, Telegram o email"]
  O6 --> f_avvisi
  Q2_1 --> O7["Google Maps, Apple Maps, directory"]
  Q2_1 --> O8["Da nessuna parte: gira da solo"]
  O8 --> f_auto(["3.16 Lavori automatici"])
```

### 2.1 Dove si apre
**Dove lo apre chi lo usa? (anche più di uno)**

*Si apre se: c'è un prodotto da costruire.*

- **Browser, pagine pubbliche**
    - Quando: deve farsi trovare o essere aperto da un link
    - Pagine già pronte in HTML (Astro): i crawler di ChatGPT, Claude e Perplexity non eseguono JavaScript [[SEO best practices#Mappa SEO: 7 rami, ogni compito è una domanda (post @lawrenceaiseo)]]
- **Browser, dietro login**
    - Quando: è uno strumento di lavoro
    - React con Vite va bene: Google qui non deve entrare
- **Icona sul telefono senza passare dagli store (PWA)**
    - Quando: uso frequente dal telefono, ma niente funzioni native pesanti
    - Costa quasi zero in più rispetto alla webapp e si aggiorna subito [[Scelta della tecnologia per app]]
    - Su iPhone le notifiche arrivano solo dopo che l'utente aggiunge l'icona alla schermata Home ◇
    - → accende: webapp
- **App Store e Google Play**
    - Quando almeno una è vera: uso quotidiano con notifiche, uso senza rete, sensori o Bluetooth, abbonamento venduto negli store, il cliente la chiede esplicitamente
    - Un sito impacchettato viene rifiutato: Apple 4.2 chiede funzioni da app (verificato il 27/12/2026)
    - Costo fisso da dire al cliente: account, aggiornamenti a ogni nuova versione di iOS e Android, revisione a ogni invio [[Pubblicazione sugli store#Quanto costa mantenere un'app (video @alebackpack)]]
    - → accende: Account e accesso, Avvisi e promemoria
- **Programma per computer**
    - Quando: file locali, stampanti, uso senza rete. Tauri se deve essere leggero, Electron se serve lo stesso motore ovunque ◇
- **Dentro WhatsApp, Telegram o email**
    - Quando: le persone sono già lì e l'azione è breve
    - WhatsApp Business Platform fa pagare i messaggi modello e, da ottobre 2026, anche quelli di servizio oltre 1.000 al mese per numero (verificato il 27/12/2026)
    - → accende: Avvisi e promemoria
- **Google Maps, Apple Maps, directory**
    - Quando: attività con una sede o una zona servita. Per alcune attività basta questo più una pagina [[Google Business Profile]]
- **Da nessuna parte: gira da solo**
    - Quando: è un'automazione. Serve solo una pagina di stato e un avviso se si ferma
    - → accende: Lavori automatici

### 2.2 Tecnologia app
**Quale tecnologia per l'app?**

*Si apre se: app negli store.*

- **React Native con Expo (scelta normale)**
    - Un codice per iOS e Android, stesso TypeScript e stesso backend della webapp; Expo Skills per Claude Code [[Claude skills and plugins#7 repo GitHub da installare per Claude (post @pranathi.rai)]]
- **Kotlin Multiplatform**
    - Solo se il cliente ha già un team o un backend Kotlin [[multi-OS tech stack#Kotlin per tutto: Android, iOS e backend (video @fullstackpeter)]]
- **Swift o Kotlin nativi**
    - Solo per AR, widget complessi, audio o video in tempo reale, prestazioni estreme
- **Flutter**
    - Solo se esiste già codice Flutter o se la grafica è tutta disegnata su misura [[Scelta della tecnologia per app]]

### 2.3 A nome di chi
**A nome di chi si pubblica l'app?**

*Si apre se: app negli store.*

- **Del cliente**
    - Account Apple (99 $ l'anno) e Google Play (25 $ una volta) intestati al cliente: se l'app nasce da un modello riusato, Apple 4.2.6 accetta solo l'invio dal titolare del contenuto (verificato il 27/12/2026)
    - Account Google personale nuovo: test chiuso con almeno 12 persone per 14 giorni di fila prima della pubblicazione; si mette in calendario subito (verificato il 27/12/2026)
- **Mio, una sola app per tutti i clienti**
    - È la strada per molti clienti: un'app unica dove l'utente sceglie l'attività. Apple 4.3 vieta copie quasi uguali della stessa app (verificato il 27/12/2026)

### 2.4 Dove stanno i dati
**Dove stanno i dati?**

*Si apre se: c'è un prodotto da costruire.*

- **Da nessuna parte: sito statico**
    - File su Cloudflare Workers: richieste ai file statici gratuite e illimitate (verificato il 27/12/2026)
    - I form arrivano per email tramite una piccola funzione
- **Cloud gestito, Convex (scelta normale)**
    - Si aggiorna in tempo reale su web e app insieme, tutto in TypeScript, regione UE in Irlanda disponibile con prezzi x1,3 (verificato il 27/12/2026) [[Providers#Perché lasciare Supabase per Convex (video @tobi.the.og)]]
    - Attenzione: ogni funzione deve controllare da sola chi sta chiedendo e quale attività; si scrive un unico controllo riusato ovunque ◇
- **Cloud gestito, Supabase (Postgres)**
    - Quando: report SQL pesanti, dati già in Postgres, strumenti esterni che leggono il database
    - Row-level security accesa su ogni tabella [[other basic concepts#4 controlli di sicurezza minimi prima del lancio (video @jordan_kodes)]]
    - Piano gratuito: 2 progetti attivi, in pausa dopo 7 giorni fermi; per un cliente vero serve il Pro da 25 $ al mese (verificato il 27/12/2026)
- **Server noleggiato, gestito da noi**
    - Quando: molti clienti piccoli su una macchina sola, o strumenti da installare (n8n, Plausible, Cal.diy)
    - Coolify per i deploy; PocketBase o Appwrite come backend [[Providers#6 repo GitHub open-source (post @replace.so)]]
    - Aggiornamenti e backup diventano compito tuo: va scritto nel contratto ◇
- **Nella sede del cliente**
    - Quando: i dati non possono uscire (segreto professionale, sanità, scelta del cliente)
    - NAS o mini PC con Docker [[make backups#Un NAS al posto di Google Drive (video @this_is_my_tech)]]; AI con Ollama e Open WebUI [[helpful github repos#10 repo GitHub con 1,8M+ stelle (post @get2ai)]]
    - Copia cifrata fuori sede obbligatoria: un NAS da solo non è un backup

> Per i siti dei clienti restano fuori Vercel gratuito, che vale solo per uso non commerciale, e GitHub Pages, che esclude i siti di attività commerciali (verificato il 27/12/2026).

### 2.5 Dominio ed email
*Si apre se: c'è un prodotto da costruire.*

- Dominio e account intestati al cliente: tu entri come collaboratore, così nessuno resta ostaggio di nessuno ◇
- Nuovo dominio: `.it` per chi lavora in Italia, `.com` se vende fuori; rinnovo automatico acceso ◇
- **Se ha già un sito:** Prima di spostare il dominio si copiano tutti i record DNS, soprattutto quelli della posta: è l'errore che lascia un'azienda senza email ◇
- **Se webapp e pagine pubbliche:** Sito su `dominio.it`, webapp su `app.dominio.it`
- **Se un prodotto per tanti clienti:** Un sottodominio per attività (`nome.prodotto.it`) e, a richiesta, il dominio proprio del cliente ◇
- **Se app negli store:** Pagina web con privacy, assistenza ed eliminazione account: gli store ne chiedono il link

## 3. Core funzionalità
Molte si accendono da sole con le risposte dei rami 1 e 2. Per le altre vale una prova sola: "senza questa, l'azione principale avviene lo stesso?". Se sì, va nella versione 2.

**Quali risposte accendono quali funzioni**

| Funzione | Si accende da sola con |
|---|---|
| 3.1 Account e accesso | Tanti clienti dello stesso settore; Gestire le attività di tutti i giorni; Offrire un prodotto digitale in abbonamento; Capire i propri numeri; Prodotti di più venditori (marketplace); App Store e Google Play; Pannello del titolare; Ruoli e permessi; Abbonamenti e piani; Chat, commenti, recensioni |
| 3.2 Ruoli e permessi | Tanti clienti dello stesso settore; Persone e turni; Titolare e collaboratori; Anche i suoi clienti; Prodotti di più venditori (marketplace) |
| 3.3 Agenda e prenotazioni | Prenotare; Appuntamenti e prenotazioni; Rispondere al telefono; Servizi e appuntamenti |
| 3.4 Pagamenti | Vendere online; Offrire un prodotto digitale in abbonamento; Comprare; Abbonamenti e piani |
| 3.5 Abbonamenti e piani | Offrire un prodotto digitale in abbonamento |
| 3.6 Catalogo, carrello, ordini | Comprare; Ordini e magazzino; Prodotti fisici; Prodotti di più venditori (marketplace) |
| 3.7 Blog, pagine e contenuti | Pubblicare contenuti o far crescere una community; Cercano su Google o chiedono a un'AI, ovunque siano |
| 3.8 Moduli e contatti | Esserci online, in modo curato; Da pubblicità a pagamento; Chiedere un preventivo; Lasciare l'email |
| 3.9 Avvisi e promemoria | Anche i suoi clienti; Prodotti fisici; App Store e Google Play; Dentro WhatsApp, Telegram o email; Agenda e prenotazioni |
| 3.10 Email dal prodotto | Le contattiamo noi (email, LinkedIn); Lasciare l'email; Preparare report periodici; Email; Pagamenti; In una casella email; I clienti finali |
| 3.11 File, foto, video | Leggere fatture, contratti, scansioni; File, corsi, software; In Excel o CSV |
| 3.12 Ricerca e filtri | Clienti e storico |
| 3.13 Mappe e luoghi | la scegli tu |
| 3.14 Dashboard, grafici, report | Capire i propri numeri; Preparare report periodici |
| 3.15 AI dentro il prodotto | Avere un assistente AI; Leggere fatture, contratti, scansioni; Rispondere sempre alle stesse domande; Rispondere al telefono; Rispondere sui documenti del cliente |
| 3.16 Lavori automatici | Automatizzare un lavoro ripetitivo; In altri programmi (cassa, gestionale, ads); Da nessuna parte: gira da solo |
| 3.17 Dati da fuori | Raccogliere dati da siti; In altri programmi (cassa, gestionale, ads) |
| 3.18 Chat, commenti, recensioni | Prodotti di più venditori (marketplace) |
| 3.19 Pannello del titolare | Tanti clienti dello stesso settore; Clienti e storico; Ordini e magazzino; Progetti e compiti; Prodotti di più venditori (marketplace); Più operatori, durate diverse, regole proprie; Dentro un gestionale o CRM |
| 3.20 Documenti: creare, firmare, leggere | Preventivi, fatture, documenti; Leggere fatture, contratti, scansioni; Preparare report periodici |
| 3.21 Più lingue | la scegli tu |
| 3.22 Uso senza rete | la scegli tu |
| 3.23 API per altri programmi | la scegli tu |
| 3.24 Wallet e smart contract | Usare blockchain, token o wallet |

### 3.1 Account e accesso
*Ti serve se qualcuno deve ritrovare i suoi dati.* Domanda: **Chi entra?** Anche più di una.

- **Solo il titolare e lo staff**
    - Better Auth con email e password più 2FA; gli account li crea il titolare, registrazione pubblica chiusa
- **I clienti finali**
    - Codice via email o "Accedi con Google", niente password da ricordare ◇
    - Prima si fa fare l'azione, poi si propone l'account
- **Aziende con più persone**
    - Organizzazioni e inviti di Better Auth; accesso aziendale (SSO) solo se un cliente lo paga
- **Va online subito e il costo per utente non è un problema**
    - Clerk: schermate già pronte [[list of APIs#API che sostituiscono intere funzioni del backend (post @coding_cosmos)]]

**Porta con sé**
- Better Auth è la scelta normale: gratuito, utenti nel database del cliente [[Providers#Stack gratis per lanciare una startup a 0 $/mese (video @peterstewiestartup)]]
- Email verificata, link di reset che scade in 30 minuti, sessioni chiuse al cambio password
- 5 tentativi ogni 15 minuti su login e reset; sessione in cookie httpOnly, mai in localStorage [[other basic concepts#5 falle della pagina di login fatta con l'AI (video @haydenschmitty)]]
- Elimina account dentro il prodotto: Apple 5.1.1(v) lo pretende (verificato il 27/12/2026)
- Su iOS, se c'è "Accedi con Google" serve anche un accesso che nasconda l'email, come "Accedi con Apple" (Apple 4.8, verificato il 27/12/2026)

### 3.2 Ruoli e permessi
*Ti serve se persone diverse vedono cose diverse.* Domanda: **Quanti livelli?**

- **Titolare e collaboratore**
    - Due ruoli fissi nel codice
- **Permessi decisi dal cliente**
    - Tabella ruolo-permesso con schermata per modificarla; da evitare nella versione 1

**Porta con sé**
- Il permesso si controlla sul server a ogni richiesta, il pulsante nascosto è solo estetica
- Prova d'attacco: con l'account di Giulia si provano a leggere, modificare e cancellare i dati di Mario [[prompts for cybersecurity#5 prompt per testare se un'app vibe-coded è sicura (video @lucadidomenicostudio)]]

### 3.3 Agenda e prenotazioni
*Ti serve se si occupa tempo, un posto o una risorsa.* Domanda: **Quanto è particolare l'agenda?**

- **Una persona, servizi semplici**
    - Cal.com incorporato nel sito: collega Google Calendar e manda i promemoria [[booking]]
- **Più operatori, durate diverse, regole proprie**
    - Modulo M-AGENDA: servizi con durata, orari per operatore, eccezioni, pause, anticipo minimo e massimo
    - → accende: Pannello del titolare, webapp
- **Posti o tavoli, corsi a numero chiuso**
    - Capienza per fascia oraria, lista d'attesa, conferma automatica quando si libera un posto ◇
- **Camere e notti**
    - Channel manager già esistente (sincronizza Booking e Airbnb): costruirlo da zero non conviene ◇

**Porta con sé**
- Doppia prenotazione impedita dal database dentro una transazione, non da un controllo nella pagina ◇
- Orari salvati in UTC e mostrati nel fuso dell'attività; prova del cambio ora legale e del cliente all'estero [[Testing#10 modi in cui un utente normale rompe un'app vibe-coded (video @ryannaghib)]]
- Promemoria il giorno prima, disdetta con un link senza login, regola scritta per chi non si presenta ◇

### 3.4 Pagamenti
*Ti serve se entrano soldi dal prodotto.* Domanda: **Dove e per cosa si paga?** Anche più di una.

- **Pochi prodotti o acconti, dal sito**
    - Stripe Payment Links: nessun carrello da costruire ◇
- **Carrello o prenotazione con pagamento**
    - Stripe Checkout, con Apple Pay, Google Pay e PayPal attivi ◇
- **Prodotti digitali venduti all'estero**
    - Polar, che gestisce l'IVA per conto tuo [[Providers#6 repo GitHub open-source (post @replace.so)]]
- **Contenuti digitali dentro l'app**
    - RevenueCat sopra i pagamenti di Apple e Google, con pulsante "Ripristina acquisti" [[multi-OS tech stack#Lo stack per un'app iOS + Android (video @peterstewiestartup)]]
- **Si paga in negozio**
    - Niente pagamento online: si registra solo lo stato "pagato"

**Porta con sé**
- Prezzo deciso dal server, mai letto dalla pagina
- Fa fede solo il webhook con firma verificata; chiave di idempotenza e pulsante disabilitato al primo tocco [[how-to-build APIs#10 regole di API design, da junior a senior (video @neuralbackend)]]
- Prove: carta rifiutata, doppio tocco, rete persa dopo il pagamento, rimborso
- Beni e servizi consumati fuori dall'app si pagano senza il sistema in-app di Apple (3.1.3(e), verificato il 27/12/2026)

### 3.5 Abbonamenti e piani
*Ti serve se si paga ogni mese o si sbloccano funzioni.* Domanda: **Come si divide l'offerta?**

- **Un piano solo**
    - Un prezzo, prova gratuita, disdetta con un clic: il più veloce da costruire e da spiegare
- **Più piani**
    - Card con le differenze vere, mensile e annuale; quello consigliato evidenziato [[AI crap to avoid]]
- **A consumo**
    - Crediti o contatore con tetto scelto dall'utente; Polar ha i contatori già pronti

**Porta con sé**
- Chi può usare cosa lo decide il server leggendo lo stato dell'abbonamento [[other basic concepts#I 3 livelli di sicurezza di un'app vibe-coded (video @buildwithnico)]]
- Prove: passaggio a un piano superiore, inferiore, disdetta, carta scaduta

### 3.6 Catalogo, carrello, ordini
*Ti serve se ci sono prodotti da scegliere.* Domanda: **Quanti prodotti e chi li aggiorna?**

- **Fino a una ventina, cambiano poco**
    - Schede prodotto nel sito Astro e Stripe Payment Links o Checkout
- **Tanti, li aggiorna il cliente**
    - Shopify con tema su misura: magazzino, spedizioni, resi e fatture hanno già un'app ◇
- **Regole di vendita particolari (preventivi, noleggio, configuratore)**
    - Modulo proprio su BASE-WEBAPP, catalogo nel database, varianti come righe separate ◇

**Porta con sé**
- Struttura di partenza: categorie, scheda, confronto, carrello, spedizione, pagamento, conferma, storico ordini [[SEO best practices#Dettagli in più dal video (@techblitz.dev)]]
- Funzione di recesso online obbligatoria verso i consumatori: "recedere dal contratto qui", conferma e ricevuta via email (art. 54-bis Codice del consumo, D.Lgs. 209/2025; verificato il 27/12/2026)
- Schema `Product` con prezzo e disponibilità uguali a quelli in pagina

### 3.7 Blog, pagine e contenuti
*Ti serve se il cliente pubblica testi, foto o eventi.* Domanda: **Chi pubblica e quanto spesso?**

- **Pubblichiamo noi, di rado**
    - File Markdown nel progetto (content collection di Astro): zero costi, zero pannelli
- **Il cliente, da solo**
    - Pannello semplice sopra gli stessi file o sul database (Keystatic, Sanity o M-ADMIN) ◇
    - Campi obbligatori: titolo, descrizione, immagine con testo alternativo
- **Il cliente conosce già WordPress e lo vuole**
    - WordPress gestito con tema leggero; pochi plugin, aggiornamenti automatici ◇

**Porta con sé**
- JSON-LD `BlogPosting` con autore, data e data di modifica [[SEO best practices#Dati strutturati JSON-LD (video @didof.dev)]]
- Una pagina per intento di ricerca, niente articoli in serie quasi uguali

### 3.8 Moduli e contatti
*Ti serve se qualcuno deve scriverti.* Domanda: **Dove finisce la richiesta?**

- **In una casella email**
    - Funzione su Cloudflare più Resend; copia di conferma a chi ha scritto
- **Dentro un gestionale o CRM**
    - Riga nel database con stato (nuovo, risposto, chiuso) e avviso al cliente
    - → accende: Pannello del titolare, webapp
- **In una chat WhatsApp**
    - Il form compone il messaggio e apre `wa.me`: nessun dato salvato ◇

**Porta con sé**
- Cloudflare Turnstile contro i bot; validazione anche sul server
- Etichetta sopra ogni campo, errore sotto il campo sbagliato [[AI crap to avoid#Testo completo delle slide (@twebmaster.ro)]]
- Informativa accanto al pulsante; consenso al marketing separato e mai preselezionato

### 3.9 Avvisi e promemoria
*Ti serve se qualcuno deve sapere qualcosa mentre non sta guardando.* Domanda: **Con quale canale?** Anche più di una.

- **Email**
    - Scelta normale: costa quasi niente e non chiede permessi
- **Notifica sul telefono**
    - Expo Notifications per l'app, web push per la PWA; permesso chiesto quando serve, non al primo avvio ◇
- **WhatsApp**
    - Modelli approvati da Meta, a pagamento per messaggio; per promemoria e conferme si usa la categoria utility
- **SMS**
    - Solo per codici e urgenze: è il più caro per messaggio ◇

**Porta con sé**
- Ogni persona sceglie cosa ricevere; un avviso inviato due volte vale come un errore, quindi chiave unica per invio ◇

### 3.10 Email dal prodotto
*Ti serve se partono conferme, reset, newsletter.* Domanda: **Che tipo di email?** Anche più di una.

- **Di servizio: conferme, reset, ricevute**
    - Resend: 3.000 email al mese gratis, 100 al giorno, 3 domini (verificato il 27/12/2026)
    - SendGrid, citato nel vault, ha tolto il piano gratuito nel 2025 (verificato il 27/12/2026) [[list of APIs]]
- **Newsletter e promozioni**
    - Servizio con gestione consensi e disiscrizione (Brevo, Mailchimp) ◇ su dominio o sottodominio separato

**Porta con sé**
- SPF, DKIM e DMARC sul dominio prima del primo invio
- Prova nelle caselle Gmail, Outlook e Libero ◇

### 3.11 File, foto, video
*Ti serve se si caricano o si scaricano file.* Domanda: **Che file sono?** Anche più di una.

- **Foto**
    - Conversione da HEIC a JPEG o WebP al caricamento, mantenendo la rotazione [[Testing#10 modi in cui un utente normale rompe un'app vibe-coded (video @ryannaghib)]]
    - Cloudinary se servono ritagli e formati automatici
- **Documenti privati**
    - Cloudflare R2 con link firmati che scadono; mai un indirizzo pubblico
- **Video**
    - Cloudflare Stream, mai la cartella `public` [[speed-up the website#Video nel sito: Cloudflare Stream invece della cartella public (video @itstundeanthony)]]

**Porta con sé**
- Lista dei tipi ammessi, peso massimo, nome del file rigenerato, archivio dove nulla può essere eseguito
- Prova d'attacco: il file di Mario si apre senza login?

### 3.12 Ricerca e filtri
*Ti serve se ci sono più di 30-40 elementi.* Domanda: **Quanto è grande l'archivio?**

- **Fino a qualche migliaio di righe**
    - Ricerca del database con indice sui campi usati
- **Grande, con errori di battitura e filtri**
    - Algolia [[list of APIs#API che sostituiscono intere funzioni del backend (post @coding_cosmos)]]

**Porta con sé**
- Filtri nell'indirizzo della pagina, così il risultato si può condividere ◇
- Schermata "nessun risultato" con un suggerimento

### 3.13 Mappe e luoghi
*Ti serve se conta dove si trova qualcosa.* Domanda: **Che mappa serve?**

- **Far vedere dove sei**
    - Immagine della mappa nello stile del sito (Snazzy Maps) con link a Google Maps: nessun dato inviato prima del clic [[Snazzy Maps (mappe personalizzate)]]
- **Più punti, percorsi, zone**
    - mapcn, che usa i componenti shadcn [[design with AI#9 siti di design per chi fa vibe coding (post @phanik.ig)]]
    - Caricata dopo il consenso o dopo un clic

**Porta con sé**
- Indirizzo scritto anche come testo

### 3.14 Dashboard, grafici, report
*Ti serve se si prendono decisioni sui numeri.* Domanda: **Chi guarda i numeri?**

- **Il titolare, ogni giorno**
    - Al massimo 4 numeri in alto, con il confronto con il periodo prima; sotto i dettagli
- **Chi fa analisi**
    - Filtri, tabella completa, esportazione CSV
- **Nessuno apre la dashboard**
    - Report via email il lunedì mattina ◇

**Porta con sé**
- Recharts nella webapp (è quello dei grafici shadcn) [[some designs#Esempio di sidebar espandibile: "Sidebar V11" (video @code.xr)]]
- Ogni numero dice periodo e fonte; totali calcolati dal server

### 3.15 AI dentro il prodotto
*Ti serve se c'è testo, voce o documenti da capire.* Domanda: **Quale livello basta?** Anche più di una.

- **Scrivere, riassumere, classificare**
    - Una chiamata al modello con risposta in JSON a schema fisso
- **Rispondere sui documenti del cliente**
    - RAG con fonte citata; RAG-Anything se ci sono tabelle e immagini [[Knowledge base personale per agenti AI#RAG-Anything: RAG multimodale basato su grafo (post @dailydoseofds_)]]
- **Fare azioni su altri sistemi**
    - Agente con pochi strumenti e conferma umana prima di ogni azione che non si annulla
- **Tutto senza far uscire i dati**
    - Ollama nella sede del cliente; qualità da provare sui suoi documenti prima di promettere

**Porta con sé**
- Limite di spesa per utente e per mese; streaming della risposta; semantic cache se le domande si ripetono [[speed-up the website#Semantic caching per le chiamate LLM, da uno a tanti server (video @goatengineerhq)]]
- Il testo di utenti e documenti è un dato, mai un ordine: niente permessi in più per la prompt injection
- Dire che si parla con un'AI è obbligatorio dal 2 agosto 2026 (AI Act, art. 50; verificato il 27/12/2026)
- 30 domande con risposta attesa, rifatte a ogni modifica del prompt o del modello [[AI engineering (iceberg)]]

### 3.16 Lavori automatici
*Ti serve se qualcosa deve partire da solo.* Domanda: **Quando parte?** Anche più di una.

- **A orari fissi**
    - Lavori programmati di Convex o Cloudflare Cron Triggers ◇
- **Quando succede qualcosa**
    - Coda in background: l'utente non aspetta [[speed-up the website#Lo "scaling cliff": 10 utenti ok, 1.000 utenti crash (video @mattmurphyai)]]
- **Passando per molte app**
    - n8n

**Porta con sé**
- Ripetizione automatica con limite, registro di ogni esecuzione, avviso se si ferma
- Rifare lo stesso lavoro non deve creare doppioni

### 3.17 Dati da fuori
*Ti serve se servono dati che non sono del cliente o stanno in altri programmi.* Domanda: **Da dove?** Anche più di una.

- **Da un'API**
    - Elenchi: public-apis e free-for-dev [[helpful github repos]]
    - Copia locale dei dati: se l'API cade, il prodotto continua
- **Da pagine web**
    - Firecrawl, crawl4AI, Scrapling, Maxun [[web scraping]]

**Porta con sé**
- Chiavi solo sul server; data dell'ultimo aggiornamento visibile

### 3.18 Chat, commenti, recensioni
*Ti serve se le persone si parlano dentro il prodotto.* Domanda: **Cosa si scambiano?** Anche più di una.

- **Recensioni**
    - Solo da chi ha comprato o prenotato; le recensioni di Google si collegano, non si ricopiano a mano ◇
- **Messaggi in tempo reale**
    - Convex se i messaggi sono semplici; Stream se servono allegati, presenza, moderazione [[list of APIs]]
- **Post e commenti**
    - Stream activity feed, con segnala e blocca

**Porta con sé**
- Testo degli utenti ripulito prima di mostrarlo (XSS) [[other basic concepts#3 buchi di sicurezza e il prompt per chiuderli, parte 3 (video @michaelly_learns)]]
- Negli store servono segnalazione, blocco e contatti per i contenuti degli utenti ◇

### 3.19 Pannello del titolare
*Ti serve se il cliente deve cambiare qualcosa senza chiamarti.* Domanda: **Cosa cambia da solo?**

- **Orari, prezzi, testi, foto**
    - Modulo M-ADMIN: una pagina per tabella, creato dallo schema ◇
- **Utenti, ordini, rimborsi**
    - Come sopra, più registro di chi ha fatto cosa

**Porta con sé**
- Indirizzo protetto dal server, 2FA obbligatoria
- Annulla o conferma con pressione lunga su ogni cancellazione [[design with AI#10 micro-interazioni che l'AI non fa se non gliele chiedi (video @waithowstudio)]]

### 3.20 Documenti: creare, firmare, leggere
*Ti serve se servono PDF, preventivi, contratti.* Domanda: **Cosa si fa con i documenti?** Anche più di una.

- **Si generano**
    - Pagina HTML trasformata in PDF, numerazione progressiva decisa dal server ◇
- **Si firmano**
    - Servizio di firma elettronica esterno ◇
- **Si leggono e si estraggono dati**
    - OCR e schema fisso, vedi 1.7
- **Si uniscono, dividono, comprimono**
    - Stirling PDF installato per il cliente [[helpful github repos#10 repo che sostituiscono app in abbonamento (post @hypertech, settembre)]]

**Porta con sé**
- Documenti privati con link che scade

### 3.21 Più lingue
*Ti serve se i clienti non parlano tutti italiano.* Domanda: **Quante e chi traduce?**

- **Due lingue, testi stabili**
    - File di traduzione nel progetto; bozza di Claude, rilettura umana delle pagine che vendono ◇
- **Molte, testi che cambiano**
    - Traduzioni nel database, con lingua di riserva ◇

**Porta con sé**
- Un indirizzo per lingua (`/en/`) e tag `hreflang`, niente traduzione automatica in base all'IP ◇
- Date, prezzi e numeri nel formato del paese

### 3.22 Uso senza rete
*Ti serve se si lavora in cantiere, in cantina, in viaggio.* Domanda: **Cosa serve senza rete?**

- **Solo leggere**
    - Ultimi dati salvati sul dispositivo, con data ben visibile ◇
- **Anche inserire**
    - Coda locale che si svuota quando torna la rete; regola scritta per i conflitti ◇

**Porta con sé**
- Prova in modalità aereo a metà di un inserimento

### 3.23 API per altri programmi
*Ti serve se altri software devono leggere o scrivere.* Domanda: **Chi la usa?**

- **Solo i nostri prodotti**
    - Funzioni tipizzate del backend, nessuna API pubblica
- **Programmi di altri**
    - Le 10 regole: nomi, `/v1/`, idempotenza, cursori, errori uguali, OpenAPI prima del codice [[how-to-build APIs#10 regole di API design, da junior a senior (video @neuralbackend)]]
    - Documentazione con Tabula [[how-to-build APIs#Tabula: documentazione interattiva da un file JSON (video @devgirl___)]]

**Porta con sé**
- Chiavi revocabili, limiti di richieste dichiarati negli header, formati non usati rifiutati [[XML injection#La tua API rifiuta l'XML? (video @deployedunsafe)]]

### 3.24 Wallet e smart contract
*Ti serve se valore o proprietà devono stare su una blockchain.* Domanda: **Cosa fa il prodotto?** Anche più di una.

- **Legge dati dalla blockchain**
    - viem o wagmi con un nodo Alchemy o Infura; nessun contratto da scrivere [[Frontend dApp e wallet]]
- **Fa entrare con il wallet o firmare**
    - Sign-In with Ethereum, WalletConnect
- **Pubblica un contratto**
    - Solidity con OpenZeppelin, prove con Foundry, analisi con Slither, prima su testnet [[Smart contract e Solidity]]
    - Audit esterno prima di toccare soldi veri: un contratto pubblicato non si corregge [[Sicurezza degli smart contract]]

**Porta con sé**
- Se si custodiscono o scambiano cripto di altri: avvocato prima del codice (MiCA) [[Regolamentazione crypto UE (MiCA e DAC8)]]

### 3.99 La base tecnica che ne esce
Poche basi, sempre le stesse: ogni cliente in più le migliora invece di ricominciare. Le righe vere si sommano.

- **Se solo materiale visivo:** Nessuna base software: si va al ramo 4
- **Se pagine pubbliche ma non Shopify ma non WordPress:** **BASE-SITO** per le pagine pubbliche: Astro, TypeScript, Tailwind, pubblicata su Cloudflare Workers
- **Se Shopify:** **Shopify** per negozio e pagine collegate
- **Se WordPress:** **WordPress gestito** per il sito
- **Se (webapp oppure pannello del titolare) ma non Shopify ma non prodotto già pronto:** **BASE-WEBAPP** per la parte dietro login: React, Vite, TypeScript, shadcn/ui su Base UI o Radix, pubblicata su Cloudflare [[Primitives]]
- **Se app negli store ma non app nativa ma non Kotlin ma non Flutter:** **BASE-APP**: React Native con Expo, stesso backend della webapp
- **Se app negli store e app nativa:** App nativa Swift o Kotlin: niente BASE, tempi e costi più alti da dire subito al cliente
- **Se app negli store e Kotlin:** App in Kotlin Multiplatform, backend Ktor o quello già esistente
- **Se app negli store e Flutter:** App in Flutter sul codice esistente
- **Se programma per computer:** Tauri con dentro la stessa interfaccia della BASE-WEBAPP ◇
- **Se lavori automatici oppure gira da solo:** **BASE-AUTOMAZIONE**: lavori programmati, coda, registro, avvisi; n8n se si passa per molte app
- **Se Convex:** Backend Convex, accesso con Better Auth, file su Cloudflare R2
- **Se Supabase:** Backend Supabase (Postgres), regole di accesso per riga
- **Se server noleggiato:** Coolify su un server in UE, PocketBase o Appwrite
- **Se server del cliente:** Docker nella sede del cliente, Postgres o PocketBase, Ollama se serve AI
- **Se marketplace:** Next.js al posto di Astro più React solo se migliaia di pagine pubbliche cambiano in base ai dati (marketplace, annunci) ◇

## 4. Interfaccia grafica
Il cliente sceglie una direzione già completa (stile, colori, font, layout, movimento) invece di venti dettagli separati. È il punto in cui si risparmia più tempo senza perdere qualità.

```mermaid
flowchart LR
  Q4_1{"4.1 Il cliente ha già un'identità visiva?"}
  Q4_2{"4.2 Che impressione deve dare nei primi 3 secondi?"}
  Q4_5{"4.5 Quanto si deve muovere?"}
  Q4_6{"4.6 Da dove vengono le immagini?"}
  Q4_8{"4.8 Tema chiaro o scuro?"}
  Q4_10{"4.10 Quale lavoro sul logo?"}
  Q4_11{"4.11 Che video serve?"}
  Q4_12{"4.12 Che 3D serve?"}
  Q4_13{"4.13 Che presentazione serve?"}
  Q4_1 --> O1["Sì, ma è datata"]
  O1 --> Q4_10
  Q4_1 --> O2["No"]
  O2 --> Q4_10
  Q4_2 --> O3["Calda e artigianale"]
  Q4_2 --> O4["Elegante e riservata"]
  Q4_2 --> O5["Naturale e curata"]
  Q4_2 --> O6["Precisa e affidabile"]
  Q4_2 --> O7["Decisa ed energica"]
  Q4_2 --> O8["Allegra e morbida"]
  Q4_2 --> O9["Uno strumento di lavoro che non stanca"]
```

### 4.1 Identità esistente
**Il cliente ha già un'identità visiva?**

*Si apre se: c'è qualcosa che si vede.*

- **Sì, e va tenuta**
    - Firecrawl o gli screenshot danno colori, font e logo; il risultato va in `DESIGN_SYSTEM.md` come variabili
    - Se un colore del marchio non si legge sul fondo, si usa solo per superfici grandi e si aggiunge una tinta più scura per i testi ◇
- **Sì, ma è datata**
    - Si tengono il colore principale e la forma del logo, si rifanno font, spazi e foto
    - Logo ridisegnato in SVG [[4+3 logos]]
- **No**
    - Si sceglie la direzione in 4.2 e il logo in 4.10

### 4.2 Impressione nei primi 3 secondi
**Che impressione deve dare nei primi 3 secondi?**

*Si apre se: c'è qualcosa che si vede.*

- **Calda e artigianale**
    - **Stile**: minimalism con fotografie grandi, dettagli handwritten o halftone
    - **Colori**: fondo `#f5e6c5`, testo `#3f422e`, pulsanti `#3f422e`, tocchi `#d78b30` solo in forme e bordi, mai nei testi (contrasto 2,2)
    - **Font** ◇: Young Serif per i titoli, Figtree per i testi
    - **Layout**: foto a tutta larghezza, menu o listino subito dopo, orari e mappa prima del footer
    - **Movimento**: ingresso lento delle foto, nient'altro
    - **Adatta a**: ristorante, forno, barbiere, B&B, artigiano
- **Elegante e riservata**
    - **Stile**: editorial design
    - **Colori**: fondo `#efe9d7`, testo `#343723`, forte `#7d2826`
    - **Font** ◇: Newsreader per i titoli, Instrument Sans per i testi
    - **Layout**: colonne strette, molto spazio, una foto per sezione
    - **Movimento**: cambio pagina con View Transitions, testi che entrano una riga alla volta
    - **Adatta a**: avvocati, notai, gioiellerie, hotel, vino
- **Naturale e curata**
    - **Stile**: flat design con forme morbide
    - **Colori**: fondo `#f4f1eb`, testo `#0d4c3c`, pulsanti `#2d5a4a`, tocchi `#7aa05a` solo in forme, mai nei testi (contrasto 2,7)
    - **Font** ◇: Hanken Grotesk con due pesi soli
    - **Layout**: blocchi alternati testo e foto, prenotazione sempre visibile
    - **Movimento**: passaggi lenti, 300-400 ms
    - **Adatta a**: medici, fisioterapisti, estetica, yoga, verde
- **Precisa e affidabile**
    - **Stile**: swiss design, dettagli blueprint
    - **Colori**: fondo `#f9f9f9`, testo `#092634`, forte `#004e72`, pulsante `#ff6e42` con testo scuro
    - **Font** ◇: Archivo per i titoli, Public Sans per i testi
    - **Layout**: griglia rigida, numeri e prove in evidenza (certificazioni, tempi, zone servite)
    - **Movimento**: solo risposte ai tocchi, 150-200 ms
    - **Adatta a**: idraulici, imprese, B2B, software
- **Decisa ed energica**
    - **Stile**: neo-brutalism o kinetic type
    - **Colori**: fondo `#FDFDFF`, testo nero, forte `#F42902`; sul rosso testo nero, o bianco solo se grande
    - **Font** ◇: Archivo largo e pesante per i titoli, Archivo normale per i testi
    - **Layout**: titoli enormi, orari e prezzi come tabellone
    - **Movimento**: testo che si muove con lo scroll (GSAP), split-flap per orari o risultati
    - **Adatta a**: palestre, eventi, sport, streetwear
- **Allegra e morbida**
    - **Stile**: claymorphism o clay 3D
    - **Colori**: fondo `#E0FFC2`, testo `#064734`, tocchi `#EC5E27` in forme e titoli grandi
    - **Font** ◇: Fredoka per i titoli, Nunito Sans per i testi
    - **Layout**: illustrazioni al posto delle foto, pulsanti grandi
    - **Movimento**: rimbalzi brevi, Rive per la mascotte
    - **Adatta a**: gelaterie, bambini, animali, community
- **Uno strumento di lavoro che non stanca**
    - **Stile**: swiss design denso, nessun effetto
    - **Colori**: fondo `#F8F3F0`, testo quasi nero, un solo forte `#014BAA`; verde, giallo e rosso solo per gli stati
    - **Font** ◇: IBM Plex Sans con cifre tabulari
    - **Layout**: menu a sinistra, tabella o agenda al centro, dettaglio in un pannello a destra
    - **Movimento**: quasi zero: conferme in 150 ms, nessuna animazione di ingresso
    - **Adatta a**: gestionali, dashboard, pannelli

> Le altre palette stanno in [[palettes]], gli altri stili in [[some designs]]. Regola dei colori: due tranquilli e uno forte. Se il prodotto ha sito e gestionale, il sito prende la direzione del cliente e il gestionale "Uno strumento di lavoro" con il colore del marchio.

### 4.3 Layout: quali pagine e cosa contengono
*Si apre se: c'è un'interfaccia.*

- **Se pagine pubbliche ma non vendere online ma non prodotto in abbonamento:** **Home**: cosa fai e dove, azione unica, prova vera (foto, recensioni, numeri), servizi con prezzo, chi siamo con la faccia, domande frequenti, contatti [[SEO best practices#Google premia l'"experience": metterci la faccia (video @orazio.timettonline)]]
- **Se pubblicità:** **Landing**: una promessa, una prova, un'azione, nessun menu
- **Se ricerca in zona:** **Pagina servizio o zona**: prezzo da, tempi, foto di lavori fatti lì, domanda e risposta, pulsante
- **Se catalogo e ordini:** **Scheda prodotto**: foto vere, prezzo, disponibilità, consegna e reso sopra la piega, recensioni sotto
- **Se prodotto in abbonamento:** **Home del prodotto**: demo vera e utilizzabile o video dello schermo, prezzi, domande; nessuna immagine generica [[AI crap to avoid]]
- **Se webapp:** **Webapp**: prima schermata con il lavoro di oggi, azione principale in un tocco, ricerca sempre raggiungibile
- **Se dashboard:** **Dashboard**: una riga di numeri, un grafico principale, una tabella; card tutte uguali da evitare
- **Se app negli store oppure PWA:** **App**: massimo 5 voci in basso, azioni nella metà inferiore dello schermo, bersagli da almeno 44 pt (iOS) o 48 dp (Android) [[apple design guidelines]]
- **Se login:** **Accesso**: una schermata, errori accanto al campo, "password dimenticata" visibile
- **Se pagine pubbliche:** **404** con ricerca o link utili [[custom 404 pages]]; pagine legali nel footer

### 4.4 Componenti
*Si apre se: c'è un'interfaccia.*

- Si guarda Component Gallery prima di scrivere: 95 design system veri, con varianti e stati [[design with AI#8 librerie UI da collegare a Claude Code o Codex (video @lucadidomenicostudio)]]
- **Se webapp oppure pannello del titolare:** Base: shadcn/ui, personalizzato con i colori e i raggi della direzione scelta; mai lasciato com'è di fabbrica
- **Se pagine pubbliche:** Sito: componenti Astro propri; da 21st.dev, OriginKit o Aceternity UI al massimo un pezzo forte per pagina
- **Se AI:** Interfacce AI: Beautiful UI per testo che arriva e caricamenti, Thinking Orbs per l'attesa
- **Se app negli store:** App: componenti nativi di Expo e React Native; le librerie web qui sopra non funzionano, valgono come idee
- Ogni componente ha tutti gli stati: normale, sopra, premuto, fuoco, disattivato, caricamento, vuoto, errore, successo
- **Se webapp oppure app negli store:** Skeleton al posto dello spinner; aggiornamento immediato con ritorno indietro se il server rifiuta [[AI crap to avoid]]
- Icone: Phosphor o Tabler, un solo stile e spessore ◇; Lucide è tra i segni di "fatto con l'AI" [[AI crap to avoid]]

### 4.5 Quanto movimento
**Quanto si deve muovere?**

*Si apre se: c'è un'interfaccia.*

- **Poco: chi lo usa ha fretta**
    - Micro-interazioni: pulsante premuto, copia riuscita, trascinamento per aggiornare, conferma con pressione lunga [[design with AI#10 micro-interazioni che l'AI non fa se non gliele chiedi (video @waithowstudio)]]
    - transitions.dev per menu, finestre, avvisi
- **Il giusto: deve sembrare curato**
    - Come sopra, più ingressi allo scroll (una volta sola) e 13 dettagli "premium" [[design with AI#13 micro-interazioni che fanno sembrare un sito "premium", parte 1 (video @shiv.remastered)]]
    - Lottie o Rive per icone e illustrazioni
- **Tanto: l'effetto è parte della vendita**
    - GSAP Skills per scroll, pinning, parallax; Spline per il 3D; Shader Gradient per gli sfondi
    - Una sola scena forte per pagina; su telefoni lenti si mostra un'immagine ferma ◇

> Sempre: `prefers-reduced-motion` rispettato, solo `transform` e `opacity`, 60 fotogrammi al secondo su un telefono medio.

### 4.6 Immagini
**Da dove vengono le immagini?**

*Si apre se: c'è un'interfaccia.*

- **Il cliente ha foto buone o si possono fare**
    - Scelta migliore per chi vende fiducia: volti, luogo, lavori fatti
    - Lista di 10 scatti da mandare al cliente, orizzontali e verticali ◇
- **Ha foto, ma scarse**
    - Ritocco con i prompt "4K effect" e "product ad", senza cambiare ciò che si vede [[design with AI#Prompt per modificare foto con l'AI (post Instagram @innovation)]]
- **Non ha niente**
    - Illustrazioni SVG con Quiver, 3D, oppure tipografia grande senza foto
    - Mai persone, piatti o lavori inventati dall'AI presentati come veri: è pubblicità ingannevole ◇

### 4.7 Testi dell'interfaccia
*Si apre se: c'è un'interfaccia.*

- Parole del cliente, prese da recensioni e messaggi veri; niente slogan, niente "non è X, è Y", niente emoji [[AI crap to avoid]]
- Pulsanti con verbo e oggetto ("Prenota il taglio"), errori che dicono cosa fare
- **Se webapp oppure app negli store:** Schermate vuote con la prima azione da fare e un esempio

### 4.8 Chiaro o scuro
**Tema chiaro o scuro?**

*Si apre se: c'è un'interfaccia.*

- **Solo chiaro**
    - Scelta normale per siti di attività locali: metà delle prove da fare
- **Entrambi, segue il telefono**
    - Per app e strumenti usati ogni giorno; colori come variabili dal primo giorno
- **Solo scuro**
    - Locali notturni, video, monitoraggio continuo

### 4.9 Controllo della grafica prima di mostrarla
*Si apre se: c'è un'interfaccia.*

- Playwright fa gli screenshot a 390, 768 e 1440 px e Claude li guarda uno per uno
- `/impeccable` e Web Design Guidelines trovano i difetti; la lista di [[AI crap to avoid]] deve dare zero voci
- Contrasto almeno 4,5:1 per i testi e 3:1 per pulsanti e testi grandi
- Il cliente commenta sul sito vero con Agentation, non via messaggi vocali

### 4.10 Logo
**Quale lavoro sul logo?**

*Si apre se: logo oppure nessuna identità oppure identità datata.*

- **Logo nuovo**
    - logo-design-skill o Quiver: 3 proposte in bianco e nero, il colore dopo [[4+3 logos#logo-design-skill nel dettaglio (video @tunestechtips)]]
    - 4 versioni: principale, secondaria, semplificata, submark [[4+3 logos#I 4 loghi di un brand, con esempi (post @expert.pitch)]]
- **Ridisegno di uno esistente**
    - Tracciato pulito in SVG, stessa idea, proporzioni corrette; confronto affiancato per il cliente
- **Il logo c'è già e va bene**
    - Si chiede il file vettoriale; se esiste solo un JPG, si ritraccia
- **Logo animato o in 3D**
    - 3dsvg.design o Blender per il 3D, Lottie o SVG animato per il sito [[3D logo]] [[4+3 logos#3dsvg.design: logo in 3D animato (video @setupsai)]]

> Prove: leggibile a 16 px, in un solo colore, su fondo chiaro e scuro, in cerchio come foto profilo. Consegna: SVG, PNG, favicon, icona app, `og:image`. Ricerca di marchi simili su EUIPO e UIBM prima di dirlo definitivo ◇.

### 4.11 Video
**Che video serve?**

*Si apre se: video.*

- **Presentare un software**
    - Shotbase per registrare lo schermo con zoom, Raylight per le inquadrature, Remotion o HyperFrames per montarlo nel codice [[design with AI#Video di lancio del software in 10 minuti, tool gratuiti (video @adrien.ninet)]]
- **Clip brevi per social e annunci**
    - Verticale 9:16, prime 2 secondi con il risultato, sottotitoli sempre; 36 formati in [[ads formats]]
- **Tanti video uguali con dati diversi**
    - Remotion: un modello, un file di dati, cento video. Gratis fino a 3 persone in azienda (verificato il 27/12/2026)
- **Video dentro una pagina**
    - Cloudflare Stream, parte solo se visibile, senza audio, con immagine di copertina

> Ordine: testo, storyboard di 6-10 riquadri approvato, montaggio, sottotitoli. Musica con licenza commerciale. Volti e voci sintetici vanno dichiarati (AI Act, art. 50; verificato il 27/12/2026).

### 4.12 3D
**Che 3D serve?**

*Si apre se: 3D.*

- **Un oggetto da foto**
    - Nano Banana per le viste, Meshy per il modello [[Modelli 3D da foto (Nano Banana e Meshy)]]
- **Una scena da modellare**
    - Blender con le 94 Blender Skills [[Claude skills and plugins#Blender Skills: 94 skill per usare Claude Code come artista 3D (video @dario.fontanel)]]
- **Un ambiente interno**
    - HomeByMe [[3D interior modeling]]
- **Un oggetto che si muove nel sito**
    - Spline, oppure file GLB compresso sotto 2 MB ◇ con immagine ferma mentre carica

### 4.13 Presentazione
**Che presentazione serve?**

*Si apre se: presentazione.*

- **Da parlare davanti a persone**
    - Una frase per slide, numero grande, niente paragrafi
- **Da inviare e leggere**
    - Titoli che da soli raccontano tutto, fonte sotto ogni numero

> Strumenti in [[App AI per presentazioni]].

### 4.14 Foto e grafiche per social
*Si apre se: grafiche social.*

- Formati: 1080×1350 per il feed, 1080×1920 per storie e reel ◇
- HTML con i colori del marchio trasformato in immagini con Puppeteer: il prossimo post costa un minuto
- Prompt con vincoli su cosa non deve cambiare [[design with AI#Altri 10 prompt per modificare foto con l'AI (post @longliveai)]]

## 5. Evergreens for optimization
Il blocco "sempre" vale per ogni prodotto e si copia già fatto. Il resto si accende con le risposte date prima. Ogni voce ha un controllo che risponde sì o no.

```mermaid
flowchart LR
  S["Sempre"] --> X1["5.1 Sicurezza"] & X11["5.11 Test"] & X12["5.12 Git e ritorno indietro"] & X14["5.14 Costi"] & X17["5.17 Manutenzione"]
  P["Pagine pubbliche"] --> X3["5.3 Cookie"] & X4["5.4 Partita IVA e obblighi"] & X7["5.7 SEO"] & X8["5.8 Citazioni AI"] & X10["5.10 Velocità"] & X6["5.6 Accessibilità"]
  LG["Login"] --> A1["5 attacchi di prova"] & X2["5.2 GDPR: scarica ed elimina i dati"]
  PG["Pagamenti"] --> B1["Webhook firmati, test sui soldi"] & X4
  AI["AI"] --> C1["Tetto di spesa, 30 prove, avviso AI Act"]
  ST["Store"] --> X9["5.9 ASO"] & D1["14 giorni di test su Google"]
  MC["Tanti clienti"] --> E1["Prova di isolamento tra attività"]
  AD["Pubblicità"] --> F1["Banner con rifiuto alla pari"]
```

### 5.0 Dati personali
**Quali dati personali passano dal prodotto?**

- **Nessuno**
    - Niente form, niente statistiche con identificativi: restano i soli obblighi di trasparenza
- **Nomi, contatti, ordini, appuntamenti**
    - Regole normali del GDPR: blocchi 5.2 e 5.3
- **Salute, minori, biometria, dati giudiziari**
    - Consulente privacy prima di scrivere codice e valutazione d'impatto (DPIA) da considerare ◇
    - Dati cifrati, accessi registrati, niente invio a modelli AI esterni senza accordo

### 5.0b Dimensione del cliente
**Il cliente ha almeno 10 dipendenti o più di 2 milioni di fatturato o di bilancio?**

*Si apre se: vendere online oppure prodotto in abbonamento oppure comprare oppure prenotare.*

- **No**
    - È una microimpresa: per i servizi è esente dall'European Accessibility Act (verificato il 19/12/2026). Le regole di 5.6 si seguono comunque
- **Sì**
    - E-commerce e servizi ai consumatori devono rispettare l'EAA dal 28/6/2025 (verificato il 19/12/2026): EN 301 549, WCAG 2.1 AA, dichiarazione di accessibilità [[Accessibilità (WCAG ed EAA)]]

### 5.1 Cybersecurity

- [ ] HTTPS, header di sicurezza (CSP, HSTS, `nosniff`), chiavi solo nel server, `.env` fuori da Git, ricerca di segreti con gitleaks
- [ ] Dipendenze aggiornate e `npm audit` senza problemi alti; skill e plugin letti prima di installarli [[AI for cybersecurity#Controllare le skill prima di installarle (video @semplice.ai)]]
- [ ] Cloudflare security-audit-skill come ultimo controllo [[AI for cybersecurity#Cloudflare security-audit-skill (video @waitwhatdidyoudo)]]
- [ ] **Se moduli di contatto oppure login oppure AI oppure API pubblica:** Limite di richieste per IP e per utente; Turnstile sui moduli pubblici [[prompts for cybersecurity#Il prompt anti-bot che mancava (video @dk.mindset)]]
- [ ] **Se moduli di contatto oppure pannello del titolare oppure chat o recensioni oppure catalogo e ordini oppure ricerca:** Ogni dato in arrivo validato sul server con uno schema; query sempre parametrizzate; testo degli utenti mostrato come testo
- [ ] **Se login:** Password solo tramite libreria (Argon2id o scrypt), 2FA per chi amministra, messaggio uguale per utente inesistente e password sbagliata [[zero-knowledge passwords]]
- [ ] **Se login:** 5 attacchi di prova: dati di un altro utente, pagina admin da utente normale, login a raffica, link di reset riusato, sessione rubata dopo il logout [[prompts for cybersecurity#5 prompt per testare se un'app vibe-coded è sicura (video @lucadidomenicostudio)]]
- [ ] **Se un prodotto per tanti clienti:** Prova automatica: l'attività A non legge né scrive nulla dell'attività B, su ogni tabella ◇
- [ ] **Se pagamenti:** Prezzo ricalcolato sul server, firma dei webhook verificata, nessun dato di carta che passa da noi
- [ ] **Se file caricati:** Tipo reale del file controllato, nome rigenerato, link che scadono
- [ ] **Se AI:** Il modello non riceve chiavi né permessi; ciò che produce si valida come input di un estraneo
- [ ] **Se API pubblica:** CORS chiuso ai domini noti; CORS non sostituisce l'autorizzazione
- [ ] **Se server noleggiato oppure server del cliente:** SSH solo con chiave, firewall, aggiornamenti automatici, pannelli non esposti su internet
- [ ] **Se Web3:** Limiti e pausa di emergenza nel contratto, chiave di amministrazione multi-firma [[Sicurezza degli smart contract]]

### 5.2 GDPR

- [ ] **Se dati di contatto oppure dati delicati:** Tabella dei dati: quale dato, perché, base giuridica, per quanto tempo, chi lo riceve. Si genera dallo schema del database ◇ [[GDPR e cookie]]
- [ ] **Se dati di contatto oppure dati delicati:** Il titolare è il cliente, tu sei responsabile del trattamento: accordo scritto (art. 28) con lui e con ogni fornitore usato ◇
- [ ] **Se dati di contatto oppure dati delicati:** Dati in UE quando il fornitore lo permette; cancellazione automatica alla scadenza scritta in tabella
- [ ] **Se login:** Scarica i miei dati ed elimina il mio account, senza scrivere a nessuno
- [ ] **Se dati di contatto oppure dati delicati:** Se i dati escono per errore, 72 ore per avvisare il Garante: chi fa cosa è scritto prima ◇
- [ ] **Se AI:** Fornitore del modello con accordo sui dati e senza addestramento sui testi del cliente

### 5.3 Privacy e cookie policy

- [ ] **Se pagine pubbliche oppure webapp oppure app negli store:** Informativa scritta sui servizi davvero usati, non copiata [[privacy policy]]
- [ ] **Se pagine pubbliche:** Zero richieste verso altri domini prima del consenso: font in casa, mappe e video dopo un clic [[AI crap to avoid#Checklist legale prima di pubblicare un sito fatto con l'AI (video @datapizza)]]
- [ ] **Se pagine pubbliche ma non pixel pubblicitari:** Solo cookie tecnici e statistiche anonime: il banner non serve, basta l'informativa (Garante, linee guida 2021; verificato il 27/12/2026)
- [ ] **Se pixel pubblicitari:** Banner con "Accetta", "Rifiuta" e X alla pari; X vale rifiuto; pixel solo dopo il sì; scelta ricordata 6 mesi; link per cambiarla nel footer
- [ ] **Se app negli store:** Etichette privacy di App Store e sezione sicurezza dei dati di Google Play uguali all'informativa

### 5.4 Obblighi del sito o dell'app

- [ ] Contratto con il cliente: cosa è compreso, quante revisioni, di chi è il codice, canone di manutenzione ◇ [[documents]]
- [ ] **Se pagine pubbliche:** Partita IVA in homepage, più ragione sociale, sede, REA e capitale se è una società
- [ ] **Se vendere online oppure prodotto in abbonamento oppure comprare:** Condizioni di vendita, prezzi IVA inclusa, recesso di 14 giorni (dove la legge lo prevede) spiegato prima del pagamento [[terms and conditions]]
- [ ] **Se vendere online oppure prodotto in abbonamento oppure comprare oppure pagamento con carrello oppure link di pagamento:** Funzione di recesso online verso i consumatori (art. 54-bis Codice del consumo; verificato il 27/12/2026)
- [ ] **Se abbonamenti:** Disdetta facile quanto l'iscrizione, rinnovo scritto accanto al prezzo
- [ ] **Se pagamenti:** Fattura elettronica o corrispettivi: lo decide il commercialista del cliente prima del lancio ◇
- [ ] **Se AI:** Avviso "stai parlando con un'AI" e contenuti generati segnalati (AI Act, art. 50)
- [ ] **Se chat o recensioni:** Regole della community, segnalazione dei contenuti, recensioni con spiegato come si verificano ◇

### 5.5 Gestione del database

- [ ] **Se c'è un database:** Schema disegnato prima del codice in `docs/DATABASE.md`, con un diagramma e i vincoli nel database [[Database]]
- [ ] **Se c'è un database:** Indice su ogni campo usato per filtrare o ordinare; niente N+1, niente `SELECT *`, liste a pagine di 20-50 [[AI crap to avoid]]
- [ ] **Se pagamenti oppure catalogo e ordini oppure prenotazioni:** Soldi in centesimi interi, date in UTC, operazioni collegate in un'unica transazione
- [ ] **Se c'è un database:** Modifiche allo schema con migrazioni versionate, prima su una copia, mai a mano in produzione
- [ ] **Se c'è un database:** Backup 3-2-1: 3 copie, 2 supporti, 1 altrove. Un ripristino provato prima del lancio e ogni 3 mesi [[make backups]]
- [ ] **Se Supabase:** Row-level security provata con due utenti diversi
- [ ] **Se Convex:** Controllo di identità e attività come prima riga di ogni funzione pubblica
- [ ] **Se pannello del titolare:** Cancellazione morbida (campo `eliminato_il`) e registro di chi ha cambiato cosa

### 5.6 Accessibilità

- [ ] **Se pagine pubbliche oppure webapp:** Tutto usabile da tastiera, fuoco visibile, etichette vere sui campi, un solo H1, testo alternativo
- [ ] **Se app negli store:** VoiceOver e TalkBack provati sul percorso principale, testo ingrandito al 200%
- [ ] **Se pagine pubbliche oppure webapp:** axe senza errori critici o gravi, più una prova a mano con VoiceOver
- [ ] **Se cliente sopra la soglia EAA:** Dichiarazione di accessibilità pubblicata e contatto per le segnalazioni

### 5.7 SEO

- [ ] **Se pagine pubbliche:** Titolo e descrizione unici, H1 con ciò che cerca la gente, indirizzi leggibili, link interni, `og:image` [[SEO best practices#On-page SEO in 60 secondi (video @zach_weup)]]
- [ ] **Se pagine pubbliche:** `sitemap.xml`, `robots.txt`, canonical, 404 vera; Search Console e Bing Webmaster il giorno del lancio [[Google Search Console]]
- [ ] **Se pagine pubbliche:** JSON-LD del tipo giusto: `LocalBusiness`, `Product`, `Article`, `FAQPage` solo se le domande sono in pagina
- [ ] **Se ricerca in zona:** Recensioni chieste con un link dopo ogni lavoro, risposta a tutte
- [ ] **Se ha già un sito:** Confronto del traffico pagina per pagina a 7 e 28 giorni dal passaggio
- [ ] **Se webapp ma non pagine pubbliche:** `noindex` su tutto ciò che sta dietro login
- [ ] **Se più lingue:** `hreflang` reciproco tra le lingue
- [ ] **Se un prodotto per tanti clienti e pagine pubbliche:** Pagine di attività diverse con testi diversi: fotocopie della stessa pagina non si posizionano ◇

### 5.8 Farsi citare dalle AI (AEO, GEO)

- [ ] **Se pagine pubbliche:** Contenuto già nell'HTML e bot delle AI ammessi in `robots.txt`
- [ ] **Se ricerca non locale oppure blog e contenuti oppure prodotto in abbonamento:** Domanda come titolo, risposta in 40-60 parole subito sotto ◇, tabella di confronto, data e autore [[AIO best practices]]
- [ ] **Se pagine pubbliche:** Prova mensile: 10 domande da cliente a ChatGPT, Claude, Perplexity e Gemini, si segna chi viene citato ◇

### 5.9 Farsi trovare negli store (ASO)

- [ ] **Se app negli store:** Nome con la parola cercata, sottotitolo con il beneficio, primi 3 screenshot che spiegano tutto ◇
- [ ] **Se app negli store:** Recensione chiesta dopo un'azione riuscita, mai all'avvio ◇
- [ ] **Se app negli store:** App Store Preflight e account di prova per il revisore [[Pubblicazione sugli store#App Store Preflight: plugin Claude che controlla l'app prima dell'invio (video @motionreel.app)]]

### 5.10 Velocità

- [ ] **Se pagine pubbliche:** Lighthouse su telefono almeno 90 in ogni voce; LCP sotto 2,5 s, INP sotto 200 ms, CLS sotto 0,1
- [ ] **Se pagine pubbliche oppure webapp:** Immagini AVIF o WebP nella misura giusta con larghezza e altezza scritte, font in `woff2`, al massimo 2 famiglie [[speed-up the website#Squoosh e Lighthouse prima del lancio (video @buildwithnico)]]
- [ ] **Se webapp oppure app negli store:** Cache dei dati già letti, liste virtualizzate sopra 100 righe, codice diviso per pagina
- [ ] **Se app negli store:** Avvio sotto 2 secondi su un Android economico ◇ [[speed-up the app]]
- [ ] **Se un prodotto per tanti clienti oppure prodotto in abbonamento:** Prova con k6: 100 utenti insieme sul percorso principale ◇ [[speed-up the website#Lo "scaling cliff": 10 utenti ok, 1.000 utenti crash (video @mattmurphyai)]]

### 5.11 Test

- [ ] Un test Playwright (Maestro per l'app ◇) che percorre l'azione principale, eseguito a ogni modifica
- [ ] **Se pagine pubbliche oppure webapp oppure app negli store:** Le 10 prove da utente normale: doppio clic, tasto indietro, due schede, rete lenta, foto HEIC, nome con emoji o apostrofo, telefono piccolo, fuso diverso, sessione scaduta, incolla con spazi [[Testing#10 modi in cui un utente normale rompe un'app vibe-coded (video @ryannaghib)]]
- [ ] **Se pagamenti oppure prenotazioni oppure abbonamenti:** Test automatici su calcoli, disponibilità e soldi, scritti prima del codice
- [ ] **Se app negli store:** Un iPhone vero e un Android vero, non solo il simulatore
- [ ] **Se AI:** Le 30 domande di prova con punteggio minimo deciso prima
- [ ] **Se lavori automatici:** Prova di guasto: si spegne un servizio e si controlla che arrivi l'avviso ◇

### 5.12 Git, pubblicazione, ritorno indietro

- [ ] Un ramo per funzione, commit piccoli, controlli automatici su GitHub Actions: tipi, lint, test, build [[Git e CI-CD]]
- [ ] Ogni modifica ha un indirizzo di anteprima da mandare al cliente; ritorno alla versione prima in un clic, provato una volta
- [ ] **Se app negli store:** EAS Build ed EAS Update per le correzioni senza revisione; versioni native sempre dalla revisione ◇
- [ ] **Se un prodotto per tanti clienti:** Funzioni nuove accese prima per un'attività sola, poi per tutte ◇

### 5.13 Controllo dopo il lancio

- [ ] **Se pagine pubbliche oppure webapp:** Uptime Kuma o servizio simile che prova la pagina ogni minuto ◇
- [ ] **Se webapp oppure app negli store:** Sentry per gli errori, con dati personali mascherati ◇
- [ ] **Se moduli di contatto oppure prenotazioni oppure pagamenti:** Una richiesta finta al giorno, automatica: se il form smette di funzionare lo scopri prima del cliente ◇
- [ ] **Se lavori automatici:** Avviso se un lavoro non parte, non solo se fallisce

### 5.14 Costi

- [ ] **Se c'è un prodotto da costruire:** Tetto o avviso di spesa su ogni servizio prima di pubblicare; costi intestati al cliente o dentro il canone [[Costi cloud e limiti di spesa]]
- [ ] **Se AI:** Tetto per utente al giorno e modello più piccolo che supera le prove
- [ ] **Se Convex:** Convex gratuito basta per molte attività piccole: 1 milione di chiamate al mese, poi 25 $ per sviluppatore (verificato il 27/12/2026)
- [ ] **Se un prodotto per tanti clienti:** Costo mensile per attività calcolato su dati veri: serve per decidere il canone

### 5.15 Statistiche e conversioni

- [ ] **Se pagine pubbliche:** Un numero solo da guardare: quante persone fanno l'azione unica su cento visite
- [ ] **Se pagine pubbliche ma non pixel pubblicitari:** Plausible, Umami o Cloudflare Web Analytics, senza cookie ◇
- [ ] **Se pixel pubblicitari:** GA4 con Consent Mode e i pixel, dopo il consenso [[Google Analytics]]
- [ ] **Se trovare clienti oppure vendere online oppure prodotto in abbonamento:** A/B test solo con abbastanza visite; sotto le mille al mese si parla con 5 persone ◇ [[A-B test e conversioni]]
- [ ] **Se webapp oppure app negli store:** Quanti arrivano alla prima azione utile e quanti tornano dopo 7 giorni ◇

### 5.16 Consegna e lancio

- [ ] Video di 3 minuti per il cliente: come si cambia un prezzo, dove arrivano le richieste ◇
- [ ] **Se ricerca in zona:** Il giorno stesso: scheda Google aggiornata col link, QR in negozio, messaggio ai clienti che hanno dato il consenso ◇
- [ ] **Se prodotto in abbonamento oppure contenuti o community:** Elenco di posti dove pubblicare [[launching#PlacesToPostYourStartup, cosa c'è dentro (video @mudasirdevv)]]
- [ ] **Se app negli store:** 14 giorni di test chiuso su Google e margine per un rifiuto di Apple messi in calendario

### 5.17 Manutenzione

- [ ] Ogni mese: dipendenze, backup ripristinato, errori nuovi, spesa, pagine lente. Lo fa un lavoro programmato di Claude Code e manda un riepilogo ◇
- [ ] Ogni soluzione buona torna nella BASE o nel modulo, così il cliente dopo parte da lì
- [ ] **Se app negli store:** Ogni anno: nuova versione di iOS e Android, rinnovo Apple

## Combinazioni da evitare

- Hai scelto "nessun dato salvato", ma ci sono funzioni che devono salvare dati: serve Convex o Supabase (2.4).
- Un prodotto per molti clienti pubblicato a nome di ciascuno: ogni cliente deve inviare la sua app dal suo account. Se sono più di 3-4, conviene l'app unica (2.3).
- Contenuti digitali venduti dentro l'app: serve il pagamento in-app con RevenueCat (3.4).
- Il pagamento in-app serve solo dentro App Store e Google Play.
- "Gira da solo" e "App Store" insieme: probabilmente basta un avviso su un'app che la persona ha già.
- Dati delicati e AI esterna: prima il consulente privacy, oppure AI nella sede del cliente (3.15).
- Hai scelto "nessun dato personale", ma le funzioni accese ne raccolgono (5.0).
- La direzione energica stanca in uno strumento usato tutto il giorno: usa "Uno strumento di lavoro" (4.2).
- Prodotto già pronto e app negli store: controlla prima se quel prodotto ha già la sua app.

## Pezzi riutilizzabili
Si costruiscono una volta sola, la prima volta che un cliente li chiede, e poi si copiano. In `cliente.config.ts` sta tutto ciò che cambia: nome, contatti, orari, servizi, colori, font, lingue, moduli accesi. ◇

| Modulo | Contiene | Serve se |
|---|---|---|
| **M-SITO** | Header, prima schermata, servizi con prezzo, prove, chi siamo, domande, contatti, footer legale, 404 | pagine pubbliche |
| **M-LEGALE** | Informativa generata dai servizi accesi, banner solo se serve, condizioni, recesso online | pagine pubbliche oppure webapp oppure app negli store |
| **M-FORM** | Form, Turnstile, controllo sul server, email al cliente e a chi scrive | moduli di contatto |
| **M-SEO** | Meta, JSON-LD per settore, sitemap, `og:image` generata, redirect | pagine pubbliche |
| **M-ACCESSO** | Better Auth, 2FA, reset, ruoli, scarica ed elimina account | login |
| **M-AGENDA** | Servizi, operatori, orari, eccezioni, prenotazione senza doppioni, disdetta | prenotazioni |
| **M-PAGAMENTI** | Checkout, webhook, rimborso, acconto, stato abbonamento | pagamenti |
| **M-ADMIN** | Elenco, scheda, modifica, cerca, esporta, registro: generati dallo schema | pannello del titolare |
| **M-AVVISI** | Email, push, WhatsApp dietro una sola funzione, con preferenze e chiave unica | avvisi |
| **M-FILE** | Caricamento, conversione, link che scadono | file caricati |
| **M-NUMERI** | Tre numeri, un grafico, una tabella, esporta CSV | dashboard |
| **M-AI** | Chiamata con schema, RAG con fonti, tetto di spesa, 30 prove | AI |
| **M-CONTROLLI** | GitHub Actions con tipi, test, axe, Lighthouse, gitleaks, richieste esterne | sempre |

**Catena veloce, dalla richiesta alla consegna** ◇
1. **Richiesta**: Claude compila da solo le risposte da sito, scheda Google e social; il cliente conferma, non scrive.
2. **Scheda**: base, moduli, pagine, evergreen accesi. Tu approvi insieme alla direzione grafica.
3. **Montaggio**: BASE più moduli più `cliente.config.ts`. Il sito è già navigabile con i testi veri.
4. **Pezzo unico**: il tempo vero si spende su una cosa sola che questo cliente ha e gli altri no.
5. **Controlli**: M-CONTROLLI gira da solo a ogni modifica; un rosso blocca.
6. **Pubblicazione**: tu approvi l'anteprima, il cliente riceve link e video di 3 minuti.
7. **Ritorno**: ciò che è venuto meglio entra nella BASE.

## Partenze pronte per settore
Risposte già compilate: si cambia solo ciò che per quel cliente è diverso.

### Barbiere o parrucchiere: farsi trovare e far prenotare
- Percorso: uno solo → trovare clienti → ricerca in zona → prenotare → pagine pubbliche → webapp → Google Maps, Apple Maps, directory → Convex
- Pagine o schermate: Home, listino, prenota, chi siamo, dove siamo
- Funzioni: account e accesso, agenda e prenotazioni, avvisi e promemoria, email dal prodotto, pannello del titolare
- Moduli: M-SITO, M-LEGALE, M-SEO, M-ACCESSO, M-AGENDA, M-ADMIN, M-AVVISI
- Direzione grafica: calda e artigianale
- Da non dimenticare: Durata diversa per servizio e per operatore, disdetta fino a X ore prima

### Barbiere già pieno: solo gestionale appuntamenti
- Percorso: uno solo → gestire attività → appuntamenti e prenotazioni → solo il titolare → no, o il cliente ha un modo di lavorare suo → webapp → app negli store → React Native con Expo (scelta normale) → del cliente → Convex
- Pagine o schermate: Oggi, settimana, nuovo appuntamento, clienti, incassi
- Funzioni: account e accesso, agenda e prenotazioni, avvisi e promemoria, pannello del titolare
- Moduli: M-LEGALE, M-ACCESSO, M-AGENDA, M-ADMIN, M-AVVISI
- Direzione grafica: uno strumento di lavoro che non stanca
- Da non dimenticare: Nuovo appuntamento in meno di 10 secondi con una mano

### Ristorante o pizzeria
- Percorso: ha già un sito → uno solo → trovare clienti → ricerca in zona → dai social → prenotare → pagine pubbliche → Google Maps, Apple Maps, directory → Convex
- Pagine o schermate: Home, menu, prenota un tavolo, eventi, dove siamo
- Funzioni: agenda e prenotazioni, avvisi e promemoria, email dal prodotto, più lingue
- Moduli: M-SITO, M-LEGALE, M-SEO, M-AGENDA, M-AVVISI
- Direzione grafica: calda e artigianale
- Da non dimenticare: Menu in HTML con allergeni, mai solo PDF; link a chi fa consegne

### B&B o affittacamere
- Percorso: uno solo → trovare clienti → ricerca in zona → ricerca non locale → prenotare → pagine pubbliche → Google Maps, Apple Maps, directory → sito statico
- Pagine o schermate: Home, camere, zona, come arrivare, prenota
- Funzioni: agenda e prenotazioni, blog, pagine e contenuti, avvisi e promemoria, email dal prodotto, più lingue
- Moduli: M-SITO, M-LEGALE, M-SEO, M-AGENDA, M-AVVISI
- Direzione grafica: elegante e riservata
- Da non dimenticare: Codice identificativo (CIN) esposto ◇, sincronia con Booking e Airbnb

### Avvocato, commercialista, architetto
- Percorso: uno solo → trovare clienti → ricerca in zona → ricerca non locale → chiedere un preventivo → pagine pubbliche → Google Maps, Apple Maps, directory → sito statico
- Pagine o schermate: Home, una pagina per materia, persone, articoli, contatti
- Funzioni: blog, pagine e contenuti, moduli e contatti, email dal prodotto
- Moduli: M-SITO, M-LEGALE, M-FORM, M-SEO
- Direzione grafica: elegante e riservata
- Da non dimenticare: Regole dell'ordine professionale sulla pubblicità ◇

### Studio medico, dentista, fisioterapista
- Percorso: uno solo → trovare clienti → ricerca in zona → prenotare → pagine pubbliche → Google Maps, Apple Maps, directory → Convex
- Pagine o schermate: Home, prestazioni, medici, prenota, contatti
- Funzioni: agenda e prenotazioni, avvisi e promemoria, email dal prodotto
- Moduli: M-SITO, M-LEGALE, M-SEO, M-AGENDA, M-AVVISI
- Direzione grafica: naturale e curata
- Da non dimenticare: Nessun sintomo nel form; il motivo della visita si dice a voce ◇

### Idraulico, elettricista, impresa edile
- Percorso: uno solo → trovare clienti → ricerca in zona → pubblicità → chiamare o scrivere su WhatsApp → pagine pubbliche → Google Maps, Apple Maps, directory → sito statico
- Pagine o schermate: Home, urgenze, una pagina per servizio, zone, lavori fatti
- Funzioni: moduli e contatti
- Moduli: M-SITO, M-LEGALE, M-FORM, M-SEO
- Direzione grafica: precisa e affidabile
- Da non dimenticare: Numero sempre visibile, tempi di intervento, prezzo di uscita

### Palestra o centro sportivo
- Percorso: ha già un sito → uno solo → trovare clienti → ricerca in zona → pubblicità → dai social → prenotare → pagine pubbliche → Google Maps, Apple Maps, directory → Convex
- Pagine o schermate: Home, corsi e orari, istruttori, prezzi, lezione di prova
- Funzioni: account e accesso, agenda e prenotazioni, moduli e contatti, avvisi e promemoria, email dal prodotto, pannello del titolare
- Moduli: M-SITO, M-LEGALE, M-FORM, M-SEO, M-ACCESSO, M-AGENDA, M-ADMIN, M-AVVISI
- Direzione grafica: decisa ed energica
- Da non dimenticare: Posti per corso e lista d'attesa; certificato medico fuori dal sito

### Negozio che vuole vendere online
- Percorso: uno solo → vendere online → ricerca non locale → pubblicità → prodotti fisici → pagine pubbliche → sito statico
- Pagine o schermate: Home, categoria, scheda, carrello, pagamento, resi
- Funzioni: pagamenti, catalogo, carrello, ordini, blog, pagine e contenuti, moduli e contatti, avvisi e promemoria, email dal prodotto
- Moduli: M-SITO, M-LEGALE, M-FORM, M-SEO, M-PAGAMENTI, M-AVVISI
- Direzione grafica: calda e artigianale
- Da non dimenticare: Giacenza unica tra negozio e sito

### Artigiano o azienda B2B
- Percorso: ha già un sito → uno solo → trovare clienti → ricerca non locale → le contattiamo noi (email, LinkedIn) → chiedere un preventivo → pagine pubbliche → sito statico
- Pagine o schermate: Home, prodotti o lavorazioni, settori serviti, certificazioni, preventivo
- Funzioni: blog, pagine e contenuti, moduli e contatti, email dal prodotto, più lingue
- Moduli: M-SITO, M-LEGALE, M-FORM, M-SEO
- Direzione grafica: precisa e affidabile
- Da non dimenticare: Schede tecniche in HTML oltre al PDF

### Gestionale unico per tante attività dello stesso settore
- Percorso: un prodotto per tanti clienti → prodotto in abbonamento → ricerca non locale → pubblicità → pagine pubbliche → webapp → PWA → Convex
- Pagine o schermate: Sito con demo e prezzi; app con oggi, clienti, impostazioni attività
- Funzioni: account e accesso, ruoli e permessi, agenda e prenotazioni, pagamenti, abbonamenti e piani, blog, pagine e contenuti, moduli e contatti, avvisi e promemoria, email dal prodotto, dashboard, grafici, report, pannello del titolare
- Moduli: M-SITO, M-LEGALE, M-FORM, M-SEO, M-ACCESSO, M-AGENDA, M-PAGAMENTI, M-ADMIN, M-AVVISI, M-NUMERI
- Direzione grafica: precisa e affidabile
- Da non dimenticare: Attività nuova pronta in meno di 10 minuti, dati importati da Excel

### Ufficio che copia dati a mano
- Percorso: uno solo → automatizzare → passare dati da un'app all'altra → leggere fatture, contratti, scansioni → gira da solo → Convex
- Pagine o schermate: Pagina di stato, casi da controllare, registro
- Funzioni: file, foto, video, AI dentro il prodotto, lavori automatici, documenti: creare, firmare, leggere
- Moduli: M-FILE, M-AI
- Da non dimenticare: La persona resta sui casi incerti; si misura il tempo risparmiato

### Assistente AI sui documenti interni
- Percorso: uno solo → avere un assistente AI → webapp → server del cliente
- Pagine o schermate: Chat con fonti, elenco documenti, domande senza risposta
- Funzioni: account e accesso, file, foto, video, AI dentro il prodotto
- Moduli: M-LEGALE, M-ACCESSO, M-FILE, M-AI
- Direzione grafica: uno strumento di lavoro che non stanca
- Da non dimenticare: Ogni risposta mostra il documento e la pagina

### Logo e video per un'attività
- Percorso: uno solo → solo materiale visivo → logo → video
- Pagine o schermate: Tavola logo, file finali, 3 clip verticali
- Direzione grafica: calda e artigianale
- Da non dimenticare: Tutto dagli stessi colori e font

## Cosa c'era sul tuo foglio e cosa ho aggiunto
| La tua voce | Cosa mancava |
|---|---|
| Obiettivo | vendere, abbonamento, contenuti, dati, assistente AI, materiale visivo, Web3; e come arrivano le persone, quale azione, chi lo usa |
| Dove essere presente | PWA, programmi per computer, dentro WhatsApp, Google Maps, automazioni senza schermo; a nome di chi si pubblica; dominio ed email |
| Core funzionalità | 22 oltre ad accesso e prenotazioni, ognuna con la scelta concreta |
| Interfaccia grafica | logo, immagini, testi, tema chiaro o scuro, video, 3D, presentazioni, controllo finale; le tue sei voci sono riunite in 7 direzioni già pronte |
| Evergreens | obblighi italiani, accessibilità, citazioni AI, store, velocità, test, ritorno indietro, controllo, costi, statistiche, lancio, manutenzione |
| (non c'era) | quanti clienti useranno lo stesso prodotto: decide quanto lavoro si riusa |

## Fonti controllate online
Pagine lette il 27/12/2026, salvo dove indicato:
- Recesso online: [CMS](https://cms.law/it/ita/publication/diritto-di-recesso-online-introdotta-la-nuova-funzione-digitale-nel-codice-del-consumo), [Agenda Digitale](https://www.agendadigitale.eu/cultura-digitale/ecommerce-scatta-lobbligo-del-pulsante-di-recesso-come-adeguarsi/)
- Store: [linee guida Apple](https://developer.apple.com/app-store/review/guidelines/), [test chiuso Google Play](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en)
- AI Act, art. 50: [Goodwin](https://www.goodwinlaw.com/en/insights/publications/2026/08/alerts-technology-dpc-eu-ai-act-transparency-obligations-now-in-force)
- Cookie e statistiche: [linee guida del Garante](https://www.garanteprivacy.it/home/docweb/-/docweb-display/print/9677876)
- Hosting: [Vercel](https://vercel.com/terms), [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits), [Cloudflare](https://developers.cloudflare.com/workers/static-assets/billing-and-limitations)
- Backend: [Convex](https://www.convex.dev/pricing), [Supabase](https://supabase.com/pricing.md)
- Email, WhatsApp, pagamenti: [Resend](https://resend.com/pricing.md), [SendGrid](https://www.twilio.com/en-us/changelog/sendgrid-free-plan), [WhatsApp](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing), [Polar](https://polar.sh/resources/comparison/stripe)
- Licenze: [n8n](https://docs.n8n.io/n8n-community-license/community-license/license-faq), [Remotion](https://www.remotion.dev/docs/license/pricing), [Cal.diy](https://cal.com/blog/cal-diy-open-source-to-closed-source)
- European Accessibility Act: controllato il 19/12/2026, fonti nella sezione 6 di [[04 Guida generale webdev]]

## Collegamenti
- [[01 Home]] · [[03 Evergreen]] · [[04 Guida generale webdev]] · [[MOC Web]] · [[MOC App]] · [[MOC Design]] · [[MOC Sicurezza]] · [[MOC Business]]
