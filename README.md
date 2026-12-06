# Ragnarok Survivor

Survivor tipo Vampire Survivors en el mundo de Ragnarok Online. Juego web (HTML5 + canvas) dentro de una APK de Android, con actualizador desde las publicaciones de GitHub. Proyecto de fans, sin fines comerciales.

- Juego: `app/src/main/assets/www` (se abre `index.html` en el navegador para probar en PC).
- Datos (clases, habilidades, cartas, monstruos, oleadas, jefes): `js/datos.js`.
- Cada push a `main` prueba el juego (`tests/smoke.cjs`), compila la APK y la publica.

Controles: joystick táctil, WASD/flechas, ratón (arrastrar) o mando. Las habilidades se lanzan solas.

Arte: por ahora de relleno. Los sprites, mapas y sonidos reales saldrán del `data.grf` del cliente oficial.
