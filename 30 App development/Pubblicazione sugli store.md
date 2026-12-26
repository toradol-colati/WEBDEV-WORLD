---
autore: ai
stato: non-verificato
creato: 2026-10-16
tags: [app, store]
---

# Pubblicazione sugli store

Nota scheletro da completare.

## Da coprire
- Account sviluppatore: Apple Developer Program (annuale) e Google Play Console (una tantum)
- Linee guida di revisione dell'App Store e motivi comuni di rifiuto, vedi [[apple design guidelines]]
- Test prima del rilascio: TestFlight (iOS) e test interni/chiusi (Android)
- Privacy: etichette privacy su App Store, sezione sicurezza dei dati su Google Play, vedi [[GDPR e cookie]]
- App Store Optimization: titolo, parole chiave, screenshot

Indice: [[MOC App]]

%% Sezione aggiunta da AI: video del 2026-12-16 %%
### Quanto costa mantenere un'app (video @alebackpack)
Conto annuo dei costi fissi di un'app pubblicata, secondo il video (2026):
- Apple App Store: 100 €/anno.
- Google Play: "30" (nel video detto come annuale).
- Sito ed email (obbligatori): circa 120 €/anno (numeri detti in modo confuso: "144 più 100€, 120€").
- Abbonamento AI (ChatGPT o Claude): 20 €/mese, 240 €/anno.
- Servizio di invio email (conferme, prenotazioni): circa 20 €/mese, 240 €/anno.
- Totale secondo il video: 874 €/anno, esclusi database e costi che crescono con gli utenti.
- Da verificare: Google Play Console è un pagamento una tantum (come scritto sopra), non annuale; prezzi attuali di Apple Developer Program; la somma del video.
- Video: https://www.tiktok.com/@alebackpack/video/7611224116623838486

> [!quote]- Trascrizione
> Vediamo quanto costa mantenere un'applicazione nel 2026. La Apple chiede 100€ all'anno per l'App Store. Google è un po' meno preziosa, ne chiede solo 30. Il sito e l'email sono obbligatorie e costano più o meno 144 più 100€, 120€ all'anno. Queste sono le spese proprio obbligatorie che non puoi farne a meno. Nel 2026 è quasi obbligatorio avere, c'è GPT o Cloud o qualcosa così, io lo pago 20€ al mese e quindi sono 240€ all'anno. E poi uso un servizio di invio d'email, ad esempio per le prenotazioni conferme, e quello è anche quasi obbligatorio perché dobbiamo inviare l'email di conferma. E lì siamo su sempre 20€ al mese, quindi 240€ all'anno, e il totale solo per mantenere l'applicazione è di 874€ all'anno. E' una spesa folle, senza pensare che poi quanto antiutenti costa il database e costa un sacco di altra roba, quindi è veramente un sacco.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Dall'idea all'App Store con Claude Code (video @daniel.cross.ai)
Il flusso completo in 6 passi, per chi non sa programmare:
1. Chiedi a Claude di installare React Native ed Expo: una sola codebase per iOS e Android (vedi [[Scelta della tecnologia per app]]).
2. Costruisci prima l'MVP, la versione più semplice dell'idea.
3. Aggiungi pian piano le funzioni avanzate e le piccole cose che fanno tornare gli utenti (un "reactivation loop").
4. Prova l'app in Chrome, poi sul telefono scansionando il QR code di Expo (a schermo: `npx expo start`).
5. Fai scrivere a Claude titolo, descrizione e certificati, e usa una skill di Claude per generare in automatico gli screenshot per l'App Store.
6. Invia per la revisione: quando Apple approva, l'app è online.
- Da verificare: il video non dice quale skill genera gli screenshot; "zero competenze" è ottimista (account Apple, certificati e revisione restano da gestire).
- Video: https://www.instagram.com/reel/Dd1G0usunmS/

> [!quote]- Trascrizione
> You can now build a full mobile app with Claude code and launch it to the App Store with zero coding skills required. Here's the full process. First, ask Claude to install React, Native, and Expo into your terminal. This is by far the fastest stack for building iOS and Android apps together using one code base. Next, build the most basic version of your idea, the MVP. Then slowly start adding more advanced features and tiny things to bring people back. A reactivation loop. Then test it in Chrome and scan the Expo QR code to confirm it works on your phone too. Once ready, ask Claude to write the title, description, and certificates. And use a Claude skill to generate a polished App Store screenshot set automatically. Finally, submit it for approval. And once Apple gives you the green light, your app is live for anyone to download. That's the entire workflow to launch something in the App Store today.

%% Sezione aggiunta da AI: video del 2026-12-23 %%
- Senza un modo per eliminare l'account dentro l'app, Apple rifiuta l'app ("Rejected: Guideline 5.1.1(v)", a schermo nel video); anche "Accedi con Apple" con email nascosta va gestito: [[Testing#10 modi in cui un utente normale rompe un'app vibe-coded (video @ryannaghib)]]

%% Sezione aggiunta da AI: video del 2026-12-23 %%
### App Store Preflight: plugin Claude che controlla l'app prima dell'invio (video @motionreel.app)
Plugin gratuito per Claude che passa l'app al setaccio delle regole Apple prima di premere "submit", per scoprire in anticipo i motivi di rifiuto più facili.
- Nome: **App Store Preflight**. Si lancia nella cartella dell'app.
- Più di 1.700 controlli, presi dalle regole di Apple (App Review Guidelines).
- Prima legge l'app, poi giudica: se c'è il login cerca il modo di eliminare l'account; se vendi un abbonamento cerca il pulsante "Ripristina acquisti" (restore). Mancarne uno può bastare per il rifiuto.
- Doppio controllo: un secondo Claude prova a smontare ogni problema trovato dal primo, restano solo quelli reali.
- Può correggere i problemi su un branch separato; non invia mai niente ad Apple al posto tuo. L'ultima parola resta ad Apple.
- Il video è una pubblicità di Motion Reel (tool che pubblica il reel di lancio il giorno dell'uscita); i passi di installazione li manda solo a chi commenta "APPLE".
- Da verificare: link al repo e comando di installazione (non mostrati); il numero di 1.700 controlli; "2.093.244 submissions rejected, 2025" (a schermo) è un dato dichiarato nel video.
- Video: https://www.instagram.com/reel/DhTIIKuuKde/

> [!quote]- Trascrizione
> Apple can reject your app before a single person sees it. Last year, it turned away 2 million submissions. So let Claude check yours first. There's a free Claude plugin called App Store Preflight. Run it in your apps folder, and it goes through more than 1,700 checks, all taken from Apple's own rules. It reads your app before it judges it. You have logins? It looks for a way to delete your account. You sell a subscription? It looks for the restore button. Miss either one, and Apple can send you back. But Claude can be wrong too. So a second Claude tries to knock down every problem the first one found. Only the real ones survive. Then it can fix those on a separate branch, and it never submits anything for you. Apple still gets the final say. While you wait, don't go quiet. Get your launch reel ready, and a tool called Motion Reel posts it the day you go live. Comment Apple, and I'll send you the install steps.
