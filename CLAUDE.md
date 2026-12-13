# Diario Puff (puff-fc.github.io)

App del equipo Puff FC. Se publica con GitHub Pages desde `main`.

## Nombres de jugadores

En la app (plantilla, estadísticas, crónicas) cada jugador va por su apodo. Cuando Pedro pase datos con el nombre real, se traduce así:

| Nombre real | En la app |
|---|---|
| Enrique (Enrique Cañadas, hermano de César) | Cañas |
| César Cañadas | César |

## Al actualizar una jornada

- Datos en `<script id="datos">` de `index.html` (una sola línea JSON): resultado en `actual.liga`, una fila por convocado en `actual.jugadores`, crónica en `actual.cronicas`, `generado`.
- `puff.ics`: resultado en el SUMMARY del partido y DTSTAMP nuevo (el fichero usa CRLF, no cambiar los finales de línea).
- `sw.js`: subir `V`.
- Crónicas: la cita se firma con `autor`/`rol` de la crónica, o con `cita_autor` si la frase es de otra persona.
