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

- **Pasos chicos y rápidos.** Cada paso es una actualización que se publica sola, se juega y no rompe el guardado. Al terminarlo: número en `app/build.gradle`, ✅ aquí y la prueba (`tests/smoke.cjs`) en verde.
- En cada paso: **qué cambia**, **dónde** y **✔ prueba**. 🗂 = usa recursos del `data.grf` (ya entregado: RAR de 13 partes, dic 2026).
- El modo Survivor se queda siempre: salidas densas y habilidades automáticas. Lo MMO se va sumando alrededor.

| Fase | Pasos | Qué se gana |
|---|---|---|
| **A · Arreglos y comodidad** | 0.9.1 → 0.9.6 | el juego actual se siente bien |
| **R · Recursos** | R | se saca del .grf todo lo de B a E de una vez |
| **B · Personaje que vive** | 0.10.1 → 0.10.5 | 9 personajes, Prontera, salidas sin límite |
| **C · Atributos, Job y SP** | 0.11.1 → 0.11.4 | el personaje crece como en RO |
| **D · Equipo** | 0.12.1 → 0.13.3 | ~250 ítems, equipo visible, slots |
| **E · Cierre** | 0.14.1 → 1.0 | MVP con ataques, logros, balance final |

---

## Fase A · Arreglos y comodidad

### ✅ 0.9.1 · Animación del personaje
- **La cara se mueve sola al quedarte quieto.** En RO, la cabeza en quieto tiene 3 cuadros (mirar al frente, izquierda y derecha) y el cliente elige uno; el juego los va alternando con el tiempo (`personaje.js`, `deLista`). Arreglo: en quieto, la cabeza usa un solo cuadro.
- **La pose de ataque se queda congelada.** La guardia (acción 4) dura 3 s tras cada habilidad y se revisa antes que andar (`render.js`); como las habilidades salen solas, casi nunca se ve caminar. Arreglo: andar manda sobre la guardia y la guardia dura ~1 s.
- ✔ quieto 5 s sin cambio de cabeza; al caminar después de atacar se usa la acción 1.

### ✅ 0.9.2 · Monstruos y jefes que no se atoran
- El campo de caminos (`mapa.js`) cubre 90 celdas alrededor de ti; fuera de él, o en celdas sin camino, el monstruo va en línea recta y se pega a muros y orillas. Los jefes nunca se reubican.
- Arreglo: monstruo que pasa ~2 s sin avanzar se reubica en un punto con camino; el empuje de los golpes y la separación entre monstruos no los dejan en celdas sin camino; también aplica a jefes.
- **Angeling y los jefes:** nacen en el borde de la vista (no lejos), se reubican si se atoran y la barra del HUD sale cuando entran en pantalla.
- ✔ ningún monstruo más de 5 s sin camino; cada jefe visible en menos de 30 s.

### ✅ 0.9.3 · Opciones: gráficos, FPS y sonido
- **Gráficos:** calidad (resolución del canvas Alta/Media/Baja), efectos todos/reducidos, cadáveres sí/no, números de daño sí/no, mostrar FPS.
- **FPS:** 30, 60 o sin límite (en el WebView de Android el máximo es la frecuencia de la pantalla, 120 Hz en el Poco). Sin límite queda por defecto.
- **Sonido:** música, efectos y sonidos de monstruos por separado; silenciar al minimizar.
- Se guarda en `ro-opciones` (`ro-vol` se migra).
- ✔ cada opción se conserva al recargar.

### ✅ 0.9.4 · Mapas y mascota
- **Textura del suelo revuelta:** la V de cada celda iba volteada; en Morroc la arena salía a cuadros y en los acantilados se mezclaban pedazos. Ahora va tal cual.
- **Texturas que no se encontraban** por mayúsculas (`BACKSIDE.bmp` vs `backside.bmp`): se buscan sin distinguir. La cara trasera de las paredes (`backside`) queda invisible: en negro tapaba partes del mapa.
- **Fuera del mapa:** negro como en RO (antes verde) y sin agua donde no hay suelo (borde de las Alcantarillas).
- **Rendimiento (Payon, Aldea Orca):** el suelo se cargaba a pedazos mientras caminabas y se soltaba; ahora todo el mapa se carga y decodifica una vez al entrar, con pantalla de carga.
- **Mascota:** te sigue a unos pasos, pasea cerca cuando te detienes, te mira, respeta paredes y reaparece a tu lado si se atora (antes iba pegada a tus pies y atravesaba todo).
- Los 6 mapas se regeneraron desde el `data.grf`.
- ✔ cada mapa termina de cargar; la mascota no pisa paredes, pasea y te sigue.

### 0.9.5 · Atributos y cartas claros + Auto
- Cada atributo con nombre claro, qué hace y a qué clases conviene. Ej.: "DES (Destreza): +2% daño y +3% vel. de proyectil · mejor para Arquero, Cazador, Mago".
- Cada carta dice "Recomendada para: …" y se marca si sirve a tu clase.
- **Auto al subir de nivel** con perfil elegible (Mago INT-DES, Guerrero FUE-AGI, Ladrón AGI-FUE, Arquero DES-AGI, Acólito INT-VIT, Mercader FUE-VIT): elige solo la opción sin pausar. Apagado, eliges tú.
- ✔ partida con Auto que llega sola a 2ª clase.

### 0.9.6 · Menú e identidad estilo RO
- Pantalla de inicio y menús con las piezas originales de la interfaz de RO (ventana de login, botones, fondos): fácil de entender y sin romper la estética.
- Menú ordenado: Jugar, Personaje, Opciones (con pestañas Gráficos / Sonido / Controles / Actualizador), Salir.
- **Cómodo en PC:** la interfaz se escala bien en pantallas grandes, con ratón y teclado (Esc para atrás); en el teléfono, botones grandes.
- **Ícono:** el ícono de Ragnarok que entregó el dueño, para la APK y el menú. Es arte de fan, no del .grf; se usa por decisión del dueño.
- 🗂 piezas de la interfaz de login y de `basic_interface`.
- ✔ el menú se recorre con táctil, ratón y teclado.

---

## Fase R · Sacar recursos (una sola vez)
Descomprimir el RAR y sacar del `data.grf` todo lo que piden las fases B a E, para no volver a abrirlo en cada paso:
- Mapa de **Prontera** (completo: el tamaño de la APK no es prioridad para el dueño).
- Sprites de NPC: Kafra, Hollegren, estilista, vendedores, maestros de clase, cuidador de mascotas y los NPCs de adorno de Prontera.
- Interfaz: diálogo de NPC, tienda, inventario, equipo, Status, Skill, barras de Job y SP, login.
- Íconos de ítems y consumibles (Poción Roja/Azul, Ala de Mosca/Mariposa), de pasivas y de los ~250 ítems de la fase D.
- Sprites de sombreros (arriba, medio, abajo) y escudos ♂/♀ por clase.
- Efectos .str y sonidos de los ataques de los 9 MVP.
- Música de Prontera.

---

## Fase B · Personaje que vive (0.10)

### 0.10.1 · 9 personajes y guardado nuevo
- Selección estilo login de RO: 9 ranuras en 3 páginas; crear y borrar con confirmación.
- Guardado en `ro-guardado` (estructura abajo). **Migración automática:** el personaje actual pasa a la ranura 1 con su zeny, mejoras Kafra, refinamiento, mascotas, Renacer y récords; las claves viejas se quedan de respaldo.
- **Exportar e importar** el guardado desde Opciones (en la APK, función nueva en Java para guardar/abrir el archivo).
- La partida sigue igual (elegir mundo, 15 min): solo cambia dónde se guarda.
- ✔ cargar un guardado de la 0.9 y que no se pierda nada; exportar → borrar → importar.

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

### 0.10.2 · Prontera
- Al entrar con un personaje apareces en **Prontera**: zona segura, sin monstruos, con su música original. Caminas con los mismos controles.
- Salida por la **puerta sur** al Campo de Prontera (la partida de 15 min de siempre, por ahora).
- 🗂 mapa y música de Prontera (fase R).
- ✔ entrar, caminar, salir por la puerta sur, volver.

### 0.10.3 · NPCs de Prontera
- Se habla tocándolos (o con clic), con la ventana de diálogo original.
- **Con función:** Kafra (guardar, almacén compartido, teletransporte a los mundos + mejoras actuales), Hollegren (refinar, pasa de la Kafra a él), estilista (peinado y colores), cuidador de mascotas (elegir mascota).
- **Todos los demás NPCs de Prontera** puestos en su lugar y usables: al hablarles dicen **"Próximamente"** hasta que tengan función (vendedores, maestros de clase, etc.).
- ✔ hablar con cada NPC; los de "Próximamente" no rompen nada.

### 0.10.4 · Inventario de consumibles y vendedor de herramientas
- Inventario básico (solo consumibles por ahora) con su ventana original.
- **Vendedor de herramientas:** Poción Roja, Poción Azul (lista para la 0.11.3), Ala de Mosca, Ala de Mariposa.
- Atajos para usar pociones y alas en la barra.
- ✔ comprar, usar en partida, que se guarde.

### 0.10.5 · Salidas de caza sin límite
- **Sin límite de tiempo.** La dificultad, que hoy crece con el tiempo y crecería para siempre, pasa a **ciclos**: sube ~15 min y vuelve a empezar al matar al MVP.
- **MVP que reaparecen** cada X minutos, con aviso.
- **Morir:** pierdes 1% de la exp del nivel (sin bajar de nivel) y vuelves a Prontera. **Ala de Mariposa:** vuelves con todo. **Ala de Mosca:** te mueve a otro punto.
- **Maestros de clase:** el cambio de clase se hace con ellos en Prontera (en la salida te avisa que ya puedes).
- **Bajar zeny y exp** (40k zeny en el primer mapa es demasiado) ahora que el personaje no se reinicia.
- Récords por personaje: mejor salida por mapa.
- ✔ salir, morir y volver con −1%, Ala de Mariposa, MVP que reaparece, cambio de clase en Prontera.

---

## Fase C · Atributos, Job y SP (0.11)

### 0.11.1 · Nivel de Job
- Nivel base y **nivel de Job** separados, con sus barras como en RO. El cambio de clase pide Job 10 (1ª) y Job 40 (2ª).
- ✔ subir de Job y cambiar de clase con el maestro.

### 0.11.2 · Ventana Status y Auto
- Puntos de atributo por nivel base con la **ventana Status original** (Str…Luk con sus +).
- **Botón Auto** con el perfil elegido (los de la 0.9.5) y reparto a mano cuando quieras. Las opciones "+3 atributo" del Survivor salen de las mejoras al azar.
- ✔ repartir a mano y con Auto.

### 0.11.3 · SP
- Barra azul; cada habilidad gasta SP. Se recupera con INT, Poción Azul o **sentándote** (acción de RO). Las habilidades siguen saliendo solas si alcanza el SP; con poco SP, ataque básico.
- ✔ quedarse sin SP y recuperarlo sentado.

### 0.11.4 · Ventana Skill y pasivas
- **Ventana Skill original**: puntos de Job, requisitos como en RO.
- **Pasivas clásicas** por clase (Sword Mastery, Increase HP Recovery, Owl's Eye, Vulture's Eye, Double Attack, Increase SP Recovery, Demon Bane, Divine Protection, Discount…).
- Las mejoras al azar tipo Survivor quedan como **bonos temporales** de cada salida.
- ✔ cada clase con sus pasivas.

---

## Fase D · Equipo (0.12 y 0.13)
Estadísticas de **rAthena** pre-renewal (`db/pre-re/item_db_equip.yml`) + íconos y nombres del `.grf`, convertidos con `tools/hacer_items.py` → `js/items-datos.js`.

### 0.12.1 · Armas e inventario completo
- Ventanas originales de inventario y equipo; equipar y quitar; el arma da ATK. El refinamiento actual pasa al arma equipada.
- ~70 armas: Knife (1201), Cutter, Main Gauche, Dirk, Dagger, Stiletto · Sword (1101), Falchion, Blade, Rapier, Scimitar, Saber · Katana, Slayer, Bastard Sword, Two-Handed Sword, Claymore · Bow (1701), Composite Bow, Great Bow, Crossbow, Arbalest · Rod, Wand, Staff, Arc Wand (1601+) · Mace, Club, Morning Star · Spear, Pike, Javelin · Axe, Battle Axe · Jur, Katar · Knuckle básicos.

### 0.12.2 · Armaduras, escudos, capas y botas
- ~90 piezas: Cotton Shirt (2301), Jacket, Adventurer's Suit, Mantle, Coat, Mink Coat, Padded Armor, Chain Mail, Full Plate, Silk Robe, Saint's Robe, Mage Coat, Thief Clothes, Tights… · Guard, Buckler, Shield, Mirror Shield · Hood, Muffler, Manteau · Sandals, Shoes, Boots, Greaves.
- **DEF y MDEF reales** (hoy el daño de los monstruos entra completo).

### 0.12.3 · Accesorios y sombreros
- ~90 piezas: Ring, Earring, Necklace, Glove, Brooch, Rosary, Clip, Critical Ring, Safety Ring · sombreros icónicos (~30-40): Poring Hat, Bunny Band, Raccoon Hat, Panda Hat, Straw Hat, Magician Hat, Headset, Safety Helmet…

### 0.12.4 · Tiendas y botín por mapa
- Vendedores de armas y armaduras en Prontera (dejan de decir "Próximamente").
- Cada mundo suelta lo suyo según los drops de rAthena de sus monstruos.
- ✔ (0.12.x) equipar cada tipo, ver el cambio en Status, comprar y vender.

### 0.13.1 · Sombreros visibles
- Arriba, medio y abajo dibujados sobre la cabeza en las 8 direcciones, como en RO.

### 0.13.2 · Escudos visibles
- El escudo en la mano, por clase y sexo.

### 0.13.3 · Slots de cartas y refinar cada pieza
- Las cartas se insertan en los slots del equipo; las que ya tiene el personaje pasan al inventario.
- Hollegren refina cada pieza (arma con sus probabilidades actuales; armaduras con su tabla).
- ✔ insertar carta, refinar armadura, ver sombrero y escudo en las 8 direcciones.

---

## Fase E · Cierre

### 0.14.1 · Ataques de MVP (1ª tanda)
- Baphomet, Golden Thief Bug, Moonlight Flower y Eddga: 2-3 ataques cada uno, con sus efectos y sonidos originales y aviso para esquivar.

### 0.14.2 · Ataques de MVP (2ª tanda)
- Orc Lord, Orc Hero, Osiris, Phreeoni y Dark Lord.

### 0.15.1 · Logros
- Primer MVP, cada mundo, refinar +10, 2ª clase, Renacer…, con su ventana; por personaje.

### 0.15.2 · Opciones que faltan
- Vibración (función nueva en Java), joystick fijo, tamaño del HUD.

### 1.0 · Versión estable
- **Balance final** por mapa y por clase con todo puesto (equipo, Job, SP).
- **Pruebas a fondo** en el teléfono del dueño y en PC, sin errores conocidos.

---

## 🔵 Después de la 1.0
- **Modo clásico** (clic para atacar, monstruos repartidos, sin oleadas) junto al Survivor.
- **Quests con guías y flechas** (tutorial + indicadores en el mapa), muy fáciles de entender.
- Clases 2-2: Cruzado, Sabio, Bardo/Bailarina, Monje, Pícaro, Alquimista.
- Ítems por tandas: drops de cada mapa → Glast Heim / Morroc altos + materiales de refinado → cartas completas y consumibles → el resto por categorías.
- Más mundos y monstruos; desbloquear mundos en orden; halcón en el hombro del Cazador; agua animada; en las Alcantarillas no ver el agua fuera de los pasillos.

## Riesgos
- **Guardado (0.10.1):** lo más delicado; va solo, con migración probada y respaldo.
- **Cambio de clase solo en Prontera (0.10.5):** cambia el ritmo del Survivor; si se siente lento, se puede permitir en la salida con un objeto.
- **Tamaño de la APK:** sube con Prontera y el equipo; no es prioridad para el dueño (teléfono de 16 GB de RAM), así que no se recorta contenido.
