# Estilo riso del Diario Puff

La línea de los cromos (papel, tinta azul y negra, granulado) llevada a la app, sobre la estructura de siempre. De momento solo la carga la beta. Es la mezcla que eligió Pedro el 22/12/2026: base de cartel riso con toques de Rio Dulce.

- `riso.css`: todo el estilo. Cuelga de `html.riso` y va encima del CSS de `index.html`. Sin esa clase, la app se ve como antes.
- `riso.js`: el título de cabecera de cada pestaña.
- `granulado.png`: el fondo granulado de la app. No es el del cromo de Claudio, que es solo suyo.
- `jugadores/`: la foto de cada jugador en trama, para la portada.
- `herramientas/`: scripts que generan las fuentes, el granulado y las tramas.

## Reglas

- **La información se presenta como en la app original**: mismas tablas, mismo orden. El estilo no cambia cómo se lee.
- **Dos letras**: Archivo Black para títulos y números, en cursiva; Archivo para todo lo demás.
- **El efecto fundido** (Puff Fundida, Archivo Black derretida), solo en el título de la pestaña y en el resultado de la portada.
- **El granulado**, solo en la cabecera, la cita, la franja del próximo partido y la previa. Nunca detrás de texto pequeño.
- **Papel y marco negro** en todas las cajas. Nada de cajas con fondo azul entero: se leen mal.
- **El azul** marca lo pequeño: Puff en las tablas, lo seleccionado y los enlaces.
- **Una sola foto**, la del goleador en la portada. En Jugadores no van fotos: para eso está el álbum.
- **Tintas**: azul `#2f66c4`, marino `#1b2a6b`, negro `#121214`, papel `#f0ebdf`, papel claro `#f7f3e8`, arena `#e3b26a`. El rojo `#c8202f` es del Adviento y de lo nuevo.
- **Resultados**: victoria en verde, empate en ocre, derrota en rojo, siempre con su letra.

## La foto de la portada

Sale sola: el máximo goleador de Puff en esa jornada y, si hay empate, el que más asistencias dio. Si nadie marcó o falta la foto, sale solo el resultado sobre el granulado. Para un jugador nuevo hace falta su cromo clásico y `python3 riso/herramientas/tramas.py cromos riso/jugadores nombre`.

## Para pasarlo a la app real

`python3 beta/beta.py publicar` lo lleva entero. Si la app real ha cambiado y se niega, hay que copiar de `beta/index.html`: `class="riso"` en `<html>`, el `<link>` a `riso.css`, el `<script>` de `riso.js` y los cambios de `ticker`, `previaHTML`, `artePartido` y `vPortada`. Al cambiar estos ficheros, subir el `?v=` de los dos.
