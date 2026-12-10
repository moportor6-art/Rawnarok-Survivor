#!/usr/bin/env python3
"""Armas visibles (0.15.2): sprite de cada tipo de arma por clase y sexo del data.grf, con el mismo formato por capas que el personaje.
   Uso: python3 tools/hacer_armas.py <data.grf> <www> [carpeta_temporal]
   Escribe www/assets/pj/arm_<clase>_<tipo>_<m|f>.png y www/js/armas-datos.js (window.PJ_ARM)."""
import sys, os, json, base64, subprocess
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from spr import leer_spr_indices, leer_act, exportar_capa
GRF, WWW = sys.argv[1], sys.argv[2]
TMP = sys.argv[3] if len(sys.argv) > 3 else '/home/claude/ro_x'
AQUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(WWW, 'assets/pj'); os.makedirs(OUT, exist_ok=True)
CLASES = {'novice': '초보자', 'swordman': '검사', 'mage': '마법사', 'archer': '궁수', 'acolyte': '성직자', 'thief': '도둑', 'merchant': '상인', 'knight': '기사',
          'wizard': '위저드', 'hunter': '헌터', 'priest': '프리스트', 'assassin': '어세신', 'blacksmith': '제철공'}   # los trascendentes usan los de su 2ª clase
# subtipo de arma de rAthena -> nombre del sprite en el cliente
TIPOS = {'Dagger': '단검', '1hSword': '검', '2hSword': '양손검', '1hSpear': '창', '2hSpear': '양손창', '1hAxe': '도끼', '2hAxe': '양손도끼', 'Mace': '클럽',
         'Staff': '롯드', '2hStaff': '롯드', 'Bow': '활', 'Katar': '카타르_카타르', 'Book': '책'}
SEXOS = {'m': '남', 'f': '여'}
ACCIONES = {0, 1, 2, 4, 5, 6, 8, 10, 12}
rutas = {}
for cl, kr in CLASES.items():
    for tipo, w in TIPOS.items():
        for s, sk in SEXOS.items(): rutas[(cl, tipo, s)] = f'data/sprite/인간족/{kr}/{kr}_{sk}_{w}'
pref = sorted({r + e for r in rutas.values() for e in ('.spr', '.act')})
ex = os.path.join(TMP, 'armas'); os.makedirs(ex, exist_ok=True)
for k in range(0, len(pref), 200):
    subprocess.run(['python3', os.path.join(AQUI, 'grf.py'), 'sacar', GRF, ex] + pref[k:k + 200], check=True, stdout=subprocess.DEVNULL)
PALETAS, PIDX = [], {}
def paleta(arr):
    k = base64.b64encode(np.asarray(arr, np.uint8)[:, :3].tobytes()).decode()
    if k not in PIDX: PIDX[k] = len(PALETAS); PALETAS.append(k)
    return PIDX[k]
capas, vistos = {}, {}
for (cl, tipo, s), r in rutas.items():
    b = os.path.join(ex, r)
    if not (os.path.exists(b + '.spr') and os.path.exists(b + '.act')): continue
    w = TIPOS[tipo]
    if (cl, w, s) in vistos:   # Staff y 2hStaff comparten sprite
        capas[f'{cl}_{tipo}_{s}'] = capas[vistos[(cl, w, s)]]; continue
    png = f'arm_{cl}_{tipo}_{s}.png'
    imgs, pal = leer_spr_indices(open(b + '.spr', 'rb').read())
    acc, ev, ms = leer_act(open(b + '.act', 'rb').read())
    d = exportar_capa(acc, imgs, ms, os.path.join(OUT, png))
    d['pal'] = paleta(pal); d['img'] = png
    capas[f'{cl}_{tipo}_{s}'] = d; vistos[(cl, w, s)] = f'{cl}_{tipo}_{s}'
# Las lanzas traen su ataque en la acción 11 (la 10 viene vacía): se copia a la 10 para que se vea al golpear
for k, c in capas.items():
    if 'Spear' in k and len(c['acciones']) > 11 and all(f == [-1] or set(f) == {-1} for f in c['acciones'][10]):
        c['acciones'][10] = c['acciones'][11]
        if len(c['ms']) > 11: c['ms'][10] = c['ms'][11]
# El Caballero (a pie) trae la lanza del Peco: no se ve; usa la de la Espadachín (mismo cuerpo y anclajes)
for tipo in ('1hSpear', '2hSpear'):
    for sx in SEXOS:
        o = capas.get(f'swordman_{tipo}_{sx}')
        if o: capas[f'knight_{tipo}_{sx}'] = o
open(os.path.join(WWW, 'js/armas-datos.js'), 'w', encoding='utf-8').write(
    "'use strict';\n// Generado por tools/hacer_armas.py desde el data.grf. No editar a mano.\nwindow.PJ_ARM = " + json.dumps({'paletas': PALETAS, 'capas': capas}, separators=(',', ':')) + ';\n')
print(len(capas), 'capas de arma,', len(PALETAS), 'paletas')
