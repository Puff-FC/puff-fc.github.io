# Diario Puff (app de Puff FC)

PWA estática del equipo Puff FC (fútbol sala amateur, liga municipal de Moratalaz). Se publica con **GitHub Pages desde `main`**: cada push a `main` sale a producción en un par de minutos, para todo el equipo. No hay build ni dependencias.

Pedro (dueño) habla español: commits, comentarios y textos de la app en español.

## Archivos

| Archivo | Qué es |
|---|---|
| `index.html` | Toda la app: CSS, JS y el Adviento. ~100 KB. **No lo leas entero**: busca la sección con `grep -n '/\* ----------' index.html` y lee solo ese tramo. |
| `datos/actual.js` | Temporada en curso: `generado`, `temporada`, `plantilla`, `liga`, `jugadores`, `cronicas`, `noticias`, `recaps`. Es el archivo que cambia cada jornada. |
| `datos/anterior.js` | Temporada 25/26 (`liga`, `jugadores`). Cerrada: no hace falta leerla salvo para preguntas históricas. |
| `datos/equipos.js` | `cortos`: nombre oficial del equipo → nombre corto que enseña la app. |
| `sw.js` | Service worker: modo sin conexión + OneSignal. |
| `puff.ics` | Calendario de partidos para suscribirse desde el móvil. |
| `cromos/web/*.jpg` | Cromos que usa la app (ficha del jugador). `cromos/*.png` son los originales en grande: la app no los usa. |
| `manifest.webmanifest`, `icons/` | Instalación como app. |

## Formato de los datos

Cada `datos/*.js` es `(window.PUFF_DATOS=window.PUFF_DATOS||{}).<clave>={...};` y lo de dentro de las llaves es JSON válido (comillas dobles, sin comas finales).

Las tablas `liga` y `jugadores` van compactas, una fila por línea:

```
"jugadores":{"campos":["jornada","jugador","jugado","goles",...],"filas":[
  [6,"Travis",1,2,3,0,0,0,0,0,0],
  ...
]}
```

El orden de cada fila es el de `campos`. Al cargar, `index.html` (bloque `const D=` al principio del script principal) las convierte en objetos, así que el resto del código usa `D.actual.liga[i].goles_local` como siempre. El resto de listas (`cronicas`, `noticias`, `recaps`, `plantilla`) son objetos normales, uno por línea.

## Tareas habituales

**Nueva jornada** (Pedro pasa el acta que apunta en el campo, los resultados de la web de la liga y, si hay, la crónica):
1. `datos/actual.js`: resultados en `liga`, una fila por jugador de Puff en `jugadores`, crónica en `cronicas`, y `generado` con la fecha ("30 de noviembre de 2026").
2. `puff.ics`: poner el resultado en el `SUMMARY` del partido de Puff ("Puff FC 8-0 Liatrancas") y actualizar los aplazamientos.
3. Subir la versión de `sw.js` (ver abajo).

**Cromo nuevo**: `cromos/web/<nombre>.jpg` (nombre en minúsculas y sin tildes, ver `cromoArchivo` en `index.html`).

**Adviento** (diciembre 2026): bloque `<!-- ADVIENTO PUFF 2026 -->` al final de `index.html`. Las preguntas están en el array `P` (pregunta, opciones, índice de la correcta, explicación). Las respuestas correctas también están en la tabla `soluciones` de Supabase, que es la que cuenta los aciertos en `#seguimiento`: si cambias una pregunta o su respuesta correcta, avisa a Pedro de que hay que actualizar `soluciones`. Cambiar una casilla ya contestada descuadra las respuestas guardadas.

## Publicar

- **Cada vez que cambie algo que se publica, sube `const V="puff-AAAAMMDD-HHMM"` en `sw.js`** (hora de Madrid). Si no, los móviles con la app instalada siguen con la copia vieja.
- `index.html` y `datos/*.js` se piden siempre a la red primero (ver `sw.js`), así que un cambio de datos se ve al abrir la app.
- Antes de hacer push, comprueba que la app carga: `python3 -m http.server` y abre la página con un viewport de móvil (390×844; la barra de pestañas solo se ve en móvil). Mira que no haya errores en la consola y que se vean las cinco pestañas.
- Agrupa los cambios relacionados en un commit. Pedro suele pedir varios ajustes seguidos: mejor hacerlos todos y publicar una vez.

## Servicios externos

- **Supabase** (proyecto `bdqjyzqnjrfaijxvsjcg`, clave pública en `index.html`): solo para el Adviento. Tablas `respuestas` (la app hace POST a `/rest/v1/respuestas`), `soluciones` (correcta de cada casilla) y `config` (clave de `#seguimiento`), y función `seguimiento(p_clave)` para la vista `#seguimiento`. Todo resumido en `supabase/schema.sql`. Las reglas (p. ej. qué casillas acepta y hasta cuándo, la repesca de Diego) viven en Supabase, no en este repo. Lo que falte en `supabase/schema.sql`, pídeselo a Pedro antes de tocarlo. Nunca pidas ni guardes la clave `service_role`.
- **OneSignal** (app `75b396da-67e2-4355-bea9-851fb3a59902`): avisos push. La app solo inicializa el SDK y pone a cada móvil las etiquetas `jugador` y `tipo` (jugador o aficionado), que sirven para segmentar. Los avisos se mandan desde OneSignal (o su conector): plantillas para lo recurrente (resultado, crónica, Adviento) y texto libre para lo demás.
