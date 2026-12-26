---
fonte: tiktok
url: https://www.tiktok.com/@allenvert/video/7720922850403683597
creator: "@allenvert"
data-video: 2026-12-19
tags: [video, anthropic, linguaggi, verifica-formale]
evergreen: false
autore: ai
stato: non-verificato
---
# Rattle, il linguaggio di Anthropic

Rattle è un linguaggio di programmazione simile a Rust, rilasciato da Anthropic come research preview. Il video dice che è pensato per l'AI: l'AI scrive bene il codice ma non lo verifica bene, e Rattle permette di dimostrare matematicamente che il codice fa quello che deve.

## Punti utili
- Repo: `github.com/anthropics/rattle`, descrizione "Rattle is a Rust-like, dependently-typed language" (a schermo 12.6k stelle, 721 fork, scritto in Rust).
- Rispetto a Python: tipi espliciti, parentesi graffe, tipo di ritorno.
- **Contratti** (`ensures`): dichiari cosa la funzione deve garantire. Esempio del video: un `max(x, y)` con contratto sul risultato.
- Sistema di prova integrato **AnTT** (file `.antt`, es. `proofs/Lib.antt`): secondo il video la correttezza si dimostra fino al codice macchina x86 eseguito dal processore.
- Limiti dalla roadmap nel README (a schermo): oggi supporta solo x86-64 Linux senza glibc; verifica un solo processo Linux in userspace; dimostra la terminazione ma non liveness né tempo costante (side channel); le chiamate a C (FFI) prendono il contratto dichiarato come assioma; overflow di stack e heap sono modellati ma non ancora esclusi. Cita anche l'uso per lo sviluppo di kernel ad alta affidabilità.
- È una research preview: Anthropic deve ancora capire se conviene davvero far programmare l'AI in questo linguaggio.

## Da verificare
- Che il repo `anthropics/rattle` esista e sia davvero di Anthropic; stelle e fork sono quelli a schermo.
- Il nome del sistema di prova: nell'audio "ANTT", nei frame "AnTT" / estensione `.antt`.
- "Dimostra fino al codice macchina x86" è come lo racconta il creator: va controllato nel README.

> [!quote]- Trascrizione
> Apparently, Anthropic just dropped a new programming language. What in the world? It's called Rattle, and it's a Rust-like programming language that lets you mathematically prove that the code actually works as intended. You see, Anthropic realized AI has a coding problem. It writes really good code, but it also doesn't do a good job at verifying that it actually works. Additionally, popular programming languages like Python are built for the human, but this is the first programming language that is actually built for AI. Okay, so for example, here's a Python function that returns the larger of two numbers, and here's what the Rattle equivalent of the code looks like. You'll notice it has explicit data types, curly brackets, and a return type, all of the good stuff. But pay attention to this one little detail, which is the ensures. This is called a contract, and it's what allows you to explicitly define what your function should guarantee. And if you really want to get technical, it uses a built-in proof system called ANTT, and it's what allows Rattle to mathematically prove that your code actually works down to the x86 machine code that your processor executes, which is absolutely wild. But here's the catch. There's always a catch. Anthropic has stated that this is an early research preview. They're still trying to figure things out and probably also decide if it's actually beneficial or not for AI to code with this. Imagine a future where AI has its own programming language. This is going to change what it actually means to be a software engineer and probably even change tech entirely. But it's too early to say.
