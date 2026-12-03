"""03/12: recorta os retratos (rosto neutro, quadro de cima a esquerda do retrato-dialogo.png) e o corpo inteiro
(pose 1 do luta.png, fundo verde) dos personagens do Legends Nerds pra pagina de links. Saida: img/ln/<id>.webp e img/ln/f-<id>.webp
py -3.11 -X utf8 prep_ln_roster.py"""
import os
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

P = "C:/Negócios JGA/personagens/"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img", "ln"); os.makedirs(OUT, exist_ok=True)
ROSTER = [  # id, pasta, universo
    ("ironman", "vingadores-doomsday/sprites/7-iron-man", "Marvel"), ("spiderman", "vingadores-doomsday/sprites/11-spider-man", "Marvel"),
    ("thor", "vingadores-doomsday/sprites/1-thor", "Marvel"), ("doom", "vingadores-doomsday/sprites/6-doctor-doom", "Marvel"),
    ("hulk", "vingadores-doomsday/sprites/10-hulk", "Marvel"), ("magneto", "vingadores-doomsday/sprites/4-magneto", "Marvel"),
    ("goku", "dragon-ball/sprites/1-goku", "Dragon Ball"), ("vegeta", "dragon-ball/sprites/2-vegeta", "Dragon Ball"),
    ("naruto", "naruto/sprites/1-naruto-uzumaki", "Naruto"), ("sasuke", "naruto/sprites/2-sasuke-uchiha", "Naruto"),
    ("gojo", "jujutsu-kaisen/sprites/2-satoru-gojo", "Jujutsu Kaisen"), ("sukuna", "jujutsu-kaisen/sprites/3-ryomen-sukuna", "Jujutsu Kaisen"),
    ("seiya", "cavaleiros-do-zodiaco/sprites/1-seiya", "Cavaleiros"), ("asta", "black-clover/sprites/1-asta", "Black Clover"),
    ("yugi", "yu-gi-oh/sprites/1-yami-yugi", "Yu-Gi-Oh"), ("godzilla", "godzilla/sprites/1-godzilla", "Godzilla"),
]


def retrato(pasta):
    im = Image.open(P + pasta + "/retrato-dialogo.png").convert("RGB"); a = np.asarray(im).astype(int)
    h, w = a.shape[:2]; q = a[: int(h * .5), : int(w * .5)]
    bg = np.median(np.concatenate([q[:6, :6].reshape(-1, 3), q[:6, -6:].reshape(-1, 3)]), axis=0)
    m = np.abs(q - bg).sum(axis=2) > 60
    if bg.mean() > 200:  # folha clara com moldura: tira a moldura escura tambem
        m &= q.max(axis=2) > 40
    ys = np.where(m.sum(1) > q.shape[1] * .08)[0]; xs = np.where(m.sum(0) > q.shape[0] * .08)[0]
    def run(v):  # maior bloco continuo (para no vao entre os quadros)
        blocos, ini, fim = [], v[0], v[0]
        for t in v[1:]:
            if t - fim > 6: blocos.append((ini, fim)); ini = t
            fim = t
        blocos.append((ini, fim))
        return max(blocos, key=lambda b: b[1] - b[0])
    (x0, x1), (y0, y1) = run(xs), run(ys)
    lado = min(x1 - x0, y1 - y0)
    cx = (x0 + x1) // 2
    ins = int(lado * .07) if bg.mean() > 200 else 0
    box = (cx - lado // 2 + ins, y0 + ins, cx + lado // 2 - ins, y0 + lado - ins)
    return im.crop(box).resize((256, 256), Image.LANCZOS)


def corpo(pasta):
    im = Image.open(P + pasta + "/luta.png").convert("RGB"); a = np.asarray(im).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    verde = (g > 110) & (g - r > 55) & (g - b > 55)
    lab, n = ndi.label(ndi.binary_closing(~verde, iterations=3))
    if not n: return None
    h, w = verde.shape
    tam = ndi.sum(np.ones_like(lab), lab, range(1, n + 1))
    obs = ndi.find_objects(lab)
    cands = [(i, obs[i]) for i in range(n) if tam[i] > h * w * .01 and obs[i][0].start < h * .5 and obs[i][1].start < w * .4]
    if not cands: return None
    i, (sy, sx) = min(cands, key=lambda c: c[1][1].start)
    rgba = np.dstack([a, np.where((lab == i + 1) & ~verde, 255, 0)]).astype(np.uint8)
    out = Image.fromarray(rgba, "RGBA").crop((sx.start, sy.start, sx.stop, sy.stop))
    out.thumbnail((360, 420), Image.LANCZOS)
    return out


folha = Image.new("RGB", (8 * 130, 2 * 130 + 2 * 220), (20, 20, 24))
for k, (i, pasta, u) in enumerate(ROSTER):
    rt = retrato(pasta); rt.save(f"{OUT}/{i}.webp", quality=86)
    folha.paste(rt.resize((128, 128)), ((k % 8) * 130, (k // 8) * 130))
    cp = None if i == "hulk" else corpo(pasta)
    if cp:
        cp.save(f"{OUT}/f-{i}.webp", quality=88)
        t = cp.copy(); t.thumbnail((128, 210))
        folha.paste(t, ((k % 8) * 130, 262 + (k // 8) * 220), t)
    print(i, rt.size, cp.size if cp else "SEM CORPO")
folha.save(os.path.join(OUT, "_folha.jpg"), quality=88)
