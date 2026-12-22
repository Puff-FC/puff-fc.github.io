"""Genera las fuentes de riso/ a partir de Archivo Black, Courier Prime (cromos) y Archivo (texto).

  python3 fuentes.py <carpeta con ArchivoBlack-Regular.ttf y CourierPrime-Bold.ttf> <carpeta de salida>

"Puff Fundida" es Archivo Black con los contornos derretidos, como el PUFF de los cromos. Cada letra
tiene dos versiones y la fuente las alterna sola (calt), para que las dos F de PUFF no salgan iguales.
Archivo Black y Courier Prime tienen licencia OFL. Necesita fonttools y brotli.
"""
import math, random, sys, pathlib
from fontTools.ttLib import TTFont
from fontTools import subset
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString

ENT, SAL = map(pathlib.Path, sys.argv[1:3])
TXT = ("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789ÁÉÍÓÚÜÑÇáéíóúüñç"
       " .,:;-–—+/()[]'\"«»¡!¿?ºª%&·…×’“”<>=#*")


def recorta(f, txt=TXT):
    o = subset.Options(); o.layout_features = ["kern", "mark", "ccmp"]; o.name_IDs = ["*"]; o.notdef_outline = True
    s = subset.Subsetter(o); s.populate(text=txt); s.subset(f); return f


def guarda(f, nombre):
    f.flavor = "woff2"; f.save(SAL / nombre); print(nombre, (SAL / nombre).stat().st_size)


class Ruido:
    """Ruido suave en 2D: suma de ondas con dirección y fase al azar."""
    def __init__(s, semilla, escala):
        r = random.Random(semilla)
        s.o = [(math.cos(a) * k, math.sin(a) * k, r.uniform(0, 6.28), 1 / (i % 3 + 1))
               for i in range(9) for a in [r.uniform(0, 6.28)] for k in [6.28 / escala * (1 + i % 3 * .9)]]
        s.n = sum(w for *_, w in s.o) ** .5
    def __call__(s, x, y):
        return sum(w * math.sin(x * a + y * b + f) for a, b, f, w in s.o) / s.n


def aplana(gs, nombre, paso):
    p = DecomposingRecordingPen(gs); gs[nombre].draw(p)
    cs, act = [], None
    for op, a in p.value:
        if op == "moveTo": act = [a[0]]
        elif op == "lineTo": act.append(("L", a[0]))
        elif op == "qCurveTo":
            pts = list(a)
            if pts[-1] is None: continue
            for i, c in enumerate(pts[:-1]):
                fin = pts[-1] if i == len(pts) - 2 else ((c[0] + pts[i + 1][0]) / 2, (c[1] + pts[i + 1][1]) / 2)
                act.append(("Q", c, fin))
        elif op in ("closePath", "endPath"): cs.append(act)
    out = []
    for c in cs:
        pts, u = [], c[0]
        for t in c[1:] + [("L", c[0])]:
            fin = t[-1]; n = max(1, round(math.dist(u, fin) / paso))
            for i in range(n):
                k = i / n
                if t[0] == "L": pts.append((u[0] + (fin[0] - u[0]) * k, u[1] + (fin[1] - u[1]) * k))
                else: pts.append(tuple((1 - k) ** 2 * u[d] + 2 * k * (1 - k) * t[1][d] + k * k * fin[d] for d in (0, 1)))
            u = fin
        out.append(pts)
    return out


def fundida():
    f = recorta(TTFont(ENT / "ArchivoBlack-Regular.ttf")); em = f["head"].unitsPerEm
    gs = f.getGlyphSet(); orden = f.getGlyphOrder(); nuevos, pares = {}, []
    amp, paso = em * .017, em * .034
    for n, g in enumerate(orden):
        cont = aplana(gs, g, paso)
        for v in (0, 1):
            rx, ry = Ruido(n * 2 + v + 11, em * .42), Ruido(n * 2 + v + 977, em * .42)
            pen = TTGlyphPen(None)
            for c in cont:
                q = [(x + amp * rx(x, y), y + amp * ry(x, y)) for x, y in c]
                if len(q) < 3: continue
                pen.qCurveTo(*[(round(x), round(y)) for x, y in q], None); pen.closePath()  # todos fuera de curva: contorno blando
            nuevos[g if v == 0 else g + ".b"] = pen.glyph()
        if cont and g != ".notdef": pares.append(g)
    ancho = dict(f["hmtx"].metrics)
    f.setGlyphOrder(orden + [g + ".b" for g in orden])
    for g, gl in nuevos.items():
        f["glyf"][g] = gl; gl.recalcBounds(f["glyf"]); f["hmtx"][g] = (ancho[g.removesuffix(".b")][0], getattr(gl, "xMin", 0) or 0)
    for t in ("GPOS", "GDEF", "GSUB", "fpgm", "prep", "cvt ", "gasp", "DSIG"):
        if t in f: del f[t]
    f["maxp"].numGlyphs = len(f.getGlyphOrder())
    a = " ".join(pares); b = " ".join(g + ".b" for g in pares)
    addOpenTypeFeaturesFromString(f, f"languagesystem DFLT dflt; languagesystem latn dflt; feature calt {{ sub [{a}] [{a}]' by [{b}]; }} calt;")
    for r in f["name"].names:
        if r.nameID in (1, 3, 4, 6, 16): r.string = "PuffFundida" if r.nameID == 6 else "Puff Fundida"
    guarda(f, "puff-fundida.woff2")


SAL.mkdir(parents=True, exist_ok=True)
fundida()
guarda(recorta(TTFont(ENT / "ArchivoBlack-Regular.ttf")), "archivo-black.woff2")
guarda(recorta(TTFont(ENT / "CourierPrime-Bold.ttf"), TXT + "‹›↻✕×▲▼◆★●○"), "courier-prime.woff2")
