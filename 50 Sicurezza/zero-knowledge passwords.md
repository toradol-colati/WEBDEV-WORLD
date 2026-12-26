---
evergreen: true
---
aka high-level one way hashing ≠ storing reversable passwords

the point is to never actually be able to see users' passwords: you have encrypted passwords stored; after the user inserts its credentials the same encryption function encrypts the input and confronts it with the stored encrypted password...if they corresponds is ok, if they don't then they don't.

## also implement:
- 2 factor authentication (or an OTP functionality) (with appropriate rate limiting)

## password management
- try bitwarden (on github)

---
%% Sezione aggiunta da AI il 2026-10-16. Tutto il testo sopra è il tuo originale, non modificato. %%
## Collegamenti
- Indice: [[MOC Sicurezza]]
- [[other basic concepts]]: checklist sicurezza
- [[prompts for cybersecurity]]: prompt per l'autenticazione
- [[on backend]]: auth lato backend

> [!warning] Da verificare (nota aggiunta da AI)
> Quello descritto è il normale **hashing delle password**, non "zero-knowledge". Le password non si criptano (la crittografia è reversibile): si fa l'hash con salt usando un algoritmo lento apposito (Argon2id, bcrypt, scrypt). Zero-knowledge è un'altra cosa, per esempio un password manager dove il server non vede mai i dati in chiaro. Titolo suggerito: "Hashing delle password e 2FA".

%% Sezione aggiunta da AI: video del 2026-12-18 %%
### Crittografia è una cassaforte, hashing è un frullatore (video @picklerickursion)
Fonte della prima riga della nota ("high-level one way hashing ≠ storing reversable passwords" è quasi alla lettera la frase finale del video). Il video conferma l'avviso qui sopra: le password non si criptano, si fa l'hash.
- **Crittografia = cassaforte**: chiude i dati, ma è fatta per essere riaperta. Se un attaccante entra nel server e trova la chiave, legge tutte le password in chiaro.
- **Hashing = frullatore**: la password diventa un "frullato" che non si può più riportare alla mela. Al login frulli quello che l'utente ha scritto e confronti i due risultati.
- Nemmeno l'admin deve poter vedere le password degli utenti.
- Da verificare: il video non dice quale algoritmo usare (vedi l'avviso sopra: Argon2id, bcrypt, scrypt, con salt). Il "bundle" a pagamento nella descrizione è promozione del creator.
- Video: https://www.instagram.com/reel/DVocaGpkbN6/

> [!quote]- Trascrizione
> Rick, check it out! I finally secured the user database! I locked every single password inside a military-grade encryption algorithm! Oh, great job, Morty. You just built a giant treasure chest and left a master key lying around for the first hacker who breaches our server. But Rick, I have to hide the passwords somehow! If they're encrypted, nobody can read them! We use a hash function for passwords, Morty. Encryption is a safe. Sure, it locks the data up, but it's designed to be undone. If someone finds the key, they can open it right back up and steal everything. Hashing is a blender. You throw the password in, hit puree, and it becomes mathematically impossible to ever turn that smoothie back into an apple. So, I shouldn't be able to see the user's passwords at all? Even if I'm the admin? Exactly! When they log in, they just put their new password into the exact same blender. If the two smoothies match, you let them in. You never actually hold the real password. It just authenticated them, and I have zero idea what they actually typed! That's zero knowledge security, Morty. Storing reversible passwords is for people who want to end up in a massive data leak. High-level one-way hashing is for the people who hit follow. Now scramble those strings!
