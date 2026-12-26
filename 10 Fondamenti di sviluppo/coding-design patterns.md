---
evergreen: true
---
SOLID design pattern

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC Fondamenti]]
- [[on backend]]: backend

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### SOLID spiegato con una cucina (video @neuroespresso)
Cinque regole per codice facile da mantenere. Claude Code non le applica se non glielo chiedi: conviene scriverle nel prompt o nel CLAUDE.md.
- **S, Single responsibility**: ogni classe ha un solo compito (il pizzaiolo fa pizze, il pasticcere i dolci).
- **O, Open/closed**: aperto alle estensioni, chiuso alle modifiche: un piatto nuovo è una pagina nuova del ricettario, non si riscrive la carbonara.
- **L, Liskov substitution**: una classe figlia deve poter sostituire la madre senza rompere niente (il cuoco sostituto cucina gli stessi piatti).
- **I, Interface segregation**: interfacce piccole e dedicate, non enormi e piene di metodi inutili per chi le usa.
- **D, Dependency inversion**: "dipendi da astrazioni, non da implementazioni" (il cuoco ordina al magazzino, non al singolo coltivatore).
- **Esempio**: repo GitHub `SilvioBaratto/solid-example`, una CNN su MNIST che classifica un'immagine PNG, scritta in due modi: un solo file che fa tutto contro un pacchetto `mnist/` con una cartella per "mestiere": `data`, `architectures`, `domain`, `preprocessing`, `training`, `inference`, `persistence`, `reporting`.
- Da verificare: i nomi dei due file confrontati (la trascrizione dice "Mnist.cl" e "Mnist.naiv"); il video dice "il secondo pattern", il primo non è tra i video salvati.
- Video: https://www.instagram.com/reel/DYAY0OKM_FN/

> [!quote]- Trascrizione
> Sono un ingegnere informatico e CloudCode potrebbe rubarmi il lavoro, ma solo se sai ingegnerizzare il codice. Perché il punto non è scrivere codice, è strutturarlo e ci sono pattern che esistono da decenni che CloudCode non applica se non glielo chiedi. Il secondo pattern che vi racconto si chiama Solid. Solid sono 5 regole di design per scrivere codice che sia facile da mantenere. S sta per single responsibility, ogni cuoco fa una cosa sola, il pizzaiolo fa pizze, il pasticcere fa dolci. Se chiedi al pizzaiolo di fare anche il tiramisù, prima o poi uno dei due piatti gli viene male. Nel codice è uguale, ogni classe deve avere un solo compito, non 20. O sta per open close, quando lo chef inventa un piatto nuovo non va a riscrivere la ricetta della carbonara per fargli spazio, aggiunge una nuova pagina al ricettario mentre le altre restano intatte. Nel codice è uguale, il tuo modulo deve essere aperto ad accogliere nuove funzioni, ma chiuso alle modifiche di quello che già funziona e che gli utenti già usano. L sta per l'ISCOV. Se il secondo chef si ammala e ne arriva un altro a volo, il sostituto deve poter cucinare gli stessi piatti senza che il cliente se ne accorga. Nel codice una classe figlia deve poter rimpiazzare la classe madre senza rompere niente. I sta per interface segregation. Pensa al banco del pizzaiolo, sopra ci stanno il forno, la pala e l'impasto. Se gli appoggi sul banco anche la macchina del caffè del barista e la cassa del cameriere, gli intasi lo spazio e ogni gesto diventa più lento. Nel codice è uguale, le interfacce devono essere piccole e dedicate al lavoro che servono, non gigantesche e piene di metodi che a quel pezzo di codice non aggiungono valore. Di sta per dependency inversion. Il cuoco non telefona al singolo coltivatore di pomodori per ordinare, chiama il magazzino e il magazzino decide come procurarli. Se domani cambi fornitore, il cuoco non se ne accorge nemmeno. Nel codice non dipendi mai dalle implementazioni concrete, ma da astrazioni che stanno in mezzo. Ora vi mostro un esempio reale. Ho preso lo stesso problema ad estrarre una CNN su Mnist e classificare un'immagine PNG. Da una parte abbiamo Mnist.cl con il pacchetto Mnist, dall'altra abbiamo Mnist.naiv, un solo file che fa tutto. Nella versione solid creo la cartella Mnist e ogni sottocartella è un mestiere. Data legge il dataset, architectures definisce il modello, preprocessing trasforma le immagini, training le allena, inference predice e reporting stampa, persiste, salva e carica i pesi. Perché tutto questo? Perché un codice che rispetta solid lo cambi senza paura, aggiunge una future e sostituisce un pezzo, scali e il resto regge. Un codice che non lo rispetta ogni modifica è una roulette russa. Grazie.
