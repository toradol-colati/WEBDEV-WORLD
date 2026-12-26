- Kronos
- Freqtrade
- skfolio
- NautilusTrader
- hummingbot

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC Finanza]]
- [[UGT useful project ideas]]: progetti
- [[helpful github repos]]: repo generali

%% Sezione aggiunta da AI: video del 2026-12-17 %%
- gs_quant (Goldman Sachs): dettagli in [[UGT useful project ideas]]

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 6 repo che "sostituiscono un intero desk quant" (video @iclosegreen)
Un sistema di trading completo, gratis e in locale, diviso per ruoli: previsione, portafoglio, esecuzione, bot, ricerca.
- **Freqtrade** e **NautilusTrader**: gli unici due mostrati a schermo (già nella lista sopra).
- Ruoli descritti nella didascalia (i nomi non sono scritti):
  1. foundation model addestrato solo su candele: gli dai OHLCV e restituisce una previsione con incertezza, non solo un segnale;
  2. ottimizzazione di portafoglio basata su scikit-learn: risk parity, stress test, factor model;
  3. motore di esecuzione in Rust: stesso codice per backtest e live, si collega a exchange crypto e broker (NautilusTrader nel video);
  4. bot di market making e arbitraggio su 140+ exchange, "34 miliardi di volume" fatti dagli utenti;
  5. bot crypto con backtest, controllo da Telegram e modulo di machine learning che si riaddestra (Freqtrade nel video);
  6. workspace di ricerca AI: fai una domanda in inglese, scarica i dati, scrive la strategia e la testa.
- Regola chiave: l'AI non manda mai ordini. Il modello prevede, l'ottimizzatore dimensiona, il motore esegue: tieni l'LLM fuori dal percorso degli ordini.
- Solo per studio e ricerca: paper trading e test, non è un consiglio di investimento.
- Da verificare: la lista completa arriva solo commentando "GIT". Per descrizione, 1, 2 e 4 sembrano Kronos, skfolio e hummingbot della lista sopra (deduzione, non detto nel video); il 6 non è identificato. Il numero di exchange e di volume viene dalla didascalia.
- Video: https://www.instagram.com/reel/DcgZhLyiZ3o/

> [!quote]- Trascrizione
> Thank you.
> (Audio quasi vuoto. A schermo: "6 github repos that run a hedge fund from your laptop", le pagine di Freqtrade e NautilusTrader, "Comment „GIT" and I'll send you the whole list".)

%% Sezione aggiunta da AI: video del 2026-12-20 %%
### 3 repo per imparare la finanza quantitativa gratis (video @nishantaqc)
1. **awesome-quant** (a schermo `wilsonfreitas/awesome-quant`): la "master list". Raccolta curata di librerie, pacchetti e risorse gratuite per quant: backtesting, analisi del rischio, ottimizzazione di portafoglio, serie storiche, dati di mercato, pricing. Il punto da cui partire se non sai da dove cominciare.
2. **Computational-Finance-Course**: un corso universitario completo, gratis. 14 lezioni su option pricing, volatilità stocastica, Monte Carlo e derivati esotici; ogni lezione ha video su YouTube, appunti in PDF e codice Python (a schermo lo schema VIDEOS / PDF NOTES / CODE per le lezioni 01-14 e l'equazione `dS = μS dt + σS dW`).
3. **Financial-Models-Numerical-Methods**: notebook Jupyter in Python sulla matematica dietro il pricing dei derivati: Black-Scholes, modelli con salti (Merton) e Heston, metodi PDE, processi di Lévy, inversione di Fourier, filtro di Kalman, calibrazione, opzioni americane (a schermo un albero binomiale con esercizio anticipato di una put americana). Tutto con codice da eseguire: capisci cosa fa la libreria invece di inserire solo numeri.
- Utile anche come materiale di studio: [[UGT other study material]].
- Da verificare: gli owner GitHub di 2 e 3 non si vedono (link solo su commento "REPOS"); le stelle di awesome-quant non tornano (in un frame "31.4K", nella schermata GitHub "4.0k", forse 24.0k sfocato).
- Video: https://www.instagram.com/reel/DhKdiYsKDVX/

> [!quote]- Trascrizione
> You can learn Quant Finance completely free using these three GitHub repos. Number one, AwesomeQuant. Think of it as the master list. It's a curated collection of free libraries, packages, and resources for quants, covering backtesting, risk analysis, portfolio optimization, time series, and market data. If you don't know where to start, start here. Number two, the Computational Finance course. This is basically a full university course, for free. 14 lectures on option pricing, stochastic volatility, and exotic derivatives. Every single lecture comes with YouTube videos, PDF notes, and Python code. Number three, Financial Models Numerical Methods. It's a set of Python notebooks that teach the actual math behind derivatives pricing. Black Skolls, jump models like Merton and Heston, the Kalman filter, even American options. All with runnable code. You stop plugging numbers into a library and start understanding what it's doing. Comment repos, and I'll send you all three links.
