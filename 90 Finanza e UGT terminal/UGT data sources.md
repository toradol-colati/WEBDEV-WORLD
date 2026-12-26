# databases
- mt5 bridge
- alpha vantage
- fred (federal reserve economic data)
- coingecko
- eia (oil, gas and energy movements)
- bureau of labor statistics

- Fincept terminal
- Vibe Trading

# financial news
- hedgeye
- bloomberg
- glassnode
- Axios Markets: fast daily markets read, good at surfacing data other outlets skip  
- Axios Pro Rata: deals, private markets, VC and PE  
- Money Stuff by Matt Levine: the best explainer of how Wall Street actually works (free tier has a monthly article cap)  
- The Daily Upside: markets and macro context without the fluff  
- The Analyst Agenda: our own newsletter, built for people who want to understand finance properly

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC Finanza]]
- [[list of APIs]]: altre API gratuite
- [[web scraping]]: quando non c'è un'API
- [[UGT useful github repos]]: repo di trading

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 5 newsletter finanziarie gratuite (video @theanalystagenda)
Il video spiega le 5 newsletter già elencate sopra in "financial news":
- **Axios Markets**: punto di partenza quotidiano, quadro generale dei mercati e dati che le grandi testate trascurano.
- **Axios Pro Rata**: M&A, private equity e venture capital; utile per sapere quali deal girano (coffee chat, colloqui).
- **Money Stuff** di Matt Levine (Bloomberg Opinion): struttura dei mercati, meccanica dei deal, corporate finance. Gratis, ma il piano free ha un limite di articoli al mese.
- **The Daily Upside**: contesto macro e di mercato, formato "fact first", niente fronzoli.
- **The Analyst Agenda**: newsletter settimanale del creator su Substack (mercati, auto, lifestyle).
- Da verificare: la lista completa di newsletter gratuite è solo su commento ("Newsletter").
- Video: https://www.instagram.com/reel/Ddq032ohg-M/

> [!quote]- Trascrizione
> Here's a list of 10 out of 10 financial newsletters that you should be reading every single day to stay on top of the markets. And I'm seriously putting you on bull knowledge here. Firstly is Axios Markets. This is the perfect starting point for a daily newsletter which gives you an overlook and situational awareness around what's going on in the markets. And they also give you data that some big outlets actually overlook. Secondly is Axios Pro Rata. Now I'm not paid to talk about them, but their Pro Rata newsletter is perfect if you're into mergers and acquisitions, private equity or venture capital. Because it gives you an idea of what deals are going on around you. And this is perfect for coffee chats, interviews and just for general knowledge to understand what companies to look for. At number three is Money Stuff by Matt Levine. This is a Bloomberg newsletter which is incredibly valuable and it's free which is even better. It covers market structures, deal mechanics and corporate finance. So incredibly valuable as an all-round newsletter for you to read every morning. At number four is the Daily Upside. This is by far one of the best free newsletters that you can access and it gives you a good context into macro and market conditions in a fact first format. Meaning you get all the information you need and nothing you don't. And finally at number five is the Analyst Agenda newsletter. Although it's a weekly newsletter I highly recommend you check it out. We cover all things that happen in the car market, in financial markets and across lifestyle content. Make sure if you want the full list of every single free newsletter to comment newsletter down below and I will send you the link for free.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 5 dataset gratuiti per progetti quant (video @quantbryan)
È la fonte delle cinque righe sotto "# databases". Tutte hanno API pubbliche gratuite o un piano free, quindi si possono dare a un'AI per costruire un progetto con dati live.
- **Alpha Vantage**: prezzi storici completi, utile per il backtest.
- **FRED** (St. Louis Fed): tassi d'interesse, inflazione, disoccupazione; per progetti senza prezzi di azioni.
- **CoinGecko**: prezzi e volumi delle crypto; buono per uno screener.
- **EIA**: petrolio, gas, energia; per cercare correlazioni tra prezzi delle azioni e offerta. A schermo: la vecchia API v1 è stata ritirata il 13/3/2023, va usata la **API v2** (con registrazione della chiave).
- **Bureau of Labor Statistics**: dati su lavoro e occupazione, per costruire indicatori economici.
- Da verificare: i limiti dei piani gratuiti (quelli di Alpha Vantage sono bassi); i link sono solo su commento "dataset".
- Video: https://www.instagram.com/reel/DeVaHToMjaW/

> [!quote]- Trascrizione
> These are the five best data sets you can use for your first quantitative finance project. And all of these have free public APIs or free tiers. So you can plug everything into your own AI like ChatGPT codecs and it'll build everything out for you with live data. First, we have Alpha Vantage. And this can give you full historical prices and this just can be best for backtesting along with seeing the actual price. Now we have FRED or the Federal Reserve. This can be stuff like interest rates, inflation, unemployment data, and much, much more. So you can build something without using stock prices. Now we have CoinGecko and this one's extremely underrated. This can give you crypto prices along with trading volume. And you can use this to easily make a screener. Now at number four, we have EIA. This can give you oil, gas, and energy movements. And this can find hidden correlation models between stock prices along with supply. Finally, at number five, we have the Bureau of Labor Statistics. This is just going to be showing overall labor and jobs data. And this can be extremely important, especially when trying to create economic indicators. And if you want to go absolutely insane, just grab all of these and feed it into your AI to build one massive project. If you guys want the direct link to all of these free sources, just comment dataset and I'll send you your way.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Risorse di finanza a pagamento e le alternative gratis (video @reasoned.hub)
Coppie "paid / free" viste nei frame salvati:
- Formazione: Coursera e Wall Street Prep (logo, probabile) a pagamento → **Forage** (job simulation, vedi [[finance]]) ed **Exceljet** (formule Excel, vedi [[Scorciatoie Excel]]) gratis.
- Dati: S&P Capital IQ Pro e Refinitiv Eikon a pagamento → **SEC.gov EDGAR** (bilanci e filing delle società USA) e **FRED** della St. Louis Fed (dati macro, già in lista) gratis.
- La descrizione cita anche MIT (corsi gratuiti) e i video di YouTube. La lista completa in PDF è solo su commento "finance".
- Da verificare: le altre coppie del video non sono nei frame salvati; il secondo logo "paid" (omino con valigetta) potrebbe non essere Wall Street Prep.
- Video: https://www.instagram.com/reel/DdUI3-dsEMa/

> [!quote]- Trascrizione
> This is paid and these are free. These are paid and these are free. Paid, free. This is paid but this is free. Paid, free. These are paid and these are free. And this is free to access. If you comment finance below and we send you all of these sources totally for free so you can start your finance journey tonight with no money up front.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
- Koyfin, SEC EDGAR, Damodaran (NYU) e altre risorse gratis per l'investment banking: [[finance#10 "career hack" gratis per l'investment banking (video @chase_enloe)]]
