---
evergreen: true
---
liquid glass 
glassmorphism
skeuomorphism
brutalism
neo-brutalism
claymorphism
minimalism
maximalism
surrealism
swiss design
neumorphism
flat design
material design
bento UI
Y2k design
restro design
cyberpunk
editorial design
particles
liquid morph
holographic
neon glow
wireframe 3D
kinetic type
isometric
clay 3D
ASCII art
gradient mesh
comic book
split-flap
retro VHS
halftone
bauhaus
pixel art
blueprint
art deco




---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC Design]]
- [[AI crap to avoid]]: stili abusati dall'AI
- [[palettes]]: colori
- [[design with AI]]: strumenti

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Esempio di liquid glass: dashboard di pubblicazione app iOS (video @_code_and_chill_)
Demo di una dashboard "vitrea" in stile liquid glass scuro (pagine Overview, Apps, Releases, Reviews, Audience, Growth, Payouts, Team; release board a colonne In development → TestFlight → In App Review → Ready for sale → Live). Utile come riferimento visivo per lo stile "liquid glass" della lista.
- Tecnica nel codice a schermo (`src/glass.ts`, funzione `paintMap`): si genera una displacement map per pixel (il "bordo" spinto lungo la normale, come un menisco) e la si applica come filtro SVG con `el.style.setProperty('backdrop-filter', \`url(#${f.id})\`)`, un passaggio per pannello: "la lente sostituisce il frost".
- Da verificare: `backdrop-filter` con `url()` a un filtro SVG funziona di fatto solo su browser Chromium; il video non ha audio né link al codice.
- Video: https://www.instagram.com/reel/De6ef-Svrlj/

> [!quote]- Trascrizione
> Oh
> (video senza parlato; a schermo: "iOS app publishing dashboard" e il codice di `glass.ts`)

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Esempio di glassmorphism: "Glassy Dashboard V2" (video @code.xr)
Dashboard finanziaria in stile glassmorphism: card traslucide su uno sfondo fotografico sfocato (un interno di casa), tema bianco e blu, sidebar a icone a sinistra e barra di navigazione a pillola in basso (Overview, Activity, Manage, Program, Account, Reports). Schermate: saldo e spese, "Savings & Goals" con anelli di avanzamento, "Reports" con grafico entrate/uscite e ciambella per categoria.
- Stack mostrato nel codice: React, `framer-motion` (`motion.div` con `whileHover={{ y: -5 }}`), icone `lucide-react`, classi Tailwind (`glass-card p-6 rounded-2xl`, `text-white/60`).
- Utile come riferimento visivo per lo stile "glassmorphism" della lista sopra; attenzione a [[AI crap to avoid]], che mette il liquid glass tra gli stili abusati.
- Da verificare: il codice completo si ottiene solo commentando "Code".
- Video: https://www.instagram.com/reel/De6yRJZTglH/

> [!quote]- Trascrizione
> we're out.
>
> (Il video è senza parlato: testo a schermo "Glassy Dashboard V2" e uno snippet JSX di un componente `StatsCard`.)

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 20 stili di design (video @lets_desygn)
Lista di 20 stili grafici, ognuno con un poster di esempio. Molti sono già nell'elenco sopra; quelli che mancano:
- pop art, collage art, vector art, futuristic, handwritten, bohemian, graffiti, aurora, victorian style
- Già presenti (anche con nome simile): minimalism, maximalism, surreal design (surrealism), swiss design, Y2K, editorial, pixel art, clay style (claymorphism / clay 3D), glassmorphism, cyberpunk, retro.
- Video: https://www.instagram.com/reel/Dcv4bXgqYLT/

> [!quote]- Trascrizione
> Minimalism, Maximalism, Surreal Design, Swiss Design, Y2K, Editorial, Pixel Art, Clay Style, Glassmorphism, Cyberpunk, Pop Art, Retro, Collage Art, Vector Art, Futuristic, Handwritten, Bohemian, Graffiti, Aurora, Victorian Style.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### 20 stili di animazione fatti con Claude (video @millee.md)
È la fonte della lista da "particles" ad "art deco" in cima alla nota: "20 insane Claude animation styles", ognuno mostrato come una card animata generata con Claude (ciambella iridescente per holographic, città isometrica, tabellone "Departures" per split-flap, gioco in pixel art con "COINS x07").
- Ordine del video: particles, liquid morph, holographic, neon glow, wireframe 3D, glassmorphism, kinetic type, isometric, clay 3D, ASCII art, gradient mesh, comic book, split-flap, retro VHS, halftone, bauhaus, pixel art, blueprint, art deco, neo-brutalism.
- Utile come lista di parole chiave da mettere nel prompt quando chiedi a Claude un'animazione.
- Da verificare: i frame arrivano fino al n. 17; blueprint, art deco e neo-brutalism (18-20) sono solo nell'audio. Nella trascrizione "Bowhouse" sta per Bauhaus. Il video non mostra i prompt usati.
- Video: https://www.instagram.com/reel/DeSkB0htIbX/

> [!quote]- Trascrizione
> Particles, Liquid Morph, Holo Graphic, Neon Glow, Wireframe 3D, Glass Morphism, Kinetic Type, Isometric, Clay 3D, ASCII Art, Gradient Mesh, Comic Book, Split Flap Display, Retro VHS, Halftone, Bowhouse, Pixel Art, Blueprint, Art Deco, Neo Brutalism.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### 15 stili di UI che ogni designer dovrebbe conoscere (video @uiux.build)
Fonte della prima parte della lista in cima (da glassmorphism a editorial design; "restro design" è "retro design"). Tutti già presenti. Le definizioni a schermo:
- **Glassmorphism**: trasparenza, blur, effetto vetro smerigliato.
- **Brutalism**: grezzo, deciso, non rifinito, alto contrasto.
- **Material Design**: a strati, strutturato, ombre e movimento.
- **Cyberpunk**: scuro, colori neon, futuristico e aggressivo.
- Da verificare: le definizioni degli altri stili non sono nei frame salvati; la "part-2" è solo su commento.
- Video: https://www.instagram.com/reel/DcyO-o1NiO4/

> [!quote]- Trascrizione
> minimalism maximalism glassmorphism numorphism claymorphism brutalism neo-brutalism skeuomorphism flat design material design bento ui y2k design retro design cyberpunk editorial design

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Liquid glass non è glassmorphism: 6 stili a confronto (video @ux.alok)
Probabile fonte delle prime righe della lista in cima (liquid glass, glassmorphism, skeuomorphism, neo-brutalism, claymorphism, minimalism). Definizioni del video:
- **Glassmorphism**: effetto vetro (nel video: app e-commerce con prova virtuale dei vestiti).
- **Skeuomorphism**: texture del mondo reale, gli oggetti digitali sembrano quasi veri.
- **Neo-brutalism**: bordi netti, colori forti, zero morbidezza.
- **Claymorphism**: forme morbide e profondità "gonfia", come un giocattolo 3D.
- **Minimalism**: tanto spazio bianco, semplice, niente di superfluo.
- **Liquid glass**: profondità e rifrazione, come una goccia d'acqua appoggiata sull'interfaccia (esempio a schermo: un bottone "Sign in with Apple").
- Nella trascrizione "Q-morphism" è skeuomorphism (lo dice la scritta a schermo) e "neobritalism" è neo-brutalism.
- Video: https://www.instagram.com/reel/DT7pQUkjxbo/

> [!quote]- Trascrizione
> This is not a liquid glass. It's glassmorphism. This is Q-morphism. It has real-world textures and the digital things look almost real. This is neobritalism. It has hard edges, bold colors and zero softness. This is claymorphism. It has soft shapes, puffy depths and almost like a 3D toy feeling. This is minimalism. It has lot of white space. It is simple and has nothing extra on the screen. This is liquid glass. It has depth, refraction and feels like a drop of water sitting on the interface. Share this with designers and I'll see you in the next one.

%% Sezione aggiunta da AI: ripasso del 2026-12-20 %%
### Dettagli in più dal video (@_code_and_chill_)
Riferito alla sezione "Esempio di liquid glass: dashboard di pubblicazione app iOS" sopra. Il codice di `src/glass.ts` (funzione `paintMap`) si legge per intero nei frame nuovi:

```ts
// the rim: pushed along the normal, like a meniscus
const depth = -d;
if (depth < band) {
  const t = 1 - depth / band;
  const amp = Math.pow(t, 2.2) * Math.min(depth / 1.2, 1)
    * o.strength * scale * 0.5;
  vx += nx * amp; vy += ny * amp;
}
px[k] = Math.max(0, Math.min(255, 128 + (vx / scale) * 254));
px[k + 1] = Math.max(0, Math.min(255, 128 + (vy / scale) * 254));

// one backdrop pass per pane: the lens replaces the frost
f.ready.then(() => {
  if (el.__lg === f.id && el.isConnected)
    el.style.setProperty('backdrop-filter', `url(#${f.id})`);
});
```

- Come si legge: vicino al bordo del pannello (`depth < band`) lo spostamento cresce con una curva `t^2.2`; lo spostamento x/y viene scritto nei canali R e G della displacement map (128 = nessuno spostamento). Lo snippet è solo un pezzo: `d`, `band`, `nx`/`ny`, `o.strength`, `scale` e `f` sono definiti altrove.
- La dashboard si chiama "vitrea". Le pagine nei frame: Studio Overview (incassi, download, rating), Release Board (colonne In development, TestFlight, In App Review, Ready for sale, Live), Your Audience (abbonati attivi, prove diventate a pagamento, piani mensile/annuale/lifetime, retention per coorte, "Why they cancel") e la scheda di una singola app.
- Video: https://www.instagram.com/reel/De6ef-Svrlj/

%% Sezione aggiunta da AI: video del 2026-12-22 %%
### Esempio di dashboard immobiliare animata: "Dashboard Animation UI" (video @code.xr)
Dashboard per un'agenzia immobiliare, tema chiaro beige con accenti verde scuro, sidebar a icone a sinistra e barra di ricerca "Search Anything..." in alto. Si apre con un'intro animata (logo a raggiera su sfondo verde) e poi passa tra le pagine:
- **Hello, John!**: card con Total Property (1,520), Number of Sales (344), Total Sales ($386k) e variazione percentuale; grafico a barre "Report Sales" per giorno con la barra attiva tratteggiata e tooltip; ciambella "Cost Breakdown" (Maintenance, Repair, Taxes, Saving); sotto "Last Transaction" e "Maintenance Request".
- **Listings**: "448 homes on the market right now", tab On market / For sale / For rent / Starred / Sold, filtri, griglia di card con illustrazioni di case e prezzo, bottone "+ New listing".
- **Properties**: barra segmentata "Where the portfolio stands" (For sale, For rent, Sold, Rented, Off market), card per quartiere con barra di avanzamento, tabella "All properties" con export CSV.
- Stack mostrato nel codice: React, `framer-motion` (`motion.div` con `whileHover={{ y: -5 }}`), icone `lucide-react` (`ShoppingBag`, `Users`, `DollarSign`, `ArrowUpRight`), classi Tailwind (`glass-card p-6 rounded-2xl`). Lo snippet è lo stesso `StatsCard` del video "Glassy Dashboard V2" sopra.
- Da verificare: il codice completo dovrebbe essere nella didascalia ("check Caption for source code"), ma la descrizione salvata non contiene link.
- Video: https://www.instagram.com/reel/DghPd8WTK7o/

> [!quote]- Trascrizione
> Bye.
>
> (Il video è senza parlato: testo a schermo "Dashboard Animation UI" e uno snippet JSX di `StatsCard`.)

%% Sezione aggiunta da AI: video del 2026-12-22 %%
### Esempio di sidebar espandibile: "Sidebar V11" (video @code.xr)
Sidebar a pillola con tema bordeaux su sfondo scuro stellato. Chiusa è una colonna di sole icone con badge di notifica; si espande in un menu "Merlot – Climate workspace" con ricerca (`⌘K`), voci Home, Measure, Analyze (con sottomenu Overview, Trends, Benchmarks), Reduce, Report (badge 3), Team, Calendar, Inbox (badge 5), box "Go Pro – 72% used" con bottone Upgrade e profilo utente in fondo.
- Dettaglio carino: la voce attiva diventa bianca e si "fonde" con un pannello laterale bianco che mostra il nome della sezione in verticale (MEASURE, REDUCE) e le azioni rapide (+, upload, filtri, condividi).
- Stack mostrato nel codice (`Dashboard.jsx`): React, icone `react-icons/fi` (`FiUsers`, `FiFolder`, `FiTrendingUp`, `FiDollarSign`), grafici `recharts` (`LineChart`, `Line`, `XAxis`, `YAxis`, `Tooltip`, `ResponsiveContainer`).
- Da verificare: il codice completo si ottiene solo commentando "Code".
- Video: https://www.instagram.com/reel/Dg2XkzAzVqL/

> [!quote]- Trascrizione
> Thank you.
>
> (Il video è senza parlato: testo a schermo "Sidebar V11" e lo snippet di `Dashboard.jsx` con l'array `stats`.)

%% Sezione aggiunta da AI: video del 2026-12-22 %%
### Esempio di liquid glass: barra di navigazione in 4 modi (video @_code_and_chill_)
Quattro varianti animate della stessa tab bar mobile (icone Home, Search, Saved, Profile) in stile liquid glass scuro, con accento giallo-lime sulla voce attiva. Utile come riferimento quando si chiede a Claude una bottom navigation:
1. **Glass Lens**: un riquadro di vetro arrotondato scivola sotto l'icona attiva.
2. **Hop**: l'icona attiva "salta" fuori dalla barra dentro un cerchio giallo, e la barra si incurva sotto di lei.
3. **Liquid Notch**: l'icona attiva sale in un cerchio scuro e la barra forma una tacca "liquida" che la segue.
4. **Name Pill**: la voce attiva si allarga in una pillola con icona e nome (Home, Search, Saved, Profile).
- Lo sfondo cambia (pietre scure, onde color rame) per mostrare la trasparenza della barra.
- Niente codice nel video né nella descrizione. Attenzione a [[AI crap to avoid]], che mette il liquid glass tra gli stili abusati.
- Video: https://www.instagram.com/reel/DhD1aklziJp/

> [!quote]- Trascrizione
> LAUGHING
>
> (Il video è senza parlato: titolo a schermo "Liquid Glass Navigation" e le quattro varianti 01 Glass Lens, 02 Hop, 03 Liquid Notch, 04 Name Pill.)

%% Sezione aggiunta da AI: video del 2026-12-22 %%
### Esempio di login/register con transizione "liquida" (video @_code_and_chill_)
Form di login per una finta università ("Pinevale State University", tema natalizio verde e bianco). Cliccando "Register Now" un pannello bianco attraversa la card con un bordo ondulato e le due metà si scambiano: Login a destra con illustrazione a sinistra diventa Register a sinistra (Full name, Campus email, Password "At least 6 characters", Create account) con illustrazione a destra.
- Il trucco sta nel bordo: la card è divisa in righe (`ROWS`) e ogni riga parte con un offset diverso, così il bordo si piega invece di spezzarsi. Codice a schermo (TypeScript):

```ts
/**
 * Start offsets (0..1) for each row: random each call, but smooth from row to
 * row (two sine waves with random phases), so neighbours move together and
 * the edge bends instead of breaking.
 */
export function rowOffsets(): number[] {
  const a = Math.random() * Math.PI * 2;
  const b = Math.random() * Math.PI * 2;
  const raw = ROWS.map((_, i) => 0.65 * Math.sin(a + i * 0.62) + 0.35 * Math.sin(b + i * 1.45));
  const lo = Math.min(...raw);
  const hi = Math.max(...raw);
  return raw.map((v) => (hi === lo ? 0.5 : (v - lo) / (hi - lo)));
}
```

- Il componente completo è in vendita: `codeandchill.store/components/pinevale`.
- Da verificare: come `ROWS` e gli offset vengono animati (non si vede nel video).
- Video: https://www.instagram.com/reel/Dg4pTUNTSR7/

> [!quote]- Trascrizione
> Welcome to You Are Like My Family Shores
>
> (Il video è senza parlato, la trascrizione automatica è rumore: titolo a schermo "Login Form Animation" e lo snippet `rowOffsets()`.)

%% Sezione aggiunta da AI: video del 2026-12-22 %%
### Esempio di "Runaway Login": il bottone scappa finché il form non è compilato (video @gtmedia.intl)
Card di login scura con accento verde acqua (GT Media, "UI 009"). Il bottone "Log in" è legato al suo posto da un "elastico" sottile e scappa dal cursore:
- form vuoto: il bottone scappa lontano ("Fill both fields to catch it.");
- un campo compilato: si sposta solo un po' ("One more. It's slowing down.");
- entrambi compilati: torna al suo posto, si illumina e al clic mostra "Signing you in...".
- Accessibilità: **Tab** raggiunge sempre il bottone ed **Enter** invia sempre; il gioco vale solo per il cursore ("CURSOR ONLY · TAB + ENTER ALWAYS WORK · NO LIBRARIES"). HTML, CSS e JS puri.
- Pezzi di codice a schermo:
  - HTML: un contenitore `.rl-track` con dentro `.rl-sock` (la presa che resta ferma), `<i class="rl-tether">` (l'elastico), `<i class="rl-knob">` e `<button class="rl-btn" type="submit">`.
  - CSS: `.rl-tether { width: 1px; height: 5px; transform-origin: 0 50%; background: #3acbbb; }`; l'elastico è largo 1px apposta, così `scaleX(dx)` lo allunga esattamente quanto la corsa.
  - JS: `const reach = n === 0 ? 162 : 96;` (quanto scappa) e un unico movimento per bottone ed elastico con `btn.animate([{ transform: \`translateX(${dx}px)\` }, { transform: \`translateX(${nx}px)\` }], o)` e `tether.animate(...)`.
- Da verificare: il codice completo (si vede solo in parte); template "link in bio".
- Video: https://www.instagram.com/reel/Dg4gey1BATI/

> [!quote]- Trascrizione
> Offbeat Hurts
>
> (Il video è senza parlato, la trascrizione automatica è rumore. Descrizione: "The Log in button runs away until you earn it. Empty form? It bolts, tied to its spot by a stretchy line. Fill one field and it only shuffles. Fill both and it snaps home and lights up. Tab and Enter always work. Plain HTML, CSS and JS.")
