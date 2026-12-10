"""Dígitos de daño originales de RO: data/sprite/이팩트/숫자.spr (0-9, K, M) -> assets/ui/numeros.png + js/numeros-datos.js

  hacer_numeros.py <data.grf> <carpeta www>
"""
import sys, os, tempfile
sys.path.insert(0, os.path.dirname(__file__))
import grf, spr
from PIL import Image

ruta, www = sys.argv[1], sys.argv[2]
tmp = tempfile.mkdtemp()
grf.sacar(ruta, tmp, ['data/sprite/이팩트/숫자']) if hasattr(grf, 'sacar') else os.system(f'python3 {os.path.dirname(__file__)}/grf.py sacar "{ruta}" {tmp} "data/sprite/이팩트/숫자"')
imgs = spr.leer_spr(open(os.path.join(tmp, 'data/sprite/이팩트/숫자.spr'), 'rb').read())[0]
H = max(i.size[1] for i in imgs)
xs, W = [], 0
for i in imgs:
    xs.append(W); W += i.size[0] + 1
hoja = Image.new('RGBA', (W, H), (0, 0, 0, 0))
for i, x in zip(imgs, xs):
    hoja.paste(i.convert('RGBA'), (x, H - i.size[1]))
hoja.save(os.path.join(www, 'assets/ui/numeros.png'))
anchos = [i.size[0] for i in imgs]
open(os.path.join(www, 'js/numeros-datos.js'), 'w').write(
    '// GENERADO por tools/hacer_numeros.py (fuente de daño original de RO: 0-9, K, M). No editar a mano.\n'
    f'const NUM_RO = {{ alto: {H}, x: {xs}, w: {anchos} }};\n')
print('ok', len(imgs), 'glifos')
