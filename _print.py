"""Prints 390x844 das 5 paginas + prancha. py -3.11 -X utf8 _print.py [slug...]  (arquivo de conferencia, nao vai pro site)"""
import os, sys, pathlib
from playwright.sync_api import sync_playwright
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("SHOTS", os.path.join(D, "_shots"))
os.makedirs(OUT, exist_ok=True)
SL = sys.argv[1:] or ["legendsnerdsbr", "legendsnerds", "psicovibes", "joaoagents", "joaoagentsbr"]
with sync_playwright() as p:
    b = p.chromium.launch()
    for s in SL:
        pg = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
        erros = []
        pg.on("pageerror", lambda e: erros.append("JS " + str(e)))
        pg.on("requestfailed", lambda r: erros.append(r.url))
        pg.on("response", lambda r: erros.append(f"{r.status} {r.url}") if r.status >= 400 else None)
        pg.goto(pathlib.Path(D, s, "index.html").as_uri()); pg.wait_for_timeout(3000)
        pg.screenshot(path=os.path.join(OUT, f"{s}.png"))
        pg.screenshot(path=os.path.join(OUT, f"{s}_full.png"), full_page=True)
        info = pg.evaluate("() => { const h=document.querySelector('h1'); return {h1w:h.scrollWidth, cw:h.parentNode.clientWidth, fs:getComputedStyle(h).fontSize, docw:document.documentElement.scrollWidth, doch:document.documentElement.scrollHeight} }")
        print(s, info, "ERROS:", erros[:6], flush=True)
        pg.close()
    b.close()
fs = [Image.open(os.path.join(OUT, f"{s}.png")) for s in SL]
W = sum(i.width for i in fs) + 40 * (len(fs) + 1); H = max(i.height for i in fs) + 80
pr = Image.new("RGB", (W, H), (24, 24, 28)); x = 40
for i in fs: pr.paste(i, (x, 40)); x += i.width + 40
pr.save(os.path.join(D, "_prancha.png")); print("prancha ok", pr.size)
