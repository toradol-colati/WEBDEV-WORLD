---
evergreen: true
---
check for "logo-design-skill" (turns claude into a logo designer)
### primary logo
the "face", what people should be recognizing instantly
### secondary
th "flex" which is a simpler version that should adapt to different layous without breaking consistency
### simplified logo
the "fit" is a stripped-down version built for small spaces where clarity matters more than details
### submark logo
the "stamp" is a compact and simplest mark used when space is thight

### [[3D logo]]
via 3dsvg.design 

### animated logo on gmail
- You can just drop your logo into Astra and ask it to provide an animated GIF of it. Give it as explicit instructions as you want.  
- If you are uploading into a Google business account, which you probably are since you have a restaurant, it won't immediately work. You're going to have to go to your Google Admin, then go to Users, then More Settings, and give the users the option to update their profile picture individually. Note: You will not be able to upload a gift directly into the Google Admin. It has to be at the user level.

### SVG logo
via Quiver, that uses "Arrow" AI (trained for this purpose), it also has an MCP server useful for AI ([[70 AI per lo sviluppo/Claude|Claude]], [[MCPs]])

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC Design]]
- [[palettes]]: colori del brand

> [!info] Contenuto duplicato
> Quiver è descritto anche in [[MCPs]] e [[Claude skills and plugins]].

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### logo-design-skill nel dettaglio (video @tunestechtips)
È la skill segnata in cima alla nota. Repo: github.com/kaankiziltug/logo-design-skill (gratis, MIT). Funziona con Claude, Codex o Gemini CLI.
1. Studia una libreria di oltre 1.400 loghi SVG reali per capire cosa funziona ed evitare somiglianze (non per copiare).
2. Scrive 8-12 concept di una riga, poi costruisce i 3 migliori come file SVG.
3. Testa ognuno a 16 px (favicon), in un solo colore e "sullo scaffale" accanto ai concorrenti.
4. Si ferma a un checkpoint con una raccomandazione finché non scegli.
5. Poi esporta il kit: app icon, favicon, versioni nero / bianco / mono, icone web e brand guidelines (utile per il set di loghi qui sopra).
- Da verificare: "~2.4k stelle" e date del README sono del creator.
- Video: https://www.instagram.com/reel/DeWzrkyEcUA/

> [!quote]- Trascrizione
> If your app still has a placeholder logo, watch this. There's a free skill that turns Claude into a logo designer. First, it studies over 1,400 real logos. Then it sketches about 10 ideas and builds the best three as real vector files. It tests everyone at favicon size, in one color, and next to competitors on a shelf. Then it stops and lets you pick. Say yes, and you get the full kit. App icon, favicon, black and white versions, and brand guidelines. Comment logo, and I'll send you the skill. And follow for more AI tips.

%% Sezione aggiunta da AI: video del 2026-12-17 %%
### Testare il logo e studiare il design (post @sbhelpers)
Dal carosello "5 siti per chi gestisce un brand di abbigliamento", le due voci utili anche fuori dalla moda:
- **symbol.space**: mette alla prova il logo a varie dimensioni, su sfondi diversi e in mockup realistici (utile per controllare tutto il set qui sopra).
- **library.obys.agency**: libreria digitale di libri classici su graphic design, tipografia e colore (Graphic Design Manual di Armin Hofmann, The Vignelli Canon, Interaction of Color di Josef Albers, Typography di Emil Ruder, The Geometry of Type, Aesthetic Intelligence, Work for Money, Design for Love).
- Le altre voci riguardano solo la moda: dsgn3d.app (mockup 3D di capi), Antique Pattern Library (schemi di ricamo, licenza CC NC), sbhelpers.xyz (sito del creator).
- Da verificare: prezzi e piano gratuito di symbol.space; se i libri su obys si leggono interi o sono estratti.
- Post: https://www.instagram.com/p/DgcuoAPCNGc/

> [!quote]- Testo delle slide
> 1: 5 WEBSITES YOU NEED WHEN RUNNING A CLOTHING BRAND
> 2: DSGN3D.APP — THE BEST SITE FOR MAKING 3D CLOTHING MOCKUPS OF YOUR DESIGNS, WITH PRESET MODELS, MATERIALS AND TECH PACKS
> 3: ANTIQUE PATTERN LIBRARY — A FREE ARCHIVE OF OLD EMBROIDERY, CROCHET & KNITTING PATTERNS, SCANNED FOR DOWNLOAD
> 4: LIBRARY.OBYS.AGENCY — A CURATED DIGITAL LIBRARY OF INFLUENCIAL BOOKS ON GRAPHIC DESIGN, TYPOGRAPHY, COLOUR AND CREATIVE PROCESSES
> 5: SYMBOL.SPACE — A SITE THAT STRESS TESTS YOUR LOGO ACROSS SIZES, BACKGROUNDS AND REAL-WORLD MOCKUPS
> 6: SBHELPERS.XYZ — CLOTHING BRAND ASSETS TO HELP RUN YOUR BRAND, TEMPLATES, GUIDES, MOCKUPS PACKS & SOME FREE ASSETS
>
> Didascalia: "5 websites that all clothing brand owners need to be using. Hope this helps !!"

%% Sezione aggiunta da AI: video del 2026-12-18 %%
- Quiver in dettaglio (perché SVG, Arrow e Arrow Max, server MCP in Claude Code, piano gratuito): [[MCPs#Quiver: SVG fatti bene per loghi, icone e illustrazioni (video @lucadidomenicostudio)]]

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Logo animato come foto profilo Gmail (video @chriscusack_)
Fonte della sezione "animated logo on gmail" qui sopra (il testo è la descrizione del video). Il trucco originale è di @edward.builds.
- L'idea: il 22% della popolazione mondiale usa Gmail; un'icona del mittente che si muove si nota nella inbox e, secondo il video, alza le aperture perché nessun altro lo fa.
- Trucco originale: trascina il logo in Gemini e chiedi "animate my logo". L'autore l'ha fatto direttamente con un'AI (a schermo il prompt "Are you able to animate ... 360°. As a GIF", risposta "one slow 360° ... looping"), senza passare da un video da convertire.
- Con un account Google Workspace l'admin non accetta GIF: vai in Admin → Users → More settings e permetti agli utenti di cambiare da soli la foto profilo, poi carica la GIF account per account.
- Da verificare: l'aumento delle aperture è un'affermazione, non misurata; "Astra" nella descrizione non è chiaro quale strumento sia.
- Video: https://www.instagram.com/reel/DdPU1d0Ng3S/

> [!quote]- Trascrizione
> Just a reminder that 22% of the global population uses Gmail and this is the easiest marketing hack that anybody can do. Drag your business logo into Gemini. Just say animate my logo. I thought this was a pretty amazing hack and so I tried it out. Things have changed. I just managed to just drop it right into Astra, check it out. But the other big thing that is not mentioned here is that if you have a Google business account, which you probably do if you have a restaurant, it's not going to work. You have to go to the admin and then you try to upload it to the admin and it'll tell you it won't accept GIFs. So what you do is then go to admin and then allow employees to add their own profile picture. So if you do that, you'll be able to upload the animated GIF to each individual account and you will have the only moving email icon in your customers email accounts. Pretty cool. This increases open rates a ton because nobody else uses moving email icons. No one else is using email icons that move. It's the simplest thing to do. Nobody else does it.

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### 3dsvg.design: logo in 3D animato (video @setupsai)
Probabile fonte della riga "via 3dsvg.design" della sezione [[3D logo]] qui sopra.
- Carichi il logo e il sito lo trasforma in una versione 3D animata; puoi cambiare i materiali ed esportare come immagine o video. Ha anche un editor a griglia per disegnare, scrivere testo o incollare codice.
- Da verificare: il video dice "una foto del logo", ma dai frame sembra che serva un SVG; "no login required" e la gratuità non sono controllati.
- Video: https://www.instagram.com/reel/DYeoRafSWRY/

> [!quote]- Trascrizione
> Powerful websites you should know. Part 1, 1027. Did you know if you go to this website, just upload a picture of your logo, and it instantly turns it into a 3D animated version? You can also adjust the materials. No login required. Easy!

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### I 4 loghi di un brand, con esempi (post @expert.pitch)
Fonte delle quattro definizioni in cima alla nota (face, flex, fit, stamp): il testo è lo stesso delle slide. Cosa aggiunge il carosello, gli esempi di marchi famosi:
- **Primary** ("Face"): il logo completo. Esempi: Warner Bros. (scudo con "WARNER BROS. PICTURES"), il castello di Walt Disney, CHANEL con CC e scritta, Heineken con stella e nastro.
- **Secondary** ("Flex"): Walt Disney solo scritta, CHANEL con CC piccola, Heineken scritta con stella.
- **Simplified** ("Fit"): "Disney", "CHANEL", "Heineken" solo scritta.
- **Submark** ("Stamp"): lo scudo WB, la "D" di Disney, la doppia C di Chanel, la stella rossa di Heineken.
- Il messaggio del post: il problema non è il logo ma il sistema di identità; un solo logo non regge su piattaforme, formati e contenuti diversi.
- Post: https://www.instagram.com/p/DXUj-xqjPAI/

> [!quote]- Testo delle slide
> 1/10: You need 4 logos to build a successful brand (griglia di loghi Disney)
> 2/10: 1. Primary Logo (Warner Bros., Walt Disney, CHANEL, Heineken) · 3/10: The "Face." The version people recognize instantly. It's what your brand is remembered by everywhere it shows up.
> 4/10: 2. Secondary Logo · 5/10: The "Flex." An alternate version that adapts your brand to different layouts without breaking consistency.
> 6/10: 3. Simplified Logo · 7/10: The "Fit." A stripped-down version built for small spaces where clarity matters more than detail.
> 8/10: 4. Submark Logo · 9/10: The "Stamp." A compact mark used when space is tight but brand presence still needs to be felt.
> 10/10: Most brands only use one. Don't be one of them!
> Didascalia: "Most brands don't have a logo problem. They have a system problem. One logo isn't enough anymore. If your brand can't adapt across platforms, sizes, and content… it breaks. The brands that feel "premium" aren't using one logo. They're using a complete identity system. Fix that, and everything changes."
