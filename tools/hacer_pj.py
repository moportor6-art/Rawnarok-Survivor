"""Personaje personalizable: cuerpo (7 clases, ♂/♀), 23 peinados por sexo y el arma clásica de cada clase,
como hojas de índices de paleta + paletas originales de pelo y ropa.

  hacer_pj.py <carpeta extraída del grf (con data/)> <www>
Escribe www/assets/pj/*.png y www/js/pj-datos.js (window.PJ).
"""
import base64, json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from spr import leer_spr_indices, leer_act, exportar_capa

SRC, WWW = sys.argv[1], sys.argv[2]
SP, PAL = os.path.join(SRC, 'data/sprite/인간족'), os.path.join(SRC, 'data/palette')
OUT = os.path.join(WWW, 'assets/pj'); os.makedirs(OUT, exist_ok=True)
CLASES = {'novice': ('초보자', '단검'), 'swordman': ('검사', '검'), 'mage': ('마법사', '롯드'), 'archer': ('궁수', '활'),
          'acolyte': ('성직자', '클럽'), 'thief': ('도둑', '단검'), 'merchant': ('상인', '도끼'),
          'knight': ('기사', '검'), 'wizard': ('위저드', '롯드'), 'hunter': ('헌터', '활'), 'priest': ('프리스트', '클럽'),
          'assassin': ('어세신', '카타르_카타르'), 'blacksmith': ('제철공', '도끼'),
          # Trascendentes (Renacer): usan el arma de su 2ª clase, como en RO
          'lordknight': ('로드나이트', '검', '기사'), 'highwizard': ('하이위저드', '롯드', '위저드'), 'sniper': ('스나이퍼', '활', '헌터'),
          'highpriest': ('하이프리', '클럽', '프리스트'), 'assassincross': ('어쌔신크로스', '카타르_카타르', '어세신'),
          'whitesmith': ('화이트스미스', '도끼', '제철공')}
SEXOS = {'m': '남', 'f': '여'}
PEINADOS = range(1, 24)
PALETAS, PIDX = [], {}
def paleta(arr):
    k = base64.b64encode(np.asarray(arr, np.uint8)[:, :3].tobytes()).decode()   # 256 colores RGB
    if k not in PIDX: PIDX[k] = len(PALETAS); PALETAS.append(k)
    return PIDX[k]
def pal_archivo(ruta): return np.frombuffer(open(ruta, 'rb').read()[:1024], np.uint8).reshape(256, 4)

def capa(base, png):
    imgs, pal = leer_spr_indices(open(base + '.spr', 'rb').read())
    acc, ev, ms = leer_act(open(base + '.act', 'rb').read())
    d = exportar_capa(acc, imgs, ms, os.path.join(OUT, png))
    d['pal'] = paleta(pal); d['img'] = png
    return d

datos = dict(cuerpo={}, cabeza={}, arma={}, paletas=None)
for cl, (kr, arma, *carpeta) in CLASES.items():
    ca = carpeta[0] if carpeta else kr
    for s, sk in SEXOS.items():
        d = capa(os.path.join(SP, '몸통', sk, f'{kr}_{sk}'), f'cuerpo_{cl}_{s}.png')
        d['ropa'] = [paleta(pal_archivo(os.path.join(PAL, '몸', f'{kr}_{sk}_{n}.pal'))) for n in range(1, 9)
                     if os.path.exists(os.path.join(PAL, '몸', f'{kr}_{sk}_{n}.pal'))]
        datos['cuerpo'][f'{cl}_{s}'] = d
        datos['arma'][f'{cl}_{s}'] = capa(os.path.join(SP, ca, f'{ca}_{sk}_{arma}'), f'arma_{cl}_{s}.png')
        print(cl, s, len(d['cuadros']), 'cuadros', len(d['ropa']), 'colores de ropa')
for s, sk in SEXOS.items():
    for n in PEINADOS:
        d = capa(os.path.join(SP, '머리통', sk, f'{n}_{sk}'), f'cabeza_{s}_{n}.png')
        d['pelo'] = [paleta(pal_archivo(os.path.join(PAL, '머리', f'머리{n}_{sk}_{c}.pal'))) for c in range(9)]
        datos['cabeza'][f'{s}_{n}'] = d
datos['paletas'] = PALETAS
with open(os.path.join(WWW, 'js/pj-datos.js'), 'w', encoding='utf-8') as f:
    f.write("'use strict';\n// Generado por tools/hacer_pj.py desde el data.grf. No editar a mano.\nwindow.PJ = ")
    json.dump(datos, f, separators=(',', ':')); f.write(';\n')
print(len(PALETAS), 'paletas distintas')
