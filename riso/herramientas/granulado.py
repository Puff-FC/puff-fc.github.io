"""Genera riso/granulado.png: el fondo granulado de la app (misma técnica que el cromo de Claudio, otro dibujo).

  python3 granulado.py <fichero de salida> [semilla]

Cuatro campos de ruido suave, uno por tinta, deciden qué tinta toca en cada punto. Necesita numpy y pillow.
"""
import sys
import numpy as np
from PIL import Image

W, H = 1200, 640          # se enseña a la mitad (pantallas de 2x)
SEMILLA = int(sys.argv[2]) if len(sys.argv) > 2 else 95
TINTAS = np.array([[247, 243, 232], [47, 102, 196], [27, 42, 107], [227, 178, 106]], np.float32)  # papel, azul, marino, arena
S = 1.25                  # se dibuja más grande y se reduce, para que el grano no quede duro
w, h = int(W * S), int(H * S)


def desenfoca(a, sigma, eje):
    x = np.arange(-3 * sigma, 3 * sigma + 1)
    k = np.exp(-x ** 2 / (2 * sigma ** 2))
    return np.apply_along_axis(lambda f: np.convolve(np.pad(f, len(x) // 2, mode="wrap"), k / k.sum(), "valid"), eje, a)


def campo(n, ancho, alto):
    r = np.random.default_rng(SEMILLA + n).random((h // 6, w // 6))
    f = desenfoca(desenfoca(r, alto, 0), ancho, 1)
    f = (f - f.min()) / (f.max() - f.min())
    im = Image.fromarray((f * 255).astype(np.uint8)).rotate(-7, Image.BICUBIC)
    im = im.crop((int(im.width * .12), int(im.height * .16), int(im.width * .88), int(im.height * .84)))  # sin las esquinas que deja el giro
    return np.asarray(im.resize((w, h), Image.BICUBIC), np.float32) / 255


p = np.stack([campo(1, 17, 5) ** 1.2 * 1.12, campo(2, 19, 6) ** 1.4 * 1.34, campo(3, 14, 6) ** 2 * 1.15, campo(4, 16, 5) ** 3 * 1.3], -1) ** 4 + 1e-7
p /= p.sum(-1, keepdims=True)
azar = np.random.default_rng(SEMILLA).random((h, w, 1), np.float32)
im = Image.fromarray(TINTAS[np.clip((azar > np.cumsum(p, -1)).sum(-1), 0, 3)].astype(np.uint8))
# paleta fija (las tintas y sus mezclas a medias), para que no se pierda la arena al reducir colores
mezclas = [(TINTAS[i] + TINTAS[j]) / 2 for i in range(4) for j in range(i, 4)]
pal = Image.new("P", (1, 1))
pal.putpalette(np.array(mezclas + [TINTAS[0]] * (256 - len(mezclas))).astype(np.uint8).tobytes())
im.resize((W, H), Image.LANCZOS).quantize(palette=pal, dither=Image.Dither.NONE).save(sys.argv[1], optimize=True)
