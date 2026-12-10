#!/usr/bin/env python3
"""0.26: peinados 24-42 (♂/♀) con sus 9 colores originales de pelo, agregados a pj-datos.js sin regenerar lo existente.

  hacer_peinados.py <data.grf> <www>
"""
import sys, os, json, base64
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from grf import indice, leer
from spr import leer_spr_indices, leer_act, exportar_capa
GRF, WWW = sys.argv[1], sys.argv[2]
OUT = os.path.join(WWW, 'assets/pj')
f, _, ents = indice(GRF)
tomar = lambda r: (lambda e: leer(f, e) if e else None)(ents.get(r.lower()))
rp = os.path.join(WWW, 'js/pj-datos.js'); tp = open(rp, encoding='utf-8').read(); i0 = tp.index('window.PJ = ') + 12
PJ = json.loads(tp[i0:].rstrip().rstrip(';'))
idx = {k: i for i, k in enumerate(PJ['paletas'])}
def paleta(arr):
    k = base64.b64encode(np.asarray(arr, np.uint8)[:, :3].tobytes()).decode()
    if k not in idx: idx[k] = len(PJ['paletas']); PJ['paletas'].append(k)
    return idx[k]
B = 'data/sprite/인간족/머리통/'
nuevos = 0
for s, sk in {'m': '남', 'f': '여'}.items():
    for n in range(24, 43):
        sp, ac = tomar(f'{B}{sk}/{n}_{sk}.spr'), tomar(f'{B}{sk}/{n}_{sk}.act')
        if not sp or not ac: print('FALTA', s, n); continue
        imgs, pal = leer_spr_indices(sp); acc, ev, ms = leer_act(ac)
        d = exportar_capa(acc, imgs, ms, os.path.join(OUT, f'cabeza_{s}_{n}.png')); d['pal'] = paleta(pal); d['img'] = f'cabeza_{s}_{n}.png'
        pelos = []
        for c in range(9):
            raw = tomar(f'data/palette/머리/머리{n}_{sk}_{c}.pal')
            if raw: pelos.append(paleta(np.frombuffer(raw[:1024], np.uint8).reshape(256, 4)))
        d['pelo'] = pelos if len(pelos) == 9 else (pelos + [d['pal']] * 9)[:9]
        PJ['cabeza'][f'{s}_{n}'] = d; nuevos += 1
with open(rp, 'w', encoding='utf-8') as fo:
    fo.write("'use strict';\n// Generado por tools/hacer_pj.py (+ hacer_clases.py, hacer_peinados.py) desde el data.grf. No editar a mano.\nwindow.PJ = ")
    json.dump(PJ, fo, separators=(',', ':')); fo.write(';\n')
print(nuevos, 'cabezas nuevas;', len(PJ['paletas']), 'paletas')
