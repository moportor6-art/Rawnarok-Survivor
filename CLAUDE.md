# Ragnarok Survivor: guía para retomar el proyecto

Léelo completo antes de tocar nada. Es el traspaso entre sesiones de Claude: qué es el juego, cómo está hecho, cómo se prueba, las reglas del dueño y **qué falta** para la versión 1.0.

## Qué es

- Survivor tipo Vampire Survivors en el mundo de **Ragnarok Online**. Proyecto de fans, para uso personal, sin fines comerciales.
- Se hace como **juego web** (HTML5 + canvas 2D, JavaScript sin frameworks ni dependencias) dentro de una **APK de Android**. La APK tiene un actualizador que baja las versiones nuevas desde las publicaciones (releases) de GitHub.
- Todo el arte, la música y los sonidos son **originales de RO**: salen del `data.grf` y de la carpeta `BGM` del cliente oficial de iRO (oct 2026). Nunca se usan sonidos hechos por código, dibujos de relleno ni nada generado con IA, salvo como respaldo mientras carga.
- La ruta por versiones está en `ROADMAP.md`. **Versión actual: 0.9.0.** Siguen 0.9.1-0.9.3 (arreglos, opciones, claridad + Auto), 0.10 (personajes + Prontera), 0.11 (Job, Status, SP), 0.12 (equipo), 0.13 (equipo visible), 0.14 (MVP), 0.15 (pulido) y la **1.0** estable. Las versiones grandes van en entregas (0.10.1, 0.10.2…).

## Reglas del dueño (moportor6-art), van primero

- **Responder siempre en español**, preciso y conciso.
- Cada actualización se **sube directo a `main` sin preguntar**. Al terminar una entrega se sube el número en `app/build.gradle` (`def version = 'X.Y.Z'`, ej. `0.10.1`) y se marca con ✅ en `ROADMAP.md`.
- **Nunca quitar** funciones, mecánicas, sprites, animaciones, sonidos, mapas ni contenido para ahorrar. No simplificar si cambia el comportamiento.
- Mantener compatibilidad con **Windows (navegador) y Android**, incluidos los controles táctiles (joystick que aparece donde tocas).
- No tocar módulos ajenos a la tarea. Antes de un cambio grande, hacer commit. Después, correr la prueba (`tests/smoke.cjs`).
- Solo recursos originales de RO (ver arriba). Si algo no existe en el `.grf`, decirlo y usar lo más cercano del propio cliente.

## Estructura

```
app/src/main/assets/www/       el juego (se abre index.html)
  index.html                   ventanas (menú, crear personaje, elegir mundo, Kafra, subir de nivel, pausa…) y orden de los scripts
  css/estilo.css               interfaz estilo RO con piezas originales (assets/ui)
  js/datos.js                  DATOS: habilidades, clases (1ª, 2ª, trans), atributos, cartas, combos, monstruos, MUNDOS (oleadas, jefes, música, dificultad)
  js/juego.js                  lógica de la partida (G = partida en curso): jugador, monstruos, habilidades, botín, subir de nivel, zeny, mascota
  js/render.js                 dibujo en canvas: mapa, sprites con animaciones de RO, efectos (mezcla aditiva), textos de daño
  js/mapa.js                   mapa real: mosaicos del suelo, objetos con profundidad, colisión (.gat) y campo de distancias para los monstruos
  js/personaje.js              tu personaje por capas (cuerpo + cabeza + arma) recoloreado con las paletas originales
  js/cuenta.js                 progresión entre partidas (localStorage 'ro-cuenta'): zeny, mejoras Kafra, refinamiento, mascotas, Renacer
  js/ui.js                     ventanas, HUD, barra de atajos, Kafra, elegir mundo, crear personaje
  js/audio.js                  música (BGM) y efectos (.wav) originales
  js/entrada.js                teclado, joystick táctil, ratón y mando
  js/principal.js              bucle principal, botón atrás de Android
  js/*-datos.js, js/mapa-*.js  GENERADOS por tools/ (no editar a mano)
  assets/                      sprites (WebP), pj (capas en gris + paletas), efectos, mapas, ui, bgm, wav
app/src/main/java/...          envoltura Android (WebView, actualizador). El juego se sirve en https://ragnarok.offline/
tools/                         herramientas para sacar y convertir recursos del data.grf (Python + Node/Playwright)
tests/smoke.cjs                prueba automática (la corre GitHub Actions antes de compilar)
.github/workflows/build-apk.yml  prueba → compila la APK → la publica como release (el actualizador la encuentra)
```

Los scripts se cargan en orden (globales, sin módulos): datos → mapas → personaje → cuenta → audio → juego → render → entrada → ui → principal.

## Cómo probar

```bash
npm install --no-save playwright@1.63.0   # una vez
node tests/smoke.cjs app/src/main/assets/www capturas
```

- Recorre el menú, crear personaje, elegir mundo, partida, subir de nivel, 1ª y 2ª clase, Baphomet, pausa, los 6 mundos con su MVP, la Kafra con mascota y la victoria. Deja capturas en `capturas/`.
- Debe terminar en `Todo bien`. Si el juego tira errores, le faltan archivos o intenta salir a internet, falla y GitHub **no publica**.
- Para probar en PC sin servidor, abrir `index.html` funciona, pero el personaje sale con su aspecto por defecto (el navegador no deja recolorear archivos locales). En la APK y en la prueba funciona completo.

## Recursos originales y herramientas (tools/)

El `data.grf` (4.5 GB) **no está en el repo**. Si hace falta sacar más recursos, hay que pedírselo al dueño. Lo sube en un RAR por partes con `data.grf` y la carpeta `BGM`.

| Herramienta | Qué hace |
|---|---|
| `grf.py` | lee el .grf (0x200/0x300, también el formato "Event Horizon" de iRO); `lista` y `sacar` |
| `spr.py` | lee .spr/.act (capas, espejo, escala, rotación, anclajes, sonidos por cuadro); arma hojas |
| `hacer_sprites.py` | monstruos y clases → `assets/sprites/*.webp` + `js/sprites-datos.js` (incluye sonidos usados) |
| `hacer_pj.py` | personaje por capas (cuerpo ♂/♀ por clase, 23 peinados, arma) en índices de paleta + paletas → `assets/pj`, `js/pj-datos.js` |
| `efecto.py`, `hacer_efectos.py` | efectos .str (capas, cuadros clave, luz aditiva) → `assets/efectos` + `js/efectos-datos.js` |
| `hacer_interfaz.py` | íconos de habilidades e ítems, ilustraciones de cartas, piezas de basic_interface, minimapas, Kafra → `assets/ui` |
| `sacar_mapa.py` → `mapa_prep.py` → `render_mapa.cjs` → `hacer_mapa.py` | mapas: .rsw/.gnd/.rsm/.gat → render WebGL (cámara RO a 45°) → mosaicos del suelo, objetos como sprites con su base, colisión → `assets/mapas/<id>`, `js/mapa-<id>.js` |
| `vista.py` | vista previa de una hoja de sprites |

Notas técnicas que costó descubrir:

- **Acciones de personaje en RO:** 0 quieto, 1 andar, 4 en guardia (con arma), 5 golpe sin arma, 6 daño, 8 muerto, **10 ataque con arma**, 12 lanzar habilidad. El arma solo se ve en las acciones 4 y 10.
- **Monstruos:** 0 quieto, 1 andar, 2 atacar, 3 daño, 4 morir. **Direcciones:** 0 abajo, 1 abajo-izq, 2 izq… 6 derecha, 7 abajo-der.
- La cabeza se pega al cuerpo restando los anclajes. De espaldas (direcciones 2 a 5) el arma va detrás del cuerpo.
- Los efectos .str se hornean sobre negro y se dibujan con `globalCompositeOperation = 'lighter'`. En la interfaz se usa `mix-blend-mode: screen`.
- En los mapas, la textura del suelo va con V volteada y normales suavizadas por vértice. Sin eso salen cuadros duros.
- Coordenadas del juego = píxeles de pantalla del mapa renderizado. 1 celda del .gat = 19.2 px. Los sprites se dibujan a 0.6.
- Nombres raros de sprites en el .grf: `wilow`, `ork_warrior`, `ork_hero`, `sand_man`, `farmiliar`, `chocho` (Chonchon), `하이프리` (High Priest).

## Cómo agregar cosas

- **Monstruo:** agrégalo a `MONSTRUOS` en `hacer_sprites.py` y corre la herramienta. Luego a `MONSTRUOS` en `js/datos.js` (vida, vel, daño, exp, tam; `spr` + `escala` para versiones gigantes; `jefe` / `mvp`).
- **Mundo:** `python3 tools/sacar_mapa.py data.grf <carpeta> <mapa>`, luego `mapa_prep` → `render_mapa` → `hacer_mapa`. Agrega su `<script>` en `index.html`, su minimapa en `hacer_interfaz.py` y una entrada en `MUNDOS` (oleadas, jefes, `bgm` del `mp3nametable.txt`, `mult`).
- **Habilidad:** entrada en `HABILIDADES` (tipos: `cerca`, `arco`, `aura`, `proyectil`, `lluvia`, `muro`, `curar`, `pasiva`, `buff`, `escudo`, `trampa`, `zona`, `halcon`), con su ícono en `hacer_interfaz.py`, su efecto .str en `hacer_efectos.py` y su .wav.

## Qué falta

El plan exacto, partido en entregas, está en `ROADMAP.md` (con causas de los bugs, archivos, recursos del .grf y prueba de cada entrega). Siguiente: **0.9.1**.

1. **0.9.1 arreglos:** cara que tiembla en quieto (la cabeza recorre sus 3 cuadros de mirada en `personaje.js`), pose de guardia que tapa el andar (`render.js`), monstruos y jefes atascados fuera del campo de caminos (`mapa.js`, `juego.js`), Angeling que no llega.
2. **0.9.2** opciones gráficas, FPS (30/60/sin límite = frecuencia de pantalla) y sonido. **0.9.3** explicación de atributos y cartas por clase + Auto al subir de nivel.
3. **0.10.1** guardado nuevo con 9 personajes y migración de `ro-pj`, `ro-cuenta`, `ro-records`; exportar/importar. **0.10.2** Prontera con NPCs. **0.10.3** salidas sin límite, MVP que reaparecen, −1% exp al morir, Ala de Mariposa, bajar zeny/exp.
4. **0.11** Job + Status con Auto; SP + Skill + pasivas. **0.12** equipo en 3 tandas (rAthena pre-re). **0.13** equipo visible y slots. **0.14** ataques de los 9 MVP. **0.15** logros, opciones restantes, tamaño de la APK.
5. **1.0** balance final y pruebas en teléfono (Poco F8 Ultra del dueño) y PC. **Después:** modo clásico, quests, clases 2-2, más contenido.
6. Detalle anotado: la carta de Andre usa la ilustración "Diligent Andre" (la única que trae el cliente).

## Estado de la cuenta del jugador (localStorage)

- `ro-pj`: personaje (nombre, sexo, peinado, colores).
- `ro-cuenta`: zeny, mejoras, refino, mascotas, Renacer.
- `ro-records`: récord por mapa.
- `ro-vol`: volumen.

Si cambias el formato, conserva lo que ya tiene el jugador y haz migración, como `leerRecords()` con el `ro-record` viejo.
