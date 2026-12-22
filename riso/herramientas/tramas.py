"""Genera riso/jugadores/<nombre>.png: la foto de cada jugador en trama azul y negra, para la portada.

  python3 tramas.py <carpeta cromos/> <carpeta de salida> [nombre ...]

Sale del cromo clásico (cromos/<nombre>.png, 900 x 1260). El nombre va en minúsculas y sin tildes. Sin nombres, los hace todos.
Un jugador sin foto no rompe nada: la portada sale solo con el resultado. Necesita numpy y pillow.
"""
import pathlib, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

ENT, SAL = map(pathlib.Path, sys.argv[1:3])
W, H, CELDA = 760, 908, 6.4
PAPEL, AZUL, NEGRO = np.array([247, 243, 232]), np.array([47, 102, 196]), np.array([18, 18, 20])
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)


def trama(d, grados):
    a = np.deg2rad(grados)
    u, v = (xx * np.cos(a) + yy * np.sin(a)) / CELDA, (-xx * np.sin(a) + yy * np.cos(a)) / CELDA
    r = np.hypot(u - np.floor(u) - .5, v - np.floor(v) - .5)
    return np.clip((np.sqrt(np.clip(d, 0, 1) / np.pi) - r) * CELDA * .9 + .5, 0, 1)[..., None]


def retrato(ruta):
    cromo = Image.open(ruta)
    im = cromo.convert("RGB").crop((102, 110, 800, 988))
    # la esquina "PUFF FC" del cromo se tapa con el otro lado de la foto
    esquina = Image.new("L", im.size, 0)
    ImageDraw.Draw(esquina).polygon([(0, 0), (330, 0), (0, 318)], fill=255)
    im.paste(im.transpose(Image.FLIP_LEFT_RIGHT), (0, 0), esquina.filter(ImageFilter.GaussianBlur(10)))
    filas = np.asarray(cromo.convert("L"), np.float32)[90:200, 420:700].mean(1)
    oscuras = np.flatnonzero(filas < 90)
    y0 = max(110, (90 + oscuras[-1] if len(oscuras) else 110) + 10)
    alto = 850 - y0
    ancho = alto * 620 / 740
    g = im.convert("L").crop((round(350 - ancho / 2), y0 - 110, round(350 + ancho / 2), 740)).resize((W, H), Image.LANCZOS)
    g = ImageOps.autocontrast(g, cutoff=1).filter(ImageFilter.GaussianBlur(1.4))
    return 1 - np.asarray(g, np.float32) / 255


SAL.mkdir(parents=True, exist_ok=True)
for n in sys.argv[3:] or sorted(p.stem for p in ENT.glob("*.png")):
    osc = retrato(ENT / f"{n}.png")
    a, k = trama(np.clip((osc - .06) / .8, 0, 1) ** .9, 15), trama(np.clip((osc - .5) / .42, 0, 1) ** 1.1, 75)
    im = PAPEL * (1 - a) + AZUL * a
    im = im * (1 - k) + NEGRO * k
    Image.fromarray(im.astype(np.uint8)).quantize(12, dither=Image.Dither.NONE).save(SAL / f"{n}.png", optimize=True)
    print(n)
