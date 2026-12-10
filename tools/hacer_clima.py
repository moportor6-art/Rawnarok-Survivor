"""0.25: texturas originales de clima (lluvia, nieve, niebla, arena, polvo, humo, nube, rayo) y sonidos de tormenta del data.grf.

  hacer_clima.py <data.grf> <www>
Escribe www/assets/ui/clima/*.png (el negro de los .bmp y el magenta pasan a transparencia) y www/assets/wav/rainstorm.wav, storm.wav.
"""
import io, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from grf import indice, leer

GRF, WWW = sys.argv[1], sys.argv[2]
f, _, ents = indice(GRF)
OUT = os.path.join(WWW, 'assets/ui/clima'); os.makedirs(OUT, exist_ok=True)
T = 'data/texture/effect/'
# nombre final: (archivo, ¿negro = transparente?)
LISTA = {'lluvia': ('waterp1.tga', 0), 'nieve1': ('efst_falling_snow/snow1.bmp', 1), 'nieve2': ('efst_falling_snow/snow2.bmp', 1),
         'nieve3': ('snow_a.bmp', 1), 'niebla1': ('fog1.tga', 0), 'niebla2': ('fog2.tga', 0), 'niebla3': ('fog3.tga', 0),
         'arena': ('sand1.bmp', 2), 'polvo': ('dust_part.bmp', 1), 'humo': ('smoke.tga', 0), 'nube': ('cloud1.tga', 0),
         'rayo': ('lightning-1.bmp', 1), 'luz': ('bubble_a.bmp', 1)}
for n, (a, k) in LISTA.items():
    e = ents.get((T + a).lower())
    if not e: print('FALTA', a); continue
    im = Image.open(io.BytesIO(leer(f, e))).convert('RGBA'); p = np.asarray(im).copy()
    if k == 1:   # luz sobre negro: el brillo pasa a opacidad
        p[:, :, 3] = np.maximum(p[:, :, :3].max(axis=2), 0)
    elif k == 2:   # magenta de RO
        p[(p[:, :, 0] > 240) & (p[:, :, 1] < 16) & (p[:, :, 2] > 240)] = 0
    Image.fromarray(p).save(os.path.join(OUT, n + '.png')); print(n, im.size)
for w in ('effect/rainstorm.wav', 'effect/storm.wav', 'effect/ef_thunderstorm.wav'):
    e = ents.get(('data/wav/' + w).lower())
    if e: open(os.path.join(WWW, 'assets/wav', os.path.basename(w)), 'wb').write(leer(f, e)); print(w)
