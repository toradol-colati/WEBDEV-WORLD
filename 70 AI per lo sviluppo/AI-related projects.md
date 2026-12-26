in some ways related to [[UGT useful project ideas]]

- RAG Document Chatbot (python, claude api, embeddings, chroma, streamlit)
- Autonomous AI agent (python, claude api, tool use, langgraph)
- ML Models as an API (python, pytorch, fastAPI, Docker)
- Recommendation engine (python, pandas, scikit-learn, flask)
- analytics dashboard (python, sql, plotly, streamlit)

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC AI tooling]]
- [[on backend]]: FastAPI e backend
- [[list of APIs]]: API utili

%% Sezione aggiunta da AI: video del 2026-12-16 %%
- Per il RAG Document Chatbot: RAG vs agentic file search vs LLM Wiki e modelli OCR per convertire i PDF in [[Knowledge base personale per agenti AI]]

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 5 progetti per farsi assumire (carosello @the.natasha.ai)
La lista qui sopra viene da questo carosello. Cosa fa ogni progetto, secondo le slide:
- **RAG Document Chatbot**: carichi un documento e ci parli; le risposte si basano sui tuoi file, non sono inventate.
- **Autonomous AI Agent**: un assistente che pianifica, chiama strumenti e finisce da solo compiti a più passi (per esempio cercare su un argomento e scrivere il report).
- **ML Model as an API**: allenare un modello (per esempio un classificatore di immagini o di sentiment) e servirlo come API pubblica.
- **Recommendation Engine**: suggerisce cosa piacerà a un utente (film, prodotti, canzoni) in base a cosa ha fatto prima, come Netflix o Spotify.
- **Analytics Dashboard**: prende dati grezzi, li pulisce e li trasforma in una dashboard interattiva.
- Consiglio della didascalia: documentare il lavoro su GitHub ed essere pronti a spiegare le scelte nei colloqui.
- Post: https://www.instagram.com/p/DdZGAbBE1LI/

> [!quote]- Testo delle slide
> Portfolio 2026. 5 Projects You Should Build to Get Hired in 2026.
> Project 01 RAG Document Chatbot: upload any document and chat with it, ask questions and get answers grounded in your own files, not made-up ones. Python, Claude API, Embeddings, Chroma, Streamlit.
> Project 02 Autonomous AI Agent: an assistant that plans, calls tools, and finishes multi-step tasks on its own, like researching a topic and writing the report. Python, Claude API, Tool Use, LangGraph.
> Project 03 ML Model as an API: train a model, say an image or sentiment classifier, and serve it as a live API anyone can send requests to. Python, PyTorch, FastAPI, Docker.
> Project 04 Recommendation Engine: suggests what a user will like next (movies, products, songs) from their past behavior, like Netflix or Spotify. Python, Pandas, scikit-learn, Flask.
> Project 05 Analytics Dashboard: pulls raw data, cleans it, and turns it into a live, interactive dashboard with the charts decision-makers actually use. Python, SQL, Plotly, Streamlit.
> Comment "Project" for the free build guide.

%% Sezione aggiunta da AI: video del 2026-12-07 %%
### 5 progetti da AI engineer, non chatbot (video @legitalgorithmswithpeter)
Tesi: collegare un'API LLM a una chat non dimostra di saper fare AI engineering. Meglio costruire questi 5 sistemi, documentare le scelte e metterli online.
- **AI Document Assistant**: carichi ~500 pagine di documenti aziendali e chiedi "qual è la policy dei rimborsi?"; il sistema recupera i passaggi giusti, risponde e mostra da dove viene l'informazione. Insegna RAG, document processing, embeddings, vector database, retrieval. Vedi [[Struttura di un progetto RAG]].
- **AI Voice Receptionist**: chiami un'attività (nel video "Acme Dental"), chiedi disponibilità e prenoti parlando; il sistema capisce la voce, risponde in modo naturale, controlla un calendario vero via API e conferma. Deve gestire interruzioni ed errori. Insegna speech-to-text, text-to-speech, tool calling, integrazione API.
- **AI Invoice Processor**: da centinaia di fatture al giorno estrae ragione sociale, numero, date, importi e tasse; poi valida, segnala i risultati incerti e manda i casi dubbi a revisione umana. Insegna OCR, structured outputs, validazione dei dati.
- **AI Research Assistant**: data una domanda cerca su più fonti, confronta e scrive un report con citazioni; le citazioni devono davvero sostenere le affermazioni e il sistema deve segnalare le fonti in conflitto ("conflict flagged" nel video). Insegna search integration, AI agents, verifica delle fonti.
- **AI Evaluation Platform** (il più importante secondo il creator): testa centinaia di domande e misura accuratezza, rilevanza, faithfulness, allucinazioni e sicurezza; confronta modelli e prompt, usa un LLM as a judge, include esempi rivisti da umani, e rilancia gli stessi test a ogni aggiornamento per beccare le regressioni. Insegna LLM evaluation, regression testing, observability (log delle chiamate live), AI quality assurance. È il "Model Evaluation" di [[AI engineering (iceberg)]].
- Video: https://www.tiktok.com/@legitalgorithmswithpeter/video/7716623022509018381

> [!quote]- Trascrizione
> If you want to become an AI engineer, stop building another basic chatbot. Connecting an LLM API to a chat interface doesn't prove you know how to engineer AI systems. Instead, build these five projects. First, an AI document assistant. Imagine uploading 500 pages of company documents and asking, what is our refund policy? Your system should retrieve relevant information, generate an answer based on those documents, and show exactly where the information came from. This teaches you RAG, document processing, embeddings, vector databases, and retrieval. Second, an AI voice receptionist. Imagine calling a business, checking appointment availability, and booking a slot just by speaking. Your system needs to understand speech, generate natural responses, check a real calendar through an API, and confirm the booking. It must also handle interruptions and errors. This teaches you speech-to-text, text-to-speech, tool calling, and API integration. Third, an AI invoice processing system. Imagine a company receiving hundreds of invoices every day. Your AI extracts company names, invoice numbers, dates, amounts, and tax details. But it must also validate the information, flag uncertain results, and send questionable records for human review. This teaches you OCR, structured outputs and data validation. Fourth, an AI research assistant. Give it a question, and it searches multiple sources, compares findings, and creates a report with citations. But those citations must actually support its claims, and the system should identify conflicting information. This teaches you search integration, AI agents, and source verification. But the fifth project is what separates someone who builds AI demos from someone who understands production AI. Build an AI evaluation platform. Your chatbot gives impressive answers, but how do you know they're actually correct? Build a system that tests hundreds of questions and evaluates accuracy, relevance, faithfulness, hallucinations, and safety. Compare different models, test different prompts, use an LLM as a judge, and include human-reviewed examples. Run the same tests after every update to catch performance regressions. This teaches you LLM evaluation, regression testing, observability, and AI quality assurance. Here's what most beginners miss. AI engineering isn't just connecting an API to a front end. It's about processing data, retrieving information, connecting tools, validating outputs, evaluating performance, and handling failures. So don't just build five chatbots. Build these five systems, document your decisions, and deploy them. That's how you create portfolio projects that demonstrate real AI engineering skills.
