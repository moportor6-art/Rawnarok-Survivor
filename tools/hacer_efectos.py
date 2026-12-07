"""Hornea efectos .str de Ragnarok a hojas de cuadros (luz sobre negro) para el juego.

  hacer_efectos.py <carpeta extraída del grf (con data/)> <www>
Escribe www/assets/efectos/<id>.webp y www/js/efectos-datos.js (window.EFECTOS).
En el juego se dibujan con mezcla aditiva ('lighter'): el negro no se ve.
"""
import json, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from efecto import leer_str, renderizar
from spr import hoja

SRC, WWW = sys.argv[1], sys.argv[2]
BASE = os.path.join(SRC, 'data/texture/effect')
OUT = os.path.join(WWW, 'assets/efectos'); os.makedirs(OUT, exist_ok=True)

# id del juego -> archivo .str (sin extensión)
EFECTOS = ['hit', 'firehit1', 'firehit2', 'fire', 'firewall', 'icecrash', 'arrowstorm', 'windhit', 'holyhit', 'cure', 'recovery',
           'invenom', 'steal_coin', 'cartrevolution', 'earthhit', 'spell', 'h_levelup', 'joblvup', 'mvp',
           'bowling', 'brandish', 'twohand', 'stormgust', 'meteor1', 'lord', 'landmine', 'claymore', 'magnus', 'sanctuary', 'kyrie',
           'sonicblow', 'venomdust', 'black_hammerfall', 'adrenaline', 'maximizepower', 'bs_refinesuccess', 'bs_refinefailed']

datos = {}
for n in EFECTOS:
    e = leer_str(open(os.path.join(BASE, n + '.str'), 'rb').read())
    paso = 3 if e['maxk'] > 90 else 2
    cuadros, ms = renderizar(e, BASE, paso)
    # recorte común (el origen del efecto es el centro del lienzo)
    cajas = [c.getbbox() for c in cuadros]
    cajas = [b for b in cajas if b]
    if not cajas: print('vacío', n); continue
    x0, y0 = min(b[0] for b in cajas), min(b[1] for b in cajas)
    imgs, meta = [], []
    for c in cuadros:
        b = c.getbbox()
        if not b: imgs.append(Image.new('RGB', (1, 1))); meta.append((0, 0)); continue
        imgs.append(c.crop(b)); meta.append((320 - b[0], 320 - b[1]))
    sheet, pos = hoja(imgs, 2048)
    sheet.save(os.path.join(OUT, n + '.webp'), quality=80, method=6)
    datos[n] = dict(ms=round(ms, 1), cuadros=[[p[0], p[1], im.width, im.height, m[0], m[1]] for p, im, m in zip(pos, imgs, meta)])
    print(n, len(imgs), 'cuadros', sheet.size)

with open(os.path.join(WWW, 'js/efectos-datos.js'), 'w', encoding='utf-8') as f:
    f.write("'use strict';\n// Generado por tools/hacer_efectos.py desde los .str originales. No editar a mano.\nwindow.EFECTOS = ")
    json.dump(datos, f, separators=(',', ':')); f.write(';\n')
