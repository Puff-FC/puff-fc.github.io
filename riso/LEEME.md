# Estilo riso del Diario Puff

La línea de los cromos (tintas planas azul y negra sobre papel) llevada a la app, en versión tranquila: primero se entiende, luego decora. De momento solo la carga la beta.

- `riso.css`: todo el estilo. Cuelga de `html.riso` y va encima del CSS de `index.html`. Sin esa clase, la app se ve como antes.
- `riso.js`: el título de cabecera de cada pestaña.
- `herramientas/fuentes.py`: genera las fuentes.

## Reglas

- **Dos letras**: Archivo Black para títulos y números; Archivo para todo lo demás. Ninguna más.
- **El efecto fundido, solo en el título de la pestaña** (Puff Fundida, que es Archivo Black derretida). Marcadores, nombres, dorsales y cifras van nítidos.
- **Sin fondos de cromo**: colores lisos.
- **Dos azules nunca se tocan.** La cabecera y los marcadores de la jornada van en negro, para que el azul de la tarjeta del partido destaque solo.
- **Azul quiere decir Puff, seleccionado o que se puede tocar.**
- **Una idea por caja**: papel claro, esquinas suaves (18 px; 12 px en botones), sin filetes ni sombras.
- **Primero lo que se entiende de un vistazo, el detalle después**: la liga sale en barras y la tabla completa se abre al tocar.
- **Tintas**: azul `#2f66c4`, negro `#121214`, papel `#f0ebdf`, papel claro `#fffdf8`. Arena `#e3b26a` para el x2 del Adviento. El rojo `#c8202f` es del Adviento y de lo nuevo.
- **Resultados**: victoria en verde, empate en ocre, derrota en rojo, con su letra o su marcador. Lo mismo para mejor y peor.
- **Etiquetas** en minúscula normal, de 12,5 px o más.

## Para pasarlo a la app real

`python3 beta/beta.py publicar` lo lleva entero. Si la app real ha cambiado y se niega, hay que copiar de `beta/index.html`: `class="riso"` en `<html>`, el `<link>` a `riso.css`, el `<script>` de `riso.js` y los cambios de las funciones `ticker`, `previaHTML`, `golesPuff`, `vPortada`, `barrasLiga` y `vLiga`. Al cambiar estos ficheros, subir el `?v=` de los dos.
