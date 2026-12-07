"""Pantalla de inicio, de carga e ícono.

  hacer_inicio.py <data.grf> <www> [ícono.png]
Del .grf: fondo de título original (유저인터페이스/rag_title.bmp) → www/assets/ui/inicio.webp
          ilustraciones de carga (basepic/loading00-03.jpg) → www/assets/ui/carga/0-3.webp
Ícono (opcional, lo entrega el dueño; es arte de fan, no del .grf): mipmaps de la APK + www/icono.png
"""
import io, os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from grf import indice, leer

GRF, WWW = sys.argv[1], sys.argv[2]
ICONO = sys.argv[3] if len(sys.argv) > 3 else None
f, _, ents = indice(GRF)
def imagen(ruta):
    return Image.open(io.BytesIO(leer(f, ents[ruta.lower()]))).convert('RGB')

ui = os.path.join(WWW, 'assets/ui')
os.makedirs(os.path.join(ui, 'carga'), exist_ok=True)
imagen('data/texture/유저인터페이스/rag_title.bmp').save(os.path.join(ui, 'inicio.webp'), quality=88, method=6)
for i in range(4):
    imagen(f'data/texture/basepic/loading{i:02d}.jpg').save(os.path.join(ui, 'carga', f'{i}.webp'), quality=85, method=6)
print('inicio + 4 cargas')

if ICONO:
    ic = Image.open(ICONO).convert('RGBA')
    res = os.path.join(os.path.dirname(__file__), '..', 'app/src/main/res')
    for carpeta, tam in (('mdpi', 48), ('hdpi', 72), ('xhdpi', 96), ('xxhdpi', 144), ('xxxhdpi', 192)):
        ic.resize((tam, tam), Image.LANCZOS).save(os.path.join(res, f'mipmap-{carpeta}', 'ic_launcher.png'), optimize=True)
    ic.resize((192, 192), Image.LANCZOS).save(os.path.join(WWW, 'icono.png'), optimize=True)
    print('ícono: 5 mipmaps + icono.png')
