"""0.27: sprite del Emperium (cristal del ítem etel_emperium del cliente: el .grf no trae el sprite de monstruo) en sprites-datos.js.
  hacer_emperium.py <data.grf> <www>"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from grf import indice, leer
from spr import leer_spr, leer_act, exportar
GRF, WWW = sys.argv[1], sys.argv[2]
f, _, ents = indice(GRF)
b = 'data/sprite/아이템/etel_emperium'
spr = leer_spr(leer(f, ents[b + '.spr'])); acc, ev, ms = leer_act(leer(f, ents[b + '.act']))
dirs = [[[(c, spr, 0, 0)] for c in acc[0]]] * 8          # una sola acción: se repite para las 8 direcciones y las 5 acciones de monstruo
partes = [dirs] * 5
son = [[[[None for c in acc[0]] for _ in range(8)]] for _ in range(5)]
son = [[[None for c in acc[0]] for _ in range(8)] for _ in range(5)]
d = exportar(partes, [ms[0]] * 5, son, os.path.join(WWW, 'assets/sprites/emperium.webp'))
p = os.path.join(WWW, 'js/sprites-datos.js'); t = open(p, encoding='utf-8').read()
i = t.index('window.SPRITES = ') + len('window.SPRITES = '); datos = json.loads(t[i:].rstrip().rstrip(';'))
datos['emperium'] = d
open(p, 'w', encoding='utf-8').write(t[:i] + json.dumps(datos, separators=(',', ':'), ensure_ascii=False) + ';\n')
print('emperium', len(d['cuadros']), 'cuadros')
