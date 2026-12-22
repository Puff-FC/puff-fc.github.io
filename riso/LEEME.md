# Estilo riso del Diario Puff

La línea de los cromos (tintas planas azul y negra sobre papel) llevada a la app, en versión tranquila: primero se entiende, luego decora. De momento solo la carga la beta.

- `riso.css`: todo el estilo. Cuelga de `html.riso` y va encima del CSS de `index.html`. Sin esa clase, la app se ve como antes.
- `riso.js`: el título de cabecera de cada pestaña.
- `herramientas/fuentes.py`: genera las fuentes.

## Reglas

- **Dos letras**: Archivo Black para títulos y números; Archivo para todo lo demás. Ninguna más.
- **El efecto fundido, solo en el título de la pestaña** (Puff Fundida, que es Archivo Black derretida). Marcadores, nombres, dorsales y cifras van nítidos.
- **Sin fondos de cromo**: ni granulado, ni brochazos, ni pizarra, ni patrón PUFF. Colores lisos.
- **Misma cabecera y mismas cajas en todas las pestañas**: cabecera azul baja y cajas de papel claro con filete fino.
- **Tintas**: azul `#2f66c4`, negro `#121214`, papel `#f0ebdf`, papel claro `#f8f5ec`. Arena `#e3b26a` para el x2 del Adviento. El rojo `#c8202f` es del Adviento y de lo nuevo.
- **Azul quiere decir Puff, seleccionado o que se puede tocar.**
- **Resultados**: victoria en verde, empate en ocre, derrota en rojo, siempre con su letra. Lo mismo para mejor y peor.
- **Etiquetas** en minúscula normal, de 12,5 px o más.
- Sin degradados, sombras ni esquinas redondeadas.

## Para pasarlo a la app real

`python3 beta/beta.py publicar` lo lleva entero. Si la app real ha cambiado y se niega, basta con copiar tres cosas de `beta/index.html`: `class="riso"` en `<html>`, el `<link>` a `riso.css` y el `<script>` de `riso.js`. Al cambiar estos ficheros, subir el `?v=` de los dos.
