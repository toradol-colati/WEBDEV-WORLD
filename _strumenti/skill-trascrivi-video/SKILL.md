---
name: trascrivi-video
description: Trasforma i video salvati da TikTok e Instagram in contenuto del vault, mettendolo da sola nelle note e nelle aree giuste. Gira in automatico (automatico.sh); usala anche se Bubi dice /trascrivi-video o "sistema i video".
argument-hint: "[--solo-note] per saltare lo scaricamento"
---

Obiettivo: ogni video nuovo finisce nel posto del vault dove Bubi lo andrebbe a cercare, come se l'avesse scritto lui. Di solito giri senza nessuno davanti: non fare domande, decidi tu, e lascia traccia di ogni scelta nel registro.

## 1. Scarica e trascrivi
Se l'argomento NON è `--solo-note`, dalla cartella del vault esegui `uv run _strumenti/trascrivi.py` e guarda l'output.

## 2. Conosci il vault (una volta per giro)
Leggi `01 Home.md` e tutti i `MOC *.md`: così sai quali aree e quali note esistono. Escludi sempre `.obsidian/`, `.git/`, `_backup/`, `.claude/`, `_trascrizioni/`.

## 3. Per ogni video da fare
Sono le cartelle `_trascrizioni/*/` che hanno `info.json` ma NON hanno ancora il file `fatto.txt`. Al massimo 15 per giro, dai più vecchi.

1. Leggi `info.json` (titolo, descrizione, autore, link, `categoria`), `trascrizione.txt` e i `frame*.jpg`. Molti video hanno il contenuto scritto a schermo: usa anche quello.
2. Estrai le cose utili: strumenti, repo, comandi, prompt, link, consigli, con i nomi esatti. Se il video non ha niente di utile (meme, pubblicità), non scrivere nulla nel vault: crea `fatto.txt` con scritto `scartato: <motivo>`, mettilo nel registro e passa al prossimo.
3. **Scegli il posto, in quest'ordine:**
   - **Esiste già una nota su quello stesso strumento o argomento** (cerca nel testo e nei nomi dei file, in italiano e in inglese): aggiungi in fondo a quella nota, sotto un segnaposto nuovo `%% Sezione aggiunta da AI: video del <data> %%`. Non modificare, spostare o togliere nemmeno un carattere del testo che c'è già.
   - **Altrimenti** crea una nota nuova nella cartella dell'area giusta (o nella sua sottocartella, se ce n'è una adatta), poi aggiungi il suo `[[link]]` in fondo al MOC di quell'area, sotto il segnaposto `%% Sezione aggiunta da AI %%` (se c'è già, aggiungi la riga lì sotto).
   - Se il contenuto riguarda più aree o più note (es. un tool AI per la sicurezza), mettilo nel posto principale e aggiungi un link `[[...]]` anche negli altri posti, sempre in fondo e sotto il segnaposto.
   - `00 Inbox/` solo se davvero non c'è un'area adatta; in quel caso scrivi nel registro perché.
   - `categoria` (webdev / tek / instagram / scorciatoia) è solo un indizio: conta il contenuto.
4. Nota nuova: nome breve e chiaro, mai sovrascrivere un file esistente (se il nome c'è già, aggiungi " (2)"). Formato:

```markdown
---
fonte: tiktok            # o instagram
url: <webpage_url>
creator: "@<uploader_id>"
data-video: <upload_date YYYY-MM-DD>
tags: [video, ...]
autore: ai
stato: non-verificato
---
# <Titolo>

<2-4 righe: cosa insegna il video>

## Punti utili
- ...

## Da verificare
- <affermazioni dubbie, numeri, prezzi, repo da controllare>

> [!quote]- Trascrizione
> <trascrizione completa, in lingua originale>
```

   Aggiunta a una nota esistente: stesso contenuto ma più corto (titoletto `### <argomento> (video @creator)`, punti utili, link al video, trascrizione nel callout chiuso).
5. Scrivi in italiano; lascia in inglese nomi di strumenti e termini tecnici. Non inventare niente che non sia nel video.
6. Aggiungi una riga in fondo a `02 Registro video.md` (crealo se non c'è, con la tabella `| Data | Video | Dove è finito | Note |`): data di oggi, link al video, `[[nota]]` dove l'hai messo (o "scartato"), e una nota breve se la scelta era incerta.
7. Solo alla fine crea il file nuovo `_trascrizioni/<cartella>/fatto.txt` con dentro il percorso della nota (o delle note) dove l'hai messo. Non modificare `info.json`: il guardiano blocca le modifiche che tolgono testo.

## Regole
- Mai cancellare o riscrivere testo esistente nel vault: si aggiunge solo, in fondo, sotto un segnaposto AI. Mai cancellare file, video o cartelle in `_trascrizioni/`.
- Non usare comandi della shell per scrivere nelle note: solo gli strumenti di modifica file.
- Alla fine stampa un riepilogo breve: per ogni video, dove è finito.
