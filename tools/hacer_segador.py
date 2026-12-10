"""Agrega el sprite del Segador (wraith_dead del cliente) a sprites-datos.js sin regenerar los demás.
  hacer_segador.py <carpeta extraída> <carpeta www>"""
import json, os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
from spr import leer_spr, leer_act, exportar
SRC, WWW = sys.argv[1], sys.argv[2]
base = os.path.join(SRC, 'data/sprite/몬스터/wraith_dead')
spr = leer_spr(open(base + '.spr', 'rb').read()); acc, ev, ms = leer_act(open(base + '.act', 'rb').read())
pd = lambda l: [l[i:i + 8] for i in range(0, len(l) // 8 * 8, 8)]
partes = [[[[(c, spr, 0, 0)] for c in cuadros] for cuadros in dirs] for dirs in pd(acc)]
son = [[[ev[c['evento']] if 0 <= c['evento'] < len(ev) and ev[c['evento']].endswith('.wav') else None for c in cuadros] for cuadros in dirs] for dirs in pd(acc)]
d = exportar(partes, ms[::8][:len(partes)], son, os.path.join(WWW, 'assets/sprites/segador.webp'))
p = os.path.join(WWW, 'js/sprites-datos.js'); t = open(p, encoding='utf-8').read()
i = t.index('window.SPRITES = ') + len('window.SPRITES = '); datos = json.loads(t[i:].rstrip().rstrip(';'))
datos['segador'] = d
open(p, 'w', encoding='utf-8').write(t[:i] + json.dumps(datos, separators=(',', ':'), ensure_ascii=False) + ';\n')
print('segador', len(d['cuadros']), 'cuadros;', len(partes), 'acciones')
