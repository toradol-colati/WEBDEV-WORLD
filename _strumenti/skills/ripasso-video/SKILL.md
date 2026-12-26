---
name: ripasso-video
description: Ripassa i video e i caroselli già messi nel vault con la vecchia estrazione (pochi fotogrammi, slide sporche) e aggiunge alle note solo il contenuto che mancava. Gira in automatico (automatico.sh); usala anche se Bubi dice /ripasso-video.
---

Contesto: i primi ~450 contenuti sono stati letti male. Dei video Claude vedeva solo 4 fotogrammi fissi, quindi spesso perdeva il testo a schermo (nomi di repo, comandi, liste). Dei caroselli vedeva screenshot pieni di rumore, e a volte ha letto solo la prima slide e ha scartato il post. Ora, per ogni contenuto, c'è un'estrazione nuova e completa in `_trascrizioni/<cartella>/ripasso/`. Il tuo lavoro: **non perdere niente**. Giri senza nessuno davanti: non fare domande, decidi tu.

## Cosa fare
Le cartelle da ripassare sono quelle con `_trascrizioni/*/ripasso/pronto.txt` e SENZA `ripasso/fatto.txt`. Fanne al massimo 12 per giro, in ordine alfabetico.

Prima, una volta per giro, leggi `01 Home.md` e i `MOC *.md` per sapere quali aree esistono.

Per ogni cartella:
1. Leggi `info.json`, `trascrizione.txt`, `fatto.txt` (dice dove era finito il contenuto, oppure `scartato: <motivo>`) e **tutte** le immagini nuove in `ripasso/`: i `frame*.jpg` per i video, oppure tutte le `slide*` e `didascalia.txt` per i post a foto (Instagram o slideshow TikTok). Guardale una per una, fino all'ultima.
2. Se era stato messo in una o più note: aprile e confronta. Cerca quello che le immagini mostrano e la nota non dice: nomi esatti di tool e repo, comandi, prompt, link, passaggi, liste, numeri, il testo di slide non riportate.
   - Se manca qualcosa di utile: aggiungilo in fondo alla nota, sotto un segnaposto nuovo `%% Sezione aggiunta da AI: ripasso del <data di oggi> %%`, con il titoletto `### Dettagli in più dal video (@creator)` o `### Testo completo delle slide (@creator)`, e il link al video. Per i caroselli riporta il contenuto di ogni slide che mancava, numerata.
   - Se la nota contiene già tutto: non toccarla.
3. Se era stato **scartato**: rivaluta da zero, leggendo tutte le immagini nuove. Se c'è roba utile, sistemala esattamente come fa la skill `trascrivi-video` (leggi `.claude/skills/trascrivi-video/SKILL.md`, punti 3-5: nota esistente, oppure nota nuova nell'area giusta + link nel MOC, e la regola evergreen con `03 Evergreen.md`). Se resta inutile, lascialo scartato.
4. Se le cose nuove sono evergreen (un tool utile in quasi ogni progetto, sicurezza, linguaggio e stile di Claude, consulenza e mentorship) e la nota non è ancora in `03 Evergreen.md`, aggiungila come dice `trascrivi-video` al punto 5.
5. Aggiungi una riga in fondo a `02 Registro video.md`: data di oggi, link al video, dove sta, e in Note `ripasso: aggiunto <cosa>`, oppure `ripasso: niente da aggiungere`, oppure `ripasso: recuperato (era scartato)`.
6. Solo alla fine crea il file nuovo `_trascrizioni/<cartella>/ripasso/fatto.txt` con una riga su cosa hai fatto.

## Regole
- Mai cancellare, spostare o riscrivere testo esistente nel vault: solo aggiunte in fondo, sotto un segnaposto AI. Mai cancellare file in `_trascrizioni/`. Non modificare `fatto.txt` né `info.json`: crea solo file nuovi.
- Non inventare niente che non si veda nelle immagini o non si senta nella trascrizione. Se una scritta è illeggibile, dillo.
- Italiano; nomi di strumenti e termini tecnici in inglese.
- Non usare la shell per scrivere nelle note, non fare commit git.
- Alla fine stampa un riepilogo breve: per ogni cartella, cosa hai aggiunto e dove.
