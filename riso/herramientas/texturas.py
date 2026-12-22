"""Genera las texturas de riso/ a partir de los fondos de los cromos.

  python3 texturas.py <fondo_granulado_azul.png> <fondo_brochazos_azul.png> <carpeta de salida>
"""
import sys, pathlib
import numpy as np
from PIL import Image
gran, broch, sal = sys.argv[1:4]; sal = pathlib.Path(sal)
# Franjas de los fondos aprobados, sin reescalar para no perder el grano
def paleta(im, n): return im.convert("RGB").quantize(n, dither=Image.Dither.NONE)
g = Image.open(gran).convert("RGB"); paleta(g.crop((300, 940, 1400, 1440)), 4).save(sal / "granulado.png", optimize=True)
b = Image.open(broch).convert("RGB"); paleta(b.crop((0, 0, 1800, 2520)).resize((900, 1260)).crop((0, 330, 900, 860)), 6).save(sal / "brochazos.png", optimize=True)
# Papel: mota suave que se repite sin costura
r = np.random.default_rng(5); n = 240
def suave(a, k):
    f = np.fft.fft2(a); u = np.fft.fftfreq(n); return np.real(np.fft.ifft2(f * np.exp(-((u[:, None] ** 2 + u ** 2) * k))))
m = suave(r.random((n, n)), 30); m = (m - m.mean()) / m.std(); f = r.normal(size=(n, n))
v = np.clip(m * .9 + f * 2.2, -9, 9)[..., None]
p = np.array([240, 235, 223]) + v
p[r.random((n, n)) > .9988] = [206, 199, 182]
Image.fromarray(p.clip(0, 255).astype(np.uint8)).quantize(24).save(sal / "papel.png", optimize=True)
for x in ("granulado", "brochazos", "papel"): print(x, (sal / f"{x}.png").stat().st_size)
