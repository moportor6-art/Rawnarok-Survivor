# Ruta de desarrollo · Ragnarok Survivor

Todo el arte, la música y los sonidos salen del `data.grf` y de la carpeta `BGM` del cliente oficial de iRO (oct 2026): nada hecho por código ni con IA.
Herramientas en `tools/`: `grf.py` (lee el .grf, incluido el formato "Event Horizon" de iRO), `spr.py` + `hacer_sprites.py` (convierte .spr/.act a hojas PNG con sus animaciones y sonidos) y `vista.py` (vista previa).

Cada versión sube el número en `app/build.gradle` (`def version`) al terminarse. Después de la 0.9 vienen la 0.10 a la 0.13; la 1.0 es la versión estable.

## ✅ 0.1 · Motor base
- Juego web dentro de la APK, con actualizador desde GitHub y prueba automática en cada compilación.
- Novato con cambio de clase a nivel 10 (Espadachín, Mago, Arquero, Acólito, Ladrón, Mercader), 3 habilidades por clase.
- Atributos de RO, cartas como mejoras, oleadas del Campo de Prontera, jefes Angeling, Deviling y MVP Baphomet; victoria a los 15 min.
- Controles táctiles, teclado y mando.

## ✅ 0.2 · Arte y sonido reales
- Lector del `data.grf` y convertidor de sprites .spr/.act (capas, espejos, escalas, anclajes, sonidos por cuadro).
- 13 monstruos reales en 8 direcciones: andar, atacar, daño y muerte.
- Las 7 clases con cuerpo y cabeza reales: quieto, andar, atacar, lanzar magia, daño y muerte.
- Música original (título y Campo de Prontera), 51 sonidos originales, volumen en Opciones.

## ✅ 0.3 · Mapa real
- Campo de Prontera (`prt_fild08`) renderizado desde sus archivos .gnd/.rsw/.rsm originales: suelo con sus sombras horneadas, agua, muralla y puerta sur de Prontera, puente a Izlude.
- 566 objetos (árboles, arbustos, rocas, murallas) con profundidad: puedes pasar por detrás de ellos.
- Colisión real desde el .gat; los monstruos rodean árboles y acantilados para alcanzarte y solo aparecen donde hay camino.
- Herramientas: `mapa_prep.py` → `render_mapa.cjs` → `hacer_mapa.py` (sirven para cualquier mapa de la 0.8).

## ✅ 0.4 · Habilidades con efectos reales
- Convertidor de efectos `.str` de RO (`tools/efecto.py`, `hacer_efectos.py`): capas, cuadros clave y mezcla de luz aditiva, igual que en el cliente.
- 19 efectos originales: Fire Bolt (fuego en vuelo e impacto), Cold Bolt (hielo), Fire Wall, Magnum Break, Bash, Holy Light (cruz), Heal y Primeros auxilios, Ruwach, Arrow Shower, Charge Arrow, Envenom, Throw Stone, Mammonite (monedas), Cart Revolution.
- Subir de nivel con la luz y ángeles originales, cambio de clase con "Job Lv Up" y anuncio "MVP".
- 20 sonidos originales de habilidades, nivel, clase y MVP; nombre de la habilidad en el aire ("Bash!!") como en RO.

## ✅ 0.5 · Interfaz estilo RO
- Piezas originales de `basic_interface` (`tools/hacer_interfaz.py`): barra de título, botones, medidores de HP (azul, rojo con poca vida) y Exp, barra de atajos y ventana de estado.
- Ventana de información con nivel, clase, HP y Exp; barra de atajos con los íconos de tus habilidades, su nivel y la recarga.
- 20 íconos reales de habilidades; las 14 cartas con su ilustración original al elegir mejora.
- Elegir clase con las 6 clases animadas; pausa con la ventana de estado original (Str…Luk, Atk, Matk, Hit, Critical…).
- Botín con los íconos originales: Jellopy, Poción Roja y Caja Azul Antigua.

## ✅ 0.6 · Tu personaje
- Pantalla Crear personaje (la primera vez, o desde Menú → Personaje): nombre, sexo, 23 peinados, 9 colores de pelo y los colores de ropa de cada clase, con vista previa caminando y girando; puedes ver cómo queda en cada clase.
- El personaje se arma por capas como en RO (cuerpo + cabeza + arma) y se recolorea con las 308 paletas originales (`tools/hacer_pj.py`).
- Arma clásica visible de cada clase: daga (Novato, Ladrón), espada, vara, arco, maza y hacha; postura de guardia y ataque con arma como en RO.
- Tu nombre aparece en la ventana de información.

## ✅ 0.7 · Segundas clases
- Cambio a 2ª clase a nivel 40 (conservas las habilidades de la 1ª): Caballero, Wizard, Cazador, Sacerdote, Asesino y Herrero, con cuerpo ♂/♀, colores de ropa y arma reales (espada, vara, arco, maza, katar doble, hacha).
- 18 habilidades con sus efectos, íconos y sonidos originales: Bowling Bash, Brandish Spear, Two-Hand Quicken · Storm Gust, Meteor Storm, Lord of Vermilion · Blitz Beat (el halcón salta entre enemigos), Land Mine, Claymore Trap · Magnus Exorcismus, Sanctuary (te cura), Kyrie Eleison (escudo) · Sonic Blow, Venom Dust, Katar Mastery · Hammer Fall (aturde), Adrenaline Rush, Maximize Power.
- Mecánicas nuevas: trampas, zonas que duran, halcón, escudo, mejoras temporales y aturdir.
- Balance: más daño para Mago, Acólito, Ladrón y Mercader; curva de experiencia más suave en niveles altos.
- Los efectos de luz se desvanecen en los bordes (sin cortes rectos).

## ✅ 0.8 · Mundo de Rune-Midgard
- Ventana Elige tu mundo con el minimapa oficial, dificultad (★), MVP final y tu récord en cada mapa.
- 6 mundos renderizados desde sus archivos originales, cada uno con su música de RO: Campo de Prontera (★), Alcantarillas de Prontera (★★), Bosque de Payon (★★), Aldea Orca de Geffen (★★★), Desierto de Morroc (★★★) y Glast Heim (★★★★).
- 46 monstruos nuevos con sprites y sonidos reales; vida, daño y experiencia según la dificultad del mapa.
- Jefes por mapa: Thief Bug gigantes y Golden Thief Bug · Vagabond Wolf, Moonlight Flower y Eddga · High Orc gigante, Orc Lord y Orc Hero · Frilldora gigante, Osiris y Phreeoni · Bloody Knight, Raydric gigante y Dark Lord.
- Herramienta `tools/sacar_mapa.py` para sacar cualquier mapa del .grf; sprites en WebP sin pérdida (más livianos).

## ✅ 0.9 · Progresión entre partidas
- Los monstruos con carta la sueltan a veces (brilla en el suelo); 4 combos de cartas con bono extra (Praderas de Prontera, Metamorfosis, Enjambre, Cazadores del bosque).
- Zeny por cada monstruo, jefe y MVP (más si ganas); se guarda entre partidas.
- Servicios Kafra (con su ilustración original): 10 mejoras permanentes (vida, daño, velocidad, suerte, imán, experiencia, zeny, Pergamino de cambio para re-elegir mejoras, Hoja de Yggdrasil para revivir).
- Refinar el arma +1 a +10 con las probabilidades de RO; desde +5 puede romperse y volver a +0; efecto y sonido originales de éxito y fallo.
- 6 mascotas que te siguen y dan bonos: Poring, Lunatic, Spore, Smokie, Savage Babe y Baby Desert Wolf.
- Renacer (con 3 mundos superados, hasta 3 veces): bonos permanentes y la 2ª clase llega trascendente: Lord Knight, High Wizard, Sniper, High Priest, Assassin Cross o Whitesmith (sprites, ropa y armas reales).
- `CLAUDE.md`: guía para que otra sesión de Claude retome el proyecto (estructura, herramientas, pruebas, reglas y lo que falta).

## Cómo se lee lo que sigue

- Las versiones grandes van **partidas en entregas** (0.10.1, 0.10.2…). Cada entrega se publica sola, se puede jugar y no rompe el guardado.
- En cada entrega: **qué cambia**, **dónde** (archivos), **🗂 data.grf** cuando hace falta sacar recursos nuevos (hay que pedirle el RAR al dueño) y **✔ prueba** (qué se agrega a `tests/smoke.cjs`).
- Orden: arreglos → personaje permanente → sistemas de RO (Job/SP, equipo) → contenido (MVP) → pulido → 1.0.

| Versión | Entregas | Peso | ¿Necesita data.grf? |
|---|---|---|---|
| 0.9.1 Arreglos | 1 | chica | no |
| 0.9.2 Opciones | 1 | chica | no |
| 0.9.3 Claridad + Auto | 1 | chica | no |
| 0.10 Personajes + Prontera | 3 | **grande** | sí (Prontera, NPCs, íconos) |
| 0.11 Job, Status y SP | 2 | media | sí (íconos de pasivas, ventanas) |
| 0.12 Equipo | 3 | **grande** | sí (íconos de ítems) + rAthena |
| 0.13 Equipo visible y slots | 2 | media | sí (sprites de sombreros y escudos) |
| 0.14 Ataques de MVP | 2 | media | sí (efectos .str y sonidos) |
| 0.15 Pulido | 2 | media | no |
| 1.0 Estable | 1 | media | no |

---

## 🔴 0.9.1 · Arreglos de animación y de monstruos
Lo más visible hoy. Causas ya ubicadas en el código:

- **La cara se mueve como loca al quedarte quieto.** En RO la acción 0 (quieto) de la cabeza no es una animación: sus 3 cuadros son *mirar al frente / izquierda / derecha* y el cliente elige uno. `personaje.js` (`deLista`) los recorre con el tiempo. Arreglo: en quieto usar siempre el cuadro 0 de la cabeza (y el que toque al girar).
- **La pose de ataque se queda congelada.** `render.js` pone la guardia (acción 4) durante 3 s después de cada habilidad y la revisa **antes** que andar; como las habilidades salen solas cada pocos segundos, casi nunca se ve caminar y el personaje se desliza en guardia. Arreglo: andar tiene prioridad sobre guardia y la guardia dura ~1 s.
- **Monstruos atrapados en los bordes.** El campo de caminos (`mapa.js`, `campo()`) solo cubre 90 celdas alrededor del jugador; fuera de él o en celdas sin camino (`dist = -1`) el monstruo va en línea recta y se pega a muros y orillas. Arreglos: si no tiene camino, reubicarlo con `puntoAparicion()` tras ~2 s atascado (hoy solo pasa a más de 900 px y **nunca** con jefes); el empuje de los golpes y la separación entre monstruos no deben dejarlo en celdas sin camino.
- **Angeling (y otros jefes) no aparece o no se mueve bien.** El jefe nace fuera de la vista, la barra del HUD sale de inmediato, Angeling camina lento (vel 50) y, como los jefes no se reubican, si se atora no llega nunca. Arreglo: los jefes nacen más cerca (en el borde de la vista), se reubican si se atoran y la barra del HUD aparece cuando entran en pantalla.
- **Dónde:** `personaje.js`, `render.js`, `juego.js` (monstruos y `aparecerMonstruos`), `mapa.js`.
- **✔ prueba:** quedarse quieto 5 s y revisar que el cuadro de la cabeza no cambie; caminar justo después de atacar debe usar la acción 1; ningún monstruo vivo más de 5 s sin camino; cada jefe visible en menos de 30 s tras aparecer.

## 🔴 0.9.2 · Opciones gráficas y de sonido
Hoy Opciones solo tiene volumen de música y efectos, más el actualizador.

- **Gráficos:** calidad de imagen (resolución del canvas: hoy `dpr` máx. 2 → Alta 2, Media 1.5, Baja 1), efectos (todos / reducidos: menos de 90 a la vez), cadáveres sí/no, números de daño sí/no, mostrar FPS.
- **FPS:** 30, 60 o **sin límite**. Aclaración: en el WebView de Android "sin límite" llega hasta la frecuencia de la pantalla (120 Hz en el Poco); más que eso no se puede. Hoy el juego ya corre a la frecuencia de la pantalla sin opción de bajarla.
- **Sonido:** música, efectos, sonidos de monstruos aparte, silenciar al minimizar (ya lo hace; se vuelve opción).
- **Guardado:** nueva clave `ro-opciones` (`ro-vol` se migra adentro).
- **Dónde:** `index.html` (ventana `opciones`), `ui.js`, `render.js`, `principal.js`, `audio.js`.
- **✔ prueba:** cambiar cada opción, recargar y ver que se conserva; correr partida en Baja y en Alta.

## 🔴 0.9.3 · Claridad de atributos y cartas + Auto
- **Atributos con explicación clara:** nombre + para qué sirve + a qué clases conviene. Ej.: "DES (DEX): +2% daño y +3% vel. de proyectil · mejor para Arquero, Cazador, Mago". Va en `ATRIBUTOS` de `datos.js`, en las cartas de subir de nivel y en la ventana de estado de la pausa.
- **Cartas:** cada carta de `CARTAS` gana un campo `clases` y la ventana muestra "Recomendada para: …"; las que sirven a tu clase actual se marcan.
- **Auto (versión Survivor):** como hoy los atributos salen en las opciones al subir de nivel (+3 cada uno) y no hay puntos para repartir, Auto aquí significa **elegir solo la opción al subir de nivel** según un perfil por clase: Mago INT-DEX, Espadachín STR-VIT-AGI, Ladrón AGI-STR, Arquero DEX-AGI, Acólito INT-VIT, Mercader STR-VIT. Prioriza habilidades de la clase, luego atributos del perfil, luego cartas recomendadas. Interruptor en la pausa y en la ventana de subir de nivel; apagado elige el jugador. No pausa el juego mientras está encendido.
- El reparto de puntos a mano con botón Auto llega en la **0.11.1**, cuando exista la ventana Status.
- **Dónde:** `datos.js`, `juego.js` (`opcionesSubida`, `aplicarOpcion`), `ui.js`.
- **✔ prueba:** partida con Auto encendido que llegue a 2ª clase sin tocar nada.

---

## 🟡 0.10 · Personajes permanentes + Prontera (el giro grande, en 3 entregas)
Objetivo: pasar de "una partida" a "un personaje que vive". Es el cambio más delicado por el guardado, por eso primero va el guardado solo y después el mundo.

### 0.10.1 · Guardado nuevo y 9 personajes
- Selección estilo login de RO: 9 ranuras en 3 páginas, crear y borrar (con confirmación), vista del personaje animado con su clase y nivel.
- Guardado nuevo en una sola clave `ro-guardado` (estructura de abajo). Cada personaje guarda nivel, clase, habilidades, atributos, zeny, mascotas y refinamiento; el almacén es compartido.
- **Migración automática:** el `ro-pj` actual se vuelve el personaje 1 y recibe el zeny, mejoras Kafra, refinamiento, mascotas y Renacer de `ro-cuenta`; `ro-records` pasa a récords del personaje 1. Las claves viejas se dejan como respaldo una versión más.
- **Exportar e importar** el guardado (texto/archivo) desde Opciones. En la APK hace falta una función nueva en la envoltura Java para guardar/abrir el archivo.
- Mientras tanto la partida sigue igual (elegir mundo, 15 min): esta entrega solo cambia **dónde** se guarda.
- **Dónde:** `cuenta.js` (se vuelve `guardado.js`), `personaje.js`, `ui.js`, `index.html`, Java (exportar/importar).
- **✔ prueba:** cargar un `localStorage` de la 0.9 y comprobar que el personaje 1 conserva todo; exportar → borrar → importar.

Estructura de guardado:
```json
{
  "version": 10,
  "characters": [{
    "id": "uuid", "name": "Nombre", "sex": "M/F", "hair": 0, "hairColor": 0, "clothColor": 0,
    "baseLevel": 1, "jobLevel": 1, "class": "novice", "exp": 0, "jobExp": 0,
    "stats": { "str": 1, "agi": 1, "vit": 1, "int": 1, "dex": 1, "luk": 1 },
    "statPoints": 0, "skills": {}, "skillPoints": 0, "zeny": 0,
    "equipment": { "rightHand": null, "leftHand": null, "armor": null, "garment": null, "shoes": null,
                   "accessory1": null, "accessory2": null, "headTop": null, "headMid": null, "headLow": null },
    "inventory": [], "pets": [], "location": "prontera", "records": {}, "rebirth": 0, "created": 0
  }],
  "sharedStorage": [],
  "settings": {}
}
```
(`jobLevel`, `skillPoints` y `equipment` quedan listos pero vacíos hasta la 0.11 y la 0.12.)

### 0.10.2 · Prontera, ciudad segura
- Mapa real de **Prontera** con su música original, con las mismas herramientas de mapas. Prontera es mucho más grande que los campos (≈ 312×392 celdas): se recorta a la zona centro-sur (fuente, Kafra, tiendas, puerta sur) para no inflar la APK (hoy los 6 mapas pesan 42 MB).
- NPCs con sus sprites originales, se habla tocándolos: **Kafra** (guardar, almacén compartido, teletransporte a los mundos + los servicios actuales), **vendedor de herramientas** (Poción Roja, Ala de Mosca, Ala de Mariposa), **Hollegren** (refinar, pasa aquí desde la Kafra), **estilista** (peinado y colores, lo que hoy hace "Personaje"), **maestros de clase** (el cambio de clase se hace solo aquí), **cuidador de mascotas**.
- Al entrar con un personaje apareces en Prontera. El menú "Elegir mundo" se vuelve el teletransporte de la Kafra.
- **🗂 data.grf:** `prontera` (.rsw/.gnd/.gat/.rsm), sprites de NPC (Kafra, Hollegren, estilista, maestros, vendedor), íconos de Ala de Mosca/Mariposa, ventana de diálogo de NPC y de tienda de `basic_interface`.
- **Dónde:** `tools/` (sacar y renderizar el mapa), `mapa.js` (zona segura, sin monstruos), `ui.js` (diálogos y tiendas), `datos.js` (NPCs).
- **✔ prueba:** entrar a Prontera, hablar con cada NPC, comprar una poción, refinar, teletransportarse.

### 0.10.3 · Salidas de caza sin límite
- Salir caminando por la **puerta sur** al Campo de Prontera; desde la Kafra, a los otros mundos.
- **Sin límite de tiempo.** Hoy la dificultad sube con el tiempo de la partida (aparición `1.2 + t/25` y vida `1 + t/300` en `juego.js`): sin límite crecería para siempre, así que se cambia por **ciclos**: la oleada sube durante ~15 min y vuelve a empezar al matar al MVP; la dificultad base la pone el mapa.
- Los **MVP reaparecen** cada X minutos (con aviso); los jefes intermedios por ciclo.
- Al morir: **−1% de la exp del nivel** (sin bajar de nivel) y vuelves a Prontera con lo recogido. **Ala de Mariposa:** vuelves con todo. **Ala de Mosca:** te mueve a otro punto del mapa.
- Las mejoras al azar al subir de nivel siguen dentro de la salida; los niveles, zeny y cartas ya son del personaje.
- **Balance de zeny y exp** (40k zeny en una partida del primer mapa es demasiado): con un personaje que ya no se reinicia, bajar el zeny por monstruo (hoy `exp × 2`, ×1.5 al ganar) y ajustar la curva de exp. Se fija aquí; el ajuste fino queda para la 1.0.
- El récord por mapa pasa a "mejor salida" (tiempo y muertes).
- **✔ prueba:** salir por la puerta sur, morir y volver con −1%, usar Ala de Mariposa, ver reaparecer un MVP.

---

## 🟡 0.11 · Job Level, Status y SP (en 2 entregas)

### 0.11.1 · Nivel de Job y ventana Status
- **Nivel base y nivel de Job separados**, con barras de Base y Job como en RO. Los puntos de habilidad salen del Job.
- Cambio de clase en el maestro: Job 10 para 1ª clase y Job 40 para 2ª (hoy es nivel base 10 y 40).
- **Ventana Status original** (Str…Luk con sus botones +). Los puntos de atributo por nivel base siguen la tabla de RO pre-renewal, adaptada a la velocidad del Survivor.
- **Botón Auto** que reparte según la build de la clase (los perfiles de la 0.9.3) y reparto a mano cuando quieras. Con esto, las opciones de "+3 atributo" salen de las mejoras al azar.
- **🗂 data.grf:** piezas de la ventana Status y de las barras de Job de `basic_interface`.
- **✔ prueba:** subir de Job, repartir a mano y con Auto, cambio de clase en el maestro con Job 10.

### 0.11.2 · SP, ventana Skill y pasivas
- **SP:** barra azul; cada habilidad gasta SP. Se recupera con INT, Poción Azul o **sentándote** (acción de RO "sentado"). Las habilidades se siguen lanzando solas, pero solo si alcanza el SP; con poco SP se prioriza el ataque básico.
- **Ventana Skill original**: subir habilidades con puntos de Job, con requisitos como en RO.
- **Pasivas clásicas** por clase: Sword Mastery, Increase HP Recovery, Owl's Eye, Vulture's Eye, Double Attack, Increase SP Recovery, Demon Bane, Divine Protection, Enlarge Weight Limit, Discount… (lista exacta por clase al empezar la entrega).
- Las mejoras al azar tipo Survivor quedan como **bonos temporales** de cada salida (se pierden al volver a Prontera).
- **🗂 data.grf:** íconos de las pasivas nuevas, ventana Skill, Poción Azul, sprite de sentado (ya viene en el cuerpo de cada clase).
- **✔ prueba:** quedarse sin SP y recuperarlo sentado; cada clase con sus pasivas.

---

## 🟡 0.12 · Equipo (≈250 ítems, en 3 entregas)
Datos de **rAthena** pre-renewal (`db/pre-re/item_db_equip.yml`): ataque, defensa, peso, nivel, clases que lo usan, slots. Íconos y nombres del `.grf`. Se convierten con una herramienta nueva `tools/hacer_items.py` a `js/items-datos.js` (generado).

### 0.12.1 · Inventario, equipo y armas (~70 ítems)
- **Ventanas originales de inventario y equipo**; equipar/quitar; el arma da ATK y cambia el daño.
- El refinamiento actual del arma pasa al arma equipada.
- **Armas:** Knife (1201), Cutter, Main Gauche, Dirk, Dagger, Stiletto · Sword (1101), Falchion, Blade, Rapier, Scimitar, Saber · Katana, Slayer, Bastard Sword, Two-Handed Sword, Claymore · Bow (1701), Composite Bow, Great Bow, Crossbow, Arbalest · Rod, Wand, Staff, Arc Wand (1601+) · Mace, Club, Morning Star · Spear, Pike, Javelin · Axe, Battle Axe · Jur, Katar · Knuckle básicos.
- **Vendedor de armas** en Prontera; cada mapa suelta las suyas.
- **🗂 data.grf:** íconos (`item\`), ventanas de inventario y equipo.

### 0.12.2 · Armaduras, escudos, capas y botas (~90 ítems)
- **Armaduras:** Cotton Shirt (2301), Jacket, Adventurer's Suit, Mantle, Coat, Mink Coat, Padded Armor, Chain Mail, Full Plate, Silk Robe, Saint's Robe, Mage Coat, Thief Clothes, Tights…
- **Escudos:** Guard, Buckler, Shield, Mirror Shield (nivel bajo-medio). **Capas:** Hood, Muffler, Manteau. **Botas:** Sandals, Shoes, Boots, Greaves.
- **DEF y MDEF reales** (hoy no hay defensa: el daño de los monstruos entra completo).
- **Vendedor de armaduras** en Prontera.

### 0.12.3 · Accesorios, sombreros y botín por mapa (~90 ítems)
- **Accesorios:** Ring, Earring, Necklace, Glove, Brooch, Rosary, Clip, Critical Ring, Safety Ring (Kafra Ring opcional).
- **Sombreros icónicos** (~30-40, nivel bajo-medio): Poring Hat, Bunny Band, Raccoon Hat, Panda Hat, Straw Hat, Magician Hat, Headset, Safety Helmet… (en esta entrega dan sus bonos; se **ven** en la 0.13.1).
- **Botín por mapa:** cada mundo suelta lo suyo según los drops de rAthena de sus monstruos.
- **✔ prueba (las 3):** equipar cada tipo, ver el cambio en la ventana de estado, comprar y vender.

---

## 🟡 0.13 · Equipo visible y slots (en 2 entregas)

### 0.13.1 · Sombreros y escudos visibles
- Sombreros (arriba, medio, abajo) y escudos dibujados sobre el personaje como en RO, con sus anclajes y en las 8 direcciones; `hacer_pj.py` saca sus capas.
- **🗂 data.grf:** sprites de accesorios (`악세사리`) ♂/♀ y de escudos por clase.

### 0.13.2 · Slots de cartas y refinar cada pieza
- Las cartas se insertan en los slots del equipo (como en RO, ya no como mejora al azar). Las cartas que ya tiene el personaje se guardan en el inventario.
- **Hollegren** refina cada pieza (arma +10 con sus probabilidades actuales; armaduras con su tabla).
- **✔ prueba:** insertar carta, refinar armadura, ver el sombrero en las 8 direcciones.

---

## 🟢 0.14 · Ataques especiales de los MVP (en 2 entregas)
Hoy los MVP son jefes fuertes sin habilidades propias. Cada uno recibe 2-3 ataques con sus efectos .str y sonidos originales, avisados para poder esquivarlos.

- **0.14.1:** Baphomet, Golden Thief Bug, Moonlight Flower, Eddga.
- **0.14.2:** Orc Lord, Orc Hero, Osiris, Phreeoni, Dark Lord.
- **🗂 data.grf:** efectos .str y .wav de sus habilidades (ej. Earthquake, Meteor Storm del Dark Lord, invocaciones).
- **✔ prueba:** cada MVP usa sus ataques al menos una vez.

## 🟢 0.15 · Pulido (en 2 entregas)
- **0.15.1 · Logros y opciones completas:** logros (primer MVP, cada mundo, refinar +10, 2ª clase, Renacer…) con su ventana; récords por personaje. Opciones que faltan: vibración (función nueva en Java), joystick fijo, tamaño del HUD.
- **0.15.2 · Tamaño y rendimiento en Android:** la APK pesa ~85 MB (mapas 42 MB, música 12 MB, sprites 11 MB). Cargar solo el mapa en curso, revisar la calidad de los mosaicos y pasar a WebGL solo si en el teléfono baja de 60 FPS con 320 monstruos.

## 🟢 1.0 · Versión estable
- **Balance final** por mapa y por clase con todo lo anterior (equipo, SP, Job). Hoy en la simulación sin moverse el Acólito y el Ladrón a veces no llegan a nivel 40 en 15 min.
- **Pruebas a fondo** en teléfono (Poco F8 Ultra del dueño) y PC, sin errores conocidos.

---

## 🔵 Después de la 1.0
- **Modo clásico** (clic para atacar, monstruos repartidos por el mapa, sin oleadas) **junto** al modo Survivor, que se mantiene.
- Quests con guías y flechas claras (estilo tutorial + indicadores en el mapa).
- Clases 2-2: Cruzado, Sabio, Bardo/Bailarina, Monje, Pícaro, Alquimista.
- Más mundos, monstruos e ítems por tandas: drops de cada mapa → Glast Heim / Morroc altos + materiales de refinado → cartas completas y consumibles → el resto por categorías.
- Desbloquear los mundos en orden; halcón sobre el hombro del Cazador; agua animada; en las Alcantarillas, no ver el agua fuera de los pasillos.

## Riesgos
- **Guardado (0.10.1):** es lo más delicado; por eso va solo, con migración probada y respaldo de las claves viejas.
- **Tamaño de la APK:** Prontera y el equipo visible suman peso; se recorta Prontera y la 0.15.2 revisa todo.
- **data.grf:** de la 0.10.2 en adelante casi todas las entregas necesitan recursos nuevos; conviene que el dueño suba el RAR una vez y se saque todo lo de 0.10 a 0.14 de una sola pasada.
