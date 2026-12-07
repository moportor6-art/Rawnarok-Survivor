# Materia prima (fase R)

Sacada con `tools/sacar_recursos.py` del `data.grf` de iRO (oct 2026), la carpeta `BGM` y rAthena (pre-renewal). **No va en la APK**: es lo que las herramientas de `tools/` convierten a `app/src/main/assets/www`. Con esto, las fases B y C (0.10 y 0.11) no necesitan el `.grf`.

- `mapas/` Prontera (.rsw/.gnd/.gat, modelos, texturas) → `mapa_prep.py` → `render_mapa.cjs` → `hacer_mapa.py`
- `npc/` sprites de NPC (.spr/.act): los 47 de Prontera según rAthena + Hollegren (`4_m_repair`), estilista (`4_m_barber`), maestros de clase (`4_[mf]_job_*`, `1_m_pastor`, `1_m_merchant`, `2_m_thiefmaster`, `2_f_magicmaster`, `1_m_knightmaster`)
- `rathena/prontera_npcs.json` posición (celda), dirección, nombre y sprite de cada NPC y portal; `*.yml` base de datos pre-renewal (ítems, exp, puntos de estado, mascotas, monstruos)
- `ui/basic_interface/`, `ui/login_interface/` ventanas originales
- `item.zip` íconos de todos los ítems
- `lua/datainfo/*.lub` datos del cliente en Lua 5.1 compilado (nombres y sprites de sombreros, ítems, NPCs); `lua/mp3nametable.txt`
- `bgm/08.mp3` música de Prontera

Fases D y E (sombreros, escudos y efectos de MVP) pesan cientos de MB: se sacan en su momento con el `.grf`.
