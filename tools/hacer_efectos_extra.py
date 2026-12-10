"""Agrega efectos .str concretos (sub-rutas) a js/efectos-datos.js sin regenerar los demás.

  hacer_efectos_extra.py <carpeta extraída (con data/)> <www>
0.17.0: Cross Impact y Rolling Cutter (cliente iRO). Id del juego -> ruta del .str bajo data/texture/effect/."""
import json, os, re, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from efecto import leer_str, renderizar
from spr import hoja

SRC, WWW = sys.argv[1], sys.argv[2]
BASE = os.path.join(SRC, 'data/texture/effect')
OUT = os.path.join(WWW, 'assets/efectos')
NUEVOS = {
    'crossimpact': 'new_crossimpact/new_crossimpact/new_crossimpact',
    'crossimpact_t': 'new_crossimpact/new_crossimpact_target/new_crossimpact_target',
    'rollingcutter': 'new_rollingcutter/new_rollingcutter/new_rollingcutter',
}
# 0.20: efectos de las clases nuevas (en la raíz de data/texture/effect/)
for n in ['holy_cross', 'shield_charge', 'cross', 'devotion', 'providence', 'spearboomerang', 'spearstab', 'crashearth', 'thunderstorm', 'lightning', 'chainlight',
          'firepillar', 'firepillarbomb', 'nc_magma_eruption', 'lava_slide', 'dancingblade', 'sonic_claw', 'sr_flashcombo', 'poison_mist', 'venomsplasher',
          'jyumonjikiri', 'sui_explosion', 'setsudan', 'magical', 'shockwave', 'hunter_shockwave_blue', 'aimed', 'homing', 'freezing', 'icy', 'i_manus',
          'so_elemental_shield', 'energycoat', 'safetywall', 'pneuma1', 'gloria', 'angelus', 'magnificat', 'aura', 'pierce', 'pong', 'mentalbreak', 'magician_safe',
          'dust', 'windhit1', 'windhit2', 'windhit3', 'note_1', 'benedictio', 'lexaeterna', 'ac_concentration', 'eraser_cutter', 'mid_frenzy', 'hell_in',
          'suicide', 'groomy', 'strangelights', 'superstar', 'wideb', 'weakness', 'poison', 'earthhit']:
    NUEVOS.setdefault(n, n)
ruta = os.path.join(WWW, 'js/efectos-datos.js')
txt = open(ruta, encoding='utf-8').read()
datos = json.loads(txt[txt.index('window.EFECTOS = ') + 17:].rstrip().rstrip(';'))
for n, p in NUEVOS.items():
    if n in datos and os.path.exists(os.path.join(OUT, n + '.webp')) and n not in ('crossimpact', 'crossimpact_t', 'rollingcutter') and n in ('earthhit', 'poison'): continue
    if not os.path.exists(os.path.join(BASE, p + '.str')): print('FALTA', n); continue
    e = leer_str(open(os.path.join(BASE, p + '.str'), 'rb').read())
    cuadros, ms = renderizar(e, os.path.dirname(os.path.join(BASE, p)), 3 if e['maxk'] > 90 else 2)   # las texturas son relativas a la carpeta del .str
    cajas = [b for b in (c.getbbox() for c in cuadros) if b]
    if not cajas: print('vacío', n); continue
    imgs, meta = [], []
    for c in cuadros:
        b = c.getbbox()
        if not b: imgs.append(Image.new('RGB', (1, 1))); meta.append((0, 0)); continue
        imgs.append(c.crop(b)); meta.append((320 - b[0], 320 - b[1]))
    sheet, pos = hoja(imgs, 2048)
    sheet.save(os.path.join(OUT, n + '.webp'), quality=80, method=6)
    datos[n] = dict(ms=round(ms, 1), cuadros=[[q[0], q[1], im.width, im.height, m[0], m[1]] for q, im, m in zip(pos, imgs, meta)])
    print(n, len(imgs), 'cuadros', sheet.size)
with open(ruta, 'w', encoding='utf-8') as f:
    f.write("'use strict';\n// Generado por tools/hacer_efectos.py (+ hacer_efectos_extra.py) desde los .str originales. No editar a mano.\nwindow.EFECTOS = ")
    json.dump(datos, f, separators=(',', ':')); f.write(';\n')
