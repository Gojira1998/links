"""04/12: Kaizer Uchiha ORIGINAL desenhado do zero no Flow do Hub 03 (Nano Banana 2, sem imagem de referencia; prompt em _sprites_novos/kaizer/prompt_original.txt).
So remete aos outros (cabelo, olhos, faixa, nucleo no peito, capa, espadao, chamas), nunca pintar sprite de outro personagem.
Tira o fundo verde, recorta e deixa no tamanho dos outros lutadores (cabe em 360x420).
py -3.11 -X utf8 prep_kaizer_ia.py [_sprites_novos/kaizer/kaizer_orig2.png]"""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

AQUI = os.path.dirname(os.path.abspath(__file__))
src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, "_sprites_novos", "kaizer", "kaizer_orig2.png")
D = os.path.join(AQUI, "img", "ln")

a = np.array(Image.open(src).convert("RGB")).astype(int)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
# o Kaizer nao tem verde nenhum: todo verde (inclusive o preso entre as pernas) e fundo
fundo = (g > 70) & (g > r + 35) & (g > b + 35)
fundo = ndi.binary_dilation(fundo, iterations=1) & (g > r + 25) & (g > b + 25) | fundo
alpha = np.where(fundo, 0, 255).astype(np.uint8)
# tira o vazamento de verde da borda
m = np.maximum(r, b)
g2 = np.where(g > m + 10, np.minimum(g, m + 10), g)
rgba = np.dstack([r, g2, b, alpha]).clip(0, 255).astype(np.uint8)
im = Image.fromarray(rgba, "RGBA")
im = im.crop(im.getbbox())
s = min(360 / im.width, 420 / im.height)
im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
# alpha duro, como os outros sprites pixel
al = np.array(im)[..., 3]; arr = np.array(im); arr[..., 3] = np.where(al > 110, 255, 0); im = Image.fromarray(arr, "RGBA")
im.save(f"{D}/f-kaizer.webp", lossless=True)
big = im.resize((im.width * 2, im.height * 2), Image.NEAREST)
bg = Image.new("RGB", big.size, (60, 22, 18)); bg.paste(big, (0, 0), big); bg.save(f"{D}/_kaizer.jpg", quality=90)
print("ok", im.size)
