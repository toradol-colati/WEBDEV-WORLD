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
Sono le cartelle `_trascrizioni/*/` che hanno `info.json` ma NON hanno ancora il file `fatto.txt`. Al massimo 25 per giro, dai più vecchi.

**Messaggio di Bubi.** Se nella cartella c'è `messaggio.txt`, è quello che Bubi ha scritto nella chat Instagram subito dopo aver mandato il post (es. "per UGT, guarda la palette"). È un'indicazione sua e vale più della tua idea: ti dice dove mettere il contenuto (un progetto, un'area, una nota) e cosa guardare con attenzione. Seguila. Riporta la sua frase nella nota, sotto il titoletto, come `> [!note] Nota di Bubi` con il testo esatto. Se cita un progetto (UGT, barbiere, stage...) e c'è una nota o un'area del progetto, mettici almeno un link. Se il testo non c'entra col post (sembra una didascalia del creator o un messaggio di chat qualunque), ignoralo e scrivilo nel registro. Quando hai finito, oltre a `fatto.txt` crea anche `messaggio-fatto.txt`.

1. Leggi `info.json` (titolo, descrizione, autore, link, `categoria`), `trascrizione.txt` e **tutti** i `frame*.jpg`. Molti video hanno il contenuto scritto a schermo: usa anche quello. Se `info.json` ha `"tipo": "foto"` è un post a immagini/carosello (Instagram, o slideshow TikTok): il contenuto sta in `slide*` (png, jpg o webp) e in `didascalia.txt`. **Leggi sempre tutte le slide, una per una, anche se dalla prima sembra da scartare**: nei caroselli la roba utile sta spesso dalla seconda in poi. Nella nota riporta il contenuto di ogni slide (anche in sintesi), così niente si perde. Nella nota metti la `fonte` giusta e al posto della trascrizione un callout con il testo delle slide.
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
tags: [video, ...]        # aggiungi "evergreen" se lo è (vedi sotto)
evergreen: false          # true se è utile in quasi ogni progetto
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
5. **Evergreen.** Decidi se il contenuto è "evergreen": uno strumento, una skill, una libreria o una pratica utile in quasi qualsiasi progetto, a prescindere dal tipo (es. un tool per velocizzare Claude Code, un generatore di favicon, una checklist SEO/GDPR, un servizio di hosting gratuito). Sono sempre evergreen anche tre famiglie che Bubi tiene a parte: **sicurezza** (checklist, prompt di audit, tool di pentest/scansione, auth, gestione segreti: vale per ogni progetto), **linguaggio e stile di Claude** (skill/prompt che cambiano come scrive o risponde: caveman, ponytail, humanizer, prefissi tipo /ghost) e **consulenza e mentorship** (council, giurie di agenti, tutor, mentore critico, premortem, prompt da consulente). Per queste tre, la riga in `03 Evergreen.md` va in fondo alla rispettiva sezione `## Sicurezza`, `## Linguaggio e stile di Claude` o `## Consulenza e mentorship` (se la sezione non c'è, creala in fondo al file), con link alla sezione precisa (`[[nota#titolo]]`). Se sì: `evergreen: true` e tag `evergreen` nella nota nuova; se aggiungi a una nota esistente che non ha la proprietà, aggiungi la riga `evergreen: true` nel suo frontmatter (solo aggiungere, mai togliere), e aggiungi una riga in fondo a `03 Evergreen.md` (crealo se manca, titolo `# Evergreen` e una riga di spiegazione) con `- [[nota]]: <a cosa serve, in 8 parole>`. Bubi non deve compilare questa lista: la mantieni tu.
6. Scrivi in italiano; lascia in inglese nomi di strumenti e termini tecnici. Non inventare niente che non sia nel video.
7. Aggiungi una riga in fondo a `02 Registro video.md` (crealo se non c'è, con la tabella `| Data | Video | Dove è finito | Note |`): data di oggi, link al video, `[[nota]]` dove l'hai messo (o "scartato"), e una nota breve se la scelta era incerta.
8. Solo alla fine crea il file nuovo `_trascrizioni/<cartella>/fatto.txt` con dentro il percorso della nota (o delle note) dove l'hai messo. Non modificare `info.json`: il guardiano blocca le modifiche che tolgono testo.

## 4. Messaggi aggiunti a post già sistemati
Cartelle con `fatto.txt` e `messaggio.txt` ma senza `messaggio-fatto.txt`: Bubi ha scritto un messaggio su un post già nel vault. Apri la nota indicata in `fatto.txt` (se era scartato, rivaluta il post seguendo il messaggio, con i punti 3.1-3.5). Aggiungi in fondo, sotto `%% Sezione aggiunta da AI: nota di Bubi del <data> %%`, il callout `> [!note] Nota di Bubi` con il testo esatto e quello che il messaggio chiede (es. i dettagli della palette), più i link verso il progetto o l'area che cita. Riga nel registro con `messaggio:` nelle Note, poi crea `messaggio-fatto.txt`.

## Regole
- Mai cancellare o riscrivere testo esistente nel vault: si aggiunge solo, in fondo, sotto un segnaposto AI. Mai cancellare file, video o cartelle in `_trascrizioni/`.
- Non usare comandi della shell per scrivere nelle note: solo gli strumenti di modifica file.
- Non fare commit git: li fa da solo il plugin Obsidian Git ogni 10 minuti (ignora quello che dice AGENTS.md sui commit, quando giri in automatico).
- Alla fine stampa un riepilogo breve: per ogni video, dove è finito.
