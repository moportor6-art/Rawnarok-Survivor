# Ragnarok Survivor: guía para retomar el proyecto

Léelo completo antes de tocar nada. Es el traspaso entre sesiones de Claude: qué es el juego, cómo está hecho, cómo se prueba, las reglas del dueño y **qué falta** para la versión 1.0.

## Qué es

- Survivor tipo Vampire Survivors en el mundo de **Ragnarok Online**. Proyecto de fans, para uso personal, sin fines comerciales.
- Se hace como **juego web** (HTML5 + canvas 2D, JavaScript sin frameworks ni dependencias) dentro de una **APK de Android**. La APK tiene un actualizador que baja las versiones nuevas desde las publicaciones (releases) de GitHub.
- Todo el arte, la música y los sonidos son **originales de RO**: salen del `data.grf` y de la carpeta `BGM` del cliente oficial de iRO (oct 2026). Nunca se usan sonidos hechos por código, dibujos de relleno ni nada generado con IA, salvo como respaldo mientras carga. **Aclaración del dueño (0.15.4):** sí se permite *mejorar* una textura real de RO (ampliarla/restaurarla con IA, opción "Calidad Mejorada"); sigue prohibido *generar* con IA contenido nuevo (proyectiles, hechizos, barreras, efectos, sprites inventados). La "Clásica" (original) es la de por defecto.
- La ruta por versiones está en `ROADMAP.md`. **Versión actual: 0.46.0** (0.30-0.32: ver ROADMAP; calidad Mejorada y mapas HD con recursos en `assets/hd/` y `assets/mapas/<id>/hd/`). El camino va en pasos chicos (0.9.1 … 0.15.6) agrupados en fases A-E hasta la **1.0** estable; ver `ROADMAP.md`.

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
  js/guardado.js               GUARDADO: 9 personajes en 'ro-guardado' (apariencia, cuenta, récords, meta, auto…), migración desde la 0.9, exportar/importar
  js/cuenta.js                 CUENTA: zeny, mejoras Kafra, refinamiento, mascotas, Renacer del personaje activo
  js/npc.js                    NPCs de Prontera (roles, diálogo, Guardián de los Mundos 0.37) y PANEL (ventana genérica)
  js/skill.js                  SKILL: ventana de habilidades y puntos de Job
  js/status.js                 STATUS: ventana de puntos de estadística (Auto/Manual)
  js/inventario.js             INV: consumibles, vendedor, atajos F1-F6
  js/equipo.js                 EQUIPO: 10 huecos, mochila, DEF/ATK, cartas insertadas, refinar, tiendas de armas/armaduras/sombreros, equipar lo mejor y vender sobrantes (tecla Q)
  js/servicios.js              SERV: almacén Kafra, misiones, buzón, subasta, chef y mercenario
  js/logros.js                 LOGROS: 43 logros por personaje (tecla L) y títulos
  js/bestiario.js              BEST: enciclopedia de monstruos con bonos (tecla B)
  js/desbloqueos.js            DESB: mundos, ranuras y clases extra que se abren con logros, arcanas
  js/clases2.js                0.20/0.21: 2ª clases 2-2 (Cruzado, Sabio, Bardo, Monje, Pícaro, Alquimista) con sus trans, 5 clases extra y 41 habilidades nuevas
  js/clases3.js                0.36: 12 terceras clases (desde las trans, Job 40) con 48 habilidades nuevas; `TERCERA` = trans → tercera
  js/monturas.js               MONT (0.24): Peco Peco, Carro, compañeros (Homúnculo, Lobo), Forja y Alquimia
  js/mundo.js                  MUNDO (0.25): hora del día, clima y elemento de cada mapa
  js/sinred.js                 SINRED (0.27): grupo de IA, Arena de duelos, defensa del Emperium (payg_cas01) y ranking local
  js/casino.js                 CASINO (0.28): tragamonedas, dados, ruleta y blackjack con zeny (azar fijable con CASINO.semilla)
  js/temporada.js              TEMPO (0.28): eventos Halloween/Navidad/Primavera por fecha, fichas, tienda del Organizador y bonos
  (0.29) El modo clásico vive en juego.js (`clasico()`, `clasicoClic`, `clasicoDir`, `rangoClasico`), entrada.js (toque corto = clic) y render.js (`RENDER.aMundo`, marcas). Opción `OPC.datos.clasico`.
  js/tutorial.js               TUTO (0.26): tutorial inicial en dos partes (ciudad y primera salida)
  js/segador.js                SEGADOR: enemigo imparable si te quedas demasiado
  js/comportamientos.js        COMP: pasivos, manadas, invocadores, ladrones, los que huyen
  js/emoticonos.js             EMO: botón + barra de emoticonos originales (pieza h-emo del HUD); datos en emoticonos-datos.js (GENERADO)
  js/mundial.js                MUNDI: Mapa Mundial original (tecla M)
  js/tintes.js                 TINTES: tintes de ropa y pelo en la Estilista
  js/combate.js                COMBATE: elementos, tamaño, estados, flechas, monstruos a distancia y ataques de MVP
  js/hud.js                    HUDED: editor del HUD (mover, escalar, girar, opacidad, ocultar; perfiles, preajustes, diseños)
  js/armas-datos.js            GENERADO por tools/hacer_armas.py (PJ_ARM: sprite de cada tipo de arma por clase y sexo)
  js/items-datos.js            GENERADO por tools/hacer_items.py (ITEMS_EQ y DROPS_EQ de rAthena)
  js/navegacion.js             NAV: minimapa del HUD, destinos y flecha guía
  js/ui.js                     ventanas, HUD, barra de atajos, Kafra, elegir mundo, crear personaje
  js/opciones.js               opciones del jugador (OPC): calidad, efectos, FPS, volúmenes; se carga primero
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

Los scripts se cargan en orden (globales, sin módulos): opciones → guardado → sprites/pj → personaje → cuenta → datos → mapas → audio → juego → render → entrada → ui → principal. Ojo: `const` de nivel superior **no** queda en `window` (usa `typeof X !== 'undefined'`).

## Cómo probar

```bash
npm install --no-save playwright@1.63.0   # una vez
node tests/smoke.cjs app/src/main/assets/www capturas
```

- Recorre el menú, crear personaje, elegir mundo, partida, subir de nivel, 1ª y 2ª clase, Baphomet, pausa, los 6 mundos con su MVP, la Kafra con mascota y la victoria. Deja capturas en `capturas/`.
- Debe terminar en `Todo bien`. Si el juego tira errores, le faltan archivos o intenta salir a internet, falla y GitHub **no publica**.
- Para probar en PC sin servidor, abrir `index.html` funciona, pero el personaje sale con su aspecto por defecto (el navegador no deja recolorear archivos locales). En la APK y en la prueba funciona completo.

## Recursos originales y herramientas (tools/)

El `data.grf` (4.5 GB) **no está en el repo** (el dueño lo entregó de nuevo en dic 2026; Claude lo extrae en `/home/claude/ro_raw`, fuera del repo). Si hace falta sacar más recursos, hay que pedírselo al dueño. Lo sube en un RAR por partes con `data.grf` y la carpeta `BGM`.

| Herramienta | Qué hace |
|---|---|
| `grf.py` | lee el .grf (0x200/0x300, también el formato "Event Horizon" de iRO); `lista` y `sacar` |
| `spr.py` | lee .spr/.act (capas, espejo, escala, rotación, anclajes, sonidos por cuadro); arma hojas |
| `hacer_sprites.py` | monstruos y clases → `assets/sprites/*.webp` + `js/sprites-datos.js` (incluye sonidos usados) |
| `hacer_pj.py` | personaje por capas (cuerpo ♂/♀ por clase, 23 peinados, arma) en índices de paleta + paletas → `assets/pj`, `js/pj-datos.js` |
| `efecto.py`, `hacer_efectos.py` | efectos .str (capas, cuadros clave, luz aditiva) → `assets/efectos` + `js/efectos-datos.js` |
| `hacer_interfaz.py` | íconos de habilidades e ítems, ilustraciones de cartas, piezas de basic_interface, minimapas, Kafra → `assets/ui` |
| `sacar_mapa.py` → `mapa_prep.py` → `render_mapa.cjs` → `hacer_mapa.py` | mapas: .rsw/.gnd/.rsm/.gat → render WebGL (cámara RO a 45°) → mosaicos del suelo, objetos como sprites con su base, colisión → `assets/mapas/<id>`, `js/mapa-<id>.js` |
| `hacer_inicio.py` | fondo de título (`rag_title.bmp`) → `assets/ui/inicio.webp`, ilustraciones de carga (`basepic/loading00-03`) → `assets/ui/carga/`, e ícono del dueño (arte de fan, no del .grf) → mipmaps de la APK + `icono.png` |
| `sacar_recursos.py` | fase R: materia prima de las fases B y C → `recursos/` (Prontera, NPCs con posiciones de rAthena, ventanas, íconos, Lua del cliente, BGM, base pre-renewal) |
| `hacer_npc.py` | sprites de NPC (`recursos/npc`) → `assets/sprites/npc_*.webp` + `js/npc-datos.js` (posiciones de rAthena) e íconos de ítems |
| `hacer_navegacion.py` | flechas, anillos e íconos de Navegación y minimapa (`navigation_interface3`, `minimap/`) → `assets/ui/navegacion` |
| `hacer_items.py` | `item_db_equip.yml` + `mob_db.yml` de rAthena + íconos del .grf → `js/items-datos.js` y `assets/ui/items/eq/` (necesita `data/idnum2itemresnametable.txt` extraído del .grf) |
| `hacer_visual.py` + `lub.py` | sombreros y escudos visibles: View de rAthena → accname/accessoryid (Lua, vía `lupa`) → sprites de `악세사리/` y `방패/` → `assets/pj/hat_*`, `esc_*` + `js/visual-datos.js` |
| `hacer_armas.py` | sprites de cada tipo de arma por clase/sexo (`<clase>/<clase>_<남|여>_<arma>`) → `assets/pj/arm_*` + `js/armas-datos.js` (lanzas: ataque en acción 11) |
| `hacer_combate.py` | `mob_db.yml` → `js/combate-datos.js` (elemento/tamaño/raza/DEF por monstruo) y, con el .grf, íconos de Poción Verde, Panacea y flechas |
| `hacer_numeros.py` | dígitos de daño originales (`이팩트/숫자.spr`) → `assets/ui/numeros.png` + `js/numeros-datos.js` |
| `simular.cjs` | simulador de balance con bot: `node tools/simular.cjs '[["knight",60,"pay_fild08"]]' 900` (muertes/s, tiempo vivo, jefes) |
| `comparar.cjs` | escena de combate con capturas y video para comparar versiones: `node tools/comparar.cjs <www> <salida> [clase]` |
| `hacer_clases.py` | 0.20/0.21: cuerpos, paletas y armas de las clases nuevas → `assets/pj`, `pj-datos.js`, `armas-datos.js` (incremental) |
| `hacer_iconos_clases.py` | íconos de las 41 habilidades nuevas y sonidos |
| `hacer_monstruos_nuevos.py` | 0.23/0.24: sprites de monstruos y homúnculos nuevos en `sprites-datos.js` sin regenerar el resto (`... homun` para los homúnculos) |
| `hacer_items_custom.py` | 0.33: `iteminfo_esp.lua` + `ragnarock.grf` del servidor del dueño (fuera del repo) → `js/items-custom.js` (ITEMS_CUSTOM, DROPS_CUSTOM, se fusionan con ITEMS_EQ) + íconos en `assets/ui/items/eq/`; lo que no entiende queda en `tools/omitidos_custom.txt` |
| `hacer_cartas_custom.py` | 0.35: cartas del iteminfo del servidor → `js/cartas-custom.js` (`CARTAS_EQ` con `en` = tipos de pieza permitidos, `DROPS_CARTAS`); se insertan con `EQUIPO.insertar`, no entran en `CARTAS` |
| `hacer_visual_custom.py` | 0.35: ClassNum del iteminfo → sprites de sombrero del `data.grf` → `assets/pj/hatc_*` + `js/visual-custom.js` (`PJ_EQ.sombrero['c<N>_m']`, `VW_CUSTOM`); el `ragnarock.grf` no se puede leer (cifrado) |
| `upscale.py` + `rrdb.py` | 0.30: Real-ESRGAN (x2plus para íconos; `RO_MODELO=compacto` = realesr-animevideov3 para hojas de sprites) → `assets/hd/…` + `js/hd-datos.js`; pesos en `/home/claude/esr` (fuera del repo) |
| `hd_lista.py` | 0.31: `js/mapa-hd.js` con los mapas que tienen `hd/`; los mapas HD se hacen con `RO_K=1.5 node tools/render_mapa.cjs` y `RO_HD=1.5 RO_REN1=<render normal> python3 tools/hacer_mapa.py …` |
| `hacer_emperium.py` | 0.27: sprite del Emperium (`etel_emperium`) en `sprites-datos.js` |
| `hacer_peinados.py` | 0.26: peinados 24-42 (♂/♀, 9 colores) agregados a `pj-datos.js` sin regenerar lo demás |
| `hacer_clima.py` | 0.25: texturas de lluvia, nieve, niebla, arena, polvo y rayo + sonidos de tormenta → `assets/ui/clima`, `assets/wav` |
| `hacer_emoticonos.py` | `emotion.spr/.act` → `assets/ui/emoticonos.png` + `js/emoticonos-datos.js` |
| `hacer_segador.py` | agrega el sprite del Segador (`wraith_dead`) a `sprites-datos.js` sin regenerar el resto |
| `vista.py` | vista previa de una hoja de sprites |

Notas técnicas que costó descubrir:

- **Acciones de personaje en RO:** 0 quieto, 1 andar, 4 en guardia (con arma), 5 golpe sin arma, 6 daño, 8 muerto, **10 ataque con arma**, 12 lanzar habilidad. El arma solo se ve en las acciones 4 y 10.
- **Monstruos:** 0 quieto, 1 andar, 2 atacar, 3 daño, 4 morir. **Direcciones:** 0 abajo, 1 abajo-izq, 2 izq… 6 derecha, 7 abajo-der.
- La cabeza se pega al cuerpo restando los anclajes. De espaldas (direcciones 2 a 5) el arma va detrás del cuerpo.
- Los efectos .str se hornean sobre negro y se dibujan con `globalCompositeOperation = 'lighter'`. En la interfaz se usa `mix-blend-mode: screen`.
- En los mapas, la textura del suelo va con la V **tal cual** (voltearla revolvía cada celda: arena a cuadros en Morroc, acantilados mezclados) y normales suavizadas por vértice. Las texturas se buscan sin distinguir mayúsculas. El agua solo se dibuja en bloques con suelo.
- Coordenadas del juego = píxeles de pantalla del mapa renderizado. 1 celda del .gat = 19.2 px. Los sprites se dibujan a 0.6.
- Nombres raros de sprites en el .grf: `wilow`, `ork_warrior`, `ork_hero`, `sand_man`, `farmiliar`, `chocho` (Chonchon), `하이프리` (High Priest).

## Cómo agregar cosas

- **Monstruo:** agrégalo a `MONSTRUOS` en `hacer_sprites.py` y corre la herramienta. Luego a `MONSTRUOS` en `js/datos.js` (vida, vel, daño, exp, tam; `spr` + `escala` para versiones gigantes; `jefe` / `mvp`).
- **Mundo:** `python3 tools/sacar_mapa.py data.grf <carpeta> <mapa>`, luego `mapa_prep` → `render_mapa` → `hacer_mapa`. Agrega su `<script>` en `index.html`, su minimapa en `hacer_interfaz.py` y una entrada en `MUNDOS` (oleadas, jefes, `bgm` del `mp3nametable.txt`, `mult`).
- **Puntos con nombre en un mapa** (portales, NPCs, llegadas): `hacer_mapa.py … <id> tools/puntos_<id>.json` con `{"nombre": [celda_x, celda_y]}` en celdas de rAthena → `MAPA.datos.puntos[nombre]` en coordenadas del juego. Prontera: `python3 tools/mapa_prep.py recursos/mapas prontera <prep>` → `render_mapa.cjs` → `hacer_mapa.py <prep> <render> app/src/main/assets/www prontera tools/puntos_prontera.json` (incluye `npc0…npcN` en el orden de `recursos/rathena/prontera_npcs.json`).
- **Habilidad:** entrada en `HABILIDADES` (tipos: `cerca`, `arco`, `aura`, `proyectil`, `lluvia`, `muro`, `curar`, `pasiva`, `buff`, `escudo`, `trampa`, `zona`, `halcon`), con su ícono en `hacer_interfaz.py`, su efecto .str en `hacer_efectos.py` y su .wav.

## Qué falta

Todo en `ROADMAP.md`, en pasos chicos con causas, archivos y prueba de cada uno. Hechos: 0.9.1 a 0.9.6 (fase A completa). Fase R hecha (materia prima en `recursos/`, ver `recursos/LEEME.md`). Hechas 0.10.1 (9 personajes), 0.10.2 (Prontera), 0.10.3 (NPCs), 0.10.4 (minimapa y Navegación, provisional) y 0.10.5 (inventario y vendedor). Hechas la 0.10.6 (salidas sin límite, nivel base permanente, maestros de clase) y la 0.11.2 (Status y puntos). Hechas también la fase C completa: 0.11.1 (Job), 0.11.3 (SP) y 0.11.4 (Skill y pasivas). Hechos 0.12.1-0.12.4 y 0.13.3 (equipo, DEF real, cartas en ranuras, refinar piezas, tiendas, botín) junto con los servicios de ciudad (almacén, misiones, buzón, subasta, chef, mercenario). Hechas también 0.13.1 y 0.13.2 (sombreros y escudos visibles). Hecho también el combate de RO (0.14.0: `combate.js`, `combate-datos.js`, `tools/hacer_combate.py`). Hecho el pulido visual 0.14.1 (dígitos originales, rayos, barras, banner). Hechos los ataques de los 9 MVP (0.14.2). Hechos los logros (0.15.1, `logros.js`, tecla L). Hecha 0.15.2 (armas visibles y vibración). Hecha 0.15.6 (balance, primera pasada). **Al final (después de la 1.0): arte de menú/carga en mayor calidad, ya guardado en `arte-menu-hd/`, ver ROADMAP.** Hecha 0.15.3 (editor del HUD) y 0.15.5 (equipar lo mejor y vender sobrantes: `EQUIPO.planMejor/equiparMejor/planVenta/limpieza`). Siguiente: ver «PLAN POR VERSIONES» al inicio de ROADMAP.md (0.16.0 evoluciones de habilidades…). El test de balance y FPS lo hace el dueño al final (0.99) (editor del HUD) y balance; ver `ROADMAP.md`. Clase meta y Auto: `METAS` en `datos.js`, `metaActual`/`elegirAuto` en `juego.js`; se guardan en el personaje (`OPC.dePersonaje`).

- **A · Arreglos y comodidad:** 0.9.1 animación (cabeza en quieto, guardia que tapa el andar) · 0.9.2 monstruos/jefes atascados y Angeling · 0.9.3 opciones gráficos/FPS/sonido · 0.9.4 mapas (textura, carga, Alcantarillas) y mascota · 0.9.5 atributos y cartas claros + Auto · 0.9.6 menú estilo RO, cómodo en PC, ícono del dueño.
- **R · Recursos:** sacar del `data.grf` de una vez todo lo de B a E (el dueño ya entregó el RAR de 13 partes en dic 2026).
- **B · Personaje que vive:** 0.10.1 9 personajes + migración + exportar/importar · 0.10.2 Prontera · 0.10.3 NPCs (los sin función dicen "Próximamente") · 0.10.4 minimapa y Navegación original de RO con flecha guía · 0.10.5 consumibles y vendedor · 0.10.6 salidas sin límite, nivel permanente, −1% exp, alas, maestros de clase, bajar zeny/exp.
- **C · 0.11.1-0.11.4:** Job, Status + Auto, SP, Skill + pasivas.
- **D · 0.12.1-0.13.3:** equipo rAthena por tipo, tiendas y botín, sombreros y escudos visibles, slots y refinar piezas.
- **E · 0.14.1-1.0:** ataques de los 9 MVP, logros, opciones restantes (vibración, joystick fijo), 0.15.3 editor del HUD (mover, escalar, ocultar, presets, por dispositivo), balance y pruebas.
- El tamaño de la APK no es prioridad para el dueño: no se recorta contenido por peso.
- Detalle: la carta de Andre usa la ilustración "Diligent Andre" (la única que trae el cliente).

## Estado del jugador (localStorage)

- `ro-guardado`: `{ version: 10, characters: [9 ranuras], sharedStorage, settings, activo }`. Cada personaje: `apariencia` (nombre, sexo, pelo, colorPelo, colorRopa), `cuenta` (zeny, mejoras, refino, mascotas, mascota, renacer), `records` (por mapa), `meta`, `auto`, `repartir` ('auto'|'manual'), `class`, `baseLevel`, `exp` (del nivel base), `stats`, `statPoints`, `jobLevel`, `jobExp`, `skills` (niveles permanentes), `skillPoints`, `equipment` (10 huecos con piezas `{id, r, c:[cartas]}`), `inventory` (piezas), `cartas` (bolsa), `armaDada`, `misiones`, `correo`, `comida`, `mercenario`, `subasta`, `location`; el almacén vive en `sharedStorage`.
- `ro-guardado-respaldo`: copia del guardado anterior (al abrir el juego y antes de importar).
- `ro-opciones`: gráficos, FPS, volúmenes, joystick, tamaño de interfaz (`ui`, variable CSS `--ui`), ayuda de teclas (`js/opciones.js`, objeto `OPC`; migra el `ro-vol` viejo). `meta`/`auto` se copian del personaje activo.
- Viejas (0.9, ya no se escriben; se migran al personaje 1 si no hay `ro-guardado`): `ro-pj`, `ro-cuenta`, `ro-records`, `ro-record`.

Si cambias el formato, conserva lo que ya tiene el jugador y haz migración (`normalizar()` y `migrar()` en `guardado.js`).
