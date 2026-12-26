---
evergreen: true
---
- strictly lock each user in its own UUID
- password resete-links expiretion
- error handling with custom error screens for every failure states

### other things
- add hsts
- add csrf tokens
- tighten CORS
- disable production debugging
- update patch dependencies
- reset session on password change
- expire reset links
- prevent user enumeration
- whitelist upload types
- verify payment webhooks
- set prices server-side
- enforce permission server-side
- block prompt injection
- cap AI usage
- limit request size
- rate limit password resets
- sanitize before storing
- lock down cors
- disable directory listing
- remove default admin routes
- protect admin routes
- lock accounts after a couple of failed logins
- log security events
- set secure cookie flags
- restrict database permissions
- enable raw level security
- keep auth tokens out of the local storage
- remove sensitive data out of the log
- keep .env off github
- validate file uploads
- 

- Hide API keys
- keep API secrets server-side
- remove secret keys from the server
- enforce paywall server-side
- Rate limit login
- Purge Git secrets
- Add bot protection
- Use public DB key
- Parameterize queries
- Enable row-level security
- Validate all input
- Encrypt sensitive data
- Escape user content
- Enforce server-side auth
- Restrict file uploads
- Lockrecord access
- Trim APi responses
- Block field tampering
- Add security headers
- Secure session cookies
- Force HTTPS
- Hash passwords
- Scan dependencies

- block XSS (basically, maybe, remove session tokens/jwts from localstorage and move them to httpOnly, Secure, SameSite=Strict cookies)
- Rate limits
- CSRF
- Exposed environments
- Insecure file uploads
- Default credentials
- Path traversal
- Unsigned webhooks
- verify webhooks
- SSRF
- FE Payment checks
- Broken password reset 
- IDOR / BOLA
- Weak session mgmt
- APis + user input
- JWT secrets
- Exposed logs
- Permissive CORS
- Exposed source maps
- verify email addresses

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC Sicurezza]]
- [[prompts for cybersecurity]]: prompt per applicare questa checklist
- [[zero-knowledge passwords]]: password e 2FA
- [[AI for cybersecurity]]: strumenti di audit
- [[on backend]]: JWT, OAuth, rate limiting
- [[XML injection]]: validazione input

> [!warning] Da verificare (nota aggiunta da AI)
> "enable raw level security" va letto **row**-level security. "remove secret keys from the server" contraddice "keep API secrets server-side": probabilmente era "dal client". "Use public DB key" si riferisce alla chiave pubblica (anon) di servizi come Supabase, sicura solo se le row-level security sono attive. Alcune voci sono ripetute più volte (CORS, HTTPS, rate limit, webhook, row-level security).

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 5 falle della pagina di login fatta con l'AI (video @haydenschmitty)
Il login aggiunto da Claude è spesso la parte più facile da attaccare. Cinque cose da chiedere esplicitamente:
1. **Session token in `localStorage`**: esposto agli attacchi cross-site scripting (XSS).
2. **Controllo admin lato client** invece che lato server.
3. **Niente 2FA né flusso OTP** (one-time password). Vedi [[zero-knowledge passwords]].
4. **Niente rate limiting** sugli endpoint di login e di reset password: chiunque può provare password a forza bruta.
5. **Niente regole sulla password** e niente controllo delle password trapelate (password leak check).
- Consiglio del video: salva il video, passa l'URL a Claude e chiedigli di implementare tutti i punti nella tua app.
- Da verificare: "anybody can sign up as anybody" detto della 2FA è confuso (la 2FA protegge il login, non la registrazione).
- Video: https://www.instagram.com/reel/DbrgSjRoVBR/

> [!quote]- Trascrizione
> Claude Code just added a login screen to your Vibe Coded app? Big moment! Feels like the app's legit. But get this, that new login page is the easiest thing in your entire application to hack. So here's five things that Claude probably forgot to do. Don't worry, all of these are Vibe Codable changes you just needed to know to ask for. Number one, your session token is stored in local storage. This leaves you wide open to what are called cross-site scripting attacks. Number two, your admin check is happening on the client side and not the server side. Number three, you have yet to set up two-factor authentication or a one-time password flow. This means that anybody can sign up as anybody. And you wouldn't think that this happens, but it does. Number four, your login endpoint and your password reset endpoint are missing rate limiting. This means that anybody can brute force their way in if they have enough time. Number five, you don't have password rulesets set up on your front-end client side, nor do you have a password leak check. I'm not going to ask you to comment or anything, so if you want to fix these issues, here's what you need to do. Save the video, share it to Claude with the URL, say, hey, pull all the stuff from this video and implement it in my application. It's really as simple as that. Why does everybody make that so hard?

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### I 3 livelli di sicurezza di un'app vibe-coded (video @buildwithnico)
Evita il livello 1, fai il 2 e il 3.
- **Livello 1 (da evitare)**: chiavi API nel codice che gira nel browser, dove chiunque le copia; row-level security spenta, quindi chiunque legge i dati degli utenti; paywall solo nel browser, si sblocca dai DevTools in due secondi.
- **Livello 2**: chiavi segrete nelle variabili d'ambiente sul server; row-level security attiva su ogni tabella (ogni utente vede solo le sue righe); il paywall lo controlla il server, con un servizio come **Polar** o **Autumn** come fonte di verità.
- **Livello 3**: rate limit su signup, login e chiamate AI; limite di spesa (spend limit) sulle chiavi API; **Cloudflare Turnstile** contro i bot nel form di registrazione; nessun lancio senza un audit di sicurezza, per esempio la security review di Claude Code (vedi [[prompts for cybersecurity]]).
- Da verificare: che Autumn sia un servizio di billing/paywall (il video lo cita solo di nome).
- Video: https://www.instagram.com/reel/DeMfelFueAw/

> [!quote]- Trascrizione
> There are three levels of app security. Level number one, the API keys sit in the code that runs in the browser where anyone can copy them. Row level security is off so anyone can read the user's data. The paywall exists in the browser. I can unlock it with the developer tools in two seconds. Level number two, secret keys live in environment variables on the server. Row level security is on for every table so each user only sees their own database rows. The server checks the paywall with something like Polar or Autumn as the source of truth. Level number three, signups, logins and AI calls have rate limits and the API keys have a spend limit. Cloudflare Turnstile blocks bots on the signup form and nothing launches without a security audit like CloudCode's security review. If you're interested in building apps, follow for more.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### 20 cose da far fare a Claude prima di lanciare l'app (video @millee.md)
Fonte del blocco "Hide API keys … Scan dependencies" qui sopra (stesse 20 voci, in ordine diverso). Ordine del video:
1. Hide API keys; 2. Purge Git secrets; 3. Use public DB key; 4. Enable row-level security; 5. Encrypt sensitive data; 6. Enforce server-side auth; 7. Lock record access; 8. Block field tampering; 9. Secure session cookies; 10. Hash passwords; 11. Rate limit login; 12. Add bot protection; 13. Parameterize queries; 14. Validate all input; 15. Escape user content; 16. Restrict file uploads; 17. Trim API responses; 18. Add security headers; 19. Force HTTPS; 20. Scan dependencies.
- Uso: incolla la lista in Claude come checklist prima del lancio.
- Video: https://www.instagram.com/reel/Db9aX8rhfhU/

> [!quote]- Trascrizione
> Hide API key, Perch Git secret, Use public database key, Enable RLS, Encrypt sensitive data, Enforce server-side auth, Lock record access, Block field tampering, Secure session cookies, Hash passwords, Rate limit login, Add bot protection, Parameterize queries, Validate all input, Escape user content, Restrict field uploads, Trim API responses, Add security headers, Force HTTPS, Scan dependencies.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Controlli di sicurezza per un'app fatta con l'AI, parte 2 (video @byarnieverma)
Fonte del blocco "block XSS … Exposed source maps" qui sopra. Numerazione del video (dal 19 al 36):
19. XSS; 20. CSRF; 21. Insecure file uploads; 22. Path traversal; 23. SSRF; 24. Broken password reset; 25. Weak session mgmt; 26. JWT secrets (deboli); 27. Permissive CORS; 28. Rate limits; 29. Exposed environments (staging o test pubblici); 30. Default credentials; 31. Unsigned webhooks; 32. FE Payment checks (pagamenti o abbonamenti controllati solo nel frontend); 33. IDOR / BOLA; 34. APIs + user input (endpoint che si fidano dell'input dell'utente); 35. log con dati sensibili; 36. source map esposte.
- Nella descrizione: commentando "safe" si riceve un documento da passare all'agente.
- Da verificare: le voci 35-36 sono solo nell'audio (i frame salvati arrivano alla 34); la parte 1 (voci 1-18) non è tra i video salvati.
- Video: https://www.instagram.com/reel/DcOELo1zGtz/

> [!quote]- Trascrizione
> Cross-site scripting, cross-site request forgery, insecure file uploads, path traversal vulnerabilities, server-side request forgery, broken password reset flows, weak session management, vulnerable JWT secrets, overly permissive cause, missing rate limits, exposed test or staging environments, default credentials left unchanged, webhook endpoints without signature verification, payment or subscription checks only done on the front end, idle and bollar, API endpoints trusting user-controlled input, logs containing sensitive info, exposed source maps.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### 20 cose da far fare a Claude prima di lanciare l'app, parte 2 (video @millee.md)
Seguito della parte 1 qui sopra; probabile fonte di gran parte delle righe in cima alla nota (da "reset session on password change" a "restrict database permissions"). Lista a schermo, da incollare a Claude:
1. Add HSTS · 2. Add CSRF tokens · 3. Reset sessions on password change · 4. Expire reset links · 5. Prevent user enumeration · 6. Whitelist upload types · 7. Verify payment webhooks · 8. Set prices server-side · 9. Block prompt injection · 10. Cap AI usage · 11. Limit request size · 12. Rate limit password resets · 13. Sanitize before storing · 14. Lock down CORS · 15. Disable directory listing · 16. Remove default admin routes · 17. Lock accounts after failed logins · 18. Log security events · 19. Set secure cookies · 20. Restrict database permissions
- L'autore stesso scrive che non sostituisce un vero penetration test.
- Da verificare: le voci 18-20 sono solo nell'audio (i frame arrivano alla 17); la prompt injection non si può "bloccare" del tutto, solo limitare.
- Video: https://www.instagram.com/reel/DcCT3UfpFAn/

> [!quote]- Trascrizione
> Add HSTS, add CSRF tokens, reset sessions on password change, expire reset links, prevent user enumeration, whitelist upload types, verify payment webhooks, set prices server-side, block prompt injection, cap AI usage, limit request size, rate limit password resets, sanitize before storing, lock down cores, disable directory listing, remove default admin routes, lock accounts after failed logins, log security events, set secure cookies, restrict database permissions.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### 3 buchi di sicurezza e il prompt per chiuderli, parte 3 (video @michaelly_learns)
Stesso autore di @millee.md. Tre prompt da dare all'AI:
- **XSS** (un commento o un nome utente con dentro codice che gira nel browser degli altri e ruba i login): "escape and sanitize anything a user submits before it ever gets shown on the page".
- **Upload di file** (un file caricato che esegue codice sul server): "check the file type and size and store uploads somewhere where it can never be executed".
- **Webhook di pagamento** (un messaggio "pagamento riuscito" falso): "verify the webhook signature so only real events from Stripe get through".
- Le stesse tre voci sono anche nella checklist di [[prompts for cybersecurity]] (punti 12-14 di @joshtheaiguy).
- Da verificare: tinyismyboss.com, la "checklist completa" consigliata, è un prodotto dell'autore (non controllato); le parti 1 e 2 non sono tra i video salvati.
- Video: https://www.instagram.com/reel/DbmKj4yOsB-/

> [!quote]- Trascrizione
> If you're vibe coding an app, here are three more security holes you probably have and are prompts you need to fix them. First is cross-site scripting. If your app shows text that a user puts in, like a comment or a username, somebody could slip in a bit of code that runs in everybody else's browser and steal their logins. To fix this, tell your AI to escape and sanitize anything a user submits before it ever gets shown on the page. Second is file uploads. If people can upload anything to your app and you're not checking it, somebody could upload a file that runs code on your server and takes the whole thing over. To fix this, tell your AI to check the file type and size and start uploads somewhere where it can never be executed. And third is payment webhooks. If you're monetizing your app, and I know you are, your app trusts a message that says the payment went through. So if you're not checking and verifying the message is really from Stripe, somebody could fake it and get your product without ever paying. To fix this, tell your AI to verify the webhook signature so only real events from Stripe get through. If you want to secure your app before going live, go to tinyismyboss.com for the full security checklist. Tiny will walk you through every security hole to make sure you're not missing anything.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Le domande prima del deploy (video @sayed.developer)
Fonte delle tre righe in cima alla nota (UUID, scadenza dei link di reset, schermate d'errore). Tutto il dialogo, come checklist da fare prima di pubblicare:
1. **Isolamento dei dati**: da loggato posso vedere i dati di un altro? Ogni utente è chiuso nel proprio UUID.
2. **Link di reset password**: scadono (nel video dopo 30 minuti).
3. **Input sanificati** su ogni campo, contro SQL injection e XSS.
4. **API aperta a tutti?** Solo richieste dal proprio dominio (CORS).
5. **Rate limiting** attivo.
6. **Gestione degli errori**: schermate d'errore per ogni caso di fallimento.
7. **Indici** sulle query principali, solo sui campi ad alto traffico. Vedi [[speed-up the website]].
8. **Log e monitoraggio**: log di base e alert sui guasti critici.
9. **Rollback**: se il deploy si rompe, si torna indietro subito con una strategia **blue-green**. Vedi [[Git e CI-CD]].
- Da verificare: il "repo completo" promesso nella descrizione arriva solo su commento "list".
- Video: https://www.instagram.com/reel/DYSOYhQtDBX/

> [!quote]- Trascrizione
> I am finally deploying my website. Wait, if I'm logged in can I see your data? No way users are strictly locked into their own UUIDs. Do your password reset links expire? They're dead after 30 minutes. Are you sanitizing every single field? Standard procedure, SQL injection and XSS don't stand a chance here. Is the API open to the whole world? We only serve requests originating from our own domain. Did you apply rate limiting? Limits are active. What about error handling? We have custom error screens for every failure state. Do you have indexes on your main queries? Only on the high traffic fields. We're keeping the traffic overhead low. What about logging and monitoring? Basic logs are flowing. I've got alerts set up for critical failures. Last one, if this deployment crashes can you roll back? Easy, we're running a blue-green strategy for instant recovery. Nice, deploy it.

### 5 cose che chi fa vibe coding dimentica prima del lancio (video @peterstewiestartup)
Ognuna può affossare una startup:
1. **Niente backup del database**: una migrazione sbagliata e perdi tutto. Vedi [[make backups]].
2. **Segreti nel repo GitHub**: chiavi API, token, URL del database (anche la secret key di Stripe) pubblici.
3. **Niente rate limiting**: chiunque può tempestare l'API e far esplodere la bolletta cloud. Vedi [[Costi cloud e limiti di spesa]].
4. **Database pubblici senza protezione**: con Supabase basta un'impostazione sbagliata per esporre tutto il database (l'auth "nella versione 2" mentre il DB è già pubblico).
5. **Niente design responsive**: perfetto su desktop, rotto su mobile (bottoni sovrapposti, testo sparito, navbar che copre mezzo schermo).
- La "guida completa al lancio" è solo su commento "STACK".
- Video: https://www.instagram.com/reel/DYSSA36Ce8v/

> [!quote]- Trascrizione
> Five things. Vibe coders always forget before shipping their app. And somehow every single one of these can completely destroy your startup. Number one. No database backups. One bad migration and your entire company becomes a memory. Bro lost the production database and tweeted, we are investigating the issue. Number two. Secrets inside the GitHub repository. API keys, tokens, database URLs. Just publicly available, like a free sample at Costco. Nothing says senior engineer like committing the Stripe secret key directly to me. Number three. No rate limiting on anything. Meaning one random guy can spam your API until your cloud bill looks like rent in San Francisco. Congratulations. Your AI startup just generated negative revenue. Number four. Public databases with zero protection. Especially with tools like Superbase, where one wrong setting can expose your entire database. Authentication coming in version two, while the database is already public, is absolutely insane behavior. And finally, number five. No responsive design. Looks incredible on desktop and completely falls apart on mobile. Wow. The buttons are overlapping. The text is gone and somehow the nav bar is covering half the screen. Follow for more startup and AI content and comment stack if you want the full launch guide.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### 4 controlli di sicurezza minimi prima del lancio (video @jordan_kodes)
Il minimo indispensabile per un'app vibe-coded, tutti già nelle liste sopra:
1. **Authentication**: gli utenti sono chi dicono di essere. Schema a schermo con Next.js e Clerk: `clerkMiddleware()` valida il cookie di sessione o il JWT; se non è valido rimanda al login, se è valido passa al codice user_id, ruoli e organizzazioni e carica la pagina protetta.
2. **Rate limiting**: bot o utenti non possono tempestare l'API.
3. **Row-level security**: ogni utente accede solo ai propri dati (esempio a schermo: una tabella ordini dove Jay vede solo le righe con SalesRep Jay e Etta solo le sue).
4. **Validazione lato server**: i dati che arrivano dal client sono corretti e attesi.
- Da verificare: "puoi far trapelare l'intero database con una riga di codice" è un aggancio, il video non dice quale.
- Video: https://www.instagram.com/reel/DXkMgEJERJg/

> [!quote]- Trascrizione
> Did you know you could leak your entire database with one line of code? And if you're vibe coding an app right now, you need to make sure you have these four security checks before your app goes live. Authentication ensures users are who they say they are. Rate limiting prevents bots or users from spamming your API. Row-level security ensures users can only access their own data. And server-side validation ensures that the data coming from the client is correct and expected. If you want to make sure your app is secure before launch, send me a direct message and we'll go through it together.

%% Sezione aggiunta da AI: ripasso del 2026-12-19 %%
### Security engineering in rap: i concetti da conoscere (video @chrisjereza)
Parodia rap (su "Jimmy Cooks" di 21 Savage), ma è un elenco compatto di concetti che mancano nelle checklist sopra, con schemi a schermo:
- **Password con hash + salt**: schema a schermo `hello` → add salt → `hello3ab9` → hash function → `39e19b234…` → si salvano hash e salt. Il salt protegge dalle **rainbow table** (tabelle di hash precalcolati). Vedi anche [[zero-knowledge passwords]].
- **Chiavi in un vault** (gestore di segreti), non nel codice.
- **RBAC** (role-based access control) e limiti di accesso.
- Attenzione ai **servizi di terze parti** ("third party… call it team effort").
- **Network segmentation** e **audit log** in ogni segmento; **anomaly detection** su ogni segmento.
- **Penetration test** per simulare un attacco reale.
- **TLS** sul handshake quando i dati passano tra connettori (a schermo lo schema TCP + TLS: SYN, SYN ACK, ACK, ClientHello, ServerHello/Certificate/ServerHelloDone, ClientKeyExchange/ChangeCipherSpec/Finished, Application Data).
- **Query sanificate** contro la SQL injection.
- **Zero trust model**.
- **AES** per cifrare i dati (crittografia simmetrica: schema a schermo con una "Shared Key" uguale per mittente e destinatario).
- **IPS** (intrusion prevention system) automatico.
- Video: https://www.instagram.com/reel/DTBcGeDioin/

> [!quote]- Trascrizione
> If you got a pass, you better hash it with assault. Oppos, get your payloads, put the keys inside a vault. RBAC access, heavy limits, spot a fault. Your ops hit a rainbow table database assaults, big stepper. Third party, OR service, call it team effort. Network segmentation, audit log in each sector. All your segments got a anomaly detector. Your penetration test them so you simulate the pressure. Keep your data safe from a variety of vectors. TLS your handshake when the data hit connectors. Sanitize your queries for the SQL code injectors. A zero trust model, they gon' call you the protector. Zero trust like your Metro making hits. AES for all the data, we symmetrically encrypt. Now your IPS on auto like your body got a switch. If they hit you with Adidas, we gon' pull up with the stick.

%% Sezione aggiunta da AI: ripasso del 2026-12-19 %%
### Dettagli in più dal video (@michaelly_learns)
Riferito ai "3 buchi di sicurezza e il prompt per chiuderli, parte 3". La serie a schermo si chiama **"Securitymaxxing your vibecoded app"** (questo è il pt.3): utile per cercare le parti 1 e 2. Lo schema dell'XSS mostrato nel video:
1. L'attaccante inserisce uno script malevolo in un sito fidato.
2. La vittima visita il sito e fa partire lo script.
3. Il browser della vittima esegue lo script e manda all'attaccante i dati (session token, cookie, ecc.) senza accorgersene.
- Video: https://www.instagram.com/reel/DbmKj4yOsB-/
