#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["yt-dlp", "mlx-whisper"]
# ///
"""
Scarica i video salvati (TikTok / Instagram), li trascrive in locale con Whisper
e prepara per ogni video una cartella con: info.json, trascrizione.txt, 4 fotogrammi.
NON scrive note e NON cancella niente: le note le scrive poi Claude (skill trascrivi-video),
lanciato in automatico da _strumenti/automatico.sh.

Da dove prende i link:
  1. iCloud Drive/video-da-trascrivere.txt  (ci scrive la Scorciatoia "Al vault" dell'iPhone)
  2. le tue raccolte TikTok private e la chat Instagram col secondo account, elencate in
     SORGENTI (lette col tuo login da leggi_salvati.py; la prima volta prende anche tutto
     l'arretrato)
  3. _trascrizioni/importati.txt  (piano B per l'arretrato Instagram, vedi sotto)
I video già fatti sono ricordati in _trascrizioni/.archivio.txt e non vengono mai rifatti.

Uso normale (lo fa da solo automatico.sh):   uv run _strumenti/trascrivi.py
Piano B, solo se la lettura della chat Instagram non funzionasse: scarica i tuoi dati da
Instagram (formato JSON) e importa i reel che ti eri mandato:
    uv run _strumenti/trascrivi.py --importa-instagram ~/Downloads/instagram-SECONDOACCOUNT.zip --da "Nome del tuo account principale"
"""
import json, re, subprocess, sys, zipfile
from pathlib import Path

STRUMENTI = Path(__file__).resolve().parent
VAULT = STRUMENTI.parent
INBOX_ICLOUD = Path.home() / "Library/Mobile Documents/com~apple~CloudDocs/video-da-trascrivere.txt"
OUT = VAULT / "_trascrizioni"
ARCHIVIO = OUT / ".archivio.txt"
IMPORTATI = OUT / "importati.txt"

# Dove salvi i video. Possono restare PRIVATI: vengono letti col tuo login.
#  - Raccolta TikTok: su tiktok.com dal Mac > Profilo > Preferiti > Raccolte > apri la raccolta
#    e copia l'indirizzo dalla barra del browser.
#  - Chat Instagram: su instagram.com dal Mac, col secondo account, apri la chat col tuo account
#    principale e copia l'indirizzo (tipo https://www.instagram.com/direct/t/1234567890/).
# Il valore è la categoria, usata da Claude come indizio su dove mettere la nota.
SORGENTI = {
    "https://www.tiktok.com/@elnegronegronegro/collection/Webdev-7614602583025404694": "webdev",
    "https://www.tiktok.com/@elnegronegronegro/collection/Tek-7613933615160511254": "tek",
    "https://www.instagram.com/direct/t/17843924127194902/": "instagram",
}
# Per scaricare yt-dlp usa i cookie del Chrome di servizio, salvati da leggi_salvati.py in
# questo file: così non deve leggerli dal Portachiavi (niente più finestre "security").
COOKIES_TXT = Path.home() / ".trascrivi-video" / "cookies.txt"
MODELLO_WHISPER = "mlx-community/whisper-large-v3-turbo"
MAX_VIDEO_PER_GIRO = 20     # a ogni giro; l'arretrato si smaltisce da solo in più giri, senza farsi bloccare

URL_RE = re.compile(r"https?://[^\s\"'<>]*(?:tiktok\.com|instagram\.com)[^\s\"'<>]*")
IG_POST_RE = re.compile(r"https?://(?:www\.)?instagram\.com/(?:[\w.]+/)?(?:reel|reels|p|tv)/[\w-]+")


def ytdlp(*args):
    cmd = [sys.executable, "-m", "yt_dlp", "--no-warnings", *args]
    if COOKIES_TXT.exists():
        cmd[3:3] = ["--cookies", str(COOKIES_TXT)]
    return subprocess.run(cmd, capture_output=True, text=True)


def link_da_file(f, categoria):
    if not f.exists():
        return []
    return [(m.group(0).rstrip(").,>]"), categoria) for m in URL_RE.finditer(f.read_text(encoding="utf-8"))]


def raccogli_link():
    link = link_da_file(INBOX_ICLOUD, "scorciatoia") + link_da_file(IMPORTATI, "instagram-vecchi")
    for url, cat in SORGENTI.items():
        r = subprocess.run(["uv", "run", "--quiet", str(STRUMENTI / "leggi_salvati.py"), url],
                           capture_output=True, text=True)
        print((r.stderr.strip().splitlines() or ["! nessuna risposta"])[-1])
        if r.returncode != 0:
            print(f"! sorgente non letta ({cat}): {r.stderr.strip()[-300:]}")
        link += [(u.strip(), cat) for u in r.stdout.splitlines() if u.startswith("http")]
    visti, per_cat = set(), {}
    for u, c in link:
        u = u.split("?")[0]
        if u not in visti:
            visti.add(u); per_cat.setdefault(c, []).append((u, c))
    # Alterna le sorgenti (prima Instagram, dove sta la maggior parte della roba), così
    # ogni giro prende un po' da tutte invece di finire prima una raccolta e poi l'altra.
    ordine = sorted(per_cat, key=lambda c: (c != "instagram", c))
    code = {c: list(per_cat[c]) for c in ordine}
    unici = []
    while any(code.values()):
        for c in ordine:
            for _ in range(2 if c == "instagram" else 1):  # Instagram conta doppio
                if code[c]:
                    unici.append(code[c].pop(0))
    return unici


def importa_instagram(percorso, mittente=None):
    """Legge l'export dati di Instagram (zip o cartella, formato JSON) e salva i link dei
    post/reel trovati nei messaggi in _trascrizioni/importati.txt. Non tocca nient'altro."""
    percorso = Path(percorso).expanduser()
    def file_json():
        if percorso.suffix == ".zip":
            with zipfile.ZipFile(percorso) as z:
                for n in z.namelist():
                    if "messages" in n and n.endswith(".json"):
                        yield n, z.read(n).decode("utf-8", "replace")
        else:
            for f in percorso.rglob("message_*.json"):
                yield str(f), f.read_text(encoding="utf-8", errors="replace")
    trovati = []
    for nome, testo in file_json():
        try:
            messaggi = json.loads(testo).get("messages", [])
        except Exception:
            continue
        for m in sorted(messaggi, key=lambda m: m.get("timestamp_ms", 0)):
            if mittente and mittente.lower() not in (m.get("sender_name") or "").lower():
                continue
            for u in IG_POST_RE.findall(json.dumps(m)):
                trovati.append(u.replace("\\/", "/"))
    OUT.mkdir(exist_ok=True)
    gia = set(IMPORTATI.read_text().split()) if IMPORTATI.exists() else set()
    nuovi = [u for u in dict.fromkeys(trovati) if u not in gia]
    with IMPORTATI.open("a") as f:
        f.writelines(u + "\n" for u in nuovi)
    print(f"{len(nuovi)} link nuovi aggiunti a {IMPORTATI} ({len(trovati)} trovati in totale).")
    if not trovati:
        print("Nessun link trovato: controlla di aver scelto il formato JSON nell'export, "
              "e il nome passato con --da.")


def gia_fatti():
    fatti = set(ARCHIVIO.read_text().split()) if ARCHIVIO.exists() else set()
    if URL_FATTI.exists():
        fatti |= set(URL_FATTI.read_text().split())
    return fatti


URL_FATTI = OUT / ".url-fatti.txt"   # per saltare subito i link già fatti, senza chiedere niente a TikTok/IG


def processa_foto(url, categoria, fatti):
    """Post Instagram fatto di foto/caroselli: niente audio, solo slide + didascalia."""
    codice = url.rstrip("/").rsplit("/", 1)[-1]
    chiave = f"Instagram-{codice}"
    if chiave in fatti:
        return 0
    cartella = OUT / chiave
    foto_da_pagina([(url, cartella)])
    slide = list(cartella.glob("slide*")) if cartella.exists() else []
    if not slide:
        print(f"! post a foto non letto: {url}")
        return 0
    print(f"→ {chiave}  post a foto ({len(slide)} slide)")
    (cartella / "trascrizione.txt").write_text(
        "(post senza video: il contenuto è nelle immagini slide* e in didascalia.txt)\n",
        encoding="utf-8")
    meta = {"title": f"Post Instagram {codice}", "webpage_url": url.replace("/reel/", "/p/"),
            "extractor_key": "Instagram", "tipo": "foto", "categoria": categoria,
            "url_salvato": url}
    (cartella / "info.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    with ARCHIVIO.open("a") as f:
        f.write(chiave + "\n")
    with URL_FATTI.open("a") as f:
        f.write(url + "\n")
    fatti.update({chiave, url})
    return 1


def processa(url, categoria, fatti):
    if url in fatti:
        return 0
    r = ytdlp("--skip-download", "--dump-json", url)
    if r.returncode != 0:
        if "instagram.com" in url and "No video formats" in r.stderr:
            return processa_foto(url, categoria, fatti)
        print(f"! info non disponibile: {url}\n  {r.stderr.strip()[:300]}")
        return 0
    info = json.loads(r.stdout.splitlines()[0])
    chiave = f"{info.get('extractor_key','')}-{info['id']}"
    if chiave in fatti:
        with URL_FATTI.open("a") as f:
            f.write(url + "\n")
        fatti.add(url)
        return 0
    cartella = OUT / chiave
    cartella.mkdir(parents=True, exist_ok=True)
    print(f"→ {chiave}  {info.get('title','')[:60]}")

    video = cartella / "video.mp4"
    r = ytdlp("-f", "mp4/best", "-o", str(video), "--no-playlist", url)
    if r.returncode != 0 or not video.exists():
        print(f"! download fallito: {r.stderr.strip()[:300]}")
        return 0

    import mlx_whisper
    try:
        testo = mlx_whisper.transcribe(str(video), path_or_hf_repo=MODELLO_WHISPER)["text"].strip()
    except Exception:  # video muto: niente audio da trascrivere, ma le immagini restano
        testo = "(video senza audio: il contenuto è solo nelle immagini)"
    (cartella / "trascrizione.txt").write_text(testo, encoding="utf-8")

    tipo = None
    if not ha_immagini(video):
        # Slideshow TikTok: il file scaricato è solo la musica, le foto le prendo dalla pagina
        foto_da_pagina([(url, cartella)])
        tipo = "foto"
    else:
        estrai_fotogrammi(video, cartella, info.get("duration"))

    meta = {k: info.get(k) for k in ("title", "description", "uploader", "uploader_id",
                                    "webpage_url", "upload_date", "duration", "extractor_key")}
    meta.update(categoria=categoria, url_salvato=url)
    if tipo:
        meta["tipo"] = tipo
    (cartella / "info.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    with ARCHIVIO.open("a") as f:
        f.write(chiave + "\n")
    fatti.add(chiave)
    with URL_FATTI.open("a") as f:
        f.write(url + "\n")
    fatti.add(url)
    return 1


def ha_immagini(video):
    """False se il file non ha una traccia video (es. slideshow TikTok scaricato come sola musica)."""
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries",
                        "stream=codec_type", "-of", "csv=p=0", str(video)],
                       capture_output=True, text=True)
    return "video" in r.stdout


def estrai_fotogrammi(video, cartella, durata=None, prefisso="frame"):
    """Un fotogramma a ogni cambio di scena (dove di solito compare testo nuovo a schermo),
    al massimo 16; se il video ha pochi stacchi, in più 4 a intervalli regolari."""
    cartella.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-n", "-i", str(video), "-vf",
                    "select='gt(scene,0.25)',scale=720:-1", "-vsync", "vfr",
                    str(cartella / "scena%03d.jpg")])
    scene = sorted(cartella.glob("scena*.jpg"))
    if len(scene) > 16:
        tieni = {scene[round(k * (len(scene) - 1) / 15)] for k in range(16)}
        for f in scene:
            if f not in tieni:
                f.unlink()
        scene = sorted(tieni)
    for k, f in enumerate(scene, 1):
        f.rename(cartella / f"{prefisso}{k:02d}.jpg")
    if len(scene) < 4:
        durata = float(durata or 30)
        for i, frac in enumerate((0.1, 0.35, 0.6, 0.85), 1):
            subprocess.run(["ffmpeg", "-loglevel", "error", "-n", "-ss", f"{durata*frac:.1f}",
                            "-i", str(video), "-frames:v", "1", "-vf", "scale=720:-1",
                            str(cartella / f"{prefisso}-t{i}.jpg")])


def foto_da_pagina(coppie):
    """Apre ogni post (Instagram o TikTok a foto) nel Chrome di servizio e salva tutte le
    slide nella cartella indicata. Un solo avvio del browser per tutta la lista."""
    lista = OUT / "_debug" / "lista-foto.txt"
    lista.parent.mkdir(parents=True, exist_ok=True)
    lista.write_text("".join(f"{u}\t{c}\n" for u, c in coppie), encoding="utf-8")
    r = subprocess.run(["uv", "run", "--quiet", str(STRUMENTI / "leggi_salvati.py"),
                        "--foto-lista", str(lista)], capture_output=True, text=True)
    if r.returncode != 0:
        print(f"! lettura slide fallita: {r.stderr.strip()[-300:]}")


# ---------- RIPASSO dei contenuti già fatti con la vecchia estrazione ----------
# Prima di questa data i video avevano solo 4 fotogrammi fissi e i caroselli
# screenshot "sporchi": li rifaccio tutti, una porzione per giro, in _trascrizioni/<x>/ripasso/.
RIPASSO_PRIMA_DI = 1797706320   # 2026-12-19 18:52 UTC
RIPASSO_IN_ATTESA_MAX = 30      # quanti ripassi preparati (e non ancora letti da Claude) tenere pronti


def prepara_ripasso():
    da_preparare, foto = [], []
    in_attesa = 0
    for d in sorted(p for p in OUT.iterdir() if p.is_dir() and not p.name.startswith("_")):
        info_f, r = d / "info.json", d / "ripasso"
        if not (d / "fatto.txt").exists() or not info_f.exists():
            continue
        if info_f.stat().st_mtime >= RIPASSO_PRIMA_DI:
            continue                      # fatto già con l'estrazione nuova
        if (r / "pronto.txt").exists():
            in_attesa += not (r / "fatto.txt").exists()
            continue
        if len(list(r.glob("fallito-*.txt"))) >= 3:
            continue                      # post sparito o illeggibile: non insisto
        da_preparare.append(d)
    posti = max(0, RIPASSO_IN_ATTESA_MAX - in_attesa)
    print(f"RIPASSO: {len(da_preparare)} da preparare, {in_attesa} già pronti per Claude, ne preparo {min(posti, len(da_preparare))}")
    for d in da_preparare[:posti]:
        info = json.loads((d / "info.json").read_text())
        r = d / "ripasso"
        video = d / "video.mp4"
        url = info.get("webpage_url") or info.get("url_salvato")
        if info.get("tipo") == "foto" or (video.exists() and not ha_immagini(video)):
            foto.append((url, r))
        elif video.exists():
            estrai_fotogrammi(video, r, info.get("duration"))
            (r / "pronto.txt").write_text(f"{len(list(r.glob('frame*.jpg')))} fotogrammi\n")
        else:
            r.mkdir(exist_ok=True)
            (r / f"fallito-{int(__import__('time').time())}.txt").write_text("manca video.mp4\n")
    if foto:
        foto_da_pagina(foto)
        for url, r in foto:
            r.mkdir(parents=True, exist_ok=True)
            n = len([f for f in r.iterdir() if f.name.startswith("slide")])
            if n:
                (r / "pronto.txt").write_text(f"{n} slide\n")
            else:
                (r / f"fallito-{int(__import__('time').time())}.txt").write_text(f"slide non lette: {url}\n")
    print("RIPASSO preparato")


MESSAGGI_IG = OUT / ".messaggi-ig.json"   # scritto da leggi_salvati.py: post -> tuoi messaggi


def applica_messaggi():
    """Se, mandando un post nella chat Instagram, Bubi ci ha scritto un messaggio (es. "per UGT,
    guarda la palette"), lo mette in messaggio.txt nella cartella del post: Claude lo usa come
    indicazione su dove metterlo e cosa guardare. Vale anche per i post già sistemati."""
    if not MESSAGGI_IG.exists():
        return
    try:
        messaggi = json.loads(MESSAGGI_IG.read_text(encoding="utf-8"))
    except Exception:
        return
    n = 0
    for codice, testi in messaggi.items():
        cartella = OUT / f"Instagram-{codice}"
        f = cartella / "messaggio.txt"
        if testi and cartella.is_dir() and (cartella / "info.json").exists() and not f.exists():
            f.write_text("\n".join(testi) + "\n", encoding="utf-8")
            n += 1
    if n:
        print(f"MESSAGGI: {n} post con un tuo messaggio da usare come indicazione")


def main():
    if "--importa-instagram" in sys.argv:
        i = sys.argv.index("--importa-instagram")
        mitt = sys.argv[sys.argv.index("--da") + 1] if "--da" in sys.argv else None
        return importa_instagram(sys.argv[i + 1], mitt)
    OUT.mkdir(exist_ok=True)
    if "--ripasso" in sys.argv:
        return prepara_ripasso()
    fatti = gia_fatti()
    link = raccogli_link()
    print(f"{len(link)} link trovati, {len(fatti)} video già trascritti in passato.")
    nuovi = 0
    for url, cat in link:
        if nuovi >= MAX_VIDEO_PER_GIRO:
            print(f"Raggiunto il massimo di {MAX_VIDEO_PER_GIRO} video: il resto al prossimo giro.")
            break
        try:
            nuovi += processa(url, cat, fatti)
        except Exception as e:  # un video rotto non ferma gli altri
            print(f"! errore su {url}: {e}")
    applica_messaggi()
    print(f"NUOVI={nuovi}")


if __name__ == "__main__":
    main()
