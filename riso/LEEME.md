# Estilo riso del Diario Puff

La línea de los cromos (papel, tinta azul y negra, granulado) llevada a la app, sobre la estructura de siempre. De momento solo la carga la beta. Es la mezcla que eligió Pedro el 22/12/2026: base de cartel riso con toques de Rio Dulce.

- `riso.css`: todo el estilo. Cuelga de `html.riso` y va encima del CSS de `index.html`. Sin esa clase, la app se ve como antes.
- `riso.js`: el título de la cabecera.
- `granulado.png`: el fondo granulado de la app. No es el del cromo de Claudio, que es solo suyo.
- `sobre.js`, `sobre.css`, `sobre-ovalo.webp`: la apertura del sobre de cromos. El sobre se dibuja en un lienzo y se rasga siguiendo el dedo; el resto (montón de cromos, resumen) está en el bloque SOBRE de `index.html`. Sin estos ficheros sale el sobre de siempre. También los carga la app real (desde el 27/12/2026). Para verla sin gastar el sobre: `/beta/?sobre`.
- `herramientas/`: scripts que generan las fuentes y el granulado.

## Reglas

- **La información se presenta como en la app original**: mismas tablas, mismo orden. El estilo no cambia cómo se lee.
- **Dos letras**: Archivo Black para títulos y números, en cursiva; Archivo para todo lo demás.
- **El efecto fundido** (Puff Fundida, Archivo Black derretida), solo en el título de la cabecera. El resultado de la portada va nítido, en cursiva.
- **El granulado**, solo en la cabecera, el resultado de la portada, la cita, la franja del próximo partido y la previa. Nunca detrás de texto pequeño.
- **Papel y marco negro** en todas las cajas. Nada de cajas con fondo azul entero: se leen mal.
- **El azul** marca lo pequeño: Puff en las tablas, lo seleccionado y los enlaces.
- **Una sola cabecera para toda la app** ("Diario Puff"), baja, y debajo la línea de partidos. No cambia por pestaña.
- **Pegatinas de la portada**: máximo goleador (azul) y máximo asistente (negro) de la jornada. Salen solas de los datos.
- **Sin fotos de jugadores** en la portada ni en Jugadores: para eso está el álbum.
- **Tintas**: azul `#2f66c4`, marino `#1b2a6b`, negro `#121214`, papel `#f0ebdf`, papel claro `#f7f3e8`, arena `#e3b26a`. El rojo `#c8202f` es del Adviento y de lo nuevo.
- **Resultados**: victoria en verde, empate en ocre, derrota en rojo, siempre con su letra.

## Para pasarlo a la app real

`python3 beta/beta.py publicar` lo lleva entero. Si la app real ha cambiado y se niega, hay que copiar de `beta/index.html`: `class="riso"` en `<html>`, el `<link>` a `riso.css`, el `<script>` de `riso.js` y los cambios de `ticker`, `previaHTML`, `artePartido` y `vPortada`. Al cambiar estos ficheros, subir el `?v=` de los dos.
