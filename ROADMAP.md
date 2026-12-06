# Ruta de desarrollo · Ragnarok Survivor

Todo el arte, la música y los sonidos salen del `data.grf` y de la carpeta `BGM` del cliente oficial de iRO (oct 2026): nada hecho por código ni con IA.
Herramientas en `tools/`: `grf.py` (lee el .grf, incluido el formato "Event Horizon" de iRO), `spr.py` + `hacer_sprites.py` (convierte .spr/.act a hojas PNG con sus animaciones y sonidos) y `vista.py` (vista previa).

## Fase 1 · Arte y sonido reales
1. ✅ Lector del `data.grf` y convertidor de sprites .spr/.act (con capas, espejos, escalas, anclajes y sonidos por cuadro).
2. ✅ Monstruos reales con sus 8 direcciones y animaciones de andar, atacar, recibir daño y morir.
3. ✅ Las 7 clases con su cuerpo y cabeza reales (Novato, Espadachín, Mago, Arquero, Acólito, Ladrón, Mercader): quieto, andar, atacar, lanzar magia, daño y muerte.
4. ✅ Música original: título (01) y Campo de Prontera (12). Volumen de música y efectos en Opciones.
5. ✅ Sonidos originales de monstruos (ataque, daño, muerte) y de armas al golpear.
6. Mapa real: suelo del Campo de Prontera (`prt_fild08`) renderizado desde sus archivos .gnd/.rsw, con árboles y rocas como obstáculos.
7. Efectos reales de habilidades (`sprite/이팩트` y `texture/effect`): Fire Bolt, Cold Bolt, Fire Wall, Magnum Break, Heal, Arrow Shower… con sus sonidos de `wav/effect`.
8. Íconos y ventanas estilo RO: íconos de habilidades, cartas (con su ilustración), Jellopy, Poción Roja, Caja Azul Antigua; HUD con la interfaz original.

## Fase 2 · Contenido
9. Crear personaje: sexo, peinado y color de pelo/ropa (paletas originales).
10. Segundas clases a nivel 40: Caballero, Mago → Wizard, Cazador (con halcón), Sacerdote, Asesino, Herrero; con sus habilidades icónicas (Bowling Bash, Storm Gust, Blitz Beat, Magnus Exorcismus, Sonic Blow, Cart Termination…).
11. Más mapas como niveles de dificultad, con su música: Payon (bosque), Geffen, desierto de Morroc, Alcantarillas de Prontera, Glast Heim.
12. Un MVP propio por mapa con ataques especiales y anuncio "MVP": Golden Thief Bug, Moonlight Flower, Osiris, Eddga, Mistress, Dark Lord, Baphomet.
13. Cartas que sueltan los monstruos (raras) en vez de solo aparecer al subir de nivel; combinaciones de cartas.
14. Armas y equipo visibles sobre el personaje (sprites de armas y accesorios del .grf).
15. Mascotas que acompañan y dan bonos (Poring, Lunatic, Baby Desert Wolf…).
16. Zeny y tienda entre partidas (Kafra): mejoras permanentes y refinamiento +1 a +10 con riesgo de romper.
17. Renacer (Trans): reiniciar con bonos y desbloquear clases trascendentes.

## Fase 3 · Pulido
18. Balance por mapa y por clase, récords y logros.
19. Más opciones: vibración, límite de FPS, joystick fijo, tamaño del HUD.
20. Rendimiento y tamaño en Android: WebGL si hace falta, cargar por mapa solo lo que se usa, paquetes para el actualizador.
