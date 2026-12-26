- [[10 important finance papers]]
- 
- ....

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC Finanza]]
- [[finance]]: certificazioni finance

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Sharpe ratio spiegato bene (video @quantpapers)
Lo Sharpe è già usato in [[UGT useful project ideas]] (frontiera efficiente, backtest), qui c'è cosa significa.
- Due investimenti fanno entrambi +40%: dal rendimento non capisci quale è migliore, guardi il percorso. Le oscillazioni ("wiggles") sono il rischio.
- **Volatilità**: quanto l'investimento si allontana dalla linea di trend. **Sharpe ratio** = rendimento medio / volatilità: quanto rendimento ottieni per unità di rischio.
- Cosa vuol dire in pratica (secondo il video): con Sharpe 0,5 perdi soldi circa un anno su tre; con 2 circa un anno su 40; a 20 non vedi quasi mai un mese in perdita.
- **Diversificazione**: due investimenti con Sharpe 2 che si muovono in direzioni opposte, tenuti insieme, salgono a 5.
- **Leva**: prendendo in prestito un dollaro per ogni dollaro, rendimento e oscillazioni raddoppiano e lo Sharpe resta uguale. Troppa leva e salti.
- Da verificare: le probabilità "1 su 3" e "1 su 40"; il "2 + 2 = 5" dipende dalla correlazione, che il video non indica.
- Video: https://www.instagram.com/reel/DeLCpE5tGB5/

> [!quote]- Trascrizione
> Sharp ratio. Explained with a worm. This separates amateur investors from billionaires. Here are two investments. Both made 40%. Which one is better? By return alone, you can't say. So look at the path each one took. The first climbed steadily. The second wiggles all over the place with one steep drop in the middle. Those wiggles are bad for three reasons. One. They're painful to hold. One month you're ahead. The next, you're way down, with no idea if you'll get back. Two. You can't trust it. After wiggling that much, it could do anything next. Three. You might need the cash. Need it on a down day and you sell at a loss. Those wiggles have a proper name. Risk. So the second investment is worse. It took far more risk to earn the same return. Returns can't see that. We need a number that can. First, put a number on the wiggles. Draw the trend line. Measure how far the investment strays from it. That's volatility. Then divide. Average return divided by volatility. That's the sharp ratio. How much return you earn for each unit of risk you take. More return? It goes up. More wiggles? It goes down. The steady one scores two. The wild one? One half. What does that feel like? At one half, you lose money roughly one year in three. At two, roughly one year in 40. At 20, the wiggles are gone. A straight line, up and to the right. You would almost never see a losing month. Impossible? One high-speed trading firm reported a single losing day in nearly five years. That's why this is the number one metric for quants. Fewer wiggles means more proof it's skill, not luck. And it shows you what to mix. Take two investments, each scoring two. When one zigs, the other zags. Hold both, and the wiggles cancel. The score jumps to five. But you can't eat a sharp ratio. What if the smooth one earns less? Then you borrow. Borrow a dollar for each dollar you have, and the return doubles. So do the wiggles. The score stays the same. So a smooth investment, with borrowed money, can beat a wild one and still be smoother. Careful. Borrow too much, and you can blow up. So yes, returns matter. But so does risk. Don't just ask how much it made. Ask how much it wiggled. Aside from the sharp ratio, there's one more number you must master in investing. Comment your guess. Then follow to find out.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Frontiera efficiente di Markowitz in Python (video @quantfinancetogo)
Parte 13 della serie "Quant Finance from scratch". Spiega e calcola la frontiera efficiente: il bordo superiore della nuvola di portafogli, cioè il massimo rendimento per ogni livello di rischio. Utile per l'"Efficient Frontier Optimizer" in [[UGT useful project ideas]] e per il paper di Markowitz in [[10 important finance papers]].
- **Asset simulati** (numeri ipotizzati, non previsioni): A tipo obbligazioni 4% annuo con rischio (volatilità) 6%; B tipo azioni 7% al 18%; C azione più rischiosa 11% al 25%. A è indipendente; B e C hanno correlazione 0,5.
- **Ogni mix è un punto**: 5.000 combinazioni casuali di pesi (da 0 a 100%, somma 100%), su una mappa rischio (x) / rendimento atteso (y). Il rischio di un mix dipende da come gli asset si muovono insieme, per questo mescolare lo abbassa.
- **Il bordo superiore**: ordina i mix per rischio e tieni un mix solo se rende più di tutti quelli con meno rischio. Passano 825 su 5.000.
- Risultati: il mix a rischio minimo oscilla del 5,7% (rendimento 4,4%), meno di A da solo. B da solo sta sotto la frontiera: allo stesso 18% di rischio la frontiera rende 9,1% invece di 7,0%, quindi Sharpe 0,34 invece di 0,22 (tasso privo di rischio 3%; Sharpe spiegato sopra).
- Lungo la frontiera più rendimento costa sempre più rischio: il punto giusto dipende da quanto rischio si vuole prendere.
- Con più mix il bordo si avvicina alla frontiera esatta, che si calcola direttamente con la programmazione quadratica (Markowitz, 1956). Idea originale: Harry Markowitz, "Portfolio Selection", Journal of Finance, 1952; Nobel per l'economia 1990 con Merton Miller e William Sharpe.
- Codice a schermo (`frontier.py`, solo NumPy, seed fisso):

```python
import numpy as np
rng = np.random.default_rng(13)
m = np.array([0.04, 0.07, 0.11])      # return
s = np.array([0.06, 0.18, 0.25])      # risk
corr = [[1, 0, 0], [0, 1, .5], [0, .5, 1]]
C = np.array(corr) * np.outer(s, s)   # together
w = rng.dirichlet([1, 1, 1], 5000)    # mixes
r = w @ m                             # mix return
v = np.sqrt((w @ C * w).sum(1))       # mix risk
o = np.argsort(v)                     # low to high
top = np.maximum.accumulate(r[o])     # best so far
edge = o[r[o] >= top]                 # the frontier
print(len(edge), "of", len(w), "mixes on the edge")
t, b = edge[0], edge[v[edge] <= s[1]][-1]  # tip, B
print(f"lowest risk {v[t]:.1%}, return {r[t]:.1%}")
print(f"edge at B's risk {r[b]:.1%}, B {m[1]:.1%}")
```

- Solo a scopo didattico, non è consulenza finanziaria (lo dice il video).
- Video: https://www.instagram.com/reel/DeD3ruoCXGg/

> [!quote]- Trascrizione
> Harry Markowitz won a Nobel Prize for this curve. It shows the best portfolios you can build, and in this video, I'll show you how to find it. Quantitative Finance from Scratch, Part 13. Let's take three simulated assets and simply assume their numbers, which for real assets would have to be estimated. A is like bonds and earns 4% a year at 6% risk, B is like stocks with 7% at 18, and C is like a riskier stock with 11 at 25. On a map with risk across and expected return up, each asset is a dot. The program mixes them in 5,000 random ways, and each mix becomes a dot too. Together, they fill a cloud. At every level of risk, the mixes on its upper edge earn the most, and all mixes below earn less for the same risk. This upper edge is the efficient frontier. To find it, the program sorts the mixes by risk and keeps a mix only if it earns more than every mix with less risk. 825 of them pass. The first one kept is the mix with the lowest risk in this simulation. At 5.7%, it swings a little less than asset A alone because mixing lowers risk, as Part 11 showed. Even asset B sits below the edge, since at the same 18% risk, the edge earns 9.1% instead of 7, and that means a higher Sharpe ratio from Part 8. Along the edge, more return always costs more risk, so which point fits depends on how much risk someone wants to take. So how do you find the curve at the heart of Markowitz's Nobel Prize? Mix the assets in every way. Put each mix on the map of risk and return, and at every level of risk, keep the mix that earns the most. Follow to really learn quantitative finance. [segue un pezzo senza senso: errore della trascrizione sulla musica finale]

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Backtesting: in-sample, out-of-sample e data mining (video @quantfinancetogo)
"Quant Finance From Scratch", parte 20. Un backtest prova una regola di trading sui dati storici, come se l'avessi usata allora, per vedere guadagno e rischio.
- Dividi il passato in due: costruisci la regola sui dati **in-sample**, poi la provi su dati successivi mai visti, **out-of-sample**. Il secondo risultato è quello onesto.
- **Data mining**: se provi abbastanza regole (per esempio con il machine learning) trovi pattern anche nel rumore, e non si ripetono su dati nuovi.
- Esempio: 498 regole su un mercato simulato senza nessun vantaggio. La migliore fa +11% in-sample e -28% out-of-sample.
- Errori classici: **look-ahead bias** (usare informazioni che allora non avevi), **survivorship bias** (testare solo le aziende che esistono ancora), dimenticare i **costi di trading**.
- Anche un backtest fatto bene descrive solo il passato: i mercati cambiano.
- Codice a schermo (`mining.py`):
```python
import numpy as np
rng = np.random.default_rng(20)
ret = rng.normal(0, .01, 2520)  # 10 years, no edge
price = np.cumprod(1 + ret)
d = np.arange(251, 2520)  # same days for all rules
n = (d < 1260).sum() - 1  # in sample: 5 years
test = {}
for look in range(2, 251):  # 2 to 250 days back
    up = price[d - 1] > price[d - 1 - look]
    for kind, hold in ("rise", up), ("fall", ~up):
        g = np.cumprod(1 + ret[d] * hold)
        test[kind, look] = g[n], g[-1] / g[n]
best = max(test, key=lambda r: test[r][0])
print(len(test), "rules, best:", *best, "days")
print(f"in sample {test[best][0] - 1:+.0%}, "
      f"out of sample {test[best][1] - 1:+.0%}")
```
- Da verificare: i numeri vengono da una sola simulazione (seed 20), non da dati reali. Vedi anche i progetti di backtest in [[UGT useful project ideas]].
- Video: https://www.instagram.com/reel/DeWlPe2id2c/

> [!quote]- Trascrizione
> A trading rule can look profitable on paper and still be worthless. In this video I explain what backtesting is and why it is so important. Quantitative Finance from Scratch, Part 20. So, what is a backtest? It tests a trading strategy on historical data, as if you had used it back then, to see whether it would have made money and how much risk it took along the way. Portfolio managers, analysts, and quant researchers run backtests before real money goes into an idea. The key is to split the past in two. You build the rule on one part, called InSample, and then test it on later data it has never seen, called OutOfSample. The OutOfSample result is the fairer check. Why does that matter so much? If you search the past hard enough, for example with machine learning algorithms that try thousands of rules, you will find patterns, even in pure noise. Many of these patterns are just statistical chance, so they do not repeat on new data. Trying rule after rule until one looks good is called data mining. Here is what that looks like. We test 498 rules on a simulated market with no edge at all. The best one makes 11% in sample, and on the data it has never seen, it loses 28%. And even a properly backtested result only describes the past. Markets change, so a pattern that worked for years can simply stop working. There are also a few classic mistakes. Using information you could not have known at that time is called look-ahead bias. Testing only companies that still exist today is called survivorship bias. And leaving out trading costs makes every rule look better than it is. So a backtest is crucial, but it only tells the truth when it never sees the future, includes the costs, and holds up on data it has never seen. Follow to really learn quantitative finance.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Autovalori e autovettori in modo intuitivo (video @clearmath_)
Ripasso di algebra lineare, utile per l'idea "Marchenko-Pastur su una vera matrice di correlazione" in [[UGT useful project ideas]] (lì si guardano gli autovalori).
- Una matrice è una **trasformazione**: sposta tutti i vettori dello spazio (a schermo: A·x = y).
- La maggior parte dei vettori esce dalla sua retta (lo "span"); alcuni invece restano sulla stessa retta e vengono solo allungati o accorciati: sono gli **autovettori**.
- Il fattore di cui vengono allungati o accorciati è l'**autovalore** (λ). Se è negativo il vettore viene anche ribaltato (a schermo: A·x = −x, λ = −1).
- Secondo la didascalia: grazie ad autovalori e autovettori, in certi casi una matrice si trasforma in una matrice diagonale, molto più facile da studiare (diagonalizzazione).
- Video: https://www.instagram.com/reel/DK4L--0sOcz/

> [!quote]- Trascrizione
> Uno degli argomenti più importanti di algebra lineare riguarda gli autovalori e gli autovettori, che possono essere spiegati in maniera molto intuitiva in realtà. Basta ricordare il fatto che una matrice non è altro che una trasformazione che appunto trasforma tutti i vettori che appartengono a un certo spazio. E notiamo che mentre alcuni vettori dopo la trasformazione vengono portati fuori dalla loro retta originaria, in gergo span, alcuni invece rimangono nella loro span e quindi vengono solo ingranditi o rimpiccioliti. Questi si chiamano autovettori e il multiplo che indica di quanto è aumentato o diminuito quel vettore si chiama autovalore. Gli autovalori poi possono anche essere negativi e questo implicherebbe che il vettore non viene solo deformato, ma anche ribaltato rispetto al verso a cui puntava.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Roll-up: comprare tante piccole aziende e rivenderle come una grande (video @guildshore)
Strategia di private equity basata sull'**arbitraggio dei multipli**: le aziende piccole valgono pochi multipli dell'EBITDA, una grande ne vale di più (per EV/EBITDA vedi [[Analizzare un'azienda in 10 minuti]]; per il finanziamento a debito vedi l'LBO Model in [[UGT useful project ideas]]).
- Esempio del video: 7 aziende dello stesso settore, ognuna con 500.000 $ di EBITDA, valutate 3x = 1,5 M$ l'una, 10,5 M$ in tutto.
- Finanziamento a schermo: seller financing 15%, prestito SBA 75%, contanti 10% (circa 1 M$).
- Le unisci sotto un solo marchio e una sola gestione: 3,5 M$ di EBITDA, che salgono a 4 M$ tagliando i costi doppi.
- Un'azienda più grande ha un multiplo più alto (dimensione, meno rischio): a 6x vale 24 M$.
- Da verificare: i conti non tornano del tutto. Il video dice "circa 1 milione" di contanti, la didascalia 1,05 M$, poi la frase finale parla di "2 milioni spesi"; e ignora il 90% preso a debito (seller financing + SBA) che va comunque restituito. Il 6x è un'ipotesi del video, non una regola.
- Video: https://www.instagram.com/reel/DNBOM1ngUui/

> [!quote]- Trascrizione
> The cool thing about private equity is that you can literally make money appear out of thin air. Imagine you find seven small businesses in the same industry, each making $500,000 in profit and trading at a 3x multiple, so you buy all seven for $1.5 million each. But you use seller financing and SBA loans to only pay 10% for each, bringing your total down to just over $1 million. But here's where the magic really happens. You centralize operations and roll them together under one brand. Now, instead of owning seven separate $500,000 a year businesses, you own one $3.5 million business. You integrate operations, cut duplicate costs, and grow EBITDA to $4 million. But here's the thing. Larger businesses command higher multiples because of their size, scale, and reduced risk. So your new $4 million a year company now trades at a 6x multiple instead of the original 3x. That's a $24 million valuation. You spent $2 million to make $24.

%% Sezione aggiunta da AI: ripasso del 2026-12-19 %%
### Dettagli in più dal video (@clearmath_)
Riguarda la sezione "Autovalori e autovettori in modo intuitivo" qui sopra.
- A schermo, oltre ad A·x = y, compare anche il calcolo per trovare gli autovalori: il determinante di (A − λI). Nell'esempio la matrice è [[1, 1], [0, 2]] e con λ = 1,67 si vede `det(1−1.67, 1; 0, 2−1.67) = −0.22`: il valore non è zero, quindi 1,67 non è un autovalore. Gli autovalori sono i λ che rendono quel determinante uguale a zero (questa regola non è detta a voce nel video).
- Video: https://www.instagram.com/reel/DK4L--0sOcz/

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal video (@quantpapers)
Riferito a "Sharpe ratio spiegato bene": il video è diviso in capitoli scritti a schermo (THE PATH, MEASURE IT, WHAT IT FEELS LIKE, LEVERAGE). Nella parte sulla leva ("WHAT BORROWING DOES", 1 $ tuo + 1 $ preso in prestito) c'è una scritta che a voce non viene detta: **"borrowing isn't free"**. Il prestito ha un costo, quindi in pratica lo Sharpe con la leva scende un po' e non resta proprio uguale.
- Video: https://www.instagram.com/reel/DeLCpE5tGB5/

%% Sezione aggiunta da AI: video del 2026-12-20 %%
- Corso gratuito di computational finance (14 lezioni con video, PDF e codice) e notebook sui modelli di pricing: [[UGT useful github repos#3 repo per imparare la finanza quantitativa gratis (video @nishantaqc)]]
