---
fonte: instagram
url: https://www.instagram.com/p/DgP4ZI_SHMT/
creator: "@pre_placement_preparations"
data-video: 2026-11-27
tags: [video, ai, llm, produzione]
evergreen: false
autore: ai
stato: non-verificato
---
# AI engineering: l'iceberg

Mappa di cosa serve per portare un sistema con LLM in produzione. Sopra la superficie c'è quello che si impara per primo (prompt, API, RAG di base); sotto c'è il lavoro vero: dati, retrieval, valutazione, costi, sicurezza, monitoraggio. Utile come checklist quando un progetto AI passa da demo a prodotto.

## Punti utili
- **Sopra la superficie** ("what newbies think AI engineering is"):
  1. Prompt Engineering: scrivere prompt migliori
  2. Calling LLM APIs: collegarsi a GPT, Claude, Gemini
  3. Building Chatbots: interfacce conversazionali
  4. Using LangChain: collegare modelli e tool
  5. RAG Basics: chattare con i documenti
  6. AI Agents: dare tool a un LLM
  7. Vector Databases: salvare gli embedding
  8. Fine-Tuning Models: personalizzare il comportamento del modello
- **Sotto la superficie** ("what AI engineering actually involves"):
  1. Data Pipelines: ingestione, pulizia, chunking, arricchimento
  2. Retrieval Engineering: ricerca ibrida, reranking, filtri sui metadati
  3. Context Engineering: scegliere a runtime le informazioni giuste da dare al modello
  4. Model Evaluation: qualità, accuratezza, rilevanza, successo del task
  5. Agent Orchestration: tool, workflow, memoria, coordinamento multi-agente
  6. Tool Calling: schemi, permessi, retry, validazione
  7. Structured Outputs: JSON affidabile, parsing, rispetto dello schema
  8. Guardrails & Safety: prompt injection, abusi, policy
  9. Model Routing: scegliere il modello per costo, latenza, capacità
  10. Observability: tracciare prompt, tool, token, errori
  11. Latency Optimization: caching, batching, streaming, esecuzione parallela
  12. Cost Optimization: budget di token, modelli più piccoli, routing intelligente
  13. Reliability Engineering: fallback, retry, timeout, gestione errori
  14. Security: autenticazione, segreti, permessi, isolamento
  15. AI Infrastructure: API, container, Kubernetes, deploy su cloud
  16. CI/CD for AI: test di prompt, workflow, modelli, deploy
  17. Production Monitoring: drift, calo di qualità, uso, incidenti
  18. Human-in-the-Loop: approvazioni, escalation, revisione
  19. Data Governance: privacy, conservazione, accessi, verificabilità
  20. System Design: sistemi AI che reggono la scala
- Messaggio del post: l'AI engineering in produzione assomiglia più a costruire sistemi distribuiti attorno a modelli probabilistici che a "chiamare un LLM".

## Collegamenti
- [[Knowledge base personale per agenti AI]]: RAG, agentic file search e chunking
- [[AI crap to avoid]]: l'iceberg "vibe coding vs app in produzione", lo stesso discorso per le app normali
- [[AI-related projects]]: il RAG Document Chatbot tocca gli strati 1-4

## Da verificare
- È una mappa didattica, non uno standard: l'elenco e l'ordine sono del creator.

> [!quote]- Testo del post
> **The AI Engineering Iceberg**
> What Newbies Think AI Engineering Is: 1 Prompt Engineering – Writing better prompts · 2 Calling LLM APIs – Connecting GPT, Claude, Gemini · 3 Building Chatbots – Creating conversational interfaces · 4 Using LangChain – Connecting models and tools · 5 RAG Basics – Chatting with documents · 6 AI Agents – Giving an LLM tools · 7 Vector Databases – Storing embeddings · 8 Fine-Tuning Models – Customizing model behavior
> What AI Engineering Actually Involves: 1 Data Pipelines – Ingestion, cleaning, chunking, enrichment · 2 Retrieval Engineering – Hybrid search, reranking, metadata filtering · 3 Context Engineering – Selecting the right information at runtime · 4 Model Evaluation – Quality, accuracy, relevance, task success · 5 Agent Orchestration – Tools, workflows, memory, multi-agent coordination · 6 Tool Calling – Schemas, permissions, retries, validation · 7 Structured Outputs – Reliable JSON, parsing, schema enforcement · 8 Guardrails & Safety – Prompt injection, abuse, policy controls · 9 Model Routing – Choosing models by cost, latency, capability · 10 Observability – Tracing prompts, tools, tokens, failures · 11 Latency Optimization – Caching, batching, streaming, parallel execution · 12 Cost Optimization – Token budgets, smaller models, smart routing · 13 Reliability Engineering – Fallbacks, retries, timeouts, error handling · 14 Security – Authentication, secrets, permissions, isolation · 15 AI Infrastructure – APIs, containers, Kubernetes, cloud deployment · 16 CI/CD for AI – Testing prompts, workflows, models, deployments · 17 Production Monitoring – Drift, quality degradation, usage, incidents · 18 Human-in-the-Loop – Approvals, escalation, review workflows · 19 Data Governance – Privacy, retention, access, auditability · 20 System Design – Building AI systems that actually scale
>
> Didascalia: "AI Engineering looks simple from the surface. The visible part is what everyone learns first: Prompt Engineering, Calling LLM APIs, Building Chatbots, LangChain, RAG Basics, AI Agents, Vector Databases, Fine-Tuning. Useful skills, yes. But they are only the tip of the iceberg. Once you start building AI systems for real users, the work gets much broader. You need data pipelines that clean, chunk, and enrich information. Retrieval engineering that combines hybrid search, reranking, and metadata filtering. Context engineering that decides what information the model should actually see. Evaluation systems that measure quality, relevance, and task success. Then come the production problems: […] This is where AI Engineering starts looking less like "calling an LLM" and more like building distributed software systems around probabilistic models. You are managing context, tools, data, permissions, failures, latency, cost, evaluation, and infrastructure at the same time. Learn the top of the iceberg first. But if you want to become a strong AI Engineer, spend most of your time understanding what sits underneath it. That is where production AI is actually built."

%% Sezione aggiunta da AI: video del 2026-12-17 %%
- [[speed-up the website]]: semantic caching delle chiamate LLM (esempio pratico di "Latency" e "Cost Optimization")

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### LLM → RAG → Agent → Agentic: ogni livello aggiunge una capacità (video @hackproduct)
- **LLM** (il modello): prompt → risposta; conosce solo i dati di training. Per bozze, riassunti, riscritture.
- **RAG** (+ retrieval): prompt → i tuoi documenti → risposta. Per wiki interni, bot di supporto, domande sulle policy.
- **AI Agent** (+ tool in un loop): task → search / code / API → fatto; agisce finché il task è finito. Per ticket, correzioni di dati, workflow a più passi.
- **Agentic AI** (+ coordinamento): obiettivo → orchestratore → research / build / review → rilasciato; tanti agenti, un obiettivo. Per pipeline di ricerca e operazioni che non stanno in una sola context window.
- Regola: aggiungi una capacità alla volta, solo quando il livello prima è il collo di bottiglia. Molti prodotti "agentic" sono un RAG con una UI più bella, e va bene: il RAG è più economico, veloce e facile da debuggare. L'errore tipico è saltare al multi-agente per un problema che un RAG risolverebbe.
- Vedi anche [[Struttura di un progetto RAG]].
- Video: https://www.instagram.com/reel/DeDW9IfMFTM/

> [!quote]- Testo a schermo (il video non ha parlato)
> LLM vs RAG vs Agent vs Agentic. each one is the last one plus one capability. LLM the model: prompt → answer, knows only its training data. RAG + retrieval: prompt → your docs → answer, answers from your docs. AI Agent + tools in a loop: task → search / code / API → done, acts until the task is done. Agentic AI + coordination: goal → orchestrator → research / build / review → shipped, many agents, one goal. Ultimo frame: model + retrieval + tools + coordination.
>
> Didascalia: "LLM vs RAG vs AI Agent vs Agentic AI — four words people use like they mean the same thing. 🧠 They don't. Each one is the last one plus ONE capability. Stop asking "do we need an agent?" Ask: which capability is actually missing? 1️⃣ LLM (Large Language Model) — the model on its own. Knows only its training data. → Perfect for: drafting, summarising, rewriting. 2️⃣ RAG (Retrieval Augmented Generation) — add retrieval. Answers from YOUR docs, not its memory. → Perfect for: internal wikis, support bots, policy Q&A. 3️⃣ AI Agent — add tools in a loop. It acts, checks the result, acts again until the task is done. → Perfect for: tickets, data fixes, multi-step workflows. 4️⃣ Agentic AI — add coordination. Many agents, one goal. → Perfect for: research pipelines, end-to-end ops that one context window can't hold. 👀 The part nobody says: most products calling themselves "agentic" are step 2 with a nicer UI. That's not a flaw. Step 2 is cheaper, faster and easier to debug. Rule: add one capability at a time, and only when the step before it is the bottleneck. Where teams go wrong: jumping straight to multi-agent for a problem RAG would solve. Now you're debugging handoffs instead of shipping."

%% Sezione aggiunta da AI: video del 2026-12-07 %%
- [[AI-related projects#5 progetti da AI engineer, non chatbot (video @legitalgorithmswithpeter)]]: 5 progetti portfolio, tra cui una AI Evaluation Platform (eval, LLM as a judge, regression testing)
