"""Saca del data.grf todo lo que necesita un mapa: .rsw/.gnd/.gat, sus modelos .rsm, texturas y agua.

  sacar_mapa.py <data.grf> <carpeta de salida> <mapa>...
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from grf import indice, leer
from mapa import leer_rsw, texturas_gnd, texturas_rsm

GRF, OUT, mapas = sys.argv[1], sys.argv[2], sys.argv[3:]
f, _, ents = indice(GRF)
def sacar(ruta):
    e = ents.get(ruta.lower())
    if not e: print('  falta', ruta); return None
    d = leer(f, e); dest = os.path.join(OUT, e[0]); os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, 'wb').write(d); return d
for m in mapas:
    for ext in ('rsw', 'gnd', 'gat'): sacar(f'data/{m}.{ext}')
    rsw = leer_rsw(open(os.path.join(OUT, f'data/{m}.rsw'), 'rb').read())
    tex = set(texturas_gnd(open(os.path.join(OUT, f'data/{m}.gnd'), 'rb').read()))
    for arch in {x['arch'] for x in rsw['modelos']}:
        d = sacar('data/model/' + arch)
        if d: tex |= set(texturas_rsm(d)[0])
    for t in tex: sacar('data/texture/' + t)
    for i in range(32): sacar(f'data/texture/워터/water{rsw["agua"]["tipo"]}{i:02d}.jpg')
    print(m, len(rsw['modelos']), 'objetos', len(tex), 'texturas')
