# Ragnarok Survivor

Survivor tipo Vampire Survivors en el mundo de Ragnarok Online. Juego web (HTML5 + canvas) dentro de una APK de Android, con actualizador desde las publicaciones de GitHub. Proyecto de fans, sin fines comerciales.

- Juego: `app/src/main/assets/www` (se abre `index.html` en el navegador para probar en PC).
- Datos (clases, habilidades, cartas, monstruos, oleadas, jefes): `js/datos.js`.
- Cada push a `main` prueba el juego (`tests/smoke.cjs`), compila la APK y la publica.

Controles: joystick táctil, WASD/flechas, ratón (arrastrar) o mando. Las habilidades se lanzan solas.

Arte, música y sonidos: del `data.grf` y `BGM` del cliente oficial de iRO, convertidos con `tools/` (ver ROADMAP.md).

**¿Retomas el proyecto (otra sesión de Claude)?** Empieza por [`CLAUDE.md`](CLAUDE.md): estado, cómo funciona, cómo probar, reglas y lo que falta para la 1.0. La ruta por versiones está en [`ROADMAP.md`](ROADMAP.md).
