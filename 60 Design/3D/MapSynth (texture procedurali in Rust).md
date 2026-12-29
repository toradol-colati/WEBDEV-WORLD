---
fonte: instagram
url: https://www.instagram.com/reel/Dhf_yG9h2_g/
creator: "@rootcausefyi"
data-video: 2026-12-28
tags: [video, 3D, texture, rust, open-source]
evergreen: false
autore: ai
stato: non-verificato
---
# MapSynth (texture procedurali in Rust)

Demo di **MapSynth**, progetto open source in Rust di Andreas Xirtus (X: andreasxirtus) che genera texture 3D (superfici di materiali) con la matematica invece che da foto scansionate. Simula come si spacca la corteccia, come cadono e marciscono le foglie, come la roccia si frattura e si consuma. Il video confronta affiancati scan fotografico (sinistra) e risultato in Rust (destra): zoomando, lo scan diventa una poltiglia sfocata, la versione generata no.

## Punti utili
- Repo: `github.com/xirtus/Mapsynth`, licenza MPL-2.0.
- Genera mappe **tileable** (ripetibili senza cuciture) per materiali PBR: albedo, normal, roughness e height, a qualsiasi risoluzione.
- Secondo il README sostituisce 11.0 MB di quattro JPEG scansionati a 1k (forest floor, willow bark, rock face, mud and leaves) con 92 KB di Rust e curve adattate; genera in circa 2,8 secondi su 4 core CPU.
- Testo a schermo: "Replacing 11 MB of photo scans with 92 KB of Rust & math"; "SIZE · 11.0 MB JPEGs vs 92 KB of code"; "METHOD · simulated bark, rock & leaves". Nel confronto: pavé di sampietrini, primo piano di pietre e fughe, foglie/terreno.
- Utile se in un progetto web 3D (scene, giochi, configuratori) servono materiali naturali leggeri da scaricare: si spedisce il generatore invece delle immagini. Vedi anche [[Modelli 3D da foto (Nano Banana e Meshy)]].
- Nome: prima si chiamava **Matsynth**, rinominato per non confondersi con **MatSynth**, il dataset PBR su HuggingFace.

## Da verificare
- I numeri (11.0 MB → 92 KB, 2,8 s su 4 core) vengono dal README, non li ha misurati il video.
- Lo stesso README ammette i limiti: a distanza "da foresta" i materiali reggono, ma da vicino scaglie della corteccia, fili d'erba e giunti della roccia sembrano ancora sintetici.
- Da controllare se si può usare nel browser (es. compilato in WebAssembly) o solo come programma che produce le immagini.
- Il video è sponsorizzato da Dart (dartai.com), "no editorial input" secondo la didascalia.

> [!quote]- Trascrizione
> Il video originale è muto (c'è solo una base musicale aggiunta da Root Cause); la trascrizione automatica contiene solo parole senza senso. Contenuto preso dal testo a schermo e dalla didascalia:
>
> "Zoom far enough into a photo-scanned 3D texture and it turns to blurry mush. MapSynth grows the surface from math instead — simulating how bark splits, leaves fall and rot, and rock fractures and weathers.
>
> Developer Andreas Xirtus (X: andreasxirtus) open-sourced the Rust project under MPL-2.0. Per the GitHub README, MapSynth replaces 11.0 MB of four 1k scanned surface JPEGs (forest floor, willow bark, rock face, and mud and leaves) with 92 KB of Rust and fitted curves — generating tileable albedo, normal, roughness, and height maps at any resolution in roughly 2.8 seconds on 4 CPU cores.
>
> Note on the name: the project was renamed from Matsynth to MapSynth to avoid colliding with HuggingFace's MatSynth PBR dataset. And the README is candid about current limits: at forest viewing distance the materials hold up, while up close bark scales, grass blades, and rock joints still read as synthetic.
>
> GitHub: github.com/xirtus/Mapsynth"
