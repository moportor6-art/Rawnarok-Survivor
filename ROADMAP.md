# Ruta de desarrollo · Ragnarok Survivor

Todo el arte, la música y los sonidos salen del `data.grf` y de la carpeta `BGM` del cliente oficial de iRO (oct 2026): nada hecho por código ni con IA.
Herramientas en `tools/`: `grf.py` (lee el .grf, incluido el formato "Event Horizon" de iRO), `spr.py` + `hacer_sprites.py` (convierte .spr/.act a hojas PNG con sus animaciones y sonidos) y `vista.py` (vista previa).

Cada versión sube el número en `app/build.gradle` (`def version`) al terminarse. La 1.0 es la versión final estable.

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

## 1.0 · Versión estable
- Balance completo por mapa y por clase, récords y logros.
- Opciones completas: vibración, límite de FPS, joystick fijo, tamaño del HUD.
- Rendimiento y tamaño en Android: WebGL si hace falta, cargar solo lo del mapa en curso, paquetes para el actualizador.
- Pruebas a fondo en teléfono y PC, sin errores conocidos.
