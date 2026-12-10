"""NPCs de Prontera: sprites de recursos/npc → hojas WebP + datos para el juego, e íconos de ítems de la tienda.

  python3 tools/hacer_npc.py recursos app/src/main/assets/www
Escribe www/assets/sprites/npc_<sprite>.webp, www/js/npc-datos.js (se suma a window.SPRITES y define NPC_PRONTERA)
y los íconos de www/assets/ui/items/ (potions, alas)."""
import json, os, sys, zipfile, io
sys.path.insert(0, os.path.dirname(__file__))
from spr import leer_spr, leer_act, exportar
from PIL import Image

REC, WWW = sys.argv[1], sys.argv[2]
NPC = os.path.join(REC, 'npc'); OUT = os.path.join(WWW, 'assets/sprites'); os.makedirs(OUT, exist_ok=True)

def por_direccion(l): return [l[i:i + 8] for i in range(0, len(l) // 8 * 8, 8)]
datos = {}
for f in sorted(os.listdir(NPC)):
    if not f.endswith('.spr'): continue
    base = f[:-4]
    try:
        spr = leer_spr(open(os.path.join(NPC, f), 'rb').read()); acc, ev, ms = leer_act(open(os.path.join(NPC, base + '.act'), 'rb').read())
        partes = [[[[(c, spr, 0, 0)] for c in cuadros] for cuadros in dirs] for dirs in por_direccion(acc)]
        if not partes: partes = [[[[(c, spr, 0, 0)] for c in cuadros] for cuadros in [acc[0]] * 8]]
        sonidos = [[[None for c in cuadros] for cuadros in dirs] for dirs in partes]
        id_ = 'npc_' + base
        datos[id_] = exportar(partes[:1], ms[::8][:1] or [100], sonidos[:1], os.path.join(OUT, id_ + '.webp'))   # solo la acción 0 (quieto)
        print(id_, len(datos[id_]['cuadros']), 'cuadros')
    except Exception as e:
        print('falló', base, e)

lista = json.load(open(os.path.join(REC, 'rathena/prontera_npcs.json')))['npcs']
npcs = [dict(nombre=n['nombre'], sprite='npc_' + n['sprite'], dir=n['dir'], punto='npc%d' % i, x=n['x'], y=n['y']) for i, n in enumerate(lista)]
with open(os.path.join(WWW, 'js/npc-datos.js'), 'w', encoding='utf-8') as f:
    f.write("'use strict';\n// Generado por tools/hacer_npc.py (sprites de NPC de recursos/npc y posiciones de rAthena). No editar a mano.\n"
            "Object.assign(window.SPRITES = window.SPRITES || {}, ")
    json.dump(datos, f, separators=(',', ':'), ensure_ascii=False)
    f.write(");\nwindow.NPC_PRONTERA = ")
    json.dump(npcs, f, separators=(',', ':'), ensure_ascii=False)
    f.write(";\n")

# Íconos de ítems (item.zip): 24x24, el magenta es transparente
ICONOS = dict(pocion_azul='파란포션', ala_mosca='파리의날개', ala_mariposa='나비의날개', pocion_naranja='주황포션', pocion_blanca='하얀포션')
z = zipfile.ZipFile(os.path.join(REC, 'item.zip')); ITM = os.path.join(WWW, 'assets/ui/items'); os.makedirs(ITM, exist_ok=True)
for k, v in ICONOS.items():
    try:
        im = Image.open(io.BytesIO(z.read(v + '.bmp'))).convert('RGBA')
        px = im.load()
        for y in range(im.height):
            for x in range(im.width):
                r, g, b, a = px[x, y]
                if r > 240 and g < 20 and b > 240: px[x, y] = (0, 0, 0, 0)
        im.save(os.path.join(ITM, k + '.png')); print('ícono', k, im.size)
    except KeyError: print('falta ícono', v)
