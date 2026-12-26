# Video TikTok e Instagram nel vault, in automatico

## Cosa cambia per te: niente

Continui esattamente come adesso:
- **TikTok**: salvi nelle tue due raccolte (webdev e tek). **Restano private.**
- **Instagram**: mandi il reel al tuo secondo account.

Il Mac, da solo, **ogni 3 ore**:
1. apre (invisibile) un Chrome di servizio loggato coi tuoi account e legge le due raccolte TikTok e la chat Instagram col secondo account;
2. scarica i video nuovi, li trascrive in locale (Whisper) e prende 4 fotogrammi (per il testo scritto a schermo);
3. lancia Claude, che per ogni video decide **dove va nel vault**: lo aggiunge in fondo alla nota che parla già di quello strumento, oppure crea una nota nuova nell'area giusta e la collega al MOC. Se riguarda più aree, mette link anche lì. Gli inutili (meme, pubblicità) li scarta;
4. ti manda una notifica sul Mac ("5 video sistemati nel vault").

Ogni scelta finisce in **`02 Registro video.md`** (data, video, dove è finito), così se Claude sbaglia posto lo vedi subito e sposti tu.

**L'arretrato si recupera da solo.** Al primo giro legge tutte le raccolte e tutta la chat, anche i reel che ti eri mandato mesi fa. Ne fa 15 per giro, per non farsi bloccare da TikTok/Instagram: in pochi giorni l'arretrato è smaltito, poi tiene il passo coi nuovi.

**Niente viene cancellato**: il testo che c'è già nelle note non viene toccato, si aggiunge solo in fondo sotto un segnaposto `%% Sezione aggiunta da AI %%`. Il guardiano `proteggi-note.py` resta attivo anche quando gira da solo.

## Installazione (una volta, circa 20 minuti)

1. I file sono già nel vault, tutti in `~/dev/WEBDEV-WORLD/_strumenti/` (questa guida è `LEGGIMI.md`). La skill per Claude la mette al suo posto `installa.sh`.
2. Apri `_strumenti/trascrivi.py` e incolla in `SORGENTI` i tre indirizzi:
   - le due raccolte TikTok: su tiktok.com dal Mac, Profilo → Preferiti → Raccolte → apri la raccolta → copia l'indirizzo in alto;
   - la chat Instagram: su instagram.com dal Mac, **entrato col secondo account**, apri la chat col tuo account principale → copia l'indirizzo (`https://www.instagram.com/direct/t/...`).
3. Nel Terminale:
   ```bash
   cd ~/dev/WEBDEV-WORLD
   zsh _strumenti/installa.sh
   ```
   Installa ffmpeg e uv se mancano, apre Chrome per il login (TikTok + Instagram col secondo account, una volta sola), fa un primo giro di prova e attiva l'avvio automatico.
4. Se il Mac chiede di accedere al Portachiavi o a Chrome, scegli **Consenti sempre**.

Fatto. Non devi più aprire niente. Il Mac deve solo essere acceso (se dorme, il giro parte appena si sveglia).

## Facoltativo: la Scorciatoia "Al vault"

Non ti serve, visto che il secondo account funziona. È solo un pulsante in più nel menu Condividi dell'iPhone per mandare un video al vault senza passare dal secondo account (utile per video che trovi altrove, es. YouTube Shorts). Se un giorno la vuoi:
App **Comandi** sull'iPhone → `+` → aggiungi l'azione **"Aggiungi a file di testo"** → testo: *Input comandi rapidi* → file: `video-da-trascrivere.txt` nella cartella principale di **iCloud Drive** → nelle impostazioni del comando attiva **"Mostra nel foglio di condivisione"**. Il Mac lo vede subito e parte da solo.

## Se qualcosa non va

- Cosa è successo: `~/Library/Logs/trascrivi-video.log`.
- Login scaduto (capita ogni qualche mese): rilancia `uv run _strumenti/leggi_salvati.py --login`.
- TikTok/Instagram cambiano spesso le pagine: la parte più fragile è la lettura della chat Instagram. Se un giorno si rompe e serve recuperare l'arretrato in un altro modo, c'è il piano B: scarichi i dati del secondo account da Instagram (formato JSON) e lanci `uv run _strumenti/trascrivi.py --importa-instagram ~/Downloads/<file>.zip --da "<nome account principale>"`.
- Per spegnerlo: `launchctl bootout gui/$(id -u) ~/Library/LaunchAgents/it.webdevworld.trascrivi-video.plist`.

## Limiti onesti

- **Non l'ho potuto provare**: dal mio ambiente TikTok e Instagram non sono raggiungibili. Il primo giro di `installa.sh` serve proprio a vedere se va; se qualcosa si rompe, mandami le ultime righe del log o collega il Mac e lo sistemo io.
- Leggere i propri salvati con un browser automatico è contro i termini d'uso delle piattaforme. A 15 video ogni 3 ore il rischio è basso, ma non è zero.
- Usa la tua sessione di Claude Code (abbonamento), niente chiavi API. Ogni giro con video nuovi consuma un po' dei tuoi limiti.
- Whisper veloce (`mlx-whisper`) richiede un Mac Apple Silicon (M1 o successivi).
