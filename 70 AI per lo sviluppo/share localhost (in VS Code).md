---
evergreen: true
---
when you have a localhost port...
...just go on the "PORTS" area (near "TERMINAL"), click on "Forward a Port"  and then "Add Port" where to copy the port number and it generates a shareable URL !!!

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC AI tooling]]
- [[VScode]]: estensioni di VS Code

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Port forwarding in VS Code (video @acadeller)
Fonte del trucco qui sopra (video in spagnolo). Cosa si vede a schermo:
- Pannello **PORTS** → "Forward a Port" → inserisci la porta (nell'esempio 5173, quella di Vite).
- VS Code genera un indirizzo del tipo `https://<id>-5173.<regione>.devtunnels.ms`: si apre in qualsiasi browser, senza installare niente.
- Da verificare: chi riceve il link può dover fare login con GitHub o Microsoft se la porta è privata; per renderla pubblica serve cambiare la visibilità della porta.
- Video: https://www.instagram.com/reel/Dc_irvpBKG4/

> [!quote]- Trascrizione
> ¿Sabías que en Visual Studio Code cuando levantas cualquier tipo de servicio web en un puerto de localhost y copias el puerto que te ha generado y te vas a la sección de ports y le das al botón de forward de port e introduces el puerto que copiaste anteriormente y en pocos segundos nos generará una URL que puedes compartir a cualquier persona? Esta se puede abrir en cualquier navegador sin la necesidad de instalar el local para poder verlo. Si te ha sido útil recuerda darle un me gusta para ver más vídeos como este.
