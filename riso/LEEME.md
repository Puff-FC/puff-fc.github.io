# Estilo riso del Diario Puff

La identidad de los cromos (risografía, referencias Matinal FC y Rio Dulce Club) llevada a la app. De momento solo la carga la beta.

- `riso.css`: todo el estilo. Cuelga de `html.riso` y va encima del CSS de `index.html`. Sin esa clase, la app se ve como antes.
- `riso.js`: el cartel de cabecera de cada pestaña y el sello de la ficha del jugador.
- `herramientas/`: scripts que generan las fuentes, texturas y dibujos.

## Reglas

- **Tintas**: azul `#2f66c4`, negro `#121214`, papel `#f0ebdf`. Apoyos: azul marino `#1b2a6b` y arena `#e3b26a`. El rojo `#c8202f` es solo del Adviento y de lo nuevo.
- **Letras**: Puff Fundida (Archivo Black derretida) para marcadores, dorsales, cifras y nombres; Archivo Black para titulares, en cursiva cuando toca gritar; Courier Prime para datos y etiquetas; Archivo para leer.
- **Cada pestaña, su cartel**: portada con el granulado, Puff FC con la pizarra, Jugadores con los brochazos, Liga con la cancha, Rivales en negro.
- **Zonas trabajadas y zonas limpias**: la textura va en cabeceras, marcador y citas. Los textos largos y las tablas, sobre papel liso.
- **Nada cruza un texto**: ni líneas ni grano por detrás de lo que hay que leer (las citas llevan su tira de papel).
- Sin degradados, sombras ni esquinas redondeadas. Lo redondo es el óvalo del sello.
- Resultados: victoria en azul, empate en hueco, derrota en negro, siempre con su letra.

## Para pasarlo a la app real

`python3 beta/beta.py publicar` lo lleva entero. Si la app real ha cambiado y se niega, basta con copiar tres cosas de `beta/index.html`: `class="riso"` en `<html>`, el `<link>` a `riso.css` y el `<script>` de `riso.js`. Al cambiar estos ficheros, subir el `?v=` de los dos.
