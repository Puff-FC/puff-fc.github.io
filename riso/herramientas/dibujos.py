"""Genera los dibujos SVG de riso/: cancha, pizarra táctica, esquinas del marco y patrón PUFF.

  python3 dibujos.py <carpeta riso>   (usa puff-fundida.woff2 de esa carpeta)
"""
import sys, pathlib, random, math
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
R = pathlib.Path(sys.argv[1]); TINTA, AZUL, CREMA, ROJO = "#121214", "#2f66c4", "#f0ebdf", "#c8202f"
def svg(n, w, h, c, extra=""): (R / n).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"{extra}>{c}</svg>')

# Cancha tumbada, como el reverso de los cromos
svg("cancha.svg", 720, 400, f'<g fill="none" stroke="{TINTA}" stroke-width="3"><rect x="16" y="16" width="688" height="368"/><path d="M360 16V384"/><circle cx="360" cy="200" r="78"/>'
    '<path d="M16 88A112 112 0 0 1 16 312M704 88A112 112 0 0 0 704 312"/><path d="M16 160H5V240H16M704 160H715V240H704"/></g>', ' preserveAspectRatio="xMidYMid slice"')

def pizarra(n, tinta, azul, semilla, w=900, h=300, cuantas=20):
    r = random.Random(semilla); o = [f'<defs><marker id="f" markerWidth="9" markerHeight="9" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8" fill="none" stroke="{tinta}" stroke-width="1.4"/></marker></defs>']
    for i in range(cuantas):
        x = 20 + (w - 40) * (i + r.random()) / cuantas; y = r.uniform(18, h - 18); a = r.uniform(0, 6.28); l = r.uniform(70, 190)
        x2, y2 = min(w - 10, max(10, x + math.cos(a) * l)), min(h - 10, max(10, y + math.sin(a) * l))
        d = ' stroke-dasharray="4 5"' if r.random() < .35 else ""
        o.append(f'<path d="M{x:.0f} {y:.0f}L{x2:.0f} {y2:.0f}" stroke="{tinta}" stroke-width="1.6"{d} marker-end="url(#f)"/>')
        c = azul if r.random() < .45 else tinta; f = "none" if r.random() < .3 else c
        o.append(f'<rect x="{x-9:.0f}" y="{y-9:.0f}" width="18" height="18" fill="{f}" stroke="{c}" stroke-width="1.8"/>')
    svg(n, w, h, "".join(o), ' preserveAspectRatio="xMidYMid slice"')
pizarra("pizarra.svg", TINTA, AZUL, 21); pizarra("pizarra-clara.svg", CREMA, "#5b8fe8", 8)

for n, d in {"no": "M2 2L20 8L8 20Z", "ne": "M20 2L2 8L14 20Z", "so": "M2 20L20 14L8 2Z", "se": "M20 20L2 14L14 2Z"}.items():
    svg(f"esq-{n}.svg", 22, 22, f'<path d="{d}" fill="none" stroke="{TINTA}" stroke-width="1.4"/>')

f = TTFont(R / "puff-fundida.woff2"); gs = f.getGlyphSet(); em = f["head"].unitsPerEm
ALT = {k: v for l in f["GSUB"].table.LookupList.Lookup for t in l.SubTable if hasattr(t, "mapping") for k, v in t.mapping.items()}
def fila(y, desp, k, **at):
    x, ps = desp, []
    for g in ["P", "U", "F", ALT["F"]]:
        p = SVGPathPen(gs, lambda v: f"{v:.1f}"); gs[g].draw(TransformPen(p, (k, 0, 0, -k, x, y))); ps.append(p.getCommands()); x += gs[g].width * k
    return x - desp, '<path d="%s" %s/>' % ("".join(ps), " ".join(f'{a.replace("_", "-")}="{v}"' for a, v in at.items()))
def patron(n, a, b):
    k = 40 / em; an, _ = fila(0, 0, k); T = round(an + 13); o = ""
    for i, at in enumerate((a, b)):
        for d in ((0, T) if i == 0 else (-T / 2, T / 2)): o += fila(34 + i * 40, d + 4, k, **at)[1]
    svg(n, T, 80, o)
patron("patron.svg", dict(fill=AZUL), dict(fill=TINTA))
patron("patron-crema.svg", dict(fill=CREMA), dict(fill="none", stroke=CREMA, stroke_width=1.1))
