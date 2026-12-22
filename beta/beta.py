"""Beta del Diario Puff.

  python3 beta/beta.py crear     Copia la app real (index.html) a beta/index.html.
  python3 beta/beta.py publicar  Pasa beta/index.html a la app real.

La beta es la misma app con estos cambios, que el script pone y quita solo:
  - Bloque BETA al principio de <head>: franja "BETA", sin indexar en buscadores,
    memoria del móvil separada (prefijo "beta:") y respuestas del Adviento sin enviar.
  - Sin avisos, sin modo sin conexión y sin aviso de instalar (enMarco = true).
  - Rutas a cromos/ con ../ delante. Iconos propios naranjas (beta/icons/).
  - Título "Diario Puff · Beta" y nombre "Puff Beta" en la pantalla de inicio.

"publicar" se niega si la app real ha cambiado desde que se creó la beta
(por ejemplo, una jornada nueva), para no machacar esos datos.
"""
import hashlib, pathlib, re, sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
REAL, BETA = RAIZ / "index.html", RAIZ / "beta" / "index.html"

BLOQUE = """<!--BETA base={base}-->
<meta name="robots" content="noindex">
<style>#beta-franja{position:fixed;left:0;right:0;bottom:0;z-index:99999;background:#e8590c;color:#fff;font:600 12px/1 system-ui,sans-serif;text-align:center;padding:6px 0 calc(6px + env(safe-area-inset-bottom));letter-spacing:.04em;pointer-events:none}@media (max-width:860px){.tabbar{transform:translateY(-24px)}}</style>
<script>
window.PUFF_BETA=true;
/* Memoria del móvil aparte: lo que hagas aquí no toca la app real */
(function(){try{const S=Storage.prototype,g=S.getItem,s=S.setItem,r=S.removeItem,p=k=>"beta:"+k;
S.getItem=function(k){return this===window.localStorage?g.call(this,p(k)):g.call(this,k)};
S.setItem=function(k,v){return this===window.localStorage?s.call(this,p(k),v):s.call(this,k,v)};
S.removeItem=function(k){return this===window.localStorage?r.call(this,p(k)):r.call(this,k)};}catch(e){}})();
/* Nada se escribe en la base de datos (respuestas del Adviento). Leer sí. */
(function(){const f=window.fetch;window.fetch=function(u,o){const url=String(u&&u.url||u),m=(o&&o.method||"GET").toUpperCase();
if(url.includes("supabase.co")&&m!=="GET"&&!url.includes("/rpc/seguimiento")){console.info("beta: envío bloqueado",url);return Promise.resolve(new Response(null,{status:201}))}
return f.apply(this,arguments)}})();
document.addEventListener("DOMContentLoaded",()=>{const d=document.createElement("div");d.id="beta-franja";d.textContent="BETA · esto no lo ve el equipo";document.body.appendChild(d)});
</script>
<!--/BETA-->
"""

# (texto en la app real, texto en la beta)
CAMBIOS = [
    ('const enMarco=(', 'const enMarco=window.PUFF_BETA||('),
    ('"cromos/', '"../cromos/'),
    ('content="Puff FC">', 'content="Puff Beta">'),
    ('<title>Diario Puff</title>', '<title>Diario Puff · Beta</title>'),
]

huella = lambda t: hashlib.sha256(t.encode()).hexdigest()[:12]


def crear():
    real = REAL.read_text(encoding="utf-8")
    assert "<!--BETA" not in real and "../cromos/" not in real and "Puff Beta" not in real, "La app real ya tiene marcas de beta"
    t = real
    for a, b in CAMBIOS:
        assert a in t, f"No encuentro {a!r} en la app real: hay que revisar beta.py"
        t = t.replace(a, b)
    t = t.replace("<head>\n", "<head>\n" + BLOQUE.replace("{base}", huella(real)), 1)
    BETA.write_text(t, encoding="utf-8")
    assert quitar(t)[0] == real, "La vuelta atrás no deja la app igual"
    print("Beta creada a partir de la app real.")


def quitar(t):
    m = re.search(r"<!--BETA base=(\w+)-->\n.*?<!--/BETA-->\n", t, re.S)
    assert m, "beta/index.html no tiene el bloque BETA"
    t = t[: m.start()] + t[m.end():]
    for a, b in CAMBIOS:
        t = t.replace(b, a)
    return t, m.group(1)


def publicar():
    real = REAL.read_text(encoding="utf-8")
    nuevo, base = quitar(BETA.read_text(encoding="utf-8"))
    if huella(real) != base:
        sys.exit("La app real ha cambiado desde que se creó la beta. Hay que pasar el cambio a mano "
                 "(o volver a crear la beta y rehacerlo).")
    REAL.write_text(nuevo, encoding="utf-8")
    crear()  # la beta queda al día con la app real
    print("Publicado en la app real. Recuerda cambiar la versión V en sw.js.")


if __name__ == "__main__":
    {"crear": crear, "publicar": publicar}[sys.argv[1] if len(sys.argv) > 1 else ""]()
