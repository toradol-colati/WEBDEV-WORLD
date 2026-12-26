---
fonte: instagram
url: https://www.instagram.com/reel/Dco2l8LqV8t/
creator: "@finance_with_tihon"
data-video: 2026-08-29
tags: [video, excel]
evergreen: false
autore: ai
stato: non-verificato
---
# Scorciatoie Excel

Sei scorciatoie da tastiera di Excel (Windows) per ordinare, formattare numeri e inserire la data, mostrate su un foglio di prova.

## Punti utili
- Ordine crescente: `Alt` `A` `S` `A` (tasti in sequenza)
- Ordine decrescente: `Alt` `A` `S` `D`
- Formato valuta: `Ctrl+Shift+4` (500 → $500.00)
- Formato percentuale: `Ctrl+Shift+5` (0.5 → 50%)
- Formato numero: `Ctrl+Shift+1`
- Data di oggi: `Ctrl+;`

## Da verificare
- Le scorciatoie sono quelle di Excel per Windows; su Mac e con tastiera italiana possono cambiare (es. `;` sulla tastiera italiana sta su un altro tasto).

> [!quote]- Trascrizione
> If you want to organize in ascending order, Alt-A-S-A. If you want to organize in descending order, Alt-A-S-D. If you want to convert to a currency, Ctrl-Shift-4. If you want to convert to a percentage, Ctrl-Shift-5. And if you want to change to proper number formatting, Ctrl-Shift-1. And if you want to know today's date, Ctrl-Semi-Colon.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Barra di ricerca in Excel con ActiveX + FILTRO (video @emanuelebrambilla_)
Una casella di testo ActiveX collegata a una cella, più una formula `FILTRO`, fa da barra di ricerca "come Google" dentro il foglio: scrivi e la tabella dei risultati si aggiorna.
- Menu **Sviluppo** → **Inserisci** → **Casella di testo** (controlli ActiveX); disegnala accanto alla cella "CERCA". Nella barra della formula appare `=INCORPORA("Forms.TextBox.1";"")`.
- Tasto destro → **Proprietà** → **LinkedCell**: la cella dove finisce il testo cercato (es. `C3`).
- Togli la **Modalità progettazione**.
- Nella cella dei risultati: `=FILTRO(A2:A100;VAL.NUMERO(RICERCA(C3;A2:A100)))` (dalla descrizione). Nel video, su una tabella Dipendente/Importo/Mese in `G4:I75`, la formula è `=FILTRO(G4:I75;VAL.NUMERO(RICERCA(C3;G4:G75));"Nessun…` (terzo argomento `se_vuoto` = testo se non trova nulla).
- `RICERCA` non distingue maiuscole/minuscole e trova anche parti del testo; `VAL.NUMERO` la trasforma in VERO/FALSO per `FILTRO`.
- Attenzione: il punto qui sopra su `RICERCA` e `VAL.NUMERO` non è detto nel video, va verificato. Nel video la casella è chiamata "blocco di testo".
- Da verificare: i controlli ActiveX esistono solo in Excel per Windows; `FILTRO` richiede Excel 365/2021; il testo completo del terzo argomento è tagliato nel frame.
- Video: https://www.instagram.com/reel/DKdyzWlsCS4/

> [!quote]- Trascrizione
> Il nuovo stagista mi ha detto che si può inserire una barra di ricerca in Excel. Impossibile! Vediamo come fa. Dal menu Sviluppo, clicchiamo su Inserisci. Cerchiamo il blocco di testo nei controlli ActiveX e ora inseriamo la casella a fianco della cella con scritto Cerca. Tasto destro Proprietà e in Linked Cell inseriamo C3, ovvero la cella che coincide con il blocco dove inseriremo il testo da cercare. Togliamo la modalità Progettazione predefinita e inseriamo questa formula Filtro accompagnata da Val.Numero e Ricerca nella cella in cui dovranno apparire i nostri risultati. Ora che abbiamo completato il filtro, testiamo la barra. Esagerata sta formula!
