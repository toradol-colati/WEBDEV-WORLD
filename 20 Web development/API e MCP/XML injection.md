---
evergreen: true
---
you may define what you send (maybe the API sends just json)
but also define what you refuse is important

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC Web]]
- [[other basic concepts]]: validazione dell'input
- [[how-to-build APIs]]: costruire API

> [!warning] Da verificare (nota aggiunta da AI)
> Il contenuto non parla di XML injection: parla di definire cosa un'API accetta e cosa rifiuta (validazione/whitelist dell'input). La vera XML injection riguarda payload XML manipolati, per esempio XXE (XML External Entities).

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### La tua API rifiuta l'XML? (video @deployedunsafe)
Fonte della nota. Collega le due righe in cima all'XML injection:
- Il tuo frontend manda solo JSON, ma gli attaccanti non usano il frontend: mandano richieste dirette con il `Content-Type` che vogliono.
- Se il server accetta e interpreta un payload XML, quel payload può fargli leggere file locali o chiamare servizi interni (è l'attacco XXE, a cui si può aggiungere SSRF).
- Definire cosa mandi non è definire cosa rifiuti: il server deve rifiutare i content type che non usi.
- Strumento citato: **DeploySafe**, incolli l'URL dell'app live e lui la prova come un attaccante (anche la gestione del content type). È il prodotto del creator.
- Da verificare: cosa controlla davvero DeploySafe e se è gratis (link solo in bio).
- Video: https://www.instagram.com/reel/DaYHzBVj35H/

> [!quote]- Trascrizione
> My API only uses JSON. That's it. That's all I send. Very clean. Very professional. Fascinating. Does your API actually reject requests that send XML instead? I mean, why would anyone send XML? My front end doesn't do that. Oh, Peter. Attackers don't use your front end. They send raw requests with whatever content type they feel like. Okay, but like, so what if they send XML? So what? So your server passes it, the XML payload tells it to read local files or ping internal services, and now some bloke in a basement has your entire file stem. That's so what? I defined what my app sends. Isn't that the same thing? Defining what you send and defining what you refuse are completely different things, you magnificent idiot. Okay, I'm freaking out a little bit. Good. Paste your URL into DeploySafe. It probes your live app exactly like an attacker would. Content type handling all of it. It actually sends the bad stuff at my app. Before someone else does. You're welcome.
