#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["playwright"]
# ///
"""
Legge, col TUO login, i posti dove salvi i video e stampa i link trovati, uno per riga:
  - le raccolte TikTok private  (es. https://www.tiktok.com/@tuonome/collection/webdev-123...)
  - la chat Instagram col tuo secondo account (es. https://www.instagram.com/direct/t/1234567890/)

Usa un Chrome "di servizio" con un profilo tutto suo (~/.trascrivi-video/profilo-browser),
separato dal tuo Chrome di tutti i giorni.

  Prima volta:  uv run _strumenti/leggi_salvati.py --login
                si apre Chrome: entra in TikTok e in Instagram (col SECONDO account, quello
                che riceve i reel), poi torna nel Terminale e premi Invio.
  Poi (lo fa trascrivi.py da solo):  uv run _strumenti/leggi_salvati.py URL [URL ...]
"""
import re, sys, time
from pathlib import Path
from playwright.sync_api import sync_playwright

PROFILO = Path.home() / ".trascrivi-video" / "profilo-browser"
# Screenshot di controllo, per capire cosa vede il browser quando non trova niente.
DEBUG = Path(__file__).resolve().parent.parent / "_trascrizioni" / "_debug"
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36")


def foto(pagina, nome):
    try:
        DEBUG.mkdir(parents=True, exist_ok=True)
        pagina.screenshot(path=str(DEBUG / f"{nome}.png"))
    except Exception:
        pass
IG_POST = re.compile(r"instagram\.com/(?:[\w.]+/)?(?:reel|reels|p|tv)/([\w-]+)")


CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORTA = 9333


class Browser:
    """Avvia il VERO Chrome (lo stesso usato per il login, quindi stessi cookie) in modo
    invisibile e ci si collega con Playwright. Niente Chrome "robot"."""

    def __init__(self, p, visibile=False):
        import subprocess, urllib.request
        PROFILO.mkdir(parents=True, exist_ok=True)
        args = [CHROME, f"--user-data-dir={PROFILO}", f"--remote-debugging-port={PORTA}",
                "--no-first-run", "--no-default-browser-check", "--window-size=1200,900",
                "--disable-blink-features=AutomationControlled"]
        if not visibile:
            args += ["--headless=new", f"--user-agent={UA}"]
        self.proc = subprocess.Popen(args, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(40):
            try:
                urllib.request.urlopen(f"http://127.0.0.1:{PORTA}/json/version", timeout=1)
                break
            except Exception:
                time.sleep(0.5)
        self.browser = p.chromium.connect_over_cdp(f"http://127.0.0.1:{PORTA}")
        self.ctx = self.browser.contexts[0]

    def new_page(self):
        return self.ctx.new_page()

    def close(self):
        try:
            self.browser.close()
        finally:
            self.proc.terminate()
            try:
                self.proc.wait(timeout=10)
            except Exception:
                self.proc.kill()


def login():
    """Apre un Chrome NORMALE (non automatico) sul profilo di servizio: così TikTok,
    Instagram e i captcha funzionano come sempre."""
    import subprocess
    PROFILO.mkdir(parents=True, exist_ok=True)
    proc = subprocess.Popen([CHROME, f"--user-data-dir={PROFILO}", "--no-first-run",
                             "https://www.tiktok.com/login",
                             "https://www.instagram.com/accounts/login/"],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("Si è aperta una finestra di Chrome separata.\n"
          "1) Scheda TikTok: accedi col tuo account.\n"
          "2) Scheda Instagram: accedi col SECONDO account (quello che riceve i reel).\n"
          "3) Chiudi QUELLA finestra di Chrome (Cmd+Q mentre è in primo piano).")
    input("Fatto tutto? Premi Invio qui... ")
    proc.terminate()


def scorri(pagina, trovati, su=False, giri_fermi=4, max_giri=400):
    fermo = giri = 0
    while fermo < giri_fermi and giri < max_giri:
        prima = len(trovati)
        if su:   # nelle chat i messaggi vecchi si caricano scorrendo verso l'alto
            pagina.keyboard.press("Home")
            pagina.mouse.wheel(0, -6000)
        else:
            pagina.mouse.wheel(0, 4000)
        time.sleep(2.5)
        fermo = fermo + 1 if len(trovati) == prima else 0
        giri += 1


def tiktok(ctx, url):
    video = {}

    def su_risposta(r):
        if "/api/collection/item_list" in r.url:
            try:
                for v in r.json().get("itemList") or []:
                    autore = (v.get("author") or {}).get("uniqueId") or "_"
                    video[v["id"]] = f"https://www.tiktok.com/@{autore}/video/{v['id']}"
            except Exception:
                pass

    pg = ctx.new_page()
    pg.on("response", su_risposta)
    pg.goto(url, wait_until="domcontentloaded")
    time.sleep(6)
    nome = "tiktok-" + url.rstrip("/").rsplit("/", 1)[-1][:20]
    foto(pg, nome + "-inizio")
    scorri(pg, video)
    foto(pg, nome + "-fine")
    for href in pg.eval_on_selector_all("a[href*='/video/']", "els => els.map(e => e.href)"):
        href = href.split("?")[0]
        video.setdefault(href.rsplit("/", 1)[-1], href)
    pg.close()
    return list(video.values())


def chiudi_popup(pg):
    """Chiude i popup di Instagram ("Attiva le notifiche", "Salva le informazioni di accesso"...)
    che coprono la chat e impediscono di scorrere. Il 20/12 uno di questi ha fermato la lettura
    a 65 link invece di ~370."""
    for _ in range(3):
        chiuso = False
        for testo in ("Non ora", "Not Now", "Not now", "Più tardi", "Chiudi", "Close"):
            try:
                b = pg.locator(f"div[role='dialog'] button:has-text('{testo}'), div[role='dialog'] [role='button']:has-text('{testo}')").first
                if b.count() and b.is_visible():
                    b.click(timeout=3000)
                    time.sleep(1.5)
                    chiuso = True
                    break
            except Exception:
                pass
        if not chiuso:
            try:
                if pg.locator("div[role='dialog']").count():
                    pg.keyboard.press("Escape")
                    time.sleep(1)
            except Exception:
                pass
            return


# Sequenza della chat (solo il pannello della conversazione a destra): ["post", codice] per
# ogni post condiviso, ["testo", "..."] per ogni messaggio scritto. Scarta i testi dentro
# l'anteprima di un post (didascalie), gli orari e le scritte di sistema.
JS_SEQUENZA_CHAT = r"""() => {
  const out = [];
  const POST = /\/(?:reel|reels|p|tv)\/([\w-]+)/;
  const carte = [];
  for (const a of document.querySelectorAll('a[href]')) {
    const m = a.href.match(POST);
    if (!m) continue;
    let c = a;
    for (let i = 0; i < 3 && c.parentElement; i++) c = c.parentElement;
    const r = c.getBoundingClientRect();
    if (r.height < 800) carte.push(r);
  }
  const dentroCarta = r => carte.some(c => r.left >= c.left - 2 && r.right <= c.right + 2 &&
                                           r.top >= c.top - 2 && r.bottom <= c.bottom + 2);
  const SISTEMA = /^((lun|mar|mer|gio|ven|sab|dom|mon|tue|wed|thu|fri|sat|sun)\w* )?\d{1,2}[:.]\d{2}$|^(oggi|ieri|today|yesterday)\b|^(hai inviato|you sent|visualizzato|seen|inviato|sent|ha messo mi piace|liked)/i;
  for (const e of document.querySelectorAll('a[href], div[dir="auto"], span[dir="auto"]')) {
    const r = e.getBoundingClientRect();
    if (r.height === 0 || r.left < 470 || r.top < 80) continue;
    if (e.closest('[contenteditable], [role="textbox"], header, [role="dialog"]')) continue;
    if (e.tagName === 'A') {
      const m = e.href.match(POST);
      if (m) out.push(['post', m[1]]);
      continue;
    }
    if (e.closest('a') || e.querySelector('div[dir="auto"], span[dir="auto"]')) continue;
    if (dentroCarta(r)) continue;
    const t = (e.innerText || '').trim();
    if (t.length < 2 || SISTEMA.test(t)) continue;
    out.push(['testo', t]);
  }
  return out;
}"""

MESSAGGI_IG = Path(__file__).resolve().parent.parent / "_trascrizioni" / ".messaggi-ig.json"


def salva_messaggi(nuovi):
    """Unisce i messaggi trovati a quelli dei giri precedenti (non toglie mai niente)."""
    import json
    try:
        tutti = json.loads(MESSAGGI_IG.read_text(encoding="utf-8")) if MESSAGGI_IG.exists() else {}
    except Exception:
        tutti = {}
    for codice, testi in nuovi.items():
        lista = tutti.setdefault(codice, [])
        for t in testi:
            if t not in lista:
                lista.append(t)
    MESSAGGI_IG.write_text(json.dumps(tutti, ensure_ascii=False, indent=1), encoding="utf-8")
    try:
        with (DEBUG / "conteggi.txt").open("a") as f:
            f.write(f"{time.strftime('%Y-%m-%d %H:%M')}  {len(nuovi):4d} post con un tuo messaggio\n")
    except Exception:
        pass


def instagram_chat(ctx, url):
    """Raccoglie i reel/post condivisi nella chat, risalendo fino all'inizio della conversazione."""
    post = {}

    def raccogli_dal_testo(testo):
        for codice in IG_POST.findall((testo or "").replace("\\/", "/")):
            post.setdefault(codice, f"https://www.instagram.com/reel/{codice}/")

    def su_risposta(r):  # i messaggi arrivano anche come JSON: ci cerco dentro i link
        if "instagram.com" in r.url and ("graphql" in r.url or "direct" in r.url):
            try:
                raccogli_dal_testo(r.text())
            except Exception:
                pass

    pg = ctx.new_page()
    pg.on("response", su_risposta)
    pg.goto(url, wait_until="domcontentloaded")
    time.sleep(8)
    chiudi_popup(pg)
    foto(pg, "instagram-inizio")

    messaggi = {}   # codice del post -> testi che Bubi ha scritto subito dopo averlo mandato

    def leggi_messaggi():
        """Legge la chat visibile in ordine: post condivisi e messaggi di testo. Il testo che
        segue un post (prima del post successivo) è l'indicazione di Bubi per quel post."""
        try:
            seq = pg.evaluate(JS_SEQUENZA_CHAT)
        except Exception:
            return
        attuale = None
        for tipo, valore in seq:
            if tipo == "post":
                attuale = valore
            elif attuale:
                messaggi.setdefault(attuale, [])
                if valore not in messaggi[attuale]:
                    messaggi[attuale].append(valore)

    class Conta:  # scorri() guarda len(): conto sia rete che pagina
        def __len__(self):
            chiudi_popup(pg)   # se ne spunta uno mentre scorro
            for h in pg.eval_on_selector_all("a[href]", "els => els.map(e => e.href)"):
                raccogli_dal_testo(h)
            leggi_messaggi()
            return len(post)

    pg.mouse.move(800, 450)
    leggi_messaggi()
    scorri(pg, Conta(), su=True, giri_fermi=6)
    salva_messaggi(messaggi)
    foto(pg, "instagram-fine")
    pg.close()
    return list(post.values())


def instagram_foto(ctx, url, cartella):
    """Post Instagram senza video (foto o carosello): salva uno screenshot per ogni slide
    e la didascalia, così Claude può leggere il testo nelle immagini."""
    import json
    cartella = Path(cartella)
    cartella.mkdir(parents=True, exist_ok=True)
    pg = ctx.new_page()
    pg.goto(url.replace("/reel/", "/p/"), wait_until="domcontentloaded")
    time.sleep(6)
    didascalia = ""
    try:
        didascalia = pg.eval_on_selector("meta[property='og:description']", "e => e.content") or ""
    except Exception:
        pass
    autore = ""
    try:
        autore = pg.eval_on_selector("meta[property='og:title']", "e => e.content") or ""
    except Exception:
        pass
    # Fotografa solo l'immagine del post (l'elemento visivo più grande in alto), non la
    # griglia "Altri post di ..." sotto, che confonderebbe Claude.
    js_box = """() => {
        let best = null, area = 0;
        for (const e of document.querySelectorAll('main img, main video')) {
            const r = e.getBoundingClientRect();
            if (r.top > 900 || r.width < 250 || r.height < 250) continue;
            if (r.left < 0 || r.right > window.innerWidth) continue;  // slide nascoste del carosello
            if (r.width * r.height > area) { area = r.width * r.height; best = r; }
        }
        return best && {x: best.x, y: best.y + window.scrollY, width: best.width, height: best.height};
    }"""
    n, viste = 0, set()
    for i in range(1, 41):
        box = pg.evaluate(js_box)
        file = cartella / f"slide{i:02d}.png"
        try:
            if box:
                pg.screenshot(path=str(file), clip=box, full_page=True)
            else:
                (pg.query_selector("article") or pg).screenshot(path=str(file))
        except Exception:
            break
        impronta = file.read_bytes()[-2000:]
        if impronta in viste:          # stessa immagine di prima: carosello finito
            file.unlink()
            break
        viste.add(impronta)
        n = i
        avanti = pg.query_selector("main button[aria-label='Avanti'], main button[aria-label='Next']")
        if not avanti:
            break
        try:
            avanti.click()
        except Exception:
            break
        time.sleep(1.5)
    pg.close()
    (cartella / "didascalia.txt").write_text(didascalia, encoding="utf-8")
    print(json.dumps({"slide": n, "titolo": autore}))


def tiktok_foto(ctx, url, cartella):
    """Post TikTok a foto (slideshow): scarica tutte le immagini originali dalla pagina."""
    import json
    cartella = Path(cartella)
    cartella.mkdir(parents=True, exist_ok=True)
    pg = ctx.new_page()
    pg.goto(url, wait_until="domcontentloaded")
    time.sleep(6)
    immagini, testo = [], ""
    try:
        dati = json.loads(pg.eval_on_selector("#__UNIVERSAL_DATA_FOR_REHYDRATION__", "e => e.textContent"))
        item = dati["__DEFAULT_SCOPE__"]["webapp.video-detail"]["itemInfo"]["itemStruct"]
        testo = item.get("desc", "")
        for im in (item.get("imagePost") or {}).get("images", []):
            lista = im.get("imageURL", {}).get("urlList", [])
            scelta = next((u for u in lista if "jpeg" in u or "jpg" in u), lista[0] if lista else None)
            if scelta:
                immagini.append(scelta)
    except Exception as e:
        print(f"! dati pagina TikTok non letti: {e}", file=sys.stderr)
    n = 0
    for i, u in enumerate(immagini, 1):
        try:
            r = pg.request.get(u)
            tipo = r.headers.get("content-type", "")
            est = "webp" if "webp" in tipo else "png" if "png" in tipo else "jpg"
            (cartella / f"slide{i:02d}.{est}").write_bytes(r.body())
            n += 1
        except Exception as e:
            print(f"! slide {i} non scaricata: {e}", file=sys.stderr)
    if n == 0:   # ripiego: fotografo l'immagine visibile
        try:
            pg.screenshot(path=str(cartella / "slide01.png"))
            n = 1
        except Exception:
            pass
    pg.close()
    (cartella / "didascalia.txt").write_text(testo, encoding="utf-8")
    print(json.dumps({"slide": n, "url": url}))


def foto_post(ctx, url, cartella):
    try:
        (tiktok_foto if "tiktok.com" in url else instagram_foto)(ctx, url, cartella)
    except Exception as e:
        print(f"! errore su {url}: {e}", file=sys.stderr)


COOKIES_TXT = Path.home() / ".trascrivi-video" / "cookies.txt"


def salva_cookies(ctx):
    """Scrive i cookie di TikTok/Instagram in un file per yt-dlp. Così yt-dlp non deve
    leggerli da Chrome e il Mac non chiede più la password del Portachiavi."""
    righe = ["# Netscape HTTP Cookie File"]
    for c in ctx.ctx.cookies():
        if not any(d in c["domain"] for d in ("tiktok.com", "instagram.com")):
            continue
        dom = c["domain"]
        righe.append("\t".join([dom, "TRUE" if dom.startswith(".") else "FALSE", c["path"],
                                 "TRUE" if c["secure"] else "FALSE",
                                 str(int(c["expires"])) if c["expires"] > 0 else "0",
                                 c["name"], c["value"]]))
    COOKIES_TXT.write_text("\n".join(righe) + "\n")
    COOKIES_TXT.chmod(0o600)


def main():
    if "--login" in sys.argv:
        return login()
    if "--foto-lista" in sys.argv:
        righe = Path(sys.argv[sys.argv.index("--foto-lista") + 1]).read_text(encoding="utf-8").splitlines()
        with sync_playwright() as p:
            ctx = Browser(p)
            try:
                for riga in righe:
                    if "\t" in riga:
                        foto_post(ctx, *riga.split("\t", 1))
            finally:
                ctx.close()
        return
    if "--foto" in sys.argv:
        i = sys.argv.index("--foto")
        with sync_playwright() as p:
            ctx = Browser(p)
            try:
                foto_post(ctx, sys.argv[i + 1], sys.argv[i + 2])
            finally:
                ctx.close()
        return
    with sync_playwright() as p:
        ctx = Browser(p)
        for url in (a for a in sys.argv[1:] if a.startswith("http")):
            try:
                trovati = instagram_chat(ctx, url) if "instagram.com/direct" in url else tiktok(ctx, url)
            except Exception as e:
                print(f"! errore leggendo {url}: {e}", file=sys.stderr)
                continue
            print(f"# {len(trovati)} link in {url}", file=sys.stderr)
            try:
                DEBUG.mkdir(parents=True, exist_ok=True)
                with (DEBUG / "conteggi.txt").open("a") as f:
                    f.write(f"{time.strftime('%Y-%m-%d %H:%M')}  {len(trovati):4d} link  {url}\n")
            except Exception:
                pass
            for v in trovati:
                print(v)
        try:
            salva_cookies(ctx)
        except Exception as e:
            print(f"! cookie non salvati: {e}", file=sys.stderr)
        ctx.close()


if __name__ == "__main__":
    main()
