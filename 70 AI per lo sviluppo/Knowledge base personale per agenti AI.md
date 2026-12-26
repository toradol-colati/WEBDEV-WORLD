---
fonte: tiktok
url: https://www.tiktok.com/@simonerizzo98/video/7633483601371335958
creator: "@simonerizzo98"
data-video: 2026-04-27
tags: [video, ai, knowledge-base, rag]
evergreen: false
autore: ai
stato: non-verificato
---
# Knowledge base personale per agenti AI

Il video sostiene che l'investimento migliore con l'AI è costruirsi una propria knowledge base (memoria personale) da dare agli agenti: prima si convertono i documenti in markdown pulito, poi si sceglie uno dei tre tipi di memoria. I modelli miglioreranno da soli; i tuoi documenti puliti restano il vantaggio.

## Punti utili
- **Passo 1, documenti in markdown**: i PDF complessi e "sporchi" vanno convertiti in markdown leggibile dall'AI con modelli di parsing/OCR: DeepSeek OCR2, Paddle OCR3, Dots OCR (vedi anche Unlimited-OCR in [[helpful github repos]]).
- **Tre generazioni di memoria** (a schermo):
  - Gen I (~2022) **RAG**: embedding precalcolati in un database vettoriale; l'LLM riceve i pezzi (chunk) simili alla domanda. Ricerca semantica, "retrieval passivo".
  - Gen II (~2024) **Agentic File Search**: l'agente naviga i file come un umano, scansiona, ragiona e segue i riferimenti. "Esplorazione dinamica". Lo usano OpenClaw, Hermes, Claude Cowork.
  - Gen III (2026) **LLM Wiki**: la conoscenza viene "compilata" in una wiki/grafo di conoscenza persistente che cresce nel tempo, mantenuta dall'agente (link, pulizia, ingestion). Tu carichi solo i documenti.
- Vale sia per uso personale sia aziendale.
- Collegati: organizzazione delle cartelle per gli agenti in [[Claude project structure]]; Graphify e codebase-memory-mcp (grafo di conoscenza del codice) in [[Claude skills and plugins]].

## Da verificare
- Nomi e versioni esatte dei modelli OCR (DeepSeek OCR2, Paddle OCR3, Dots OCR).
- Quale progetto/repo è "LLM Wiki" (nel video "introdotto da meno di un mese", aprile 2026): non nominato con link.
- Che OpenClaw, Hermes e Claude Cowork usino davvero l'agentic file search.

> [!quote]- Trascrizione
> L'investimento migliore che puoi fare ad oggi con l'intelligenza artificiale è quello di costruirti la tua propria base di conoscenza, la knowledge base, la tua memoria personale. Per prima cosa devi convertire i tuoi PDF complessi e sporchi in documenti markdown leggibili dall'intelligenza artificiale. Per fare questo ci sono dei modelli appositi per il parsing, come DeepSeek OCR2, Paddle OCR3 e Dots OCR. Poi ci sono tre generazioni di memoria possibile che si può costruire. La prima è quella più tradizionale, un sistema RAG di Retrieval Documentary Generation dove si crea questo database vettoriale ed è utile per fare la ricerca semantica. Che cos'è la ricerca semantica? Ti permette, cioè permette al tuo agente di fare delle ricerche per concetti nei tuoi documenti e reperirne le informazioni. Poi, dato che siamo nell'era agentica, abbiamo l'agente file search e quindi l'agente naviga i file e i documenti come un essere umano, scansiona, ragiona e segue il filologico dei documenti e le varie citazioni di fonti. Questa è un'esplorazione dinamica. OpenClaw, Hermes, tutti questi, a Cloud Cowork, tutti questi agenti AI utilizzano l'agente file search. E poi abbiamo un nuovissimo approccio che è stato introdotto veramente da meno di un mese che si chiama LLM Wiki dove andiamo a creare quello che è un grafo di conoscenza dei vari documenti sotto forma di wiki che facciamo manutenere direttamente l'agente AI. Quindi noi ci dobbiamo preoccupare solamente di caricare i documenti e l'agente AI si occuperà di tutto, di gestire i link dei documenti, di pulirli, di fare la ingestion, tutto. A mio avviso questo è il migliore investimento che puoi fare perché i modelli AI andranno via sempre a crescere di intelligenza, di capacità, ma per rendere il modello AI personale, per farlo lavorare sui tuoi documenti, per far conoscere all'agente AI chi sei e cosa ti serve, devi costruire la tua base di conoscenza. E quindi devi già iniziare da adesso a pulire i documenti, a prepararla per l'agente AI di oggi e per l'agente AI del futuro. E solamente in questo modo potrai avere realmente un assistente agentico su misura su di te e sulle tue necessità, sia da privato che da azienda. E tu quale sistema di memoria stai utilizzando? Stai già preparando la knowledge base? Non ci avevi ancora pensato? Fammelo sapere con un commento qua sotto e seguimi per rimanere aggiornato sul mondo delle AI. Ciao!

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### RAG-Anything: RAG multimodale basato su grafo (post @dailydoseofds_)
Post Instagram del 2026-10-14: [link](https://www.instagram.com/p/DegUW7YG_O1/). Un RAG "classico" (Gen I sopra) non gestisce bene documenti con immagini, tabelle, equazioni e grafici. **RAG-Anything** è un sistema RAG tutto-in-uno, open source e multimodale, costruito su **LightRAG** dallo stesso team. Unisce RAG e grafo di conoscenza, quindi sta a metà tra Gen I e Gen III.
- Quattro fasi: 1) parsing del documento, 2) comprensione e analisi dei contenuti, 3) costruzione di un indice a grafo di conoscenza multimodale, 4) retrieval che tiene conto del tipo di contenuto.
- Dallo screenshot del README: licenza MIT, Python 3.10, su PyPI (v1.2.6), circa 2,1k stelle, paper arXiv 2410.05779.
- Per convertire prima i PDF scansionati: Unlimited-OCR in [[helpful github repos]].
- Da verificare: il link alla repo è solo nei commenti del post (probabilmente sotto HKUDS, il team di LightRAG, ma non è scritto).

> [!quote]- Testo del post
> RAG-Anything: All-in-One RAG System. Welcome to RAG-Anything. (badge: Project Page, arXiv 2410.05779, Based on LightRAG, Stars 2.1k, Python 3.10, PyPI v1.2.6, MIT license) (schema: Multi-modal Content Parsing → Graph-based Multi-modal Knowledge Grounding → Query/Response)
>
> Didascalia: "A graph-powered all-in-one RAG system! 🎯 Fully open-source and multimodal. Modern documents increasingly contain diverse multimodal content like text, images, tables, equations, charts, and multimedia. Naive RAG cannot handle it. RAG-Anything is a graph-driven, all-in-one multimodal document processing RAG system built on LightRAG. It supports all content modalities within a single integrated framework that is built through four stages: 1️⃣ Document parsing 2️⃣ Content understanding and analysis 3️⃣ Multimodal Knowledge Graph Index construction 4️⃣ Modality-aware retrieval. Built by the team behind LightRAG! GitHub repo in the comments!"

%% Sezione aggiunta da AI: video del 2026-12-17 %%
- Graphify per il codice + Obsidian (con kepano/obsidian-skills) per tutto il resto, uniti con `graphify --obsidian`: [[Claude skills and plugins#Graphify + Obsidian: meno token con Claude Code (post @sebastianhardy_)]]

%% Sezione aggiunta da AI: video del 2026-12-19 %%
### I 7 livelli di un second brain (video @itsnextwork)
Video di 6 secondi, senza audio: solo una grafica con il logo di Obsidian e il grafo delle note. I 7 livelli, in ordine: **Capture** (raccogliere), **Link** (collegare), **Organize** (organizzare), **Templates**, **Search** (cercare), **Ask AI** (interrogare le note con l'AI), **Build** (costruirci sopra). Il livello "Ask AI" corrisponde alle tre generazioni di memoria qui sopra.
- Da verificare: il video non spiega i livelli, li nomina soltanto (i "progetti" sono su commento "levels").
- Video: https://www.instagram.com/reel/DfCf5JvlPCk/

> [!quote]- Testo a schermo
> The 7 levels of a second brain. Lvl 1 Capture, Lvl 2 Link, Lvl 3 Organize, Lvl 4 Templates, Lvl 5 Search, Lvl 6 Ask AI, Lvl 7 Build. (nextwork)
