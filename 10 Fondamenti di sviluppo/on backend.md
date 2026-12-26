
## Languages
- Java
    (springboot) is for enterprise-grade like banks and fintech, it's super scalable and adopted by huge companies
- Node.js
    (express o nest.js) is fast, modern, perfect for startups/APIs/real-time apps
- Python
    (django or fastapi) is great for data-heavy apps, AI integrations, rapid dev

## Other concepts
http
routing
middleware
auth
rate limiting
caching
sessions
API patterns

SQL, 
NoSQL, 
transactions, 
indexing, 
query optimization

system architecture
load balancing
distributed caching, 
job queues, 
messaging systems, 
API gateways, 
JWT, 
OAuth, 
microservices. 

event-driven architecture, 
Kafka, 
RabbitMQ, 
idempotency, 
CQRS, 
event sourcing, 
observability

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC Fondamenti]]
- [[Providers]]: dove ospitare il backend
- [[zero-knowledge passwords]]: autenticazione e password
- [[other basic concepts]]: JWT, OAuth, rate limiting lato sicurezza
- [[make backups]]: backup del database
- [[coding-design patterns]]: principi di progettazione
- [[Database]]: SQL, indici, migrazioni
- [[how-to-build APIs]]: costruire API

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Python 3.15: lazy imports per avviare le app più in fretta (video @pycodeai)
Python carica tutti i moduli importati all'avvio, anche quelli che non usi mai: per questo le app grandi ci mettono secondi a partire. Python 3.15 aggiunge la parola chiave `lazy`.
```python
lazy import pandas
lazy import torch
lazy import requests
app.run()   # started!
```
- Il modulo viene caricato solo la prima volta che lo usi; se non lo usi mai, non viene mai caricato.
- Limite: `lazy` funziona solo al livello più alto del file, non dentro una funzione.
- Da verificare: versione e sintassi esatta (probabilmente PEP 810, "explicit lazy imports"), se esiste anche `lazy from x import y`, il dato "avvio più veloce del 50-70% nei progetti reali".
- Video: https://www.instagram.com/reel/Dd9SeJLpaM8/

> [!quote]- Trascrizione
> Every time you run Python, it loads code you never use. Look at the top of your file. Import pandas, import torch, import requests. Before your first line even runs, Python loads every single one. Even the ones you never touch. That's why big apps take seconds just to start. Python 3.15 fixes this with one new word. Lazy. Write lazy import pandas and Python waits. It only loads pandas the moment you actually use it. Never use it? It never loads. In real projects, that cuts startup time by 50 to 70%. One catch. Lazy only works at the top of your file, not inside a function. Save this and follow PyCode AI for more.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Roadmap backend: Java, Node.js o Python e poi cosa studiare (video @algorithmswithpeter)
Fonte delle sezioni "Languages" e "Other concepts" in cima alla nota (stesse parole della descrizione). Cosa aggiungono le infografiche del video:
- **Ordine di studio**: 1) fondamenti (HTTP, routing, middleware, auth, rate limiting, caching, sessioni, pattern API: REST, GraphQL); 2) database (SQL relazionale, NoSQL document e key-value, transazioni, indici, **schema design**, ottimizzazione delle query); 3) architettura (load balancing, cache distribuita, job queue, messaging, API gateway, JWT, OAuth, microservizi, "sistemi che non esplodono ai picchi di traffico"); 4) sistemi distribuiti (event-driven, Kafka, RabbitMQ, idempotenza, CQRS, event sourcing, **replica dei dati**, observability con log, metriche e tracing).
- In cima mancano solo "schema design" e "data replication".
- Da verificare: il corso "creato da ingegneri di Meta, Google, Harvard, MIT, Microsoft e Stanford" è la pubblicità del video, link solo su commento.
- Video: https://www.instagram.com/reel/DS5blb1Av5A/

> [!quote]- Trascrizione
> Peter, I want to become a back-end developer. Where should I start? Should I learn Java back-end, Node, JS back-end, Python back-end? Which one actually matters? Good question Stewie. If you choose Java back-end, you'll work with Spring Boot Enterprise Grade, super scalable, and used by banks, fintech, and huge companies. If you choose Node.js back-end, you'll work with Express or NestJS fast, modern, perfect for startups, APIs, and real-time apps. If you choose Python back-end, you'll use Django or FastAPI, amazing for data-heavy apps, AI integrations, and rapid development. So, they've all got strengths. Wonderful, but what comes after picking one? That's when you start the real back-end roadmap. First, learn fundamentals, HTTP, routing, middleware, authentication, rate limiting, caching, sessions, and API patterns. Then, learn databases properly. SQL, NoSQL, transactions, indexing, schema design, query optimization. Already more useful than every CRUD app tutorial I've ever seen. Oh, we're just getting warmed up. Real back-end engineering means learning system architecture, load balancing, distributed caching, job queues, messaging systems, API gateways, JWT, OAuth, microservices, and designing systems that don't explode when traffic spikes. Finally, something real, not make a to-do list in 20 minutes. Exactly. And once you hit the advanced stage, you'll dive into distributed systems, event-driven architecture, message brokers like Kafka and RabbitMQ, idempotency, CQRS, event sourcing, data replication, and observability with logs, metrics, tracing. Peter, this is the stuff companies actually expect back-end developers to know. Yes! And instead of wasting months on random YouTube chaos, you can learn all this from this back-end development course created by engineers from Meta, Google, Harvard, MIT, Microsoft, and Stanford. If you want the link to that course, hit like and comment back-end, and I'll send it to you.
