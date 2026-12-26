---
fonte: instagram
url: https://www.instagram.com/reel/DdlZT6NC-my/
creator: "@stanc.dev"
data-video: 2026-09-23
tags: [video, cloud, costi, aws, prompt, evergreen]
evergreen: true
autore: ai
stato: non-verificato
---
# Costi cloud e limiti di spesa

Un prompt da dare a Claude prima del deploy, per non ricevere da AWS una fattura con tre zeri in più. Mette avvisi e tetto di spesa, toglie le risorse inutilizzate e dimensiona bene istanze, storage e database.

## Punti utili
- Il prompt (da adattare al tuo progetto):
  > Hey Claude, I do not want my AWS bill to bankrupt me, so please add billing alerts, a budget cap, and check for my free tier. Find unused resources, delete orphan volumes, and check idle instances. Right-size my instances, enable auto-scaling limits, add a CDN, check storage lifecycle rules, and review my database tier. Check unattached IPs, review log retention, cache expensive queries, check my egress traffic, and compare pricing plans. Check regional pricing and flag any other risks.
- La checklist a schermo:
  - **Prevenzione**: billing alerts, budget cap, controllo del free tier.
  - **Pulizia**: risorse inutilizzate, volumi orfani, istanze ferme (idle), IP non collegati.
  - **Dimensionamento**: istanze della taglia giusta, limiti all'auto-scaling, tier del database.
  - **Traffico e dati**: CDN, regole di ciclo di vita dello storage, retention dei log, cache delle query costose, traffico in uscita (egress).
  - **Prezzi**: confrontare i piani e i prezzi per regione.
- Vale anche fuori da AWS: le stesse voci esistono su quasi tutti i cloud (vedi [[Providers]]).

## Da verificare
- Un "budget cap" vero su AWS non esiste di default: AWS Budgets manda avvisi e può lanciare azioni, ma non blocca la spesa da solo. Controlla cosa ha configurato davvero Claude.
- Prima di far cancellare volumi o IP, controlla che non servano: sono azioni non reversibili.
- La frase finale del video, "make no mistakes", è una battuta, non un'istruzione utile.

> [!quote]- Trascrizione
> Hey Claude, I do not want my AWS bill to bankrupt me, so please add billing alerts, a budget cap, and check for my free tier. Find unused resources, delayed orphan volumes, and check idle instances. Right-size my instances, enable auto-scaling limits, add a CDN, check storage lifecycle rules, and review my database tier. Check unattached IPs, review log retention, cache expensive queries, check my egress traffic, and compare pricing plans. Check regional pricing and flag any other risks. And most important, make no mistakes.

%% Sezione aggiunta da AI: video del 2026-12-20 %%
- GPU di Google Colab a compute units che si fermano a zero, senza addebiti extra: [[MCPs#Google Colab MCP: GPU NVIDIA del piano Gemini dentro Claude (video @ashutoshwithclaude)]]
