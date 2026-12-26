---
evergreen: true
---
keep record of primitives, in order to not ask AI for reinventing them each time (saves tokens and time and effort):
- choose the preferred primitive library (RadixUI or BaseUI)
- setup a design system with ui.shadcn.com
- install the project. created on this website each time you begin a new project
- there's also a useful skill at shadcn / ui (github repo)

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC Web]]
- [[design with AI]]: shadcn, Beautiful UI e altre librerie
- [[Claude project structure]]: il file DESIGN_SYSTEM.md

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Non lanciare senza primitive (video @buildwithnico)
Fonte dei passi qui sopra: [reel di @buildwithnico](https://www.instagram.com/reel/DanT1aqMKNM/) (2026-07-10).
- Il problema: con l'AI menu e dialog spesso non funzionano bene su mobile, il modal non si chiude e resta tanto codice custom da mantenere.
- Un dropdown fatto bene richiede collision detection, chiusura col click fuori e accessibilità: meglio non farlo reinventare ogni volta all'AI.
- Passi: 1) scegli la libreria di primitive (a schermo si vede Base UI); 2) su ui.shadcn.com crea il progetto, cioè il tuo design system; 3) installalo nell'app. A schermo il comando è `pnpm dlx shadcn@latest init --preset <id> --template next`.
- Consiglia di installare anche la skill AI di shadcn.

> [!quote]- Trascrizione
> Did you vibe code your app? It's unusable. Maybe. Why? I told you to use primitives. What are primitives? Basically, they're pre-built components that make menus and dialogues work the way they should. I still don't get it. Take a drop down. It looks simple, but to do it correctly, you need things like collision detection, click outside handling, and accessibility support. You don't want AI to reinvent this each time. Okay, well, how do I set this up? Three easy steps. First, choose your preferred primitive library. Here are two. Step two, go to this website. It's a component library built on top of both frameworks, depending on what you choose. Then create a new project. You're essentially creating your design system here. And step three, install it in your project. You can easily just style the components as you want, but the annoying logic is already taken care of. I also recommend installing this AI skill with it. Whoa, where did you even learn this? I follow Nico. He talks about building and shipping apps.
