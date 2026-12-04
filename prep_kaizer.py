"""03/12 noite: Kaizer Uchiha montado com pedacos dos nossos sprites (mesmo estilo de pixel).
Corpo e cabelo saiyajin do Goku (gi preto, detalhes vermelho Uchiha), Sharingan, reator do Homem de Ferro,
capa do Thor, espada do Asta nas costas e a faixa do Gojo na testa. Saida: img/ln/f-kaizer.webp + _kaizer.jpg (conferencia)
py -3.11 -X utf8 prep_kaizer.py"""
import os
import colorsys
import numpy as np
from PIL import Image

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img", "ln")
ld = lambda k: Image.open(f"{D}/f-{k}.webp").convert("RGBA")
goku, thor, asta, iron = ld("goku"), ld("thor"), ld("asta"), ld("ironman")
PX, PY = 160, 10                     # deslocamento do Goku dentro da tela nova
W, H = goku.width + PX + 30, goku.height + PY
tela = Image.new("RGBA", (W, H), (0, 0, 0, 0))


def so(im, cond):
    a = np.array(im).copy()
    a[..., 3] = np.where(cond(a.astype(int)) & (a[..., 3] > 0), a[..., 3], 0)
    return Image.fromarray(a, "RGBA")


# 1) espada do Asta nas costas (cabo sobre o ombro de tras, lamina descendo pra esquerda)
esp = asta.crop((0, 222, 172, 412))
esp = so(esp, lambda a: (abs(a[..., 0] - a[..., 1]) < 30) & (abs(a[..., 1] - a[..., 2]) < 30) & (a[..., 0] < 170))
# 2) capa do Thor (so o vermelho do lado de tras, sem as munhequeiras)
def capa_ok(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    ys, xs = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    verm = (r > 90) & (r > g * 1.8) & (r > b * 1.6)
    pulso = (xs > 95) & (ys > 175) & (ys < 230)
    m = verm & (xs < 150) & (ys > 92) & ~pulso
    from scipy import ndimage as ndi
    return ndi.binary_dilation(m, iterations=1) & (a[..., 3] > 0)
capa = so(thor.crop((0, 0, 160, 380)), capa_ok)
capa = capa.resize((int(capa.width * .95), int(capa.height * .95)), Image.NEAREST)
tela.alpha_composite(capa, (PX - 78, PY + 40))
tela.alpha_composite(esp, (PX + 26 - 165, PY + 246 - 30))

# 3) corpo do Goku recolorido: gi laranja vira preto, azul vira vermelho Uchiha
g = np.array(goku).astype(float)
rgb = g[..., :3] / 255
out = g.copy()
for y in range(g.shape[0]):
    for x in range(g.shape[1]):
        if g[y, x, 3] == 0: continue
        h, l, s = colorsys.rgb_to_hls(*rgb[y, x])
        R, G, B = g[y, x, :3]
        if s > .35 and (h < .12 or h > .95) and l > .2 and G < R * .66 and B < R * .3:   # laranja do gi (pele tem G alto)
            v = .05 + l * .26
            out[y, x, :3] = [v * 255 * 1.05, v * 255 * .92, v * 255 * 1.12]
        elif s > .3 and .55 < h < .72:                               # azul (camisa, faixa, pulso, bota)
            r2, g2, b2 = colorsys.hls_to_rgb(.995, min(.62, l * 1.05), .85)
            out[y, x, :3] = [r2 * 255, g2 * 255, b2 * 255]
corpo = Image.fromarray(out.clip(0, 255).astype(np.uint8), "RGBA")
cp = np.array(corpo)
# Sharingan: branco do olho vira vermelho com pupila preta
ey = cp[84:102, 95:122]
bran = (ey[..., 0] > 170) & (ey[..., 1] > 170) & (ey[..., 2] > 170)
ys, xs = np.where(bran)
if len(ys):
    ey[bran, :3] = [215, 20, 30]
    cy, cx = int(ys.mean()), int(xs.mean())
    ey[cy - 1:cy + 2, cx - 1:cx + 2, :3] = [10, 5, 5]
cp[84:102, 95:122] = ey
corpo = Image.fromarray(cp, "RGBA")
tela.alpha_composite(corpo, (PX, PY))

# 4) reator do Homem de Ferro no peito (redesenhado no pixel, com brilho azul)
rt = np.zeros((21, 21, 4), np.uint8)
for y in range(21):
    for x in range(21):
        d = ((y - 10) ** 2 + (x - 10) ** 2) ** .5
        if d <= 10: rt[y, x] = (20, 22, 30, 255)
        if d <= 8.6: rt[y, x] = (70, 190, 255, 255)
        if d <= 6.5: rt[y, x] = (170, 235, 255, 255)
        if d <= 4: rt[y, x] = (255, 255, 255, 255)
tela.alpha_composite(Image.fromarray(rt, "RGBA"), (PX + 94, PY + 146))

# 5) faixa do Gojo na testa, com as pontas voando pra tras
from PIL import ImageDraw
fx = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(fx)
o = lambda pts: [(PX + x, PY + y) for x, y in pts]
d.polygon(o([(74, 70), (126, 78), (127, 86), (73, 79)]), fill=(242, 242, 248, 255), outline=(14, 12, 18, 255))
d.polygon(o([(76, 71), (40, 62), (20, 70), (44, 72), (74, 78)]), fill=(232, 232, 240, 255), outline=(14, 12, 18, 255))
d.polygon(o([(75, 76), (46, 84), (26, 96), (50, 90), (74, 80)]), fill=(214, 216, 228, 255), outline=(14, 12, 18, 255))
d.line(o([(76, 82), (124, 84)]), fill=(178, 180, 196, 255))
tela.alpha_composite(fx)

bb = tela.getbbox(); tela = tela.crop(bb)
s = min(360 / tela.width, 420 / tela.height); tela = tela.resize((round(tela.width * s), round(tela.height * s)), Image.NEAREST)
tela.save(f"{D}/f-kaizer.webp", lossless=True)
big = tela.resize((tela.width * 2, tela.height * 2), Image.NEAREST)
bg = Image.new("RGB", big.size, (60, 22, 18)); bg.paste(big, (0, 0), big); bg.save(f"{D}/_kaizer.jpg", quality=90)
print("ok", tela.size)
