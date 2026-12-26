in some ways related to [[AI-related projects]]

- Options pricing and greeks engine (black scholes, binomial trees, monte carlo; calculate the greeks and build the volatility surface from real market data)
- Pairs trading backtester (cointegration to find stocks that move together, spread calculator when it breaks, adding transactions costs, testing on out-of-sample-data)
- Limit order book market-making simulator
- ML alpha signal (predicts return but validate it with walk forward testing and no data leakage, in order to not overfit)

- Reverse DCF model
- Three statement model from primary filings
- Systematic strategy backtest

- end-to-end data pipeline
    1. data source through API
    2. kafka (for event streaming)
    3. spark (to clean and transform)
    4. snowflake (data warehouse)
    5. looker (data visualization)
- real time data pipeline
    1. event source (json)
    2. kafka
    3. spark
    4. snowflakes
    5. analytics
- data warehouse on the cloud 
    1. raw data (csv or json)
    2. snowflake (data warehouse)
    3. dbt (to transform and model)
    4. Analitycs (BI ready tables)
- data lakehouse
    1. raw data
    2. snowflake
    3. dbt
    4. data marts
    5. BI tool

- analyze a company
    ![[Screenshot 2026-10-14 alle 19.14.36.png]]
- other classics: Three-statement model; DCF model; Forecasting model; M&A model; LBO model

# a useful python toolkit
"GS Quant" on github (but it may be a sort of scam)

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC Finanza]]
- [[UGT data sources]]: fonti dati

> [!warning] Da verificare (nota aggiunta da AI)
> `gs-quant` è il toolkit Python pubblicato da Goldman Sachs su GitHub: va bene se il link è quello ufficiale (`goldmansachs/gs-quant`).

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Tier list dei progetti quant dopo uno stage di quant trading (video @_indialogue)
Classifica di progetti di math e machine learning da mettere nel portfolio, con il motivo.
- **S tier: Kalshi mispricing e arbitrage engine.** Insegna come funziona la microstruttura del mercato e la modellazione probabilistica, soprattutto se lavori su esecuzione a bassa latenza o prendi i dati dalla REST API di Kalshi.
- **S tier: information diffusion model.** Misurare quanto velocemente un'informazione nuova entra nei prezzi, soprattutto intorno a eventi programmati (earnings call, riunioni della Fed): insegna la lagged analysis.
- **B tier: Monte Carlo per le opzioni.** Utile per capire volatilità e P&L atteso, ma simula iterazioni su dati storici, non genera niente di nuovo.
- **C tier: crypto data pipeline.** Va bene se non conosci blockchain o Postgres, ma è un problema di software engineering, non di quant.
- **D tier: previsione del prezzo delle azioni.** Comune e debole: di solito il modello cattura il momentum, non un vero segnale.
- **D tier: Black-Scholes.** Insegna le greche, ma è troppo standard e un po' superato (nota: l'"Options pricing and greeks engine" qui sopra parte da Black-Scholes, quindi va arricchito).
- Da verificare: è il giudizio personale di un creator; i nomi Kalshi e "Information Diffusion Model" sono presi dalla tier list a schermo.
- Video: https://www.instagram.com/reel/DccAK8kS41L/

> [!quote]- Trascrizione
> Math and machine learning projects I'd build after my quant trading internship tier listed. Stock price prediction, D tier. All these projects that try to predict tomorrow's returns from today's prices are usually super common and very weak. The flaw of this model is that it often captures momentum and not actually signal. Monte Carlo options model, B tier. This one really helps you understand options volatility and expected P&L. But at the end of the day, it's really just simulating a bunch of iterations of back-tested data. So you're not actually generating anything new. Calci mispricing and arbitrage engine, S tier. This project will directly teach you how market microstructure works and how you can work with probability modeling. Especially if you're working with low latency execution or pulling data through Calci's REST API, this could be an awesome project. Crypto data pipeline, C tier. If you don't understand how blockchain works or have never worked with Postgres, this could be a great project for you. But at the end of the day, the pipeline is mainly a software engineering problem and not actually a quant problem. Black Scholl's option pricing, D tier. This one does teach you a lot about the Greeks, but it's way too standard and somewhat outdated. Information diffusion model, S tier. If you can measure how fast new information gets incorporated into prices, you're golden. Especially if you look at scheduled events like earnings calls or Fed meetings, you can learn a lot about lagged analysis. Comment what I should hear this next and follow for more.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### GS Quant, il toolkit Python di Goldman Sachs (video @quantbryan)
Riguarda il "GS Quant" segnato qui sopra.
- **gs_quant** è un toolkit Python open source per strategie di trading, analisi e strutturazione di derivati, risk management e analisi statistica dei dati.
- Secondo la descrizione mostrata nel video, è creato e mantenuto dagli sviluppatori quantitativi (quant) di Goldman Sachs. Nel repo si vedono le cartelle `gs_quant`, `docs` e anche `.claude/skills`.
- Consiglio del video: usarlo insieme a Claude, ChatGPT o Gemini per costruire progetti quant.
- Da verificare: link al repo solo nei commenti ("goldman"); quello ufficiale dovrebbe essere `goldmansachs/gs-quant` su GitHub. Alcune funzioni potrebbero richiedere un accesso ai dati di Goldman Sachs.
- Video: https://www.instagram.com/reel/DcLDeEEh8Gg/

> [!quote]- Trascrizione
> Goldman Sachs has released a quant toolkit for anybody to use for completely free. It's a Python toolkit built to support workflows around derivatives, trading strategies, risk management, along with financial data analytics. And what's especially interesting is that for individuals aspiring to go into quant, this open source is being maintained by quant developers that actually work at Goldman Sachs. And if you pair this open source with Claude or ChatGPT, you can literally build out whatever you want in the quant realm. And ensure to follow you as I post videos like this every single day for nearly every single finance career.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 5 progetti di data engineering (carosello @datavidhya)
Le pipeline "end-to-end", "real time", "data warehouse" e "data lakehouse" qui sopra vengono da questo carosello. In più c'è:
- **Data lake su AWS**: salvare e interrogare i dati con S3 e Athena.
- **Data pipeline orchestration**: costruire e schedulare pipeline con Airflow (Python, AWS).
- Nell'ultima slide c'è anche un "End-to-End Analytics Project": dai dati grezzi alla dashboard con Spark, dbt e Snowflake.
- Post: https://www.instagram.com/p/DdrBbESiDQI/

> [!quote]- Testo delle slide
> 5 Data Engineering projects every student should build.
> 01 Build an end-to-end data pipeline: ingest real-time data, process it, store it in a data warehouse and visualize insights. (Data Source API → Kafka → Spark → Snowflake → Looker)
> 02 Build a data warehouse on the cloud: load raw data from S3 into Snowflake, model it with dbt, and create analytics-ready tables.
> 03 Build a real-time data pipeline: stream data using Kafka, process with Spark and store it in a data warehouse.
> 04 Build a data lakehouse with dbt: ingest data into a lakehouse, transform it with dbt, and build analytics models. (S3 → Snowflake → dbt → Data Marts → BI Tool)
> 05 Start building your data engineering portfolio today: Build a Data Warehouse (Snowflake, dbt, SQL); Real-time Data Pipeline (Kafka, Spark, Python); Data Pipeline Orchestration (Airflow, Python, AWS); Data Lake on AWS (AWS, S3, Athena); End-to-End Analytics Project (Spark, dbt, Snowflake).
> Didascalia: "Follow and Comment 'Projects' for hands on projects on Data Vidhya to add to your resume."

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Portfolio quant prima di candidarsi: 4 progetti e come documentarli (carosello @quant_grad)
Due si sovrappongono a quelli sopra (pairs trading, Monte Carlo); qui ci sono i requisiti concreti.
- **Momentum Strategy Backtest**: dati storici, strategia momentum con medie mobili o segnali di rendimento. Deve mostrare: scaricare e pulire i dati, regole di entrata e uscita, backtest **senza look-ahead bias**, confronto con buy-and-hold.
- **Monte Carlo Risk Simulator**: migliaia di percorsi simulati del portafoglio da rendimenti e volatilità storici; percentili 5°, 50° e 95°; stima di VaR o perdita attesa.
- **Mean-Reversion Pairs Strategy**: due asset storicamente legati; test di correlazione vs **cointegrazione**, spread e z-score mobile, soglie di entrata e uscita, backtest **out-of-sample**.
- **Efficient Frontier Optimizer**: migliaia di combinazioni di portafoglio, rendimento atteso e volatilità, Sharpe ratio, frontiera efficiente e portafoglio a Sharpe massimo.
- **Checklist di documentazione** per ogni progetto: 1) l'idea (che problema risolvi), 2) la matematica (modello e ipotesi), 3) il codice (riproducibile), 4) i risultati (cosa ha funzionato e cosa no), 5) il README scritto "da ricercatore, non da tutorial". Il GitHub deve far venire domande a chi ti valuta.
- Post: https://www.instagram.com/p/DeCNHd4kz0D/

> [!quote]- Testo delle slide
> How to Build a Quant Portfolio Before You Even Apply. 4 projects that prove you can actually work with data, models, and markets.
> #4 Your first backtest. Momentum Strategy Backtest. Pull historical price data and build a simple momentum strategy using moving averages or return signals. Your project should show: fetch and clean historical market data; define entry and exit rules; backtest without look-ahead bias; compare against buy-and-hold. The goal: show that you understand how a trading idea becomes a testable strategy.
> #3 Model market risk. Monte Carlo Risk Simulator. Simulate thousands of possible portfolio paths and visualize how returns and losses can unfold under uncertainty. Build it with: historical returns and volatility; thousands of simulated paths; 5th, 50th and 95th percentile outcomes; VaR or expected-loss estimates. The goal: demonstrate probability, simulation and risk thinking, not just Python.
> #2 Find statistical relationships. Mean-Reversion Pairs Strategy. Find two historically related assets and test whether their spread tends to return toward its mean. Your project should include: correlation vs. cointegration testing; spread and rolling z-score; entry and exit thresholds; out-of-sample backtesting. The goal: show that you understand statistical arbitrage beyond simply plotting two stocks.
> #1 Build a portfolio model. Efficient Frontier Optimizer. Simulate thousands of portfolio combinations and plot risk against expected return. Build it to show: portfolio weights and constraints; expected return and volatility; Sharpe ratio calculation; efficient frontier + max-Sharpe portfolio. The goal: turn portfolio theory into something you can actually code, visualize and explain.
> The portfolio checklist. Don't just build projects. Document them. Every quant project should have: 01 The idea (what problem are you trying to solve?); 02 The math (what model, assumption or statistical method did you use?); 03 The code (can someone reproduce your results?); 04 The results (what worked, what failed, and what did you learn?); 05 The README (explain the project like a researcher, not like a tutorial). Your GitHub should make the recruiter want to ask you questions.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 4 progetti quant avanzati (carosello @aryanbuildsai)
Più difficili delle liste sopra: derivazioni da master, ma costruibili al 3°-4° anno con algebra lineare e statistica di base. Devi saper spiegare ogni parametro.
- **Marchenko-Pastur su una vera matrice di correlazione**: rendimenti giornalieri di qualche centinaio di azioni, autovalori confrontati con la densità di Marchenko-Pastur (cosa farebbe una matrice di puro rumore con N asset e T osservazioni). Solo gli autovalori sopra λ+ sono segnale, il più grande è il fattore di mercato. "Pulisci" la matrice appiattendo gli autovalori di rumore, costruisci un portafoglio a varianza minima con matrice grezza e pulita e confrontali out-of-sample.
- **Kalman filter al posto dell'hedge ratio fisso**: il β tra due azioni è uno stato nascosto che segue un random walk; il filtro lo aggiorna ogni giorno. L'errore di previsione diviso per la sua deviazione standard dà uno z-score per entrare e uscire. Il rumore di processo Q è la manopola: troppo alto e β insegue il rumore, troppo basso e torni all'OLS. Confronto con un OLS mobile sulla stessa coppia, out-of-sample. (Evoluzione del pairs trading qui sopra.)
- **Avellaneda-Stoikov, market making con rischio di inventario**: si quota attorno a un prezzo di riserva invece che al mid; se sei lungo le quote scendono, se sei corto salgono; lo spread si allarga con volatilità e tempo rimasto. Simula un mid browniano con ordini Poisson e confronta con una quotazione simmetrica ingenua. (Si lega al "limit order book market-making simulator" sopra.)
- **Almgren-Chriss, vendere una grossa posizione al costo minimo**: minimizzare costo atteso + λ × varianza del costo (λ = avversione al rischio). Con impatto lineare la traiettoria ottima ha forma chiusa. Disegna le traiettorie per vari λ e la frontiera costo/varianza, poi prova un impatto a radice quadrata, più vicino ai dati reali.
- Post: https://www.instagram.com/p/DeeX52FDCg3/

> [!quote]- Testo delle slide
> 4 Advanced Quant Projects to build in college.
> Run Marchenko-Pastur on a real stock correlation matrix. Pull daily returns for a few hundred stocks, build the correlation matrix, and plot its eigenvalues against the Marchenko-Pastur density. That density describes what a matrix of pure noise would look like for the same number of assets N and observations T. Eigenvalues inside the band between λ- and λ+ can't be told apart from noise, so only the few above λ+ carry real structure, and the largest is the market factor. λ± = σ²(1 ± √q)², q = N/T. Clean the matrix by flattening the noise eigenvalues and keeping the signal ones, then build a minimum variance portfolio from both the raw and the cleaned matrix and compare them out of sample. The gap between the two is what trusting noise costs you, and measuring it is the whole point.
> Simulate Avellaneda-Stoikov market making and watch inventory risk. A market maker earns the spread, but every fill changes inventory, and inventory is risk. Avellaneda and Stoikov solve this by quoting around a reservation price instead of the mid price. If you're long, both quotes shift down so you sell more easily, and if you're short they shift up. The quoted spread widens with volatility and with the time left in the session. r(s,t) = s − qγσ²(T−t); δa + δb = γσ²(T−t) + (2/γ) ln(1 + γ/k). Simulate a Brownian mid price with Poisson order arrivals whose intensity falls as you quote further from the mid, then run the strategy against a naive symmetric quote and compare profit and inventory. The paper reports that inventory-aware quoting reduces the spread of outcomes at a small cost in average profit. Check that your simulation agrees before you believe it.
> Replace a fixed hedge ratio with a Kalman Filter. A static OLS hedge ratio assumes the relationship between two stocks never changes, but it drifts. Treat the hedge ratio β as a hidden state that follows a random walk, and the Kalman filter updates it every day. It's a Bayesian update that weighs the new price against the previous estimate, with the weight (the Kalman gain) set by how noisy you think each one is. The spread you trade is the filter's prediction error, and dividing it by its own standard deviation gives a live z score for entries and exits. The process noise Q is the knob that matters: too high and β chases noise, too low and you've rebuilt OLS. Backtest it against a rolling OLS hedge on the same pair, out of sample.
> Solve Almgren-Chriss and find the cheapest way to sell a large position. Selling a large position in one go moves the price against you, but selling slowly leaves you exposed to price moves while you wait. Almgren-Chriss turns that trade-off into one objective: minimise expected cost plus λ times the variance of cost, where λ is your risk aversion. With linear temporary impact the optimal schedule has a closed form, so a patient trader sells almost evenly and a nervous one sells early. min E[C] + λVar[C]; x(t) = X sinh(κ(T−t))/sinh(κT), κ = √(λσ²/η). Plot trajectories for several values of λ, plus the efficient frontier of expected cost against variance. Then swap in square root impact, which is closer to what real data show, and see how the schedule changes. The model's linear impact is a simplification, and finding where it breaks is the useful part.

%% Sezione aggiunta da AI: video del 2026-10-23 %%
### Trading bot che si migliora da solo: architettura in 6 step (post @arwazaz_)
- **Step 1, research engine**: dati di mercato (TradingView, MetaTrader 5, news ed economic calendar, dati custom CSV/API) → pipeline (OHLCV, allineare i timeframe, feature e indicatori, salvare in database) → agenti AI che analizzano il mercato e propongono idee. Ogni esperimento va salvato (parametri, date, esito).
- **Step 2, dall'idea alla strategia eseguibile**: trasformare un'idea a parole in regole precise (mercato, timeframe, filtro di trend, ingresso, uscita, position size, risk controls) e poi in codice Python backtestabile.
- **Step 3, backtest senza ingannarsi**: split in-sample 60% / out-of-sample 20% / test finale 20%, robustness test (heatmap dello Sharpe sui parametri), walk-forward, distribuzione dei rendimenti, costi e slippage realistici. Scarta se funziona solo con pochi parametri, se crolla con i costi, se ha poche operazioni o non batte un buy & hold.
- **Step 4, loop di auto-miglioramento controllato**: osserva → diagnostica → ipotesi → esperimento → valida → tieni o torna indietro (versioni v1.0, v1.1...) → registra. Una modifica alla volta, confronto con la baseline.
- **Step 5, esecuzione con risk controls**: position sizing fisso (es. 1% di rischio per trade), max exposure, daily loss limit, max drawdown, filtro di volatilità, controllo spread/slippage, circuit breaker; controlli prima di ogni ordine; broker via MetaTrader 5 (libreria Python); prima paper trading, poi live con size piccola.
- **Step 6, deploy e monitoraggio**: dashboard, alert automatici (drawdown, slippage, ordini rifiutati, feed scollegato), log, system health; si parte con 1 mercato e 1 strategia e si scala dopo.
- Strumenti a schermo: TradingView, MetaTrader 5, Python, OpenAI, Anthropic, Gemini.
- Da verificare: repo e roadmap completi solo a chi commenta "ROADMAP", non nel post. Il post stesso dice che nessuna AI garantisce strategie in profitto.
- Post: https://www.instagram.com/p/De2EFbZjBHi/

> [!quote]- Testo delle slide
> 01 The ultimate self-improving trading bot: Market data (TradingView, MetaTrader 5, News & Events, Alternative data) → Research agents (Market analyst, Strategy researcher, Code agent, Research reviewer) → AI orchestrator (Plan, Reason, Use tools, Improve) → Memory & observability → Reasoning engine (LLM) → Validation & testing → Strategy update (approve/reject, version control) → Execution layer (MetaTrader 5, Order manager, Broker adapter, Execution monitor); Error analysis; Continuous self-improvement loop: log results, analyze, generate ideas, test new version, compare. · 02 Step 1 Build the research engine: data sources → data pipeline (fetch OHLCV, clean & align timeframes, create features & indicators, add market events, store in database) → research engine (AI) → experiment output; store every experiment. · 03 Step 2 From idea to executable strategy: strategy idea → rules & logic → machine-readable spec; components: indicators, signal logic, position sizing, risk management, execution rules; parameter ranges; a strategy must be precise and unambiguous. · 04 Step 3 Backtest without fooling yourself: data split in-sample 60% / out-of-sample 20% / test set 20%; robustness test; walk-forward analysis; distribution of returns; realistic costs & slippage; reject if works only in one small parameter range, performance disappears after costs, uses future information, survivorship bias, too few trades, not consistent across periods, no edge over a simple baseline. · 05 Step 4 A controlled self-improvement loop: observe, diagnose, hypothesize, experiment, validate, keep or revert, store & learn. · 06 Step 5 Execute with risk controls: execution flow, risk management rules (position sizing fixed % risk per trade e.g. 1%, max exposure, daily loss limit, max drawdown, volatility filter, spread & slippage check, circuit breaker), broker integration (MT5), pre-trade validation, order monitoring, live vs paper trading, risk dashboard. · 07 Step 6 Deploy, monitor & automate: deployment architecture, monitoring dashboard, automated alerts, logs & analytics, scaling options (single strategy → multi-strategy → advanced), system health. · 08 Complete roadmap: system architecture, data & research engine, strategy development, backtesting & validation, self-improvement loop, execution & risk management, deployment & monitoring, tools, repositories & setup. Comment "ROADMAP".
> Didascalia: Comment ROADMAP and I'll share the complete build plan, GitHub repositories, tools, and implementation sequence. [...] The key is controlled self-improvement: analyze results, test one change at a time, compare it against a baseline, and keep only versions that pass predefined validation gates. No AI can guarantee profitable strategies. The goal is to build a system that researches systematically, learns from evidence, and manages risk.

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Testo completo delle slide (@arwazaz_)
Dettagli concreti delle slide 2-7 che la sezione "Trading bot che si migliora da solo" sopra non riporta. Il testo delle infografiche è piccolo: numeri e codice sono trascritti come si leggono, da verificare. La slide 8 nella nuova estrazione è nera (il suo testo, la roadmap, è già nel callout sopra).
2. **Research engine**.
   - Prompt d'esempio: "Find a mean reversion strategy for NIFTY 50 on 15 minute timeframe. Use RSI and a trend filter. Generate entry and exit rules, parameters, and backtest code using Python." Risposta d'esempio: "RSI Mean Reversion with EMA Trend Filter", entry RSI < 30 e prezzo > EMA 200, exit RSI > 50 o stop loss, position size 1% di rischio per trade, backtest in Python.
   - Codice d'esempio: `yfinance` + `pandas`, `yf.download("^NSEI", start="2020-01-01", end="2024-01-01", interval="1d")`, poi colonne `ema_20` (`ewm(span=20).mean()`) e `rsi` (length 14).
   - Feature engineering: medie mobili, RSI/MACD, volatilità (ATR), trend/regime, volume, news/eventi.
   - Tabella degli esperimenti (id, strategy_name, params, start_date, end_date, status): rsi_mean_rev, breakout_v1, mean_rev_trend, vol_filter_v1, news_spike, con stato Tested / Rejected / Improved.
3. **Dall'idea alla strategia**.
   - Idea d'esempio: "Trade in the direction of the trend, but only during high volatility, with pullback entries."
   - Regole: mercato NIFTY 50 / EURUSD / XAUUSD; timeframe 15 minuti; trend filter EMA 200 (prezzo > EMA); volatility filter ATR > X; entry con pullback alla EMA 50 e RSI > 50; exit take profit a 2R o trailing stop; position size 1% di rischio per trade; risk controls max 2 trade al giorno e niente trading durante le news.
   - Range dei parametri (default, range, step): EMA trend 200 (50-300, 50); EMA entry 50 (10-100, 10); RSI period 14 (10-30, 2); RSI threshold 50 (40-70, 5); ATR period 14 (10-30, 2); ATR multiplier 1.5 (0.5-3.0, 0.5); take profit 2.0 R (1.0-5.0, 0.5); stop loss 1.0 R (0.5-3.0, 0.5). Consiglio: range realistici, niente over-optimization.
   - Key takeaways: strategia precisa e non ambigua; regole chiare di entry, exit, sizing e rischio; ogni idea convertita in codice backtestabile.
4. **Backtest**.
   - Metriche d'esempio (dopo i costi): total return +28,4%, CAGR 12,8%, Sharpe 1,21, max drawdown −14,8%, win rate 54,3%, 312 trade, profit factor 1,46; distribuzione dei rendimenti: media 0,12%, dev. std 1,35%, skewness 0,18, kurtosis 3,1.
   - Impatto dei costi sul rendimento: senza costi +48,2%; + commissioni +36,1%; + commissioni e spread +29,4%; + slippage +20,7%; tutti i costi realistici +18,6%. Costi da includere: commissioni, spread, slippage sugli ordini a mercato, financing/swap, latenza, fill parziali, impatto del position sizing.
   - Key takeaways: usare in-sample, out-of-sample e walk-forward; includere sempre costi realistici; testare la robustezza dei parametri, non solo la combinazione migliore; confrontare con un benchmark semplice; promuovere solo strategie che passano tutti i controlli.
5. **Loop di auto-miglioramento**.
   - Esempio di diagnosi: la strategia va male in alta volatilità (cause: regime ad alta volatilità, più slippage, stop presi, parametro instabile) → ipotesi: filtro di volatilità con ATR → nuova versione (codice a schermo: `entry = (rsi < 30) & (atr < atr_threshold)`, `exit = (rsi > 50) | (stop_loss)`, `position_size = risk_pct * account_equity`).
   - Registro delle versioni (OOS return, max DD, stato): v1.0 base 12,4%, −20,1% (baseline); v1.1 + filtro EMA 8,7%, −18,3% (rejected); v1.2 filtro ATR 16,9%, −20,4% (improved); v2.0 entry modificata 14,1%, −19,8% (tested); v2.1 ATR + trend 21,3%, −17,6% (promoted).
6. **Esecuzione e rischio**.
   - Flusso: segnale → pre-trade checks → risk engine → invio ordine al broker (MT5) → monitoraggio di fill, slippage e PnL. Prima dell'invio: segnale valido, mercato aperto, dati freschi, limiti di posizione, spread e slippage nel range, nessun conflitto, size valida. Se un controllo fallisce l'ordine è rifiutato e loggato.
   - Codice MT5 a schermo: `import MetaTrader5 as mt5`, `symbol = "XAUUSD"`, `lot = 0.1`, una `request` con `"action": mt5.TRADE_ACTION_DEAL`, `"type": mt5.ORDER_TYPE_BUY`, `"deviation": 20`, `"magic": 123456`, `"comment": "AI_BOT"`, poi `mt5.order_send(request)`.
   - Paper trading (demo): testare l'esecuzione, validare le regole di rischio, controllare slippage e fill, monitorare in tempo reale, abbastanza a lungo. Live: partire con size piccola, limiti stretti, monitoraggio continuo, alert e kill switch, scalare solo dopo risultati costanti.
   - Key takeaways: sempre un risk engine tra strategia ed esecuzione; prima il paper trading; limiti severi di posizione, esposizione e perdita; monitorare ordini, slippage e rischio; **mai lasciare che l'AI scavalchi i risk controls**.
7. **Deploy e monitoraggio**.
   - Flusso: research → backtest → paper trade → review (atteso vs reale) → deploy live, dentro un loop di miglioramento continuo.
   - Scaling in 3 fasi: 1) una strategia (1 mercato, regole di rischio base, paper trading, aggiornamenti manuali); 2) multi-strategia (più mercati, loop di miglioramento AI, test automatici, monitoraggio continuo); 3) avanzato (portafoglio di strategie, position sizing dinamico, automazione completa, deploy in produzione).
   - System health da tenere d'occhio: data feed, trading engine, connessione col broker, agente AI, disco, CPU e memoria.
   - Key takeaways: architettura modulare; partire dal paper trading; monitorare trade, performance ed errori; automatizzare alert e controlli di rischio; mettere in produzione solo versioni validate.
- Post: https://www.instagram.com/p/De2EFbZjBHi/
- Correzione: nel codice yfinance della slide 2 l'argomento `interval` è quasi illeggibile; più probabile `"15m"` (in linea col timeframe a 15 minuti) che `"1d"` come scritto sopra.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### I 5 modelli finanziari "classici" spiegati (carosello @corporatefinanceinstitute)
Sono gli "other classics" segnati sopra; qui cosa fa ognuno e dove si usa.
- **Three-Statement Model**: collega conto economico, stato patrimoniale e rendiconto finanziario in Excel, così un solo set di ipotesi muove tutto il modello. Quasi tutti gli altri si basano su questo. Usato in corporate finance, FP&A, investment banking, commercial lending.
- **DCF Model**: flussi di cassa futuri → scontati al WACC → valore attuale. Valuta un'azienda sul valore attuale netto dei flussi futuri; è lo standard per le valutazioni. Usato in equity research, investment banking, corporate development.
- **Forecasting Model**: ipotesi → proiezioni → scenari. Proietta ricavi, costi e flussi di cassa su un periodo; è il lavoro quotidiano in FP&A (budget, rolling forecast, scenario planning).
- **M&A Model**: acquirente + target = combinata. Modello pro forma per testare l'impatto dell'operazione: accretion, dilution, sinergie. Usato in investment banking e corporate development.
- **LBO Model**: equity + debito → acquisizione → rendimenti. Acquisizione finanziata soprattutto a debito, con rendimenti dal ripagarlo nel tempo. Il più tecnico dei cinque, test tipico ai colloqui di private equity.
- Il post spinge la certificazione FMVA di CFI (vedi [[finance]]).
- Post: https://www.instagram.com/p/DeQK_T3jLPV/

> [!quote]- Testo delle slide
> 5 Financial Models Every Finance Pro Should Know How to Build. Swipe to Learn.
> 1. Three-Statement Model (Income Statement ↔ Balance Sheet ↔ Cash Flow Statement). Links the income statement, balance sheet, and cash flow in Excel so one set of assumptions drives the whole model. Almost every other financial model builds on this one. Used in corporate finance, FP&A, investment banking, and commercial lending.
> 2. DCF Model (Future Cash Flows → Discounted at WACC → Present Value). Values a company based on the net present value of its future cash flows. It's the standard model behind most valuation work. Used in equity research, investment banking, and corporate development.
> 3. Forecasting Model (Assumptions → Projections → Scenarios). Projects revenue, expenses, and cash flow over a defined period. It's the day-to-day deliverable in most FP&A roles. Standard for budgeting, rolling forecasts, and scenario planning.
> 4. M&A Model (Acquirer + Target = Combined). Combines two companies into a pro forma model to test deal impact: accretion, dilution, and synergies. It's the deliverable that decides whether a deal moves forward. Used in investment banking and corporate development.
> 5. LBO Model (Equity + Debt → Acquisition → Returns). Models an acquisition financed mostly with debt, with returns from paying it down over time. The most technical model in the set, and a common skill test for PE interviews. Used in private equity and investment banking.
> Build All 5 in CFI's FMVA Certification. The financial modeling credential trusted by 3 million professionals across investment banking, FP&A, private equity, and corporate development.
> Didascalia: Being able to build these 5 financial models could be what secures you a job interview over the other 500 applicants. [...] Learn how to build all five in CFI's FMVA® program, link in bio. For a limited time, CFI memberships are 20% off!

%% Sezione aggiunta da AI: post del 2026-12-17 %%
### Self-Improving Trading Engine, seconda versione (post @arwazaz_)
Stesso creator e stessa idea del "Trading bot che si migliora da solo" sopra. Dettagli nuovi:
- **Tech stack d'esempio**: Python (core), Backtrader / VectorBT (backtest), Claude / OpenRouter (agenti di ricerca), PostgreSQL (trade e risultati), Docker (deploy), Vercel / Railway (orchestrazione). Broker: Zerodha / Dhan / IBKR.
- **Cosa salvare per ogni trade**: strategy_id, symbol, entry_time, entry_price, exit_price, position_size, slippage, commission, pnl, MAE, MFE, exit_reason. Non solo se ha vinto, ma perché è entrato, come è stato eseguito e come si è mosso il mercato.
- **Evaluation engine**: performance (rendimento netto dei costi, win rate, profit factor, expectancy, Sharpe), rischio (max drawdown, losing streak, esposizione/leva, VaR/CVaR), robustezza (out-of-sample, walk-forward, sensibilità ai parametri, performance per regime di mercato). Una strategia può essere profittevole e comunque fragile.
- **Agenti di ricerca**: Research Agent (analizza i risultati, trova la causa), Hypothesis Agent (propone miglioramenti), Coding Agent (implementa), Review Agent (controlla codice, logica, look-ahead bias). Esempio: breakout che perde con bassa volatilità → ipotesi filtro ATR → `EMA_BREAKOUT_V2` → nuovo backtest.
- **Validazione**: in-sample → out-of-sample → walk-forward → robustness test (parametri, costi) → approva o scarta; se scartata torna agli agenti. "Never let AI approve its own strategy": l'AI propone, test indipendenti e risk control decidono cosa va live.
- Loop: TRADE → RECORD → EVALUATE → IMPROVE → VALIDATE → REPEAT.
- Da verificare: le metriche a schermo sono illustrative; roadmap solo su commento "ROADMAP".
- Post: https://www.instagram.com/p/DfWdUerE2lp/

> [!quote]- Testo delle slide
> 01 Build a Self-Improving Trading Engine: a complete system that researches, tests and improves its own strategies (Market Data Layer, Strategy Engine, Evaluation Engine, Research Agents, Backtest & Validation, Live Execution).
> 02 System Architecture: 1 Data Layer (OHLCV, Tick, News, Events, Fundamentals); 2 Strategy Engine (Signals, Entry/Exit, Position Size, Risk Rules); 3 Backtest Engine (Historical Test, Costs & Slippage, Multi-Asset, Metrics); 4 Evaluation Engine (Performance, Risk, Robustness, Failure Detection); 5 AI Research Agents (Research, Hypothesis, Coding, Review); 6 Validation & Release (Out-of-Sample, Walk-Forward, Stability, Approve/Reject); Live Execution approved only (Broker/API Zerodha/Dhan/IBKR, Order Execution, Risk Manager, Monitoring). Tech stack (example): Python, Backtrader/VectorBT, Claude/OpenRouter, PostgreSQL, Docker, Vercel/Railway.
> 03 The Data & Trade Memory Engine: Market Data → Signal → Execution → Trade Log → Learning Data. What we store per trade: strategy_id, symbol, entry_time, entry_price, exit_price, position_size, slippage, commission, pnl, mae, mfe, exit_reason. Key takeaway: store not just whether a trade won or lost, but why it was taken, how it was executed, and how it behaved in the market.
> 04 The Evaluation Engine: don't just measure returns, find the weaknesses. A Performance (net return after costs, win rate, profit factor, expectancy, Sharpe); B Risk (max drawdown, losing streak, exposure/leverage, tail risk VaR/CVaR); C Robustness (out-of-sample, walk-forward, parameter sensitivity, market regime performance). Weakness detected: high volatility regime, drawdown increased, breakout false signals → test a volatility filter (ATR). Key takeaway: a strategy can be profitable and still be fragile.
> 05 The AI Research Agent: Research, Hypothesis, Coding and Review agents → new strategy candidate (V2). Example flow: issue (breakout underperforms in low volatility) → hypothesis (ATR-based filter) → implementation (EMA_BREAKOUT_V2) → review & test (look-ahead bias check, new backtest). Key takeaway: the AI research agent doesn't "guess", it uses evidence.
> 06 Validation & Robust Testing: never let AI approve its own strategy. Candidate → in-sample → out-of-sample → walk-forward → robustness tests → approve or reject (if rejected, back to research agent). Tests for generalization, stability, parameter robustness, execution realism.
> 07 The Self-Improving Trading Engine: research & improvement loop, live trading (approved only): execution engine, risk manager, live monitoring, trade & model registry. Comment "ROADMAP".
> Didascalia: "What if your trading system could learn from its own mistakes and continuously improve? [...] 1. Market Data 2. Strategy Engine 3. Backtesting 4. Evaluation Engine 5. AI Research Agents 6. Validation 7. Controlled Deployment. [...] TRADE → RECORD → EVALUATE → IMPROVE → VALIDATE → REPEAT. One important rule: AI can propose improvements, but independent validation and risk controls must decide what reaches live trading."

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 4 progetti quant per il CV (video @nishantaqc)
È il video da cui vengono i quattro progetti in cima alla nota (options pricing, pairs trading, limit order book, ML alpha signal). Dettagli in più:
- **Options pricing e greche**: dimostra che capisci la matematica dei derivati, non solo le formule.
- **Pairs trading backtester**: costi di transazione e test out-of-sample sono "ciò che separa un backtest vero da uno finto".
- **Limit order book simulator**: simula come un market maker quota bid e ask, guadagna lo spread e gestisce il rischio di inventario. Secondo il video pochi candidati ce l'hanno ed è ciò che interessa a Jane Street, Citadel Securities e Optiver. (Vedi anche Avellaneda-Stoikov sopra.)
- **ML alpha signal**: a schermo lo schema della walk-forward validation (finestre train/test che scorrono in avanti, equity out-of-sample "cucita" insieme, "no data leakage"). Evitare l'overfitting mostra che "pensi da ricercatore".
- Da verificare: la "full list with resources" è solo su commento "quant". Nella trascrizione "black skulls" sta per Black-Scholes.
- Video: https://www.instagram.com/reel/DeTi6DdBxCD/

> [!quote]- Trascrizione
> Here are four quant finance projects you need to add on your resume to stand out in 2026. Number one, an options pricing and Greeks engine. Build a pricer from scratch using black skulls, binomial trees, and Monte Carlo. Then calculate the Greeks and build a volatility surface from real market data. It shows interviewers you understand the math behind derivatives, not just the formulas. Number two, a pairs trading backtester. Find stocks that move together using co-integration, then trade the spread when it breaks apart. The key is adding transaction costs and testing on out-of-sample data. That's what separates a real backtest from a fake one. Number three, a limit order book simulator. You'll simulate how a market maker quotes bids and asks, earns the spread, and manages inventory risk. Very few candidates have this, and it's exactly what firms like Jane Street, Citadel Securities, and Optiver care about. And number four, a machine learning alpha signal. Build a model that predicts returns, but validate it properly with walk-forward testing and no data leakage. Most people overfit and get fake results. Showing that you avoided that tells recruiters you think like a researcher. Comment quant, and I'll send you the full list with resources on how to build each one.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Progetti di finanza che fanno assumere gli studenti (carosello @theanalystagenda)
Probabilmente è il post da cui vengono "Reverse DCF model", "Three statement model from primary filings" e "Systematic strategy backtest" in cima alla nota. Il nuovo è il primo.
1. **Equity research initiation con una variant view**: dimostra che sai formarti un'opinione originale e difenderla per iscritto e con statistiche quantificabili, non solo descrivere l'ovvio. *Nuovo*.
2. **Reverse DCF**: parti dal prezzo di mercato e ricavi le variabili che lo giustificano. "Quasi tutti sanno fare un DCF, quasi nessuno un buon Reverse DCF."
3. **Three Statement Model da documenti ufficiali (primary filings)**: è la base del financial modelling. Saper leggere i bilanci pubblicati mostra che hai le basi.
4. **Backtest di una strategia sistematica**: mostra che capisci le dinamiche di mercato. Errore tipico: strategie in overfitting.
- Consiglio della didascalia: meglio pochi progetti fatti a fondo. Un DCF con una variant view su cui chi ti intervista non è d'accordo vale più di quattro generici. Un backtest che fallisce out-of-sample e spiega perché vale più di un backtest equal-weight pulito ma mai messo sotto stress. Nessuno di questi si fa in un weekend.
- Da verificare: la didascalia parla di cinque progetti e cita anche comparable company analysis e LBO, ma le slide ne mostrano solo quattro. La lista completa e le guide sono solo su commento "finance".
- Post: https://www.instagram.com/p/DeOxJDXk5B0/

> [!quote]- Testo delle slide
> 10/10 projects to become freakishly good at finance + what they prove.
> 1. Equity research initiation with a variant view. Proves you can form an original opinion and defend it with writing and quantifiable statistics. You aren't just writing about what's obvious. You're giving the reader a reason to engage with your personal process.
> 2. Reverse DCF Model. Shows you can take a given market price and work out the variables from that price. Most candidates can build a DCF with their eyes closed, almost none can build a strong Reverse DCF. This is how you stand out.
> 3. Three Statement Model from primary filings. The building blocks of financial modelling. Get the three statement model right and you can build any model from there. Understanding how to read public filings also shows recruiters you understand the basics.
> 4. Systematic strategy backtest. If you want to show true understanding of market dynamics and trading fluency, building a systematic strategy with backtests to show for will put you ahead of 99% of other candidates. Too many people build backtested strategies that overfit like crazy. Don't be like them.
> If you want the full list of these projects, as well as step by step guides on how to complete each one, comment "finance" below and I'll send you the link. Follow to learn exactly how to break into high finance.
> Didascalia: "Comment "finance" and I'll send you the five projects that get finance students hired, plus exactly how to build each one. Competent finance students finish university with the same three-statement model and the same Apple DCF as everyone else in their cohort. Disgustingly good ones finish with five specific projects, chosen because each one proves a different kind of thinking a recruiter cannot fake their way past. Depth beats breadth here. A DCF with a variant view your interviewer disagrees with is worth more than four generic ones. A backtested strategy that fails out of sample and explains why is worth more than a clean equal-weight backtest that never got stress tested. None of these are a weekend job. That is the point. [...] Covered in this video: the five best finance projects for university students, DCF valuation with a genuine variant view, equity research and initiating coverage, comparable company analysis, LBO modelling, and Python backtesting for quant finance."

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Testo completo delle slide (@arwazaz_)
Pezzi delle slide del "Self-Improving Trading Engine, seconda versione" che sopra non c'erano (tutti marcati come illustrativi nel post):
3. Slide 3, esempio di trade log in Python:
```python
trade_log = {
    "strategy_id": "EMA_BREAKOUT_V1",
    "symbol": "EURUSD",
    "entry": 1.0850,
    "exit": 1.0870,
    "slippage": 0.0001,
    "commission": 2.0,
    "pnl": 200.0,
    "exit_reason": "TAKE_PROFIT"
}
```
4. Slide 4, confronto V1 (baseline) vs V2 (improved): win rate 52.4% → 56.8%, profit factor 1.32 → 1.52, expectancy 0.18R → 0.26R, max drawdown 13.6% → 10.2%, Sharpe 1.08 → 1.34. Heatmap di sensibilità dei parametri: ATR multiplier (1.0–3.0) × EMA length (10–60).
5. Slide 5, la modifica alla strategia proposta dal Coding Agent:
```python
# EMA Breakout V2 (with volatility filter)
atr = ta.atr(14)
if atr > atr_threshold:
    if close > ema_fast:
        signal = "BUY"
else:
    signal = "NO_TRADE"
```
6. Slide 6, esempio di esito della validazione per `EMA_BREAKOUT_V2`: out-of-sample PASS, walk-forward PASS, **parameter stability FAIL**, transaction costs (slippage + commission) PASS → **FINAL STATUS: REJECTED**. Cioè basta un test fallito per scartare la versione, anche se le metriche sono migliori. Walk-forward illustrato con finestre train/test alternate 2021–2026 (T1/V1, T2/V2, T3/V3).
7. Slide 7, live trading: oltre a execution engine, risk manager e live monitoring c'è un **Trade & Model Registry** (versioning, performance, log) e un "candidate flow" V1, V2, V3… che passa la validazione o torna alla ricerca.
- Post: https://www.instagram.com/p/DfWdUerE2lp/

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 5 progetti quant da un weekend, in pandas (carosello @blunt.by.rushi)
Cinque progetti da CV con dati simulati (titoli indiani Nifty: RELIANCE, ITC, INFY, HDFCBANK, TCS). Il #2, #3 e #4 si sovrappongono a quelli sopra; qui c'è il codice di partenza.
- **#5 EWMA crossover backtest**: compri quando la EWMA veloce (span 20) supera quella lenta (span 50), vendi quando torna sotto. Sposta il segnale di un giorno (`shift(1)`) per non usare dati futuri (no lookahead), poi confronta con buy-and-hold. Esempio: +78% vs +122% di buy-and-hold, ma max drawdown −14% vs −24%.
- **#4 Monte Carlo price simulator** (GBM): slide non scaricata.
- **#3 Sharpe ratio dashboard**: classifica cinque titoli per Sharpe, Sortino e max drawdown. Il titolo che rende di più (INFY) non è il migliore: ITC è primo per Sharpe. "Risk decides that."
- **#2 Pairs trading bot**: slide non scaricata.
- **#1 Efficient frontier optimizer** (il preferito dall'autore): slide non scaricata.
- Lo starter code completo si ottiene commentando "PROJECTS" sotto al post.
- Post: https://www.instagram.com/p/DhE7-MfCHjN/

```python
# ewma_backtest.py
fast = price.ewm(span=20, adjust=False).mean()
slow = price.ewm(span=50, adjust=False).mean()
signal = (fast > slow).astype(int)
position = signal.shift(1).fillna(0)  # no lookahead
daily = price.pct_change().fillna(0)
strategy = (1 + position * daily).cumprod()
buy_hold = (1 + daily).cumprod()
# +78% vs +122%, but max drawdown -14% vs -24%
```

```python
# sharpe_dashboard.py
def sharpe(r):
    ex = r - RF / 252                          # RF = 6.5%
    return ex.mean() / r.std() * np.sqrt(252)

def max_drawdown(r):
    eq = (1 + r).cumprod()
    return (eq / eq.cummax() - 1).min()

rank = rets.apply(sharpe).sort_values(ascending=False)
# ITC 0.85, INFY 0.74, HDFCBANK 0.69 ...
```

Da verificare: le slide 3, 5, 6, 7 sono vuote (download non riuscito), quindi mancano il codice del Monte Carlo, del pairs trading, dell'efficient frontier e la slide finale; da riscaricare. I numeri della tabella sono letti da un'immagine piccola.

> [!quote]- Testo delle slide e didascalia
> Slide 1: "Quant projects worth putting on your resume (starter code for all 5 at the end)". Anteprime: #5 EWMA crossover, #4 Monte Carlo GBM, #3 Sharpe dashboard, #2 Pairs trading, #1 Efficient frontier.
> Slide 2: "5. EWMA crossover backtest. Your first strategy, in pandas. The quickest way to find out if a trading idea actually beats just holding the stock. Buy when a fast EWMA crosses above a slow one, sell when it drops back under. Shift every signal a day so you never trade on the future, then compare it with buy-and-hold." Grafico: RELIANCE, EWMA 20/50 crossover, simulated data; strategy +78% vs buy & hold +122%.
> Slide 3: vuota (non scaricata).
> Slide 4: "3. Sharpe ratio dashboard. Risk first, in pandas. The stock that returned the most isn't always the one worth holding. Risk decides that. Score five Nifty stocks on Sharpe, Sortino and max drawdown, then rank them. Here INFY returned the most, but ITC ranks first." Tabella (ret, Sharpe, Sortino, MaxDD): ITC 21%, 0.85, 1.23, −11%; INFY 29%, 0.74, 1.12, −37%; HDFCBANK 19%, 0.69, 1.00, −20%; RELIANCE −8%, 0.04, 0.06, −39%; TCS 2%, −0.11, −0.16, −41%. Istogramma dei rendimenti giornalieri di ITC.
> Slide 5, 6, 7: vuote (non scaricate).
> Didascalia: "Comment “PROJECTS” and I’ll send you the starter code for all 5 👇 Most finance resumes say “proficient in Python.” Few prove it. 5 quant projects you can build in a weekend: 5️⃣ EWMA crossover backtest 4️⃣ Monte Carlo price simulator 3️⃣ Sharpe ratio dashboard 2️⃣ Pairs trading bot 1️⃣ Efficient frontier optimizer (my pick) (Simulated data, for learning only)"
