---
evergreen: true
---
in general, before launching, always prompt "run a full security audit and report any remaining vulnerabilities"

- rate limiting (max 5 attempts per 15 mins on login routes) on all endpoints
- hide/remove hardcoded API keys, tokens and passwords, from the entire codebase
- move all sensitive data to environment variables in order to expose nothing on frontend nor commit it to github
- sanitize all user inputs and reject anything oversized or malformed

For secure authentication
    "Act as a senior security engineer. Review the authentication system of this project and make it secure. Ensure passwords are securely hashed, sessions expire, email verification is enabled, password reset tokens expire, login attempts are rate limited, and authentication secrets are never exposed to the frontend. Refactor any insecure authentication logic!"

To implement data isolation
    "Review all API endpoints and database queries. Ensure every request verifies the logged-in user owns the data being accessed. Prevent insecure direct object reference (IDOR) vulnerabilities by enforcing ownership checks before reading, modifying, or deleting any resource!"

For secure deployment & monitoring in order to prevent abuse & bots attacks
    "Configure the application for secure deployment. Enforce HTTPS, ensure secrets are stored securely, restrict direct database access from the public internet, and add logging for authentication attempts, API errors, and unusual traffic patterns so suspicious behavior can be detected."

To protect secrets and API keys
    "Scan the entire project for secrets and credentials. Ensure API keys, database service keys, and tokens are never exposed in frontend code or committed to the repository. Move all secrets to secure environment variables and ensure they are only used on the server."

To validate & sanitize user input
    "Identify every place where user input enters the system including forms, APIs, uploads, and query parameters. Add strict validation and sanitization to prevent SQL injection, command injection, script injection, and unsafe file uploads. Reject invalid data and enforce strict input types."

just launch a claude code /security-review ([[70 AI per lo sviluppo/Claude|Claude]])

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC Sicurezza]]
- [[other basic concepts]]: checklist completa
- [[zero-knowledge passwords]]: password e 2FA

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 5 prompt per testare se un'app vibe-coded è sicura (video @lucadidomenicostudio)
Prompt pratici da dare a Claude Code: invece di chiedere una revisione, gli fai provare davvero gli attacchi. Prima seleziona Opus e imposta l'effort alto.
1. **Accesso tra utenti**: "Crea due utenti di prova, Mario e Giulia. Accedi come Giulia e prova a leggere, modificare e cancellare i dati di Mario." Se ci riesce, problema serio.
2. **ID in sequenza (IDOR)**: chiedi di verificare se ordini e documenti usano numeri in sequenza nell'indirizzo, e se cambiandone uno si vedono i documenti di un altro utente. Completa il prompt "data isolation" qui sopra.
3. **Chiave pubblica (Supabase, Firebase)**: "Usa la chiave pubblica della mia app per verificare quali tabelle e dati sono accessibili senza autorizzazione." La chiave nel browser è normale; il rischio è il database senza regole di accesso (vedi row-level security in [[other basic concepts]]).
4. **File caricati**: carica un file come Mario e verifica se Giulia, o una persona non autenticata, riesce ad aprirlo (fatture, documenti, foto con link che funzionano senza login).
5. **Dati in eccesso al browser**: chiedi di controllare tutte le pagine e verificare quali dati arrivano davvero al browser. Esempio a schermo: la pagina mostra solo il nome, ma nella risposta ci sono anche email, telefono e indirizzo, visibili a chiunque apra la console.
- Da verificare: il testo esatto dei prompt 2, 4 e 5 (nei frame ci sono solo i testi di 1 e 3).
- Video: https://www.tiktok.com/@lucadidomenicostudio/video/7714399710835985697

> [!quote]- Trascrizione
> Hai creato un'app con il Vibe Coding? Ti lascio 5 prompt per capire se è davvero sicura. Servono a scoprire, per esempio, se un utente può accedere ai dati di altri utenti. L'ultimo è un problema che non noteresti mai guardando semplicemente l'app. Prima di partire, in Cloud Code, seleziona come modello Opus 5.5 e imposta l'Effort Ad Hike. Mi raccomando, è molto importante. Poi, se non mi conosci, io sono Luca, sono lo sviluppatore software da 10 anni con 5 anni di esperienza nel mondo della cyber security applicata allo sviluppo del software. E in questo canale parlo di sviluppo software e automazioni con l'AI, anche e soprattutto per chi non è uno sviluppatore. Prompt numero 1. Partiamo da una cosa semplice. Fai creare a Cloud due utenti di prova, Mario e Giulia. Poi chiedi di accedere come Giulia e provare a leggere, modificare o cancellare i dati di Mario. Se riesci a farlo, hai un problema serio. Prompt numero 2. Guarda come vengono identificati ordini e documenti. Se gli indirizzi utilizzano numeri in sequenza, potrebbe bastare cambiarne uno per accedere ai documenti di un altro utente. Con questo prompt chiedi a Cloud di verificare se succede davvero. Numero 3. Questo prompt è importante soprattutto se utilizzi su Pubbase o Firebase. Nel codice della tua app c'è una chiave pubblica, che chiunque può recuperare dal browser. Non è un errore, perché è normale. Il problema nasce però se il database non ha regole che limitano l'accesso ai dati. In quel caso, anche senza autenticarsi, qualcuno potrebbe riuscire a leggere informazioni che non dovrebbe. Quarto prompt. Riguarda i file caricati dagli utenti. Pensa a fatture, documenti o foto. A volte vengono salvati con link che funzionano anche senza effettuare il login. Chiedi a Cloud di caricare un file come Mario e verificare se Giulia, o addirittura una persona non autenticata, riesce ad aprirlo. E arriviamo all'ultimo consiglio, che spesso passa completamente inosservato. Immagina una pagina che mostra soltanto il nome di un utente. In realtà, il browser potrebbe ricevere anche email, numero di telefono e altri dati personali. Non li vedi sullo schermo, ma sono accessibili a chiunque apra la console per sviluppatori. Chiedi a Cloud quindi di controllare tutte le pagine e verificare quali dati vengono effettivamente inviati al browser. Se conosci qualcuno che ha creato un'app con l'AI e ci gestisce i dati dei clienti, mandagli questo video. E seguimi, perché qui parliamo di come sviluppare software con l'AI, ma facendolo bene.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
- I 3 livelli di sicurezza di un'app vibe-coded (segreti sul server, RLS, paywall lato server, rate limit, Turnstile, audit prima del lancio): [[other basic concepts#I 3 livelli di sicurezza di un'app vibe-coded (video @buildwithnico)]]
- 5 falle della pagina di login da far correggere a Claude: [[other basic concepts#5 falle della pagina di login fatta con l'AI (video @haydenschmitty)]]

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### 19 controlli di sicurezza prima di condividere il link (video @joshtheaiguy)
Checklist da passare (o far passare a Claude) su un'app vibe-coded prima di mandarla in giro:
1. Proteggere le route di admin
2. Permessi verificati lato server
3. Row-level security attiva
4. Verifica dell'email
5. Password con hash sicuro
6. Niente token di autenticazione nel local storage
7. Segreti delle API solo lato server
8. File `.env` fuori da GitHub
9. Niente dati sensibili o segreti nei log
10. Query SQL parametrizzate
11. Validare gli input dei form
12. Bloccare il cross-site scripting (XSS)
13. Validare i file caricati
14. Verificare la firma dei webhook
15. Rate limit su tutte le richieste
16. Stringere le impostazioni CORS
17. Debug disattivato in produzione
18. Aggiornare le dipendenze vulnerabili
19. Usare la skill/comando di security review di Claude Code fatto da Anthropic
- Da verificare: le voci 18 e 19 non si vedono nei frame salvati, vengono solo dal parlato ("Anthropix Cloud Code Security Review" è quasi certamente la security review di Claude Code di Anthropic; "core settings" a voce, ma a schermo è "Tighten CORS").
- Video: https://www.instagram.com/reel/Ddy9GSdSvUV/

> [!quote]- Trascrizione
> Protect my admin roots, enforce permissions server-side, enable row-level security, verify email addresses, hash passwords securely, keep auth tokens out of the local storage, keep API secrets server-side, remove environment files from GitHub, keep sensitive data out of the logs, use parameterized SQL queries, validate form inputs, block cross-site scripting, validate file uploads, verify webhook signatures, rate limit all requests, tighten core settings, disable production debugging, update the vulnerable dependencies, and use Anthropix Cloud Code Security Review skill.

%% Sezione aggiunta da AI: post del 2026-12-18 %%
### 6 prompt di sicurezza per app vibe-coded (post @kema_the_engineer)
Fonte dei prompt in cima alla nota ("For secure authentication", "To implement data isolation", ecc.): il testo è identico alle slide. Cosa aggiunge il post, una riga di spiegazione per ogni area:
- **Secure Authentication**: come l'app verifica chi è l'utente.
- **Data isolation**: tiene i dati di ogni utente nascosti agli altri (IDOR).
- **Secure Deployment & Monitoring**: rilasciare il software in modo sicuro e sorvegliare le minacce.
- **Prevent Abuse & Bot Attacks**: bloccare script automatici e utenti malevoli. Nel post la slide usa lo stesso prompt del deployment: non c'è un prompt anti-bot a parte (per il rate limit vedi la prima riga della nota).
- **Protect Secrets and API Keys**: credenziali, password e token nascosti a chi non è autorizzato.
- **Validate & Sanitize User Input**: controllare e ripulire ogni dato inviato dagli utenti.
- Post: https://www.instagram.com/p/DdE0jm-DVBN/

> [!quote]- Testo delle slide
> Secure Authentication: This is how your application verifies who the user is. Prompt to use: "Act as a senior security engineer. Review the authentication system of this project and make it secure. Ensure passwords are securely hashed, sessions expire, email verification is enabled, password reset tokens expire, login attempts are rate limited, and authentication secrets are never exposed to the frontend. Refactor any insecure authentication logic."
> Implement data isolation: keeps each user's data private from others. Prompt to use: "Review all API endpoints and database queries. Ensure every request verifies the logged-in user owns the data being accessed. Prevent insecure direct object reference (IDOR) vulnerabilities by enforcing ownership checks before reading, modifying, or deleting any resource."
> Secure Deployment & Monitoring: safely releasing software and continuously watching for threats. Prompt to use: "Configure the application for secure deployment. Enforce HTTPS, ensure secrets are stored securely, restrict direct database access from the public internet, and add logging for authentication attempts, API errors, and unusual traffic patterns so suspicious behavior can be detected."
> Prevent Abuse & Bot Attacks: blocking automated scripts and harmful users from exploiting your system. Prompt to use: (stesso testo della slide precedente)
> Protect Secrets and API Keys: keeping sensitive credentials like passwords and access tokens hidden from unauthorized users. Prompt to use: "Scan the entire project for secrets and credentials. Ensure API keys, database service keys, and tokens are never exposed in frontend code or committed to the repository. Move all secrets to secure environment variables and ensure they are only used on the server."
> Validate & Sanitize User Input: checking and cleaning any data users submit to make sure it's safe and won't harm your system. Prompt to use: "Identify every place where user input enters the system including forms, APIs, uploads, and query parameters. Add strict validation and sanitization to prevent SQL injection, command injection, script injection, and unsafe file uploads. Reject invalid data and enforce strict input types."
> (ultima slide vuota) Didascalia: "#vibecoder"

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Il prompt anti-bot che mancava (video @dk.mindset)
Stessa serie di "6 prompt" di @kema_the_engineer qui sopra. Nei frame salvati ci sono due prompt: "Prevent users from accessing other users' data" (identico al prompt "data isolation" in cima alla nota) e un prompt **Prevent Abuse & Bot Attacks** diverso da quello del post di kema, che lì ripeteva il testo del deployment:
```
Add abuse protection to the application. Implement rate limiting for login attempts, API endpoints, account creation, and AI generation requests. Prevent bots or automated scripts from repeatedly calling endpoints or scraping data.
```
- Serve a impedire che i bot tempestino l'app di richieste o la sovraccarichino.
- Da verificare: gli altri 4 prompt non sono nei frame salvati (guida completa solo su commento "SECURITY"); la trascrizione ("Mata") è rumore, il video è solo musica e testo a schermo.
- Video: https://www.instagram.com/reel/DWEO58FEj61/

> [!quote]- Testo a schermo
> Most vibe-coded apps aren't secure ⚠️ Don't get hacked. / Run these security "prompts" before you ship ✅
> Prevent users from accessing other users' data: "Review all API endpoints and database queries. Ensure every request verifies the logged-in user owns the data being accessed. Prevent insecure direct object reference (IDOR) vulnerabilities by enforcing ownership checks before reading, modifying, or deleting any resource." 👉 ensures users can only access their own data.
> Prevent Abuse & Bot Attacks, stop bots and protect your app from abuse: "Add abuse protection to the application. Implement rate limiting for login attempts, API endpoints, account creation, and AI generation requests. Prevent bots or automated scripts from repeatedly calling endpoints or scraping data." 👉 stops bots from spamming and overloading your app. Comment "SECURITY" ⬇️

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### 5 prompt prima di pubblicare un'app vibe-coded (video @peterstewiestartup)
Fonte delle righe in cima alla nota, dalla prima ("run a full security audit…") a "sanitize all user inputs…". I cinque prompt nell'ordine del video:
1. Rate limiting su tutti gli endpoint: massimo 5 tentativi ogni 15 minuti sulle route di login, contro il brute force.
2. Scansiona tutto il codice in cerca di API key, token e password scritti nel codice.
3. Sposta tutti i dati sensibili nelle variabili d'ambiente: niente esposto nel frontend né committato su Git.
4. Sanifica tutti gli input degli utenti e rifiuta quelli troppo grandi o malformati.
5. Fai un audit di sicurezza completo e riporta le vulnerabilità rimaste.
- La coda della trascrizione dopo "Do it now." è rumore di trascrizione, tagliata qui sotto.
- Video: https://www.instagram.com/reel/DWwLhCEAtV_/

> [!quote]- Trascrizione
> I just vibe-coded an entire app in two hours. It works! It looks great, but I have no idea if it's actually secure. Like, could someone hack this thing? Oh, they absolutely could. And they will. Unless you use these five prompts to lock it down before it's too late. Prompt number one. Tell your AI to implement rate-limiting on all endpoints. Five attempts max per 15 minutes on login routes. That way hackers can't brute-force their way in. Oh yeah, that's smart. What about the passwords I left in the code? You did what? That's prompt number two, you buffoon. Tell the AI to scan your entire codebase for any hard code. And prompt three. Move all sensitive data to environment variables. Make sure nothing is exposed in the front end or committed to Git. You absolute walnut. Okay, okay, I'm writing this down. What else? Prompt four. Sanitize all user inputs and reject anything oversized or malformed. Unless you want someone injecting code straight into your database. That sounds bad. It is bad, Peter. And finally, prompt five. Run a full security audit and report any remaining vulnerabilities. Think of it as a final health check before you unleash your little creation on the world. Dang, Stewie. You just saved my app and probably my identity. You're welcome. Now, if you found this useful, follow this page for more tips so you don't get destroyed on the internet. Do it now. […]

%% Sezione aggiunta da AI: video del 2026-12-29 %%
- 16 prompt da dare a Claude uno alla volta, tra cui 4 di sicurezza (chiavi API sul server, controllo proprietario dei record, limite ai login, validazione lato server): [[AI crap to avoid#16 prompt per rendere un'app vibe-coded pronta per la produzione (video @tokens.per.second)]]
