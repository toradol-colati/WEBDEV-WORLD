##### for both iOS and Android
frontend: React Native
backend: Supabase
analytics: Posthog
payments: Revenue Cat


also Kotlin is a multi-OS language, for both frontend and backend

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC App]]
- [[Providers]]: Supabase e altri
- [[speed-up the app]]: performance
- [[Scelta della tecnologia per app]]: alternative a React Native

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Kotlin per tutto: Android, iOS e backend (video @fullstackpeter)
Probabile fonte della riga "also Kotlin is a multi-OS language" qui sopra.
- **Android**: Kotlin (di JetBrains) è il linguaggio preferito da Google per Android.
- **iOS**: con **Kotlin Multiplatform** il codice compila in binari nativi (su iOS lo stesso codice ARM di Swift), senza bridge né motore di rendering separato come Flutter. Condividi la logica; con **Compose Multiplatform** anche la UI.
- **Backend**: meno verboso di Java, più type-safe di Python e Node, prestazioni della JVM. Framework: **Ktor** o **Spring Boot**.
- **AI**: **Koog** (framework open source di JetBrains per agenti AI in Kotlin) e **Spring AI** per collegarsi ai modelli di OpenAI e altri.
- Non per tutto: per il frontend web restano Next.js o Vue, per funzioni iOS molto specifiche Swift.
- Da verificare: "95% delle top 1.000 app Android", Google Docs su iOS in Kotlin Multiplatform, McDonald's, Netflix, Duolingo, AWS che ha riscritto Quantum Ledger Database in Kotlin. "KOOG" nella trascrizione dovrebbe essere Koog. La coda della trascrizione dopo "Cheaper." è rumore di trascrizione, tagliata qui sotto.
- Video: https://www.instagram.com/reel/DVpHT8CE6DS/

> [!quote]- Trascrizione
> I am so tired of writing slop AI-generated code in TypeScript, Peter. What other language can I actually use for full-stack development? If you're interested in full-stack, the king of versatility right now might be Kotlin. It's a language developed by JetBrains that took the Android scene by storm. Google made it their preferred language for Android development. And today, 95% of the top 1,000 Android apps have Kotlin in their code base. Yeah, I know Kotlin is used for Android. But what if I want to build iOS apps as well? Not an issue. Because of Kotlin Multiplatform, instead of running your code through a bridge or a separate rendering engine like Flutter, Kotlin Multiplatform compiles down to actual native binaries. On iOS, it produces the same ARM code as Swift. You share your business logic across platforms. And if you want to share your UI as well, Compose Multiplatform lets you do exactly that with a single declarative UI framework. And this isn't some proof of concept. Google Docs on iOS is fully running Kotlin Multiplatform in production. McDonald's, Netflix, and Duolingo are shipping with it too. Okay, that's impressive. So what should I use for my backend? Probably Kotlin as well. It's much less verbose than Java, more type-safe than Python and Node, and has top-tier JVM performance that beats both out of the water. With frameworks like Ktor or Spring Boot, you're tapping into one of the largest backend ecosystems out there. AWS literally rewrote their Quantum Ledger database from Java to Kotlin because of its expressiveness and structured concurrency. Okay, but I still need Python or TypeScript for anything AI-related, right? Not even for that. JetBrains released KOOG, an open-source AI agent framework built for Kotlin, and Spring AI gives you direct integration with models from OpenAI and others. So should I just use Kotlin for everything? Not everything. You might still prefer Next.js or Vue for web frontends, or Swift for deep iOS platform features. But for Android, backend, and cross-platform mobile, Kotlin is a top-tier choice. Give it a real shot. The developer experience alone will keep you there. Cheaper. […]

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Lo stack per un'app iOS + Android (video @peterstewiestartup)
Fonte delle prime righe della nota (React Native, Supabase, PostHog, RevenueCat).
- **React Native**: una codebase, due piattaforme.
- **Supabase**: backend open source con database Postgres, auth e storage tutto in uno.
- **RevenueCat**: gestisce gli abbonamenti Apple e Google al posto tuo. Vedi [[Acquisti in-app e abbonamenti]].
- **PostHog**: analytics open source, self-hostable, con session replay.
- Video: https://www.instagram.com/reel/DWy3RRCgtYC/

> [!quote]- Trascrizione
> Peter, what on earth are you doing on that laptop? Stewie, I'm building a mobile app for iOS and Android at the same time. That's actually not entirely idiotic. How? React Native, baby. One code base, two platforms. It's like getting a burger and fries with one order. Fine. And the back end? Superbase. Open source, Postgres database, auth storage, all in one. It's like Lois, but actually useful. I'm going to ignore that. What about payments? Revenue cat. Because managing Apple and Google subscriptions yourself is the worst thing I've ever heard of. And I once ate a waffle off the floor. Fair point. Analytics? Post hog. Open source, self-hostable session replays the whole thing. Peter, this is genuinely a solid tech stack. Undisturbed. Hmm, hmm, hmm, hmm, hmm, hmm. If even this man can figure it out, follow the account. You have no excuse.
