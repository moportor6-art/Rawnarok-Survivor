# Ruta de desarrollo · Ragnarok Survivor

## 📌 PLAN POR VERSIONES (dic 2026) · manda sobre el resto de este archivo

✅ hecho y subido · 🟡 hecho, falta probar en tu celular · ⬜ pendiente

### YA HECHO (0.9 → 0.15.6)
- ✅ 0.9.x Arreglos y comodidad · 0.10.x Personajes, Prontera, NPCs, minimapa, inventario · 0.11.x Job, Status, SP, Skill
- ✅ 0.12.x–0.13.x Equipo de rAthena, tiendas, botín, cartas, refinar, sombreros y escudos visibles, servicios de ciudad
- ✅ 0.14.0 Combate de RO · 0.14.1 Pulido visual · 0.14.2 Ataques de los 9 MVP · 0.15.1 Logros
- 🟡 0.15.2 Armas visibles y vibración
- 🟡 0.15.3 Editor del HUD completo
- 🟡 0.15.5 Equipar lo mejor y vender sobrantes
- 🟡 0.15.6 Balance primera pasada + flechas que atraviesan + MVP más duros

### SIGUIENTE (dic 2026)
- 🟡 0.42-0.47 hechas y subidas (armas al atacar, pausa global de habilidades, atributos, ataques de monstruos, 25 monstruos de rango): faltan probar en el celular.
- ✅ **0.48 · Mega ampliación HD (personaje):** 1199 capas (cuerpos, cabezas, armas, sombreros, escudos, custom) ampliadas 2× con Real-ESRGAN conservando los índices de paleta (`tools/upscale_pj.py`, `assets/hd/pj/`, `js/hd-pj.js`): los colores de pelo, ropa y tintes siguen funcionando; con «Calidad Mejorada» `personaje.js` usa la hoja 2× (`canvas.k`). 
- ✅ **0.49 · Mega ampliación HD (interfaz):** marcos, botones, barras, ventana de estado, atajos, botones de Navegación, ícono MVP, Kafra, Mapa Mundial, fondos de título/menú/carga y minimapas ampliados 2× (`upscale.py ui`, `assets/hd/ui/`); en CSS la clase `hd` de `<html>` (puesta por `CALIDAD`) cambia las imágenes y duplica los cortes de `border-image` (bloque final de `estilo.css`).
- ✅ **0.50 · Balance medido:** arreglado un fallo real de la 0.45 (`cargaT` chocaba con `comportamientos.js` → ahora `mvCargaT`); ataques de monstruos normales a 0.6× daño, enfriamiento ×1.4 y tope de 1 lanzamiento cada 1.1 s; veneno de los normales más suave; drops de equipo ×0.3 y cartas ×0.04 (antes 80-324 piezas y 126-710 cartas por 10 min, ahora ~14-44 y ~7-69); prueba larga de 90 s en `pay_fild08` en el smoke. Nota: `gef_fild10` sigue siendo duro para el cazador-bot (muere ~390 s incluso sin ataques de monstruos; el bot no esquiva).
- ✅ **0.51 · Contenido a medias:** paletas de ropa de Royal Guard y Ranger (7 cada una, nombres `로얄가드`/`레인저`); cartas custom 307 → 383 (daño mágico por elemento `atk_*`, resistencia por elemento `res_*`, daño a jefes `jefe`, coste de SP `spCoste`, reducción de lanzamiento → ASPD, daño de habilidad suelto); **arreglo:** `G.D.mod` no existía, así que los bonos `raza_/tam_/ele_` de las cartas nunca se aplicaban (ahora sí); minijefes Mavka (Pay Dun), Violy (Glast Heim) y Dimik (Dungeon de Geffen) con sprites originales y sus habilidades de `mob_skill_db`; Auto Guard (aura dorada, 80 % menos de daño 3.5 s; Golem, Doppelganger, Dimik) y Cloaking (translúcido hasta que te acercas o lo golpeas; Frilldora, Hode, Sand Man); botones de velocidad x1/x2/x4/x5/x10 (pieza `h-vel` del editor del HUD; varios pasos de simulación por cuadro, solo en partida); pruebas del smoke más robustas (render y Emperium).
- ✅ **0.51.1:** las piezas con cartas muestran el bono de cada carta (✦) y el arma con cartas insertadas suelta un destello dorado.
- ✅ **0.52 · Rendimiento de efectos:** las hojas de 12 efectos (Storm Gust 1950×11736 px = 91 MB, Lord of Vermilion 13373 px, Benedictio, etc.) superaban la textura máxima de la GPU del celular y se dibujaban por la vía lenta (FPS a ~50 con Storm Gust en clases altas). Ahora van en páginas de 2048×2048 (`tools/reempacar_efectos.py`; cuadro con 7º valor = página, `pag` en el efecto; HD en 4096×4096).
- ✅ **0.52.1:** tope de superficie de efectos aditivos por cuadro (2.2× la pantalla; se omiten los más viejos) y ajuste automático: si los FPS caen por debajo de ~85 % de la meta (60, o el límite elegido) el tope baja hasta 0.2× y vuelve a subir al recuperarse. El daño no cambia, solo qué se dibuja.
- ✅ **0.52.2:** tope visual del tamaño de cada efecto original (máx. 80 % del ancho de pantalla; el área de daño no cambia) y presupuesto de superficie por cuadro bajado a 1× la pantalla. Medido con `tools/perfil.cjs`: dibujo de ~23 ms a ~12 ms con un Mago de INT alta.
- ✅ **0.53:** dificultad y economía. Jefes y MVP escalan con tu nivel (vida ×(1+(nv-25)/6)^1.15 y más con el tiempo), los monstruos normales aguantan y pegan más desde el nivel 40; zeny por monstruo ×0.12 y cofres de jefe con menos zeny (antes ~700 mil por salida). Corregido: el escalado usaba `P` inexistente. `tools/jefes.cjs` mide cuánto tarda en caer un jefe. Pendiente: capas/robes visibles (el `data.grf` trae `sprite/로브/`).
- ✅ **0.54:** artesanía y más equipo. Nuevo NPC «Herrero de leyendas» (Prontera): fabrica 126 piezas únicas del servidor (armas por tipo, armaduras, escudos, capas, zapatos, sombreros, accesorios; 3 niveles) con zeny + materiales reales de RO (Iron Ore, Steel, Oridecon, Elunium, Star Crumb… que caen de cualquier monstruo y los raros —Evil Horn, Emperium, etc.— de los 26 jefes/MVP con sus drops de rAthena). Lo que se fabrica ya no cae como botín. Tandas nuevas: +180 piezas originales de RO en las tiendas (armas 208, armaduras 87, sombreros/acc. 109) y ~350 piezas de misión/MVP como botín de jefes según su nivel. Economía: comprar cuesta el doble del valor (vender igual), refinar ~2× más caro, mercenarios ×2. `tools/hacer_materiales.py`.
- ✅ **0.54.1:** vender ya no rompe la economía (piezas del servidor ×0.04 del valor, originales ×0.25; antes ~30 mil z cada una), materiales visibles en el Inventario (no se venden) y drops comunes de materiales ~4× más raros (el nivel 1 salía en una sola salida).
- ✅ **0.54.2:** piezas de nivel alto usables: el requisito cuenta el nivel base, el 80 % del nivel de la salida en curso o el 80 % del mejor nivel de salida que hayas alcanzado (`pj.nivelMax`); antes las del servidor pedían nivel base 99, imposible.
- ✅ **0.55.2:** clima (lluvia, arena) con un relleno de patrón en vez de decenas de drawImage por cuadro; con «Ver FPS» el contador muestra además el tiempo de CPU de simular («act») y de dibujar («dib») en ms: si los FPS caen con esos números bajos, el cuello es la GPU (relleno de pantalla), no el JavaScript.
- ✅ **0.55.1:** rendimiento del 3.er mapa en adelante: la sombra de cada monstruo era un relleno de trazado (hasta ~360 por cuadro); ahora es una elipse prehecha estampada con drawImage (misma apariencia). `tools/perfil.cjs` sigue sirviendo para medir.
- ✅ **0.55:** armas con ataque físico y mágico separados (estilo Lineage 2: Mago/Sacerdote usan sobre todo el mágico), «Ideal: clases» en cada arma, nuevo mod `danoMag`, etiquetas claras (Fuerza, Inteligencia, velocidad de lanzar habilidades…), bonos de forja por familia de arma (+Inteligencia, menos coste de SP… para magos; +Fuerza/crítico para guerreros; etc.) que crecen con el nivel de la receta, y filtro del Herrero de leyendas por clase (cicla: mi clase / cada familia / todas). Dificultad: jefes ~4× más vida a nivel alto (exponente 1.55, más con el tiempo y la dificultad del mapa) y monstruos normales más fuertes desde el nivel 30. Rendimiento: las sombras de los monstruos son una elipse prehecha (antes 320 rellenos de trazado por cuadro en el 3.er mapa, ~20 ms).
- ⬜ Íconos custom (~430 ítems del servidor): descartado por ahora (el `ragnarock.grf` usa un cifrado propio que no se puede leer; si el dueño pasa los íconos sueltos, se agregan).
- ⬜ 0.99 pulido y pruebas de FPS (dueño) → 1.0 → modo clásico MMO.

### 🔴 URGENTE / ALTA (para llegar a la 1.0)
- ✅ **0.16.0 · Evoluciones de habilidades** (habilidad al máximo + pasiva nv 3+ = versión evolucionada: ×2 daño, −20% recarga, más proyectiles/rebotes/área; 25 evoluciones en `EVOLUCIONES`, `habEf` en juego.js)
- ✅ **0.16.1 · Objetos del suelo y descartar:** Carne (cura 50%), Lupa (imán de botín), Botella de fuego (bomba de pantalla), íconos originales (`tools/hacer_objetos.py`) · botón Descartar (3 por salida) al subir de nivel
- ✅ **0.16 extra · Guía y caminata automática:** Navegación con «★ Siguiente objetivo» (misión activa → su mundo; si no, el próximo mundo sin superar por dificultad), tecla G, opción «Caminar solo hacia la guía» (sin teletransportar, cualquier control la cancela). Prontera tiene ahora una puerta a cada uno de los 6 mundos. Drops: ya son por monstruo (rAthena `DROPS_EQ`), el Poring solo suelta un Cuchillo.
- ✅ **0.16.2 · Cofres con premios múltiples y Maldición:** el cofre de jefe da 3 premios y el de MVP 5 (evolución si hay, mejoras, zeny, vida/SP, equipo de su tabla rAthena, carta) · Maldición 0-5 al elegir mundo: +20% vida, +15% daño y +10% apariciones por nivel, a cambio de +25% exp/zeny/drops/cartas por nivel y +1/+2 premios por cofre (`premiosCofre`, `recompMald` en juego.js)
- ✅ **0.17.0 · Pulido de RO:** Cross Impact y Rolling Cutter (Assassin Cross; íconos y efectos .str originales del cliente, `tools/hacer_efectos_extra.py`, sonido de Sonic Blow por no existir uno propio) con sus evoluciones · círculo mágico original (`magic_ring_a`) girando en los avisos de MVP y al lanzar habilidades de área · icono original de MVP junto al jefe · ventana de Navegación con las piezas originales (botones, cierre, barra inferior)
- ✅ **0.17.1 · Mercenario y NPCs:** el mercenario contratado se dibuja (sprite original de RO: arquero Hunter con arco, lancero Knight con lanza, espadachín con espada), te sigue y pelea solo (flecha del arquero, cuerpo a cuerpo los demás) · sprite de sentado (acción 2) tras 1.5 s quieto · NPCs sin función ahora tienen: guías y guardias (objetivo, llevarte a la puerta, caminar solo), rumores (monstruos, elementos y debilidades del próximo mundo), logros, récords por mundo, viajero, letrero, vendedores de comida, mascotas y mercenarios (ya nadie dice «Próximamente»)
- ✅ **0.18.0 · Colección:** Enciclopedia de monstruos (`js/bestiario.js`, BEST, tecla B y botón en la pausa): fichas con elemento/raza/tamaño, botín conocido y bonos permanentes por bajas (+3/+6/+10% de daño contra ese monstruo y −3/−6% del daño que te hace; un mundo completo da +3% exp) · misiones del tablón con «Guiar» y «Caminar solo» hacia su mundo y seguimiento de misiones activas en el HUD (`h-mision`, editable) · títulos: cualquier logro conseguido se puede usar como título junto a tu nombre
- ✅ **0.19.0 · Desbloqueos, Segador y comodidades:** (1) **Desbloqueos** (`js/desbloqueos.js`, DESB): los mundos se abren en cadena al superar otro (Payon ← Campo de Prontera, Geffen ← Payon, Morroc ← Geffen, Glast Heim ← Morroc; Alcantarillas libre; un récord previo en ese mundo lo mantiene abierto) y las ranuras de personaje 4-6 / 7-9 se abren con 5 / 15 logros de la cuenta (una ranura con personaje siempre está abierta); candados en la ventana de mundos, la selección y las puertas de Prontera; la guía no apunta a mundos cerrados. (2) **Arcanas**: 8 arcanas (Sol, Luna, Estrella, Torre, Justicia, Fortuna, Emperatriz, Muerte) que se abren con un logro y se eligen en la ventana de mundos; cada una da una ventaja con su precio. (3) **El Segador** (`js/segador.js`, sprite `wraith_dead` del cliente): llega 2 min después de empezar un ciclo nuevo (o a los 11 min con Maldición ≥ 3; −4 min con la arcana «La Muerte»), atraviesa muros, se acelera cada 20 s hasta 1.35× tu velocidad y pega el 35% de tu vida máxima; tiene 150 000 de vida. (4) **Emoticonos** (`js/emoticonos.js`, 48 originales de `emotion.spr`): botón que despliega la barra y la pliega al elegir (editable en el editor del HUD, pieza `h-emo`), Alt+1…9, y tu mercenario y mascota te imitan. (5) **Mapa Mundial** (`js/mundial.js`, imagen original `worldmap.jpg`, tecla M o botón en Navegación): un marcador por mundo con candado/✔ y Guiar / Caminar solo. (6) **Prefijo y sufijo de cartas**: 1ª carta → prefijo, 2ª → sufijo en el nombre de la pieza (`CARTA_NOMBRE`). (7) **Tintes** (`js/tintes.js`, la Estilista): 12 tintes de 1 500 z para ropa y pelo, de por vida, que solo pintan la ropa/pelo y conservan las sombras. (8) **Comportamientos** (`js/comportamientos.js`, COMP): pasivos, manadas, invocadores (Orc Lady, Thief Bug ♀, Evil Druid), ladrones (te roban el 6% del zeny y huyen) y los que huyen heridos; la enciclopedia muestra la conducta. Herramientas nuevas: `tools/hacer_emoticonos.py`, `tools/hacer_segador.py`. Prueba: paso «0.19» del smoke.
### 🟠 CONTENIDO (antes de la 1.0: la estable lleva todo)
- ✅ **0.20 · Clases 2-2:** Cruzado, Sabio, Bardo/Bailarina, Monje, Pícaro, Alquimista con sus formas trans (Paladín, Profesor, Clown/Gypsy, Campeón, Stalker, Creador): cuerpos, armas, 41 habilidades con íconos y efectos originales, metas y evoluciones (`js/clases2.js`, `tools/hacer_clases.py`, `hacer_iconos_clases.py`). **Pendiente:** 3ª clases (Rune Knight, etc.)
- ✅ **0.21 · Clases extra:** Super Novice, Taekwon, Soul Linker, Ninja, Gunslinger (se abren con logros: nivel 30, 1000 muertes, 10 MVP, todos los mundos, ciclo 2; `DESB.claseAbierta`)
- ✅ **0.22 · Más ciudades:** Geffen, Payon, Morroc y Alberta (mapas, minimapas y música originales) con Kafra, tiendas, maestros, viaje de pago entre ciudades, Ala de Mariposa a la ciudad guardada y pines en el Mapa Mundial
- ✅ **0.23 · Más mundos, monstruos y MVP + mazmorras con pisos:** Pirámides de Morroc, Cueva de Payon, Dungeon de Geffen (4 pisos que cambian de mapa con el tiempo) y Playa de Comodo; 26 monstruos nuevos y 4 MVP (Pharaoh, Doppelganger, Dracula, Drake) con sus ataques; puertas desde cada ciudad
- ✅ **0.24 · Monturas, compañeros y oficios:** Peco Peco (sprite original bajo el personaje, +25% mov.), Carro, Homúnculos (Lif, Amistr, Filir, Vanilmirth) y Lobo, Forja (Hollegren) y Alquimia (`js/monturas.js`, MONT). Cocina ya existía (chef)
- ✅ **0.25 · Mundo vivo:** hora del día (día de 6 min: amanecer, día, atardecer y noche con tinte y luz del jugador; las mazmorras son interiores) · clima (lluvia, tormenta con rayos que dañan monstruos, niebla, tormenta de arena y nevada) con texturas y sonidos originales (`tools/hacer_clima.py`) · cada clima y la noche potencian o debilitan elementos de tus ataques; de noche No-muertos, Demonios y Fantasmas pegan +15% y dan +10% exp · elemento de cada mapa (`CFG` en `js/mundo.js`, según la tabla de RO) · 4 conductas nuevas de monstruos (Embosca/enterrado, Embiste, Estalla al morir, Se regenera) visibles en la enciclopedia
- ✅ **0.26 · Comodidad:** zoom de la cámara (0.7×-1.6×: rueda, teclas +/−, pellizco de dos dedos u Opciones) · tamaño del texto (pequeño/normal/grande/enorme, escala todas las reglas de fuente del CSS) · tutorial inicial en dos partes (ciudad y primera salida, adaptado a celular o PC, saltable y repetible desde Opciones; `js/tutorial.js`) · Peluquería de la Estilista con 19 peinados originales nuevos (24-42, ♂/♀, 9 colores, 1,200 z cada uno, `tools/hacer_peinados.py`) junto a los tintes de la 0.19 · **Idiomas: descartado por el dueño (el juego es solo en español)**. Emoticonos y tintes ya estaban desde la 0.19
- ✅ **0.27 · Modo sin red:** grupos de IA (3 aventureros contratables) · Arena de 5 duelos contra jugadores de IA · defensa del Emperium en el castillo de Payon (8 min) · ranking local
- ✅ **0.28 · Casino y eventos de temporada:** Casino de Prontera (tragamonedas, dados, ruleta, blackjack) · eventos de Halloween, Navidad y Primavera por fecha con fichas, tienda y bonos
- ✅ **0.29 · Modo clásico:** toca/clic para caminar y atacar (solo atacas lo que tocas), población fija sin oleadas, sin Segador, +25% exp; casilla en Opciones
- ✅ **0.30 · Calidad Clásica / Mejorada:** opción en Opciones; íconos (ítems, habilidades, cartas) y las 189 hojas de sprites de monstruos/NPC ampliadas 2× con Real-ESRGAN (`tools/upscale.py`, mezcla 25 %) en `assets/hd/`. El personaje por capas, efectos y marcos de interfaz no se amplían
- ✅ **0.31 · Mapas en alta definición:** 16 mapas re-renderizados a 1.5× (`assets/mapas/<id>/hd/`, `js/mapa-hd.js`), opción «Calidad de mapas» y sprites nítidos/suaves. Faltan los mapas de pisos de mazmorra secundarios (se usan en normal)
- ✅ **0.32 · Arte de menú y pantallas de carga en alta calidad:** 19 ilustraciones oficiales al azar en menú, selección y carga; opción para volver al fondo original
- ✅ **0.33 · Ítems custom (fase 1):** 1.128 ítems equipables del servidor del dueño (464 armas, 211 armaduras, 174 sombreros, 111 accesorios, 81 zapatos, 65 capas, 22 escudos) con ícono, estadísticas leídas de la descripción y botín por nivel. **Pendiente (fase 2):** cartas custom (460), aspecto visible de sombreros/escudos/armas custom, disfraces y habilidades/bonos de set/refinamiento que otorgan (ver `tools/omitidos_custom.txt`)
- ✅ **0.35 · Ítems custom (fase 2):** 291 cartas del servidor convertidas en cartas de equipo (`js/cartas-custom.js`, `tools/hacer_cartas_custom.py`): solo entran en su tipo de pieza (arma, armadura, calzado, sombrero, capa, escudo, accesorio), con bonos reales de estadísticas, ATK/MATK, vida/SP, crítico, ASPD, esquiva y daño contra elemento/raza/tamaño (`ele_*`, `raza_*`, `tam_*`); caen de monstruos de nivel parecido y de MVP; no entran en las mejoras de la partida. 163 sombreros y 15 escudos custom ahora se ven en el personaje (`js/visual-custom.js`, `tools/hacer_visual_custom.py`). Límites: el `ragnarock.grf` viene cifrado y no se puede leer (solo se usan sprites que también están en el `data.grf`); quedan sin interpretar las 231 cartas que solo tienen habilidades, sets o bonos de refinamiento.
- ✅ **0.36 · Terceras clases:** 12 clases (Rune Knight, Royal Guard, Ranger, Warlock, Sorcerer, Arch Bishop, Mechanic, Guillotine Cross, Shadow Chaser, Minstrel/Wanderer, Sura, Genetic) que salen de cada clase trascendente al llegar a Job 40 (`NIVEL_TERCERA_CLASE`, maestro de clase o al subir de nivel). `js/clases3.js`: 48 habilidades nuevas (3 activas + 1 pasiva por clase, con íconos y efectos originales de RO) y 36 evoluciones; conservan las habilidades de su clase anterior. Cuerpos ♂/♀ del cliente (`tools/hacer_clases.py <grf> <www> clase1,clase2…`) e íconos (`hacer_iconos_clases.py`); usan el equipo y las armas de su rama. Royal Guard y Ranger no traen paletas de ropa en el cliente.
- ✅ **0.37 · Guardián de los Mundos y salidas de 30 min:** cada salida dura ahora 30 minutos (`DURACION = 1800`, `ESC_TIEMPO`): oleadas, jefes, aparición de enemigos, crecimiento de vida y Segador se estiran a ese ritmo (misma curva que antes, al doble de largo). Todos los mundos están bloqueados salvo el Campo de Prontera y se abren en cadena al superar el anterior (`DESB.REQ_MUNDO`, ahora también las Alcantarillas). Nuevo NPC llamativo en Prontera (grande, con aura dorada y estrella flotante, `rol: 'guardian'`): muestra el estado de cada mundo, deja ir a los abiertos y paga un premio una sola vez por mundo superado (`pj.guardian.cobrado`).
- ✅ **0.38 · Fondos completos (pulido):** pantalla de carga y fondos de menú/selección ya no se recortan ni dejan barras negras: la ilustración original va entera sobre una copia ampliada y desenfocada de sí misma que llena toda la pantalla (canvas en la carga, `::before/::after` con `--fondo` en el menú); el HUD y los avisos se ocultan mientras carga el mapa.
- ✅ **0.38.1 · Arreglos:** «vender sobrantes» ya funciona (antes casi todo con bonos contaba como valioso y vendía 0; ahora solo es valioso lo que compite con lo mejor de su tipo, además de candado/refinado/cartas/precio alto); destello del ataque básico más grande (escala 0.45 → 1.0).
- ✅ **0.39 · Gráficos claros y más HD:** Opciones → Gráficos con preset de calidad (Rendimiento / Equilibrado / Mejorada / Máxima / Personalizado) y cada ajuste con su explicación (imagen, mapas, estilo de sprites, resolución, efectos, FPS…); los 9 mapas HD que faltaban (ya son 25 de 25); efectos de habilidades ampliados 2× (`assets/hd/efectos`, 100 de 102 hojas); Skill con «Subir Auto/Manual» (`aprenderAuto`); inventario y tiendas con filas legibles y panel que se desplaza en pantallas bajas; interruptor «Vender lo inferior: Sí/No»; cada salida empieza de cero (`reiniciarSalida`: clase, niveles, stats y habilidades vuelven a Novato; se conserva equipo/zeny; opción en Controles); economía: drops de equipo ×1.5 (antes ×5), cartas ×1, zeny por monstruo a la mitad (primera pasada de balance, 0.99 la afina). **Pendiente de la ampliación:** personaje por capas (índices de paleta: hay que ampliar y recuantizar a la paleta) y marcos de interfaz.
- ✅ **0.40 · NPC caminantes y plaza ordenada:** los 6 maestros de clase y los NPC que solo charlan pasean por Prontera con cuerpo y cabeza originales de RO (andar, dirección, se detienen si estás cerca; no abren nada solos, solo aparece «Hablar (E)»), con consejos y charlas; con «cada salida empieza de cero» los maestros ya no cambian de clase (con la opción apagada sí). Los NPC importantes se ordenan en la plaza por filas (comercio con el Mercader de pociones y alas al centro, progreso y Guardián, servicios, misiones/buzón, modo sin red), con los dispersos (buzón, misiones, subasta, cocina, mercenarios, logros, récords, viajero) traídos a la plaza y etiquetas en español (`PLAZA` en `npc.js`).
- ✅ **0.41 · Guardar partida y salir:** botón «Guardar y salir» en la pausa de las salidas (`guardarSalida`/`continuarSalida` en `juego.js`, guarda en `pj.salida`: mundo, reloj, posición, vida/SP, nivel de salida, habilidades, cartas, atributos, zeny, jefes vistos); al volver con ese personaje la ciudad ofrece «Continuar salida» (`UI.ofrecerSalida`, también en el Guardián de los Mundos); empezar otra salida descarta la guardada. No disponible en arena/Emperium.
- ✅ **0.42 · Armas visibles al atacar:** (también al lanzar hechizos: con arma equipada se usa la animación de golpe) el ataque con arma (acción 10, 9 cuadros de 100 ms) duraba 0.35 s y solo se mostraban los 3 primeros cuadros (arma apenas levantada); ahora el tiempo se escala para ver el golpe completo (`render.js jugador`). Los hechizos usan la acción 12 de RO (sin arma).
- ✅ **0.43 · Balance de habilidades (pausa global):** antes todas salían a la vez al terminar su cooldown. Ahora tras lanzar una habilidad hay una pausa global (`gcdDe` en `datos.js`: cd<3 → 0.25 s, 3-8 → 0.45 s, ≥8 «únicas» → 0.8 s; el ataque básico y los buffs no la usan) y sale primero la que más lleva esperando (`juego.js`, bucle de habilidades).
- ✅ **0.44 · Atributos con efecto real:** revisión de `recalcular()`: FUE/DES suben el daño físico (DES ahora 3% por punto, como FUE, para arqueros), INT el mágico, AGI la cadencia (−cooldown) y la velocidad, VIT vida/DEF/regeneración, LUK los críticos, INT/DES el SP y el área/velocidad de proyectiles. Nuevo: AGI da esquiva (0.3% por punto, tope 50%).
- ✅ **0.45 · Ataques de monstruos normales (mob_skill_db de rAthena):** ~30 monstruos usan sus habilidades reales de RO con el sistema de avisos de los MVP (`ATQ` en `combate.js`, hoy también para no-MVP): Strouf (Lightning Bolt, Frost Diver), Anubis, Wraith (Curse), Deviling/Angeling (Dark Strike, Holy, Heal, invocación), Raydric (Magnum Break), Marc/Munak/Golem/Khalitzburg (aturdir), venenos (Ghoul, Zombie, Poporing, Scorpion…), Heal que cura a los vecinos, etc. Solo atacan a menos de 420 px, enfriamientos largos y tope de 10 avisos a la vez. Los datos se leyeron de `db/re/mob_skill_db.txt` (versión Renewal).
- ✅ **0.46 · Arqueros y magos de RO:** 9 monstruos nuevos con sprites originales (`hacer_monstruos_nuevos.py ... arq`): Goblin, Kobold y Raydric Archer, Wootan y Stone Shooter, Gargoyle (flechas), Penomena (escupe veneno), Evil Cloud Hermit (mágico) y Dark Priest (mago: Dark Strike, Lord of Vermilion, Heal). Los de arco disparan proyectiles de lejos (`RANGO` en `combate.js`, algunos con aturdir/veneno) y aparecen en Aldea Orca, Glast Heim, Cueva de Payon, Dungeon de Geffen y Comodo.
- ✅ **0.47 · Todos los monstruos de rango de rAthena:** 16 más con sprites originales (Mandragora, Hydra, Rotar Zairo, Cruiser, Mole, Megalith, Antique Firelock, Live Peach Tree, Parasite, Drosera, Kavac, Gazeti, Beholder, Seeker, Nepenthes, Ragged Zombie), cada uno con su proyectil (`RANGO`) y repartidos por los 12 mundos. Quedan fuera los fijos (Poton Canon), jefes y los de nivel 75+ muy raros (Violy, Dimik, Mavka).

### 🏁 CIERRE
- ⬜ **0.99 · Pulido final y pruebas del dueño: balance y FPS** (celular 120 Hz y PC) con TODO el contenido ya dentro → arreglos de lo que salga; revisar otros fondos incompletos que el dueño encuentre (los de carga y menú ya se arreglaron en la 0.38)
- ⬜ **1.0 · Versión estable:** solo se publica cuando el contenido de las 0.20-0.33 esté completo y probado

---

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
| **B · Personaje que vive** | 0.10.1 → 0.10.6 | 9 personajes, Prontera, salidas sin límite |
| **C · Atributos, Job y SP** | 0.11.1 → 0.11.4 | el personaje crece como en RO |
| **D · Equipo** | 0.12.1 → 0.13.3 | ~250 ítems, equipo visible, slots |
| **E · Cierre** | 0.14.1 → 1.0 | MVP con ataques, logros, balance final |

**Orden de trabajo acordado (dic 2026), de lo que falta hasta cerrar todo:**
1. **0.10.6 parte 2** · nivel base y Job permanentes (barra doble), −1% exp al morir, exp según nivel del mapa, maestros de clase.
2. **Fase C** · 0.11.1 Job · 0.11.2 Status + Auto · 0.11.3 SP (activa la Poción Azul) · 0.11.4 Skill y pasivas.
3. ✅ (0.12.4, junto con D) **Servicios de ciudad que ya tienen NPC** (Kafra: guardar posición, almacén, teletransporte pagado; misiones con guía; Mercenary Manager; Chef; Mailbox; Subasta) → sale justo después de C, porque usan Prontera y los recursos que ya tenemos.
4. **Fase D** · equipo (0.12.1 → 0.13.3): hecho completo (0.13.2).
5. ✅ **Combate de RO (0.14.0)** (elementos/tamaño/raza, estados alterados, flechas, comportamientos) → antes de los MVP, para que sus ataques usen estados y elementos.
6. **Fase E** · MVP con ataques, logros, editor del HUD, opciones, balance.
7. **Versión 1.0**.
8. **Después de la 1.0**, en este orden: mejoras de definición · más ciudades y Mapa Mundial · mazmorras · monturas y oficios (Forja, Alquimia, Cocina) · clases 2-2 y extra · clima · grupos de IA, Arena y ranking · enciclopedia, casino y eventos · idiomas y cámara.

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

### ✅ 0.9.5 · Atributos y cartas claros + Auto
Hoy: los atributos dicen "FUE (STR) · +3% daño físico por punto" y las 14 cartas solo su bono (`datos.js`, `ATRIBUTOS` y `CARTAS`).
- **Nombres claros, con el de RO al lado:** Fuerza (STR), Agilidad (AGI), Vitalidad (VIT), Inteligencia (INT), Destreza (DEX), Suerte (LUK).
- **Para qué sirve y a quién conviene**, en las opciones al subir de nivel y en la ventana de estado de la pausa:

| Atributo | Qué hace en el juego | Mejor para |
|---|---|---|
| Fuerza | +3% daño físico | Espadachín, Caballero, Mercader, Herrero |
| Agilidad | +3% vel. de ataque, +1% movimiento | Ladrón, Asesino, Caballero, Cazador |
| Vitalidad | +8 vida y regeneración | todas (tanques: Espadachín, Acólito) |
| Inteligencia | +3% daño mágico, +2% área | Mago, Wizard, Acólito, Sacerdote |
| Destreza | +2% daño, +3% vel. de proyectil | Arquero, Cazador, Mago, Wizard |
| Suerte | +1.5% crítico, más cartas y pociones | Ladrón, Asesino, Herrero |

- **Cartas:** cada una con campo `clases` y una línea "Recomendada para: …"; borde dorado si sirve a tu clase actual. Los combos (4) muestran qué cartas faltan.
- **Clase meta (perfil de build):** eliges a qué clase quieres llegar, aunque seas Novato; la lista va por 1ª clase:

| Clase meta | Build clásica de RO | Reparto |
|---|---|---|
| Espadachín → Caballero | FUE-AGI | Agilidad y Fuerza altas, algo de Vitalidad y Destreza |
| Mago → Wizard | INT-DES | Inteligencia y Destreza, algo de Vitalidad |
| Arquero → Cazador | DES-AGI | Destreza muy alta, Agilidad, algo de Suerte |
| Acólito → Sacerdote | INT-VIT | Inteligencia, Vitalidad, algo de Destreza (apoyo) |
| Ladrón → Asesino | AGI-FUE | Agilidad y Fuerza, algo de Suerte (críticos) |
| Mercader → Herrero | FUE-DES | Fuerza, Destreza y Vitalidad |

  - Al cambiar de clase, la que coincide con tu clase meta sale marcada como **"Recomendada"**; si eliges otra, pregunta si cambias también la build.
  - Con las clases 2-2 (después de la 1.0), cada 1ª clase tendrá dos caminos (ej. Acólito → Sacerdote o Monje).
  - En esta versión el selector va en la **pausa** y en la **ventana de subir de nivel**; desde la 0.10.1 también al crear personaje, y en la 0.11.2 se muda a la ventana Status con el mismo perfil guardado.
- **Auto (mejoras al azar):** interruptor junto al selector. Prioridad al elegir: habilidad de tu clase que aún no tienes → subir tu habilidad principal → atributo de la build → carta recomendada → lo demás.
  - Con Auto encendido no se abre la ventana (no pausa) y sale un aviso corto de lo elegido. El cambio de clase sí pregunta siempre.
- Se guarda en `ro-opciones` (`auto`, `perfil`).
- **Dónde:** `datos.js` (textos, `clases` de cartas, `PERFILES`), `juego.js` (`opcionesSubida`, elegir solo), `ui.js` (subir de nivel, pausa).
- ✔ partida con Auto y clase meta que llega sola a 2ª clase (la recomendada); cada carta tiene su recomendación.

### ✅ 0.9.6 · Menú e identidad estilo RO
- **Pantalla de inicio:** fondo con una ilustración de carga original (`basepic/loading00-03.jpg`), logo y la ventana de login de RO (`login_interface/win_login`, botones originales) con: Jugar, Personaje, Servicios Kafra, Opciones, Salir.
- **Opciones con pestañas:** Gráficos · Sonido · Controles · Actualizador. Controles: tamaño del joystick y mostrar teclas en PC (la parte de joystick fijo y tamaño del HUD sigue en la 0.15.2).
- **Opciones dentro de la partida:** desde la pausa, sin salir al menú (hoy solo desde el menú principal).
- **Pantalla de carga de mapa** con la ilustración original de carga en vez del fondo oscuro.
- **Cómodo en PC:** la interfaz se escala según la pantalla (nada diminuto en monitores grandes), Esc = atrás/pausa, Enter = aceptar, ratón en todo. En el teléfono, botones de al menos 44 px.
- **Ícono:** el del dueño para la APK (`mipmap-*`) y el menú.
- 🗂 `login_interface` y `basepic/loading*` (ya en el .grf entregado).
- **Dónde:** `index.html`, `css/estilo.css`, `ui.js`, `entrada.js`, `tools/hacer_interfaz.py`, `app/src/main/res/mipmap-*`.
- ✔ recorrer todo el menú con táctil, ratón y teclado; abrir Opciones desde la pausa y volver a la partida.

---

## ✅ Fase R · Sacar recursos (una sola vez)
**Hecho (dic 2026):** `tools/sacar_recursos.py` dejó en `recursos/` (60 MB, fuera de la APK) todo lo de las fases B y C: Prontera, 84 NPCs de Prontera con su posición de rAthena (47 sprites) + 20 sprites para Hollegren, estilista y maestros de clase, 811 piezas de ventanas, 10 772 íconos de ítems, datos Lua del cliente, la música de Prontera y la base de datos pre-renewal de rAthena. Las fases D y E (sombreros, escudos, efectos de MVP: cientos de MB) se sacan en su momento.

El RAR ya está descomprimido en la sesión de trabajo (no va al repo). Se saca y convierte con `tools/` todo lo de las fases B a E:

| Para | Qué | Dónde está en el .grf |
|---|---|---|
| 0.9.6 | login, fondos de carga | `유저인터페이스/login_interface`, `basepic/loading*` |
| 0.10.2 | Prontera (mapa, música) | `prontera.rsw/.gnd/.gat`, BGM del `mp3nametable.txt` |
| 0.10.3 | NPCs: Kafra, Hollegren, estilista, maestros, vendedores, cuidador, guardias y adorno | `sprite/npc/4_f_kafra1…9`, `4_m_job_*`, etc. |
| 0.10.3 | ventana de diálogo de NPC | `basic_interface/dialog_*` |
| 0.10.4 | inventario y tienda, íconos de Poción Roja/Azul, Ala de Mosca/Mariposa | `basic_interface/itemwin_*`, `유저인터페이스/item/*` |
| 0.11 | ventanas Status y Skill, íconos de pasivas | `basic_interface/statwin*`, `skill_*`, `item/` de habilidades |
| 0.12 | íconos de ~250 ítems | `유저인터페이스/item/`, `collection/` |
| 0.13 | sombreros ♂/♀ y escudos por clase | `sprite/악세사리/`, `sprite/방패/` |
| 0.14 | efectos y sonidos de los 9 MVP | `texture/effect/*.str`, `wav/` |

- **Posiciones de los NPCs** en Prontera: no vienen en el cliente; se toman de los scripts de **rAthena** (`npc/`), igual que las estadísticas de ítems.
- Se agrega `tools/sacar_todo.py` que deja todo listo de una pasada y anota qué no se encontró.

---

## Fase B · Personaje que vive (0.10)

### ✅ 0.10.1 · 9 personajes y guardado nuevo
**Hecho:** `js/guardado.js` (`GUARDADO`). Cada personaje guarda `apariencia` (lo de `ro-pj`), `cuenta` (lo de `ro-cuenta`: zeny, mejoras, refino, mascotas, Renacer), `records`, `meta` y `auto`, más los campos listos para las siguientes versiones. `CUENTA` y `PERSONAJE` leen del personaje activo. Respaldo automático en `ro-guardado-respaldo`. Exportar/Importar en Opciones → Guardado (APK: selector de archivos del sistema; PC: descarga/abrir).
- **Pantalla de selección estilo RO** (`login_interface/win_select`): 9 ranuras en 3 páginas, personaje animado, nombre, clase, nivel y zeny; botones Jugar, Crear, Borrar (confirmación escribiendo el nombre).
- **Crear personaje** agrega el selector de **clase meta** (con su build explicada en una línea).
- **Guardado:** una clave `ro-guardado` (estructura abajo). Se escribe al terminar cada partida y al cambiar algo en la Kafra; copia de respaldo `ro-guardado-respaldo` de la versión anterior.
- **Qué pasa de cuenta a personaje:** zeny, mejoras Kafra, refinamiento, mascotas y mascota activa, Renacer y récords. El almacén queda compartido.
- **Migración:** al abrir la 0.10.1, si hay `ro-pj`/`ro-cuenta`/`ro-records` y no hay `ro-guardado`, se crea el personaje 1 con todo; las claves viejas no se borran.
- **Exportar/Importar** en Opciones: PC descarga/abre un `.json`; Android usa una función nueva de la envoltura Java (guardar/abrir archivo).
- La partida sigue igual (elegir mundo, 15 min).
- **Dónde:** `cuenta.js` → `guardado.js` (nuevo), `personaje.js`, `ui.js`, `index.html`, Java.
- ✔ guardado de la 0.9 → migra sin perder nada; crear 9, borrar 1; exportar → borrar todo → importar.

```json
{
  "version": 10,
  "characters": [{
    "id": "uuid", "name": "Nombre", "sex": "M/F", "hair": 0, "hairColor": 0, "clothColor": 0,
    "baseLevel": 1, "jobLevel": 1, "class": "novice", "exp": 0, "jobExp": 0,
    "stats": { "str": 1, "agi": 1, "vit": 1, "int": 1, "dex": 1, "luk": 1 },
    "statPoints": 0, "skills": {}, "skillPoints": 0, "zeny": 0,
    "upgrades": {}, "refine": 0, "pets": [], "pet": null, "rebirth": 0, "records": {},
    "equipment": { "rightHand": null, "leftHand": null, "armor": null, "garment": null, "shoes": null,
                   "accessory1": null, "accessory2": null, "headTop": null, "headMid": null, "headLow": null },
    "inventory": [], "location": "prontera", "created": 0
  }],
  "sharedStorage": [],
  "settings": {}
}
```

### ✅ 0.10.2 · Prontera
**Hecho:** mapa completo de Prontera (1263 objetos) con su música (`08.mp3`). Al elegir personaje apareces en la plaza; ciudad segura (`entrarCiudad`/`actualizarCiudad` en `juego.js`, `CIUDADES` y `REGRESOS` en `datos.js`). Puerta sur (celda 156,22 de rAthena) → Campo de Prontera por el norte (170,374); el portal norte del campo (170,378) regresa a Prontera con el zeny ganado. Puertas oeste, este y castillo: "Próximamente". Mientras llega la Kafra (0.10.3), los otros mundos se eligen desde la pausa ("Ir a un mundo"). Al terminar una partida: "Volver a Prontera". El minimapa con tu posición llega en la 0.10.4 (Navegación).
- Mapa completo de **Prontera** con su música, renderizado con las mismas herramientas (ya corregidas en la 0.9.4).
- **Zona segura:** sin monstruos ni habilidades; el personaje camina con su animación normal; la mascota te sigue.
- Al elegir personaje apareces en la plaza central (o donde guardaste con la Kafra, desde la 0.10.3).
- **Puerta sur → Campo de Prontera:** al cruzarla empieza la partida de siempre (15 min, por ahora). Al terminar vuelves a Prontera.
- HUD de ciudad: nombre del mapa, minimapa original, zeny; sin barra de habilidades.
- **Dónde:** `tools/` (render de Prontera), `mapa.js` (portales), `juego.js` (modo ciudad), `datos.js` (`CIUDADES`).
- ✔ entrar, caminar por la ciudad, salir por la puerta sur, terminar la partida y volver.

### ✅ 0.10.3 · NPCs de Prontera
**Hecho:** los 84 NPCs originales de Prontera en su sitio (posiciones de rAthena, sprite y dirección del cliente, nombre al acercarte) + servicios junto a la plaza: Kafra, Hollegren, estilista, instructor, criador de mascotas, mercader y los 6 maestros de clase. Botón **Hablar** (o tecla E) al estar cerca; ventana de diálogo propia (`PANEL`). Kafra: mejoras, renacer y teletransporte a mundos; Hollegren: refinar; criador: mascotas; estilista: nombre/peinado/colores sin salir de la ciudad; instructor: clase meta. Maestros, guardias y adorno dicen "Próximamente". Código en `npc.js`, sprites con `tools/hacer_npc.py` → `npc-datos.js`.
**Pendiente de esta etapa:** guardar posición y almacén compartido en la Kafra; reiniciar atributos (0.11.2); diálogo con "Siguiente" y la ventana `dialog_*` original.

**Plan original:**
- Todos los NPCs de Prontera en su lugar (posiciones de rAthena), con su sprite, dirección y nombre encima. Se les habla tocándolos o con clic estando cerca; ventana de diálogo original (texto, "Siguiente", opciones).
- **Con función ya:**
  - **Kafra:** guardar posición, almacén compartido, teletransporte a los 6 mundos, mejoras permanentes (las de hoy).
  - **Hollegren:** refinar (pasa de la Kafra a él).
  - **Estilista:** peinado y colores (lo que hoy hace "Personaje").
  - **Cuidador de mascotas:** elegir y comprar mascota (pasa de la Kafra a él).
- **Instructor** (junto a los maestros de clase): cambiar la clase meta y **reiniciar los puntos de estadística por zeny** (funciona desde la 0.11.2; antes dice "Próximamente").
- **El resto (maestros de clase, vendedores, guardias, adorno):** al hablarles dicen **"Próximamente"**, con su nombre.
- **Dónde:** `datos.js` (`NPCS`), `npc.js` (nuevo: diálogo), `render.js`, `ui.js`.
- ✔ hablar con cada NPC; los de "Próximamente" no rompen nada.

### ✅ 0.10.4 · Minimapa y Navegación (el asistente con flecha)
**Hecho (versión provisional):** minimapa arriba a la derecha con la imagen original del mapa (fondo magenta pasado a transparente) y puntos (tú, NPCs por tipo, salidas en rojo, MVP en los mundos); botón **Nav** / tecla N con destinos por categoría (Servicios, Comerciantes, Cambio de clase, Salidas, Otros), flecha guía sobre el personaje que sigue el camino real (campo de distancias de todo el mapa en `mapa.js`), marcador saltando sobre el destino, distancia en metros y se quita al llegar. En los mundos guía al portal de regreso. Código en `navegacion.js`.
**Piezas originales ya puestas (dic 2026, con el .grf):** flechas de 8 direcciones sobre el camino (`navi_grid1_*`), anillos y ícono del destino (`location1-4`, `ico_destination`), marcadores del minimapa (`player_1`, `boss_1`), generadas con `tools/hacer_navegacion.py` → `assets/ui/navegacion/`. **Falta:** la ventana de lista con las piezas de `navigation_interface3` (fondos, botones) y los datos de `navi_map_us.lub`; la sugerencia para novatos.

**Plan original:**
Usa la **ventana de Navegación original de RO** (`유저인터페이스/navigation_interface3`, 202 piezas; datos en `lua files/navigation/navi_map_us.lub`) y las piezas del minimapa (`유저인터페이스/minimap/`).
- **Minimapa** arriba a la derecha (debajo del zeny), con la imagen original del mapa y puntos: tú (blanco), NPCs por tipo (Kafra, comerciantes, maestros de clase…), portales y salidas (rojo); en los mundos, el portal de regreso y el MVP cuando aparece. Tocarlo lo agranda.
- **Botón Navegación** junto al minimapa (en PC también la tecla **N**). Abre la lista de destinos por categoría, con los íconos originales:
  - **Servicios:** Kafra, Hollegren (refinar), estilista, cuidador de mascotas, instructor.
  - **Cambio de clase:** los maestros de cada clase.
  - **Comerciantes:** herramientas (0.10.5), armas y armaduras (0.12.4).
  - **Salidas (modo Survivor):** puerta sur → Campo de Prontera, y las demás cuando abran.
- **La flecha:** al elegir destino aparece la flecha de Navegación sobre tu personaje apuntando hacia allá, con la distancia, y una línea/marca en el minimapa. Sigue el camino real (rodea edificios con el mismo campo de caminos de los monstruos) y se quita sola al llegar; al llegar a un NPC se abre su diálogo.
- **Para novatos:** al entrar por primera vez a Prontera, la Navegación sugiere "Ir a un maestro de clase" cuando ya puedes cambiar, o "Salida: Campo de Prontera" si aún no.
- **Dónde:** `navegacion.js` (nuevo), `mapa.js` (posición en el minimapa y camino), `render.js` (flecha), `ui.js`, `tools/hacer_interfaz.py` (piezas de navegación y minimapa).
- 🗂 `navigation_interface3`, `minimap/`, `navi_map_us.lub` (están en el `.grf` entregado; se suman a `recursos/`).
- ✔ elegir cada destino y llegar siguiendo la flecha; el punto del minimapa coincide con tu posición.

### ✅ 0.10.5 · Inventario de consumibles y vendedor de herramientas
**Hecho:** `inventario.js`. Poción Roja, Blanca y Azul, Ala de Mosca y Ala de Mariposa con precios de rAthena (Azul se usará con el SP, 0.11.3); comprar/vender (mitad de precio) en los mercaderes; inventario (botón **Inv** / tecla I); atajos F1–F6 y casillas táctiles abajo a la derecha en los mundos; se guarda por personaje (`cuenta.inventario`). Pociones curan lo de RO pero al menos 15% / 50% de la vida máxima. Ala de Mariposa vuelve a Prontera con tu zeny. Falta la Poción Naranja (su ícono no está en `item.zip`) y la ventana `itemwin` original.

**Plan original:**
- **Inventario** (ventana original `itemwin`), por ahora solo consumibles; se guarda por personaje.
- **Vendedor de herramientas:** Poción Roja, Poción Azul (sirve desde la 0.11.3), Ala de Mosca, Ala de Mariposa, con precios de RO.
- **Atajos:** la barra de abajo acepta ítems (arrastrar o tocar); teclas F1-F9 en PC.
- Poción Roja en partida: cura al instante (las pociones que caen siguen igual).
- ✔ comprar, usar en partida, quedan guardadas.

### ✅ 0.10.6 · Salidas de caza sin límite
**Hecho (parte 1):** sin reloj: cada 15 min empieza un **ciclo** (mundo superado la primera vez, jefes y MVP vuelven a salir, +35% de vida y daño por ciclo, "Ciclo N" en el HUD); morir = −20% del zeny de la salida; zeny por monstruo `exp × 0.5` (MVP +400, jefe +80) y sin el ×1.5; salir por el portal o por Ala de Mariposa guarda récord; récords con MVP derrotados; nivel recomendado por mundo en el teletransporte; Poción Naranja (ícono `주홍포션`) y teclas F1–F6.
**Hecho (parte 2, dic 2026):** nivel base permanente por personaje (1-99, `expBase(n)` calibrado para nivel 10 en 1-2 salidas y 40 en ~12), barra doble (Base permanente + Salida temporal), puntos de estadística `nivel÷5+3` al subir, morir −1% de la exp base (sin bajar de nivel), exp reducida (−25% por cada 5 niveles sobre el rango del mapa + 10, mínimo 10%), la clase pasa a ser del personaje (cambio por nivel base 10/40 en la salida con "Más tarde" o con los **maestros de clase** de Prontera) y las habilidades de tu clase quedan aprendidas en nivel 1. Código en `juego.js` (`ganarBase`, `repartirAuto`, `gastarPunto`), `datos.js` (`expBase`, `costoStat`, `NIVELES_MUNDO`).

**Plan original:**
- **Sin reloj de 15 min.** La dificultad pasa a **ciclos**: sube ~15 min, sale el MVP y, al matarlo, vuelve a empezar algo más fuerte que el ciclo anterior.
- **MVP que reaparecen** con aviso; jefes intermedios en cada ciclo.
- **Morir:** −1% de la exp del nivel base y −20% del zeny ganado en la salida; vuelves a Prontera (ver decisiones abajo).
- **Ala de Mariposa:** vuelves a Prontera cuando quieras, sin pérdida. **Ala de Mosca:** te lleva a otro punto del mismo mapa.
- **Cambio de clase:** en la salida (ventana con "Más tarde") o con los maestros de clase en Prontera (la Navegación te lleva).
- **Dos barras:** nivel base/Job permanentes (lentos) + nivel de salida temporal (rápido, mejoras al azar).
- **Bajar zeny y exp:** zeny por monstruo de `exp × 2` a ~`exp × 0.5` y sin el ×1.5 al ganar (meta: en el primer mapa, una salida de 15 min da unos 4-8 mil zeny, no 40 mil). Se ajusta jugando.
- **Nivel recomendado por mundo** (como los mapas de RO): Campo de Prontera 1-15 · Alcantarillas 10-25 · Bosque de Payon 20-35 · Aldea Orca 30-50 · Desierto de Morroc 35-55 · Glast Heim 50-70 (se ajusta jugando). Se ve en el teletransporte de la Kafra. Si tu nivel base supera el rango por más de 10, la exp baja (−25% por cada 5 niveles de más, mínimo 10%), para que convenga ir a mapas más difíciles.
- **Récords** por personaje: tiempo de la mejor salida, MVP derrotados.
- ✔ salir, morir (−1%), volver con Ala de Mariposa, ver reaparecer un MVP, cambiar de clase con el maestro.

**Decidido con el dueño (dic 2026):**
- **Dos barras de progreso:**
  - **Nivel base y Job (permanentes):** suben lento, como RO. Cada nivel base da **puntos de estadística** como en RO pre-renewal (`nivel ÷ 5 + 3` por nivel) para repartir en Status (a mano o Auto); cada nivel de Job da 1 punto de habilidad. Los puntos se acumulan desde la 0.10.5 y se reparten cuando llega la ventana Status (0.11.2).
  - **Nivel de salida (temporal):** sube rápido, igual que hoy, y da las mejoras al azar del Survivor (+nivel de habilidad, cartas, +3 atributo). Vuelve a 1 al terminar cada salida.
- **Ritmo del nivel base:** nivel 10 (1ª clase) en la 1ª o 2ª salida · nivel 40 (2ª clase) en unas 10-15 salidas · 99 como meta de largo plazo.
- **Cartas:** las que sueltan los monstruos son **permanentes** (inventario; desde la 0.13 van en los slots). Las de la ventana de mejoras son bono temporal de la salida.
- **Habilidades hasta la 0.11:** las de tu clase quedan aprendidas en nivel 1 para siempre; en la salida se suben temporalmente.
- **Cambio de clase en ambos lados:** en la salida sale la ventana al llegar al Job (con botón "Más tarde") y en Prontera con el maestro de clase. Sin objeto.
- **Morir:** −1% de la exp del nivel base (sin bajar de nivel) y −20% del zeny ganado en esa salida (los ahorros no se tocan). Con **Ala de Mariposa** vuelves con el 100%.

---

## Fase C · Atributos, Job y SP (0.11)

### ✅ 0.11.1 · Nivel de Job
**Hecho:** `jobLevel`/`jobExp` por personaje (Novato hasta 10, clases hasta 50); el Job sube con la misma exp que el nivel base (×0.9); el cambio de clase pide Job 10 (1ª) y Job 40 (2ª), con el maestro o en la salida ("Más tarde"); al cambiar, el Job vuelve a 1 y los puntos de habilidad se conservan. Barra Job en el HUD.

**Plan original:**
- Nivel base y **nivel de Job** separados, con sus barras como en RO. El cambio de clase pide Job 10 (1ª) y Job 40 (2ª).
- ✔ subir de Job y cambiar de clase con el maestro.

### ✅ 0.11.2 · Ventana Status y Auto
**Hecho (junto con 0.10.6):** `status.js`. Botón **Stat** del HUD (brilla con puntos libres), tecla T y botón en la pausa; reparto Auto/Manual por personaje, costo de RO por punto (`floor((v-1)/10)+2`, tope 99), "Repartir Auto", atributos de la build con ★, el Instructor reinicia los puntos por zeny (nivel base × 100).

**Plan original:**
- **Puntos de estadística por nivel base** como RO pre-renewal (`nivel ÷ 5 + 3` por nivel); subir un atributo cuesta más mientras más alto está (fórmula de RO), tope 99.
- **Ventana Status original:**
```
┌ Status ───────────────────────────┐
│ Clase meta: [ Mago → Wizard ▼ ]   │
│ Reparto:  (●) Auto   ( ) Manual   │
│ Fuerza        1   [+]             │
│ Agilidad     12   [+]             │
│ Vitalidad    20   [+]             │
│ Inteligencia 54   [+]  ← build    │
│ Destreza     38   [+]  ← build    │
│ Suerte        1   [+]             │
│ Puntos libres: 7  [Repartir Auto] │
└───────────────────────────────────┘
```
  - **Auto:** reparte solo en cada nivel según la clase meta. **Manual:** con los [+]; "Repartir Auto" gasta los libres una vez. Los atributos de la build salen marcados.
- **En la salida no se abre nada:** con Auto sale un aviso ("Nivel base 23 · +3 Inteligencia"); en Manual el botón de Status del HUD muestra los puntos pendientes, como en RO, y se reparten desde la pausa.
- Las opciones "+3 atributo" de las mejoras al azar siguen como bono temporal de la salida.
- ✔ repartir a mano y con Auto.

### ✅ 0.11.3 · SP
**Hecho:** barra de SP (máx. `30 + INT×3 + DEX + nivel base×1.5`), cada habilidad gasta SP según su recarga (el ataque básico es gratis), sin SP solo sale el básico ("Sin SP"), se recupera con INT, la Poción Azul (40-60, mín. 30% del máximo) y **quieto más de 1.5 s (triple, ⌂ en la barra)**. En la ciudad el SP está lleno. **Pendiente:** el sprite de personaje sentado (acción 2 de RO, no exportada aún).

**Plan original:**
- Barra azul; cada habilidad gasta SP. Se recupera con INT, Poción Azul o **sentándote** (acción de RO). Las habilidades siguen saliendo solas si alcanza el SP; con poco SP, ataque básico.
- ✔ quedarse sin SP y recuperarlo sentado.

### ✅ 0.11.4 · Ventana Skill y pasivas
**Hecho:** `skill.js`. Botón **Skill** / tecla K / botón en la pausa; 1 punto de habilidad por nivel de Job; las habilidades de tu clase empiezan en Nv. 1 y se suben hasta su máximo; requisito simple como el árbol de RO (cada habilidad activa pide la anterior de su clase al Nv. 3). Habilidades permanentes + bonos temporales de la salida encima. **Pasivas nuevas** (íconos originales): Increase HP Recovery (Espadachín), Increase SP Recovery (Mago), Owl's Eye y Vulture's Eye (Arquero), Demon Bane y Divine Protection (Acólito), Overcharge (Mercader), además de Sword Mastery, Double Attack y Discount que ya había. Demon Bane da +3% de daño general hasta que llegue el sistema de razas (fase de combate de RO).

**Plan original:**
- **Ventana Skill original**: puntos de Job, requisitos como en RO.
- **Pasivas clásicas** por clase (Sword Mastery, Increase HP Recovery, Owl's Eye, Vulture's Eye, Double Attack, Increase SP Recovery, Demon Bane, Divine Protection, Discount…).
- Las mejoras al azar tipo Survivor quedan como **bonos temporales** de cada salida.
- ✔ cada clase con sus pasivas.

---

## Fase D · Equipo (0.12 y 0.13)
Estadísticas de **rAthena** pre-renewal (`db/pre-re/item_db_equip.yml`) + íconos y nombres del `.grf`, convertidos con `tools/hacer_items.py` → `js/items-datos.js`.

### ✅ 0.12.1 · Armas e inventario completo
**Hecho (0.12.4, entrega junta con los servicios de ciudad):** `tools/hacer_items.py` → `js/items-datos.js` (848 piezas de rAthena pre-renewal con ATK/DEF/MDEF, ranuras, nivel y clases permitidas, y los bonos simples de su script: FUE/AGI/VIT/INT/DES/SUE, vida, SP, crítico, esquiva, vel. de ataque…; las que traen condiciones o efectos especiales solo dan lo básico) + 848 íconos originales en `assets/ui/items/eq/`. `js/equipo.js` (EQUIPO): ventana Equipo (tecla Q, botón Equip, pausa), 10 huecos, mochila de 120, arma inicial por clase (el refinamiento de antes pasó al arma), armas a dos manos quitan el escudo, al cambiar de clase lo que ya no sirve vuelve a la mochila. ATK del arma = +0.8% de daño por punto y +3% por refinamiento. Notas: los precios de rAthena van ×0.3; las cartas no tienen restricción por tipo de pieza; los nombres de ítems están en inglés (como en el cliente).
- Ventanas originales de inventario y equipo; equipar y quitar; el arma da ATK. El refinamiento actual pasa al arma equipada.
- ~70 armas: Knife (1201), Cutter, Main Gauche, Dirk, Dagger, Stiletto · Sword (1101), Falchion, Blade, Rapier, Scimitar, Saber · Katana, Slayer, Bastard Sword, Two-Handed Sword, Claymore · Bow (1701), Composite Bow, Great Bow, Crossbow, Arbalest · Rod, Wand, Staff, Arc Wand (1601+) · Mace, Club, Morning Star · Spear, Pike, Javelin · Axe, Battle Axe · Jur, Katar · Knuckle básicos.

### ✅ 0.12.2 · Armaduras, escudos, capas y botas
**Hecho:** DEF real = equipo + refinamiento + 0.5×VIT; el daño recibido baja `DEF/(DEF+160)` (junto con la reducción de pasivas, tope 70%). MDEF = equipo + INT/VIT; se muestra en Status y queda lista para los ataques mágicos de los MVP (hoy todo el daño de monstruos es físico).
- ~90 piezas: Cotton Shirt (2301), Jacket, Adventurer's Suit, Mantle, Coat, Mink Coat, Padded Armor, Chain Mail, Full Plate, Silk Robe, Saint's Robe, Mage Coat, Thief Clothes, Tights… · Guard, Buckler, Shield, Mirror Shield · Hood, Muffler, Manteau · Sandals, Shoes, Boots, Greaves.
- **DEF y MDEF reales** (hoy el daño de los monstruos entra completo).

### ✅ 0.12.3 · Accesorios y sombreros
- ~90 piezas: Ring, Earring, Necklace, Glove, Brooch, Rosary, Clip, Critical Ring, Safety Ring · sombreros icónicos (~30-40): Poring Hat, Bunny Band, Raccoon Hat, Panda Hat, Straw Hat, Magician Hat, Headset, Safety Helmet…

### ✅ 0.12.4 · Tiendas y botín por mapa
**Hecho:** Armero, Armadurera y Sombrerera (junto a la plaza) con ~70/35/33 artículos y venta; botín de equipo por monstruo con los drops de rAthena × 5 (49 monstruos del juego tienen botín de equipo); las cartas que caen se guardan en la bolsa del personaje además del bono temporal.
- Vendedores de armas y armaduras en Prontera (dejan de decir "Próximamente").
- Cada mundo suelta lo suyo según los drops de rAthena de sus monstruos.
- ✔ (0.12.x) equipar cada tipo, ver el cambio en Status, comprar y vender.

### ✅ 0.13.1 · Sombreros visibles
**Hecho:** `tools/hacer_visual.py` (necesita `pip install lupa`: lee `accessoryid.lub`/`accname.lub` del cliente, bytecode de 32 bits que `tools/lub.py` reconvierte) → 524 sprites de sombrero (306 piezas, ♂/♀) en `assets/pj/hat_*` + `js/visual-datos.js`. Se dibujan sobre la cabeza (abajo, medio, arriba) en las 8 direcciones y todas las acciones del juego; se saltan los animados de más de 150 KB.
- Arriba, medio y abajo dibujados sobre la cabeza en las 8 direcciones, como en RO.

### ✅ 0.13.2 · Escudos visibles
**Hecho:** escudo por clase y sexo (Guard, Buckler, Shield, Mirror Shield; los demás usan el Guard), detrás del cuerpo cuando miras hacia ese lado. El sprite solo existe en las acciones con arma (guardia/ataque), como en RO. Las clases trans usan el escudo de su 2ª clase.
- El escudo en la mano, por clase y sexo.

### ✅ 0.13.3 · Slots de cartas y refinar cada pieza
**Hecho:** insertar cartas en las ranuras (para siempre) y Hollegren refina arma y armaduras (mismas probabilidades; si falla vuelve a +0, no se rompe). 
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

### 0.15.2 · Armas visibles y vibración ✅
- **Armas visibles:** `tools/hacer_armas.py` saca del `.grf` el sprite de cada tipo de arma (daga, espada, 2 manos, lanza, hacha, club, báculo, arco, katar, libro) por clase y sexo → `assets/pj/arm_*.png` + `js/armas-datos.js` (`PJ_ARM`). `personaje.js` dibuja la que llevas en la mano derecha (si tu clase puede usarla y tiene sprite de ese tipo; si no, la clásica de la clase). Las lanzas traen su ataque en la acción 11 (se copia a la 10) y el Caballero usa la lanza de la Espadachín.
- **Vibración:** función `vibrar` en el puente de Java (`BRNative`), opción Apagada/Suave/Normal/Fuerte en Opciones (Controles); vibra al recibir golpe (más con jefes), subir de nivel y terminar la partida. En PC no hace nada.
- *(El joystick fijo se descartó: el dueño no lo quiere.)*

### 0.15.5 · Equipar lo mejor y vender sobrantes ✅
- En Equipo → Mochila: **Equipar lo mejor** (elige por clase entre lo puesto y la mochila: arma 1 mano + escudo o 2 manos, armadura, capa, zapatos, sombreros, 2 accesorios; el arquero prefiere arco), **Vender sobrantes** y **Equipar y vender**, siempre con una ventana de confirmación que lista lo que se pone y lo que se vende (con botón «Conservar»).
- **Nunca se vende** lo valioso: con candado 🔒, refinado, con cartas, con efectos especiales para tu clase, de precio ≥ 50 000, ni lo que pondría «Equipar lo mejor». De tu clase pero con nivel mayor se guarda la mejor de cada tipo («para más adelante»). Vender solo en la ciudad.
- Filtros de la mochila (Todo · Puedo usar · Mejoran mi equipo · Para más adelante · Sobrantes · Valiosas · Con candado), orden por lo mejor y candado por pieza.

### 0.15.6 · Balance (primera pasada, con simulador) ✅
- Nuevo `tools/simular.cjs`: un bot juega salidas sin dibujar (clase, nivel base con estadísticas repartidas en Auto, mejor equipo de tienda) y mide tiempo vivo, muertes/s y cuánto tarda en caer cada jefe.
- Lo que midió: **cazador y asesino** casi no mataban (1-3 muertes/s contra 10-19 de mago/sacerdote) y tenían ~170 de vida a cualquier nivel (su build no llevaba VIT); los **jefes y MVP caían en 5-30 s**; Glast Heim mataba incluso a nivel 99.
- Cambios: builds Auto de Cazador y Asesino con VIT (y Caballero VIT 3); vida extra a Arquero/Ladrón/Cazador/Asesino y sus trans; **flechas que atraviesan** (Double Strafe y Charge Arrow); Arrow Shower, Blitz Beat, Sonic Blow y Venom Dust más fuertes o más amplios; **MVP con el doble de vida y jefes ×1.4**, y más zeny de MVP (600) y jefe (100); Glast Heim −10 % vida y −9 % daño.
- Límite: el bot es torpe (no esquiva como una persona ni usa cartas ni refinos), así que sirve para comparar clases y detectar extremos, no para fijar la dificultad exacta. Siguen pendientes: Mago/Sacerdote limpian el mapa mucho más rápido que el resto y el Herrero (Mercader) cae en el mundo 4; hay que afinar con tus partidas reales.

### Al final (después de la 1.0) · Arte de menú y pantallas de carga en mayor calidad
- El dueño entregó **19 ilustraciones oficiales de RO más nítidas** (wallpapers de clases: Taekwon, Soul Linker, Ninja, Gunslinger, Champion, Professor, White Smith, Assassin Cross…, chibis de Warp Portal y un arte vertical con Poring/Peco). Están guardadas en **`arte-menu-hd/menu_00.jpg … menu_18.jpg`** (800×600 casi todas; la 17 es vertical).
- Plan: reemplazar/añadir al fondo de título (`assets/ui/inicio.webp`) y a las **pantallas de carga** (`assets/ui/carga/`) y, si cabe, a la selección/creación de personaje; recortar los textos de copyright/logotipos de la esquina o dejar el logo de RO; adaptar a pantalla ancha (800×600 → cubrir sin deformar, con degradado en los bordes). Elegir una al azar en cada carga.
- Es arte original de RO (no generado con IA), así que cumple la regla de recursos. Se hace junto con la 0.15.4 (calidad Clásica/Mejorada) o justo antes de publicar la 1.0.

### 0.15.4 · Calidad de imagen: Clásica o Mejorada (upscaling)
- Opción en Opciones, como en el D2 del dueño: **Clásica** (texturas originales de RO, por defecto) o **Mejorada** (versión ampliada con IA a 2× o 4×). Se puede cambiar en cualquier momento y se guarda en `ro-opciones`.
- Sprites (monstruos, personaje por capas, NPC, efectos, interfaz): ampliarlos con un modelo para pixel art, sin tocar los originales; los de la opción Mejorada viven en carpetas aparte (`assets/hd/…`) y se cargan solo si se elige.
- Mapas: en vez de IA, volver a renderizar el suelo y los objetos a mayor resolución desde el .rsw/.gnd/.rsm (la cámara RO a 45° ya existe), que da más nitidez real.
- Ojo: duplica o cuadruplica el tamaño de los recursos y la memoria en el teléfono; hay que medir rendimiento (el dueño ya dijo que el tamaño de la APK no es prioridad).
- *Límite que fijó el dueño:* solo **mejorar** texturas reales de RO (ampliar/restaurar); nunca generar con IA proyectiles, hechizos, barreras ni arte nuevo.
- **Método (el mismo del D2 del dueño):** **Real-ESRGAN** (`RealESRGAN_x2plus`, PyTorch en CPU, sin GPU) con un script `tools/upscale.py`. La IA solo escala el **color** sobre fondo neutro; la **transparencia** se escala aparte (bicúbica + umbral suave) para que los bordes no salgan sucios. El resultado se **mezcla ~25 % con un escalado Lanczos** (variable `RO_BLEND`) para no parecer pintura y conservar la textura original. Si se usan modelos x4, se reducen a x2 con Lanczos (queda más nítido).
- **Mapas:** sin IA (re-render a mayor resolución desde los archivos originales, ver arriba).
- **Cuándo:** al final, **después de la 1.0** (decisión del dueño).

### 0.15.3 · Editor del HUD ✅
- `js/hud.js` (HUDED), botón «HUD» en la pausa y «Editar HUD…» en Opciones → Controles. Edita **17 piezas** (estado, habilidades, ítems, tiempo, zeny/pausa, minimapa, botones, jefe, barra de exp, Hablar, Navegación, estados, avisos, banner, obtenidos, joystick y FPS): **posición** (arrastrar, flechas, sliders), **tamaño**, **ancho y alto por separado**, **giro** (slider, ±15°/±90°, dos dedos), **opacidad** y **visible/oculto**.
- Un perfil por dispositivo (táctil / PC), preajustes (Predeterminado, Zurdo, Compacto, Botones grandes, Transparente), 3 diseños propios, imán a la cuadrícula, deshacer, reiniciar pieza/todo, cancelar. Se guarda en `ro-opciones` (`hud`); posiciones en % de pantalla.
- El tamaño del joystick editado también cambia su radio real de control.

### 1.0 · Versión estable
- **Balance final** por mapa y por clase con todo puesto (equipo, Job, SP).
- **Pruebas a fondo** en el teléfono del dueño y en PC, sin errores conocidos.

---

## 🟢 Mejoras de definición (al final, antes o junto a la 1.0)
- **Mapas en alta definición:** hoy se renderizan a 1 píxel por unidad del juego (~19 px por celda) y en pantallas grandes se agrandan ~2.4×, por eso el suelo y los edificios se ven borrosos. Volver a renderizar los 7 mapas a 2× o 3× (`render_mapa.cjs` con escala, `hacer_mapa.py`). Pesan 4-9× más (el tamaño no es prioridad).
- **Opción en Gráficos → Calidad de mapas** (normal / alta / ultra) para elegir la resolución de los mosaicos.
- **Nitidez de sprites:** opción de escalado nítido (píxel) o suave para personajes y monstruos.
- ✔ comparar capturas a 1080p antes y después; la carga y los FPS siguen bien en el teléfono.

## 🟣 Del Ragnarok original que falta (revisión dic 2026)
Lo que tiene RO y **no estaba en este plan**. Cada punto sale al final de su fase o después de la 1.0; el dueño decide el orden. Los NPCs de Prontera que hoy dicen "Próximamente" ya existen en el mapa (Mercenary Manager, Chef Assistant, Mailbox, Auction Hall Guide, Pet Enthusiast, Bulletin Board…), así que varios de estos puntos solo les dan función.

**Mundo y ciudades**
- **Más ciudades** con su Kafra y música: Geffen, Payon, Morroc, Alberta, Aldebaran, Izlude, Comodo, Yuno; portales entre ellas y **Mapa Mundial** (`btn_worldmap` ya está en la Navegación original).
- **Mazmorras** (Pirámides de Morroc, Mina de Orcos, Torre de Geffen, Culvert, Sphinx, Byalan): mapas con pisos, no solo campos.
- **Clima y hora del día** (lluvia, nieve, niebla, noche con luz) y **efectos de mapa** (hojas, luciérnagas).
- **Mapas con elemento** (fuego, agua, tierra, viento) que cambian qué monstruos y daños salen.

**Combate**
- **Elementos y tamaño/raza** de monstruos con la tabla de daño de RO (agua vs fuego, sagrado vs no-muerto, tamaño pequeño/mediano/grande); las armas y cartas por elemento y raza.
- **Estados alterados** completos: veneno, congelado, petrificado, aturdido, silencio, ceguera, maldición, sueño; con sus íconos del cliente y cura (Panacea, Green Potion).
- **Ataque a distancia con flechas** como consumible (munición) y **cartas de monstruo con prefijo/sufijo** al equiparse.
- **Monstruos con comportamiento propio** (activos, pasivos, de grupo, que invocan, que roban), no solo "perseguir".

**Personaje**
- **Monturas y compañeros:** Peco Peco del Caballero, **Carro** del Mercader (vender/comprar con él), halcón del Cazador (ya anotado), Warg del Cazador trans.
- **Habilidades de oficio:** **Forja** del Herrero (armas con forja), **Alquimia** (crear pociones y bombas), **Cocina** (comida con bonos), **Homúnculo** del Alquimista, **Mercenarios** de alquiler (Mercenary Manager).
- **Clases extra:** Super Novice, Taekwon/Star Gladiator/Soul Linker, Ninja, Gunslinger; y las trans y 3ª clases (hoy solo hay las de la 2ª).
- **Tintes** (ropa y pelo; hoy hay paletas de creación) y **peinados y sombreros de tienda** de cambio de aspecto.
- **Emoticonos** (Alt+1…9 / menú) y **títulos** del logro.

**Servicios de ciudad**
- **Almacén de Kafra** (compartido entre tus 9 personajes), guardar posición, **teletransporte pagado** entre ciudades.
- **Correo** (Mailbox), **Subasta** (Auction Hall) y **tablón de misiones** (Bulletin Board) como minijuegos locales: no hay otros jugadores, así que funcionan contra un mercado simulado.
- **Misiones con recompensa** (cazar N monstruos, llevar un objeto, matar al MVP) con **guía de Navegación**; las de Prontera de rAthena (Veeyop, Sagle, etc.).
- **Enciclopedia de monstruos** (Monster Book): vistos, derrotados y qué sueltan; completar da bonos como el álbum de cartas de RO.
- **Casino/minijuegos** (apuestas de zeny en la Kafra) y **eventos de temporada** (Halloween, Navidad, Primavera) con sus sombreros y música.

**Social (modo sin red)**
- **Grupos de IA:** compañeros controlados por el juego (Sacerdote que cura, Caballero que protege) para jugar acompañado.
- **Arena y Batalla** (PvP contra IA) y **Guerra del Emperium** simplificada en el castillo de Prontera.
- **Ranking** local por personaje y mundo (tiempo, MVP, nivel).

**Comodidad**
- **Cámara** (zoom y rotación del suelo), **modo claro/oscuro** de interfaz y **tamaño de texto** para leer en el teléfono.
- **Idiomas:** el juego está en español; opción de inglés/portugués con los nombres originales de ítems y monstruos.
- **Ayuda y tutorial** al empezar (Navegación + misiones de novato).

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

## ✅ Servicios de Prontera (entregados con la 0.12.4)
`js/servicios.js` (SERV). Kafra: **almacén** compartido entre tus personajes (equipo, cartas y consumibles) y **guardar posición**. **Tablón de misiones** (16 misiones de matar / jefes / MVP, hasta 4 activas, premios en zeny, exp, consumibles y equipo, flecha de Navegación hacia la salida). **Buzón** (bienvenida, regalos por nivel base cada 10 y arma al cambiar de clase). **Subasta** (14 lotes que cambian cada día). **Chef** (9 platos para la próxima salida). **Administrador de mercenarios** (contrato de 3 salidas con bonos).
Simplificaciones que quedan para después: el mercenario no se dibuja ni pelea (solo da bonos); la subasta es un mercado simulado (no hay otros jugadores); el **teletransporte pagado** de la Kafra no se hizo (sigue gratis para no frenar el avance); los demás NPC de Prontera siguen diciendo "Próximamente".


### 0.14.0 · Combate de RO ✅
`js/combate.js` (COMBATE) + `js/combate-datos.js` (generado por `tools/hacer_combate.py` desde `mob_db.yml`: elemento, tamaño, raza, DEF y MDEF de 59 monstruos). **Elementos** (tabla aproximada de nivel 1, escalada por nivel del elemento; la de rAthena no estaba al alcance), **penalización por tamaño del arma** (daga, espadas, lanzas, hachas…), **raza/tamaño** con bonos de cartas y equipo (`raza_X`, `tam_X`), DEF/MDEF de monstruos. **Estados del jugador** (veneno, aturdir, congelar, silencio, maldición, ceguera) provocados por monstruos concretos (`MOB_EST`, mapa manual), resistidos por VIT/INT/LUK, con insignias en el HUD (`#h-est`). **Curas:** Poción Verde (F7) y Panacea (F8). **Flechas:** 8 tipos con elemento, paquetes de 50 en el vendedor, 300 de regalo la primera vez con arco; las habilidades de arco gastan 1 de cada 4 disparos, y sin flechas pegan la mitad. **A distancia:** el Orc Archer, Evil Druid y Dark Lord disparan (`G.proyMon`), la magia respeta la MDEF. Números de daño naranja (débil) y azul (resiste). Prueba nueva en `smoke.cjs`.

### 0.14.1 · Pulido visual ✅
Inspirado en el RO actual (videos del dueño). **Dígitos de daño originales** (`숫자.spr`: 0-9, K, M → `assets/ui/numeros.png` + `js/numeros-datos.js`, `tools/hacer_numeros.py`), teñidos por tipo (blanco normal, amarillo crítico, naranja débil, azul resiste, rojo el daño que recibes, verde cura), más grandes cuanto más pega y con "salto" al aparecer. **Cajita oscura** con el nombre de cada habilidad. **Rayos de luz dorados** al lanzar habilidades y en críticos; **resplandor** al usar un buff. **Barras de vida y SP** bajo el personaje. **Banner de zona** al entrar a un mapa y **avisos de objeto obtenido**. Atajos F1-F8 en 2 filas (ya no pisan la barra de habilidades). `tools/comparar.cjs` arma una escena de combate y graba capturas y video para comparar versiones.

### 0.14.2 · Ataques de los 9 MVP ✅
(Adelantó las dos tandas de ataques de MVP en una sola entrega.) `COMBATE.ATQ` en `combate.js`: 3 ataques por MVP (Baphomet, Golden Thief Bug, Moonlight Flower, Eddga, Orc Lord, Orc Hero, Osiris, Phreeoni, Dark Lord) con sus efectos y sonidos originales. Tipos: **meteoros** (círculos en tu zona), **anillo** (alrededor del jefe), **orbes** (disparo radial), **carga** (embestida en línea) e **invocar** (esbirros del mapa). Todos **avisan** con un círculo o línea roja en el suelo (`G.avisos`) y se esquivan caminando; aplican estados (aturdir, maldición, ceguera, veneno, silencio). Más rápidos en cada ciclo. Prueba nueva en `smoke.cjs`.

### 0.15.1 · Logros ✅
`js/logros.js` (LOGROS): 39 logros por personaje (`pj.logros`, `pj.contadores`): monstruos derrotados (1/100/1.000/10.000), MVP (primero, 10, 50 y uno por cada MVP), cada mundo conquistado, ciclos, niveles base/Job, 2ª clase, Renacer, refinado +4/+7/+10, cartas, zeny y misiones. Se revisan solos cada ~3 s con aviso de "Logro" y sonido; ventana con progreso (tecla **L** o botón *Logros* del menú de pausa). Además: números de daño más grandes y círculo de hechizo (`spell`) al lanzar magia.
