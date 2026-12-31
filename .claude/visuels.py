"""Fabrique les images d'un carrousel (1080 x 1350). Usage : python3 .claude/visuels.py images.json DOSSIER
images.json : {"nom": "saint-valentin", "images": [{"photo": "black-bain", "titre": "...", "texte": "...", "grand": true, "adresse": false, "haut": false}]}
"photo" : un nom du dossier photos/, ou une liste de trois noms pour trois bandes verticales."""
import functools, html, http.server, json, pathlib, sys, threading
from playwright.sync_api import sync_playwright
RACINE = pathlib.Path(__file__).resolve().parent.parent
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=str(RACINE)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{srv.server_port}'
CSS = '''@font-face{font-family:Jost;src:url(/font/jost-latin-wght-normal.woff2);font-weight:100 900}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Jost;color:#fff;background:#111}
.p{position:absolute;inset:0;background-size:cover;background-position:center}.o{position:absolute;inset:0;background:linear-gradient(180deg,#0000 38%,#000000d9 88%)}
.t{position:absolute;left:80px;right:80px;bottom:120px}h1{font-size:118px;line-height:1;font-weight:500;letter-spacing:-2px;text-wrap:balance}h2{font-size:84px;line-height:1.04;font-weight:500;letter-spacing:-1px;text-wrap:balance}p{font-size:42px;line-height:1.3;margin-top:24px;text-wrap:balance}
.s{display:flex;position:absolute;inset:0;gap:10px}.s i{flex:1;background-size:cover;background-position:center}b{display:inline-block;margin-top:34px;font-size:46px;font-weight:600;background:#fff;color:#151515;padding:16px 34px;border-radius:12px}
.haut .t{bottom:auto;top:100px}.haut .o{background:linear-gradient(0deg,#0000 45%,#000000c4 95%)}'''
def page(d):
    ph = d['photo']; e = html.escape; h = 'h1' if d.get('grand') else 'h2'
    for n in (ph if isinstance(ph, list) else [ph]):
        assert (RACINE / 'photos' / f'{n}.jpg').is_file(), f'photo absente : {n}'
    fond = '<div class=s>' + ''.join(f'<i style="background-image:url(/photos/{n}.jpg)"></i>' for n in ph) + '</div>' if isinstance(ph, list) else f'<div class=p style="background-image:url(/photos/{ph}.jpg)"></div>'
    return f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body class="{"haut" if d.get("haut") else ""}">{fond}<div class=o></div><div class=t><{h}>{e(d["titre"])}</{h}><p>{e(d.get("texte", ""))}</p>{"<b>loftcocoonspa.fr</b>" if d.get("adresse") else ""}</div>'
c = json.load(open(sys.argv[1])); dst = pathlib.Path(sys.argv[2]); dst.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    pg = p.chromium.launch().new_page(viewport={'width': 1080, 'height': 1350})
    for i, d in enumerate(c['images'], 1):
        pg.goto(BASE + '/robots.txt'); pg.set_content('<base href="' + BASE + '/">' + page(d), wait_until='networkidle'); pg.evaluate('document.fonts.ready')
        f = dst / f'{c["nom"]}-{i}.jpg'; pg.screenshot(path=str(f), type='jpeg', quality=88); print(f)
