"""Prepara as imagens das paginas de links (corta, recolore, recorta fundo, comprime em webp). py -3.11 -X utf8 prep_img.py
Fontes: kit-contas-02-12/links-arte (geradas no Creative Hub 4) e 5-estilos (carrosseis 02 e 03)."""
import colorsys, os
import numpy as np
from PIL import Image, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); IMG = os.path.join(D, "img")
ART = os.path.join(D, "..", "kit-contas-02-12", "links-arte")
EST = os.path.join(D, "..", "kit-contas-02-12", "5-estilos")


def salva(im, nome, q=72, maxkb=160):
    p = os.path.join(IMG, nome)
    while True:
        im.save(p, "WEBP", quality=q, method=6)
        kb = os.path.getsize(p) / 1024
        if kb <= maxkb or q <= 40: break
        q -= 6
    print(f"{nome:24s} {im.size} {kb:.0f} KB q{q}")


def fundo916(src, nome, w=1080, maxkb=170):
    im = Image.open(src).convert("RGB")
    h = int(w * 16 / 9)
    r = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    l, t = (im.width - w) // 2, (im.height - h) // 2
    salva(im.crop((l, t, l + w, t + h)), nome, 66, maxkb)


def recolor_ln(im):
    """laranja -> ciano, vermelho -> violeta (mantem navy e branco)."""
    a = np.asarray(im.convert("RGBA")).astype(np.float32) / 255
    rgb = a[..., :3]; mx = rgb.max(-1); mn = rgb.min(-1); d = mx - mn + 1e-6
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
    s = np.where(mx > 0, d / (mx + 1e-6), 0); v = mx
    quente = (s > .28) & ((h < 60) | (h > 320))
    laranja = quente & (h >= 15) & (h < 60)
    h2 = h.copy()
    h2[laranja] = 190 + (h[laranja] - 15) * .3
    verm = quente & ~laranja
    h2[verm] = 262
    hh = (h2 / 60) % 6; c = v * s; x = c * (1 - np.abs(hh % 2 - 1)); m = v - c
    z = np.zeros_like(c)
    sel = [(hh < 1, (c, x, z)), ((hh >= 1) & (hh < 2), (x, c, z)), ((hh >= 2) & (hh < 3), (z, c, x)),
           ((hh >= 3) & (hh < 4), (z, x, c)), ((hh >= 4) & (hh < 5), (x, z, c)), (hh >= 5, (c, z, x))]
    out = np.zeros_like(rgb)
    for msk, (R, G, B) in sel:
        out[..., 0] = np.where(msk, R + m, out[..., 0]); out[..., 1] = np.where(msk, G + m, out[..., 1]); out[..., 2] = np.where(msk, B + m, out[..., 2])
    a2 = a.copy(); a2[..., :3] = np.where(quente[..., None], out, rgb)
    return Image.fromarray((a2 * 255).clip(0, 255).astype(np.uint8), "RGBA")


def hue_rot(im, deg):
    """gira o matiz de todos os pixels (objetos recortados, sem navy)."""
    a = im.getchannel("A") if im.mode == "RGBA" else None
    h, s_, v = im.convert("RGB").convert("HSV").split()
    h = h.point(lambda x: (x + round(deg / 360 * 255)) % 256)
    out = Image.merge("HSV", (h, s_, v)).convert("RGB")
    if a: out.putalpha(a)
    return out


def avatar_ln():
    src = os.path.join(ART, "ln-mascote.png")
    if not os.path.exists(src): return
    im = Image.open(src).convert("RGBA")
    # badge centrado ~ (1024,1024) raio ~ 760 com o anel laranja; corta um pouco por dentro do anel
    c, R = 1024, 735
    im = im.crop((c - R, c - R, c + R, c + R)).resize((480, 480), Image.LANCZOS)
    salva(im.convert("RGB"), "ln-av-pt.webp", 82, 60)
    salva(recolor_ln(im).convert("RGB"), "ln-av-en.webp", 82, 60)


def objetos_ln():
    src = os.path.join(ART, "ln-objs.png")
    if not os.path.exists(src): return
    from rembg import remove
    im = Image.open(src).convert("RGB"); W, H = im.size
    nomes = {(0, 0): "card", (1, 0): "d20", (0, 1): "pad", (1, 1): "cristal"}
    for (qx, qy), n in nomes.items():
        q = im.crop((qx * W // 2, qy * H // 2, (qx + 1) * W // 2, (qy + 1) * H // 2))
        cut = remove(q)
        bb = cut.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox()
        if bb: cut = cut.crop(bb)
        cut.thumbnail((300, 300), Image.LANCZOS)
        salva(cut, f"ln-o-{n}.webp", 80, 45)
        rot = {"card": 165, "d20": 265, "cristal": 165}
        if n in rot: salva(hue_rot(cut, rot[n]), f"ln-o-{n}-en.webp", 80, 45)


def psico():
    v2 = os.path.join(EST, "02-psicovibes", "v2", "arte")
    tex = Image.open(os.path.join(v2, "tex-a.png")).convert("RGB"); tex.thumbnail((900, 900))
    salva(tex, "pv-tex.webp", 70, 90)
    for a, n, w in (("ob2.png", "pv-rosa.webp", 260), ("ob1.png", "pv-petalas.webp", 280), ("ob3.png", "pv-cel.webp", 260)):
        im = Image.open(os.path.join(v2, a)).convert("RGBA"); im.thumbnail((w, w), Image.LANCZOS)
        salva(im, n, 80, 40)
    bg = os.path.join(ART, "pv-bg.png")
    fundo916(bg if os.path.exists(bg) else os.path.join(v2, "tex-a.png"), "pv-bg.webp")


def agents():
    tex = Image.open(os.path.join(EST, "03-joao-agents", "arte", "hub-tex.png")).convert("RGB"); tex.thumbnail((900, 900))
    salva(tex, "jabr-tex.webp", 70, 90)
    for a, n in (("ja-bg.png", "ja-bg.webp"), ("jabr-bg.png", "jabr-bg.webp"), ("ln-bg-pt.png", "ln-bg-pt.webp"), ("ln-bg-en.png", "ln-bg-en.webp")):
        p = os.path.join(ART, a)
        if os.path.exists(p): fundo916(p, n)
    av = os.path.join(ART, "jabr-av2.png")
    if os.path.exists(av):
        im = Image.open(av).convert("RGB")  # recorte no rosto + gola (cabeca ~ y 950 em 2048)
        cx, cy, h = 1024, 1060, 700
        im = im.crop((cx - h, cy - h, cx + h, cy + h)).resize((480, 480), Image.LANCZOS)
        salva(im, "jabr-av.webp", 82, 60)


if __name__ == "__main__":
    import sys
    so = sys.argv[1:]
    for f in (avatar_ln, objetos_ln, psico, agents):
        if not so or f.__name__ in so: f()
