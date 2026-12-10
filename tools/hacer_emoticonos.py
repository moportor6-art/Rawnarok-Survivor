"""Emoticonos originales de RO (data/sprite/이팩트/emotion.spr/.act) → assets/ui/emoticonos.png + js/emoticonos-datos.js.

  hacer_emoticonos.py <carpeta extraída (con data/)> <www> [cuántos=48]
Cada acción del .act es un emoticono (burbuja animada). Datos: window.EMOS = { cuadros, acciones: [[cuadros por emoticono]], ms: [ms por emoticono] }."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from spr import leer_spr, leer_act, exportar

SRC, WWW = sys.argv[1], sys.argv[2]; N = int(sys.argv[3]) if len(sys.argv) > 3 else 48
b = os.path.join(SRC, 'data/sprite/이팩트/emotion')
spr = leer_spr(open(b + '.spr', 'rb').read()); acc, ev, ms = leer_act(open(b + '.act', 'rb').read())
N = min(N, len(acc))
partes = [[[[(c, spr, 0, 0)] for c in acc[a]]] for a in range(N)]
d = exportar(partes, [ms[a] for a in range(N)], [[[None for _ in acc[a]]] for a in range(N)], os.path.join(WWW, 'assets/ui/emoticonos.png'))
d['acciones'] = [a[0] for a in d['acciones']]
with open(os.path.join(WWW, 'js/emoticonos-datos.js'), 'w', encoding='utf-8') as f:
    f.write("'use strict';\n// Generado por tools/hacer_emoticonos.py desde emotion.spr/.act del cliente. No editar a mano.\nwindow.EMOS = ")
    json.dump(d, f, separators=(',', ':')); f.write(';\n')
print(N, 'emoticonos', len(d['cuadros']), 'cuadros')
