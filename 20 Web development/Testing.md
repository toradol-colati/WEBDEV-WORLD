---
evergreen: true
autore: ai
stato: non-verificato
creato: 2026-10-16
tags: [web, testing]
---

# Testing

Nota scheletro da completare.

## Da coprire
- Piramide dei test: unit, integrazione, end-to-end
- Unit test: Vitest, Jest, pytest
- End-to-end: Playwright (citato anche in [[design with AI]]), Cypress
- Test delle API
- Test di accessibilità automatici, vedi [[Accessibilità (WCAG ed EAA)]]
- Test nella pipeline, vedi [[Git e CI-CD]]

Indice: [[MOC Web]]

%% Sezione aggiunta da AI: video del 2026-12-18 %%
- Load test prima del lancio (traffico simulato per trovare dove l'app crolla): [[speed-up the website#Lo "scaling cliff": 10 utenti ok, 1.000 utenti crash (video @mattmurphyai)]]

%% Sezione aggiunta da AI: video del 2026-12-23 %%
### 10 modi in cui un utente normale rompe un'app vibe-coded (video @ryannaghib)
Non sono attacchi: è gente che usa l'app. Una lista di casi da provare a mano (o da far provare a Claude) prima del lancio. A schermo, il voto dell'app scende da 4,6 a 1,1 man mano che i casi si accumulano.
1. **Doppio tap sul pulsante di pagamento**: due `POST /api/checkout` a 400 ms di distanza → "charged twice, 1 order". Fix a schermo: disabilita il pulsante al tap + una **idempotency key** (vedi [[how-to-build APIs#10 regole di API design, da junior a senior (video @neuralbackend)]]).
2. **Email con la maiuscola** (es. `Mario@...` invece di `mario@...`).
3. **Apostrofo nel cognome** (es. O'Brien).
4. **Foto caricata direttamente da iPhone**: `IMG_4471.HEIC 2.8 MB` → anteprima rotta, perché Chrome non mostra il formato HEIC. Fix a schermo: converti in JPEG al caricamento, mantenendo la rotazione.
5. **Email di reset della password**.
6. **Prenotazione da un altro fuso orario**.
7. **Connessione persa subito dopo aver pagato**.
8. **Nessun pulsante per eliminare l'account**: a schermo "Rejected: Guideline 5.1.1(v)" nella revisione Apple. Fix: fai eliminare l'account dentro l'app (vedi [[Pubblicazione sugli store]]).
9. **Accesso con Apple nascondendo l'email** ("Hide My Email").
10. **10.000 persone insieme** dopo un post su Instagram (vedi il load test qui sopra).
- Da verificare: i fix dei punti 2, 3, 5, 6, 7, 9 e 10 non si vedono nei fotogrammi salvati (solo i titoli); gli esempi tra parentesi ai punti 2 e 3 sono miei.
- Video: https://www.tiktok.com/@ryannaghib/video/7710070040439033102

> [!quote]- Trascrizione
> Oh nice, you just vibe coded an app? What if I just double tapped your pay button, typed my email with a capital letter, put an apostrophe in my last name, uploaded a photo straight from my iPhone, tried to reset my password, booked something from a different time zone, lost signal right after I paid, tried to delete my account, signed in with Apple and hid my email, or posted your app on Instagram and 10,000 people tried to use it at once. Now, none of these are hacks. That's just people using your app, and they are going to find a lot of little things that you're going to need to fix. Follow for more.
