# Beta del Diario Puff

Espacio de pruebas en https://puff-fc.github.io/beta/. Es la misma app, pero:

- Lleva una franja naranja "BETA" abajo y su propio icono naranja, con el nombre "Puff Beta".
- No hay avisos, ni modo sin conexión, ni aviso de instalar.
- Guarda sus datos aparte en el móvil y no envía respuestas del Adviento.
- No sale en buscadores ni está enlazada desde la app. Ojo: el repo es público, así que no es secreta.

## Cómo se trabaja

1. Los cambios nuevos se hacen en `beta/index.html`.
2. Pedro los mira en /beta/.
3. Si le convencen: `python3 beta/beta.py publicar` y se cambia la versión `V` de `sw.js`.

Para empezar una prueba desde la app real tal como está: `python3 beta/beta.py crear`.
Si la app real ha cambiado mientras tanto (una jornada nueva), `publicar` se niega y el cambio se pasa a mano.
