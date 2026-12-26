---
evergreen: true
---
Mongoose library, has an embedded http server for C and C++

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC Web]]
- [[on backend]]: concetti di backend
- [[list of APIs]]: API già pronte
- [[XML injection]]: cosa accettare e cosa rifiutare

> [!warning] Da verificare (nota aggiunta da AI)
> "Mongoose" è ambiguo: quello citato è il web server embedded in C/C++ di Cesanta. Nel mondo JavaScript "Mongoose" è l'ODM per MongoDB, una cosa diversa.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Tabula: documentazione interattiva da un file JSON (video @devgirl___)
Fonte della riga su Mongoose in cima: l'autrice ha scritto un'API in C con Mongoose e non poteva generarne la documentazione.
- **Il problema**: Swagger / OpenAPI generano la documentazione leggendo i metadati del codice (decorator, annotazioni, tipi). In C puro con Mongoose non ce ne sono: ogni route è scritta a mano.
- **Tabula**: descrivi l'API in un solo file JSON e lui crea un sito di documentazione interattivo: endpoint, schemi, form per provare le chiamate, dark mode. Zero dipendenze, nessuno step di build, funziona con qualsiasi linguaggio o framework. Open source e gratuito, su npm.
- **Comando** (a schermo): `npx tabula-docs init`
- Da verificare: il link del repo (è "nella bio" dell'autrice); il nome esatto del pacchetto npm (a schermo `tabula-docs`).
- Video: https://www.instagram.com/reel/DXWiZLFDT2R/

> [!quote]- Trascrizione
> I recently built an API in C. Yes, I know, I'm weird. Using a library called Mongoose, which is an embedded HTTP server for C and C++. And when I was done, I realized that I had no way to document this API. Swagger, OpenAPI, those tools can auto-generate documentation by reading your code's metadata, like decorators, annotations, type definition. But in row C in Mongoose, there is none of that. No metadata, no annotation, nothing to scrap, because I wrote every single root by hand. So I did what every reasonable developers would do. I built my own tool. It's called Tabula. You describe your API in a single JSON file and it renders a full interactive documentation site. Endpoints, schemas, tried forms. It even supports dark mode with zero dependencies and zero build step. And then I realized I had accidentally built a complete open source tool that would work for any language or any framework. And if you want to try it, just run the single comment, NPX TabulaDops, in it. And that's it. It's free. It's open source. It's on NPM. And the link is in the bio. Please don't hesitate if you have any feedback or if you want to contribute to this project, I would be more than happy. Have a good day. Bye-bye.

%% Sezione aggiunta da AI: video del 2026-12-19 %%
### 10 regole di API design, da junior a senior (video @neuralbackend)
Checklist da passare su ogni API prima di una code review:
1. **Nomi nelle URL, non verbi**: `POST /orders`, non `POST /createOrder`.
2. **Versione dal primo giorno** (es. `/v1/`), così puoi cambiare senza rompere i client.
3. **Idempotency key**: un pagamento ritentato non deve mai addebitare due volte.
4. **Pagina ogni lista**, con cursori e non con offset.
5. **Una sola forma per gli errori**: stessi campi `code`, `message`, `details` ovunque.
6. **Status code veri**: un errore non risponde mai 200.
7. **Header di rate limit**: `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `Retry-After`, così il client sa il suo limite e quando si azzera.
8. **Mai rompere un campo**: aggiungi campi nuovi, non rinominare i vecchi (retrocompatibilità).
9. **Valida al bordo**: rifiuta l'input sbagliato prima che arrivi alla logica (vedi [[XML injection]]).
10. **Spec first**: il file OpenAPI è il contratto tra app e server, non un ripensamento (per generare la documentazione: Tabula qui sopra).
- Collegati: [[on backend]] (idempotency), paginazione anche in [[speed-up the website]].
- Video: https://www.instagram.com/reel/DhJDTfFzbW9/

> [!quote]- Trascrizione
> 10 API design rules that separate juniors from seniors. Save this. 1. Nouns in URLs. Post slash orders, not slash create order. 2. Version from day one, so you can change without breaking clients. 3. Item potency keys. A retried payment should never charge twice. 4. Paginate every list, with cursors, not offsets. 5. One error shape. Same code, message, and details everywhere. 6. Real status codes. A failure never returns 200. 7. Rate limit headers. Tell clients their limit and when it resets. 8. Never break a field. Add new ones, don't rename old ones. 9. Validate at the edge. Reject bad input before it reaches your logic. 10. Spec first. The open API file is the contract, not an afterthought. How many does your API follow? Save this before your next code review. Follow Neural Backend for more.

%% Sezione aggiunta da AI: ripasso del 2026-12-19 %%
### Dettagli in più dal video (@devgirl___)
Nel video si vede il sito di **Mongoose**, la libreria citata nella riga in cima alla nota (quella in C/C++, non l'ODM per MongoDB). Cosa dice la pagina:
- **Networking library**: in una sola libreria event-driven mette stack TCP/IP, TLS, web server embedded, HTTP, WebSocket, MQTT e aggiornamenti OTA. Open source, "12k+ stars on GitHub".
- **Web UI Wizard**: un builder visuale che genera dashboard complete per i dispositivi "senza competenze di frontend" (sul sito c'è il pulsante "Use Web UI Wizard to evaluate").
- Esempi di uso embedded: dashboard dei dispositivi (impostazioni, monitoraggio, grafici in tempo reale), REST API (health check, controllo remoto), aggiornamenti del firmware via OTA.
- Loghi delle aziende clienti sulla pagina: Siemens, Bosch, Schneider Electric, Samsung, Broadcom, Pilz, Google.
- Da verificare: il numero di stelle e i clienti sono quelli che dichiara il sito; le condizioni della licenza (open source per l'uso open source o commerciale?) non si vedono.
- Video: https://www.instagram.com/reel/DXWiZLFDT2R/
