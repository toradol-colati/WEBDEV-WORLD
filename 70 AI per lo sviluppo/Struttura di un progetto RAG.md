---
fonte: instagram
url: https://www.instagram.com/p/DfBZIM-SUJp/
creator: "@ds_ai_ketan"
data-video: 2026-10-27
tags: [video, ai, rag, struttura-progetto]
evergreen: false
autore: ai
stato: non-verificato
---
# Struttura di un progetto RAG

Esempio di struttura di cartelle per un progetto RAG (Retrieval-Augmented Generation) in Python pronto per la produzione: ogni fase della pipeline (ingestione, chunking, embedding, vector DB, retrieval, prompt, LLM, API) ha la sua cartella. Serve a lavorare in team, fare debug, scalare e fare deploy senza caos.

## Punti utili
```
rag_project/
├── README.md          # descrizione, setup, come avviare, architettura
├── requirements.txt   # dipendenze Python
├── .env               # API key e segreti (non va su GitHub)
├── .gitignore
├── config.yaml        # modelli, dimensione dei chunk, impostazioni DB
├── src/
│   ├── ingestion/     # loader.py: carica PDF, CSV, siti web
│   ├── chunking/      # chunker.py: divide il testo in pezzi piccoli
│   ├── embeddings/    # embedder.py: trasforma i chunk in embedding
│   ├── vectordb/      # vector_store.py: ChromaDB, Pinecone, FAISS
│   ├── retrieval/     # retriever.py: cerca i chunk per similarità
│   ├── prompts/       # prompt_templates.py: template dei prompt
│   ├── llm/           # llm_client.py: chiamate a OpenAI, Claude, Gemini
│   ├── api/           # routes.py: endpoint FastAPI / Flask
│   └── utils/         # helpers.py
├── tests/             # test_app.py: unit e integration test
├── logs/              # app.log: debug e monitoraggio
└── main.py            # entry point
```
- Consiglio del post: tieni configurazione, prompt e segreti separati dal codice.
- Vedi anche [[AI engineering (iceberg)]] (cosa serve oltre al RAG di base) e [[Knowledge base personale per agenti AI]].

## Da verificare
- È lo schema di un creator, non uno standard: va adattato al framework usato (LangChain, LlamaIndex, ecc.).

> [!quote]- Testo del post
> Immagine: "RAG Project Structure – Example" con l'albero di cartelle sopra e le descrizioni: README.md – Project description, setup guide, how to run, architecture · requirements.txt – List of all Python dependencies · .env – Stores API keys and sensitive information (not pushed to GitHub) · .gitignore – Tells Git what files/folders to ignore · config.yaml – Configuration file for models, chunk size, DB settings, etc. · ingestion/ – Load data from PDFs, CSVs, websites, etc. · chunking/ – Split text into small chunks · embeddings/ – Convert text chunks into embeddings · vectordb/ – Handle vector database operations (ChromaDB, Pinecone, FAISS) · retrieval/ – Retrieve relevant chunks using similarity search · prompts/ – Store prompt templates · llm/ – Handle LLM calls (OpenAI, Claude, Gemini, etc.) · api/ – API endpoints (FastAPI / Flask) · utils/ – Helper functions and common utilities · tests/ – Unit and integration tests · logs/ – Log files for debugging and monitoring · main.py – Entry point of the application. Key Takeaways: Clean structure makes projects scalable and maintainable · Easy for team collaboration and onboarding · Easy debugging and testing · Production ready & deployment friendly. Tip: Keep configuration, prompts and secrets separate from code. By Ketan Sagare.
>
> Didascalia: "AI Engineering project structure matters a lot. If your AI project is not properly organized: • Team collaboration becomes difficult • Debugging takes more time • Scaling becomes messy • Deployment gets harder. Thats why production-level AI & RAG systems follow a clean architecture. In this structure I explained: • requirements.txt • README. md • config.yaml • .env • ingestion, chunking, embeddings, retrieval folders • vector DB handling • API layer • logs & testing setup. A clean structure makes your AI projects: • Scalable • Maintainable • Easy to debug • Production ready. Want to become an AI Engineer? Follow a structured learning path with hands-on projects to build real skills and transition into AI: Link in BIO"
