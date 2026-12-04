"""03/12 noite: pose parada (quadro 1) e pose de golpe (quadro 4, o soco) de cada lutador, tiradas do luta.png (grade 3x2, fundo verde).
Tudo sai olhando pra DIREITA (vira quem nasceu olhando pra esquerda), na MESMA escala entre as duas poses do mesmo lutador.
Saida: img/ln/f-<id>.webp (parado) e img/ln/a-<id>.webp (golpe). Conferencia: img/ln/_poses.jpg
py -3.11 -X utf8 prep_ln_poses.py"""
import os
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

P = "C:/Negócios JGA/personagens/"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img", "ln")
ROSTER = {"ironman": "vingadores-doomsday/sprites/7-iron-man", "spiderman": "vingadores-doomsday/sprites/11-spider-man",
          "thor": "vingadores-doomsday/sprites/1-thor", "doom": "vingadores-doomsday/sprites/6-doctor-doom",
          "magneto": "vingadores-doomsday/sprites/4-magneto", "goku": "dragon-ball/sprites/1-goku", "vegeta": "dragon-ball/sprites/2-vegeta",
          "naruto": "naruto/sprites/1-naruto-uzumaki", "sasuke": "naruto/sprites/2-sasuke-uchiha", "gojo": "jujutsu-kaisen/sprites/2-satoru-gojo",
          "sukuna": "jujutsu-kaisen/sprites/3-ryomen-sukuna", "seiya": "cavaleiros-do-zodiaco/sprites/1-seiya", "asta": "black-clover/sprites/1-asta",
          "yugi": "yu-gi-oh/sprites/1-yami-yugi", "godzilla": "godzilla/sprites/1-godzilla"}
PARADO_ESQ = {"godzilla", "sukuna"}  # conferido 03/12 noite com zoom no rosto: Sukuna nasce olhando pra esquerda; Homem de Ferro ja nasce olhando pra direita
GOLPE_ESQ = set()  # preencher se a conferencia mostrar golpe virado errado


def bonecos(a, verde):
    """acha os bonecos da folha (blocos grandes), separa em 2 fileiras e devolve [fileira de cima, fileira de baixo] ordenadas da esquerda pra direita"""
    h, w = verde.shape
    m = ndi.binary_opening(~verde, iterations=1)
    lab, n = ndi.label(ndi.binary_closing(m, iterations=4))
    tam = ndi.sum(np.ones_like(lab), lab, range(1, n + 1)); obs = ndi.find_objects(lab)
    figs = [(i + 1, obs[i]) for i in range(n) if tam[i] > h * w * .012]
    meio_y = h / 2
    cima = sorted([f for f in figs if (f[1][0].start + f[1][0].stop) / 2 < meio_y], key=lambda f: f[1][1].start)
    baixo = sorted([f for f in figs if (f[1][0].start + f[1][0].stop) / 2 >= meio_y], key=lambda f: f[1][1].start)
    return m, lab, tam, obs, figs, cima, baixo


def recorta(a, m, lab, tam, obs, figs, alvo):
    li, (sy, sx) = alvo
    fig_ids = {f[0] for f in figs}
    larg = sx.stop - sx.start
    keep = [li]
    for i, o in enumerate(obs):  # efeitos do golpe (teia, garra, pedras) ao lado, na mesma altura, que nao sejam outro boneco
        k = i + 1
        if k == li or k in fig_ids or o is None or tam[i] < 40: continue
        cy, cx = (o[0].start + o[0].stop) / 2, (o[1].start + o[1].stop) / 2
        if sy.start <= cy <= sy.stop - (sy.stop - sy.start) * .12 and sx.start - larg * .5 <= cx <= sx.stop + larg * .5:
            keep.append(k)
    mk = np.isin(lab, keep) & m
    ys, xs = np.where(mk)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    rgba = np.dstack([a[y0:y1, x0:x1], np.where(mk[y0:y1, x0:x1], 255, 0)]).astype(np.uint8)
    cx = xs.mean() - x0; meio = (x1 - x0) / 2
    return Image.fromarray(rgba, "RGBA"), ("dir" if cx < meio else "esq")  # braco esticado puxa a caixa pro lado do golpe


def main():
    folha = []
    for k, pasta in ROSTER.items():
        a = np.asarray(Image.open(P + pasta + "/luta.png").convert("RGB")).astype(int)
        r, g, b = a[..., 0], a[..., 1], a[..., 2]
        verde = (g > 110) & (g - r > 55) & (g - b > 55)
        m, lab, tam, obs, figs, cima, baixo = bonecos(a, verde)
        par, _ = recorta(a, m, lab, tam, obs, figs, cima[0])
        gol, lado = recorta(a, m, lab, tam, obs, figs, baixo[0])
        if k in PARADO_ESQ: par = par.transpose(Image.FLIP_LEFT_RIGHT)
        if (lado == "esq") != (k in GOLPE_ESQ): gol = gol.transpose(Image.FLIP_LEFT_RIGHT)
        s = min(360 / par.width, 420 / par.height)
        par = par.resize((round(par.width * s), round(par.height * s)), Image.LANCZOS)
        gol = gol.resize((round(gol.width * s), round(gol.height * s)), Image.LANCZOS)
        par.save(f"{OUT}/f-{k}.webp", quality=88); gol.save(f"{OUT}/a-{k}.webp", quality=88)
        folha.append((k, par, gol)); print(k, par.size, gol.size, "golpe detectado olhando", lado)
    W = 2 * 230; sh = Image.new("RGB", (5 * W, 3 * 260), (30, 30, 38))
    for i, (k, pa, go) in enumerate(folha):
        x, y = (i % 5) * W, (i // 5) * 260
        for j, im in enumerate((pa, go)):
            t = im.copy(); t.thumbnail((220, 250)); sh.paste(t, (x + j * 230, y + 5), t)
    sh.save(f"{OUT}/_poses.jpg", quality=85)


if __name__ == "__main__":
    main()
