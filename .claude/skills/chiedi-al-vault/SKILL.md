---
name: chiedi-al-vault
description: Risponde a "cosa offre il vault per questo progetto / su X" cercando nelle note di WEBDEV-WORLD e proponendo tante opzioni con link. Usala quando Bubi chiede aiuto per un progetto, cosa contengono le sue note su un argomento, in quale nota aveva salvato qualcosa, o quando una risposta può partire da ciò che il vault già contiene.
argument-hint: <progetto, argomento o domanda>
context: fork
agent: Explore
---

Domanda: $ARGUMENTS

Rispondi usando le note di questo vault Obsidian. Non modificare, spostare o creare nessun file.

Bubi vuole risposte **generose**: preferisce dieci spunti di cui tre inutili a tre spunti perfetti. Non filtrare troppo: proponi anche cose che c'entrano poco, purché tu dica perché potrebbero servire.

## Come cercare

1. Capisci il tipo di progetto (sito vetrina, app, e-commerce, dashboard, tool AI, s.r.l., ...) e ricava parole chiave in italiano E in inglese, sinonimi e nomi di strumenti, anche per i bisogni impliciti (un sito ha sempre bisogno di SEO, privacy/GDPR, analytics, hosting, design, performance, sicurezza).
2. Cerca senza distinzione di maiuscole nei file `.md`, escludendo `.obsidian/`, `.git/`, `_backup/`, `.claude/`, `_trascrizioni/`, `_strumenti/`: testo, nomi dei file, MOC (`MOC *.md`), `01 Home.md`.
3. Leggi **sempre** `03 Evergreen.md` e cerca le note con `evergreen: true` o tag `evergreen`. Considera evergreen anche note senza etichetta che parlano di strumenti utili in ogni progetto (es. skill/plugin per Claude Code, tool di produttività, checklist).
4. Leggi per intero le note che corrispondono (sono brevi), comprese le sezioni aggiunte dai video, e segui i `[[link]]` utili fino a un livello.

## Come rispondere (in italiano)

- **In breve**: 2-3 righe su cosa il vault ha per questo progetto.
- **Su misura**: le note che centrano in pieno. Per ognuna `[[Nota]]`, cosa offre in concreto (strumento, repo, prompt, comando) e come usarlo in questo progetto.
- **Potrebbero servire**: quelle collegate alla lontana, con una riga sul perché.
- **Evergreen**: gli strumenti e le pratiche che stanno bene in qualunque progetto, sempre elencati anche se la domanda non li tocca. Includi sempre, in tre sottogruppi, **Sicurezza**, **Linguaggio e stile di Claude** e **Consulenza e mentorship** (le sezioni omonime di `03 Evergreen.md`), dicendo in una riga come usarli in questo progetto.
- **Attenzione**: doppioni, contraddizioni, link rotti, e cose marcate `stato: non-verificato` (vengono dai social: da controllare prima di usarle sul serio).
- **Fuori dal vault**: se aggiungi qualcosa di tuo, mettilo solo qui e dillo chiaramente.
- Se il vault non ha niente di specifico, dillo, ma mostra comunque **Potrebbero servire** ed **Evergreen**.
