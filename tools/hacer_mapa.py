"""Convierte un mapa renderizado (render_mapa.cjs) en recursos del juego.

  hacer_mapa.py <carpeta de mapa_prep> <carpeta de render_mapa> <www> <id del mapa>
Escribe www/assets/mapas/<id>/ (suelo i_j.webp, objetos hN.webp) y www/js/mapa-<id>.js (window.MAPAS[id]).
Coordenadas del juego: píxeles de pantalla, con (0,0) en la esquina superior izquierda del mapa renderizado.
"""
import json, os, sys, base64, math
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from spr import hoja

PREP, REN, WWW, ID = sys.argv[1:5]
J = json.load(open(os.path.join(REN, 'objetos.json')))
G = json.load(open(os.path.join(PREP, 'geo.json')))
GAT = json.load(open(os.path.join(PREP, 'gat.json')))
OUT = os.path.join(WWW, 'assets/mapas', ID); os.makedirs(OUT, exist_ok=True)
X0, Y0, T = J['X0'], J['Y0'], J['tam']
ANCHO, ALTO = J['cols'] * T, J['filas'] * T

# Suelo: mosaicos webp (sin transparencia)
for i in range(J['cols']):
    for j in range(J['filas']):
        Image.open(os.path.join(REN, 'suelo', f'{i}_{j}.png')).convert('RGB').save(os.path.join(OUT, f'{i}_{j}.webp'), quality=82, method=6)

# Objetos: imágenes iguales se guardan una sola vez, empacadas en hojas
unicas, idx, objs = [], {}, []
for o in J['objetos']:
    im = Image.open(os.path.join(REN, 'obj', o['capa'] + '.png'))
    bb = im.getbbox()
    if not bb: continue
    im = im.crop(bb)
    k = im.tobytes()
    if k not in idx: idx[k] = len(unicas); unicas.append(im)
    objs.append([idx[k], o['x'] - X0 + bb[0], o['y'] - Y0 + bb[1], round(o['by'] - Y0)])
# Repartir en hojas de hasta 2048x2048
hojas, asign, actual, alto = [], {}, [], 0
for n, im in sorted(enumerate(unicas), key=lambda t: -t[1].height):
    actual.append(n)
    sheet, pos = hoja([unicas[k] for k in actual], 2048)
    if sheet.height > 2048 and len(actual) > 1:
        actual.pop(); hojas.append(actual); actual = [n]
hojas.append(actual)
rects = [None] * len(unicas)
for h, lista in enumerate(hojas):
    sheet, pos = hoja([unicas[k] for k in lista], 2048)
    sheet.save(os.path.join(OUT, f'h{h}.webp'), quality=88, method=6)
    for k, p in zip(lista, pos): rects[k] = [h, p[0], p[1], unicas[k].width, unicas[k].height]
objetos = [rects[u] + [x, y, by] for u, x, y, by in objs]   # [hoja, sx, sy, w, h, x, y, base]
objetos.sort(key=lambda o: o[7])

# Colisión: cada celda del .gat proyectada a la pantalla, de norte (lejos) a sur (cerca)
PASO = 8   # unidades del juego por casilla de colisión
cw, ch = math.ceil(ANCHO / PASO), math.ceil(ALTO / PASO)
mask = Image.new('L', (cw, ch), 0)
dr = ImageDraw.Draw(mask)
S, SE, CE = G['cam']['S'], G['cam']['sen'], G['cam']['cos']
GW, GH, tipo, alto = GAT['w'], GAT['h'], GAT['tipo'], GAT['alto']
def proy(X, Yh, Z): return ((X * S - X0) / PASO, ((CE * Yh - SE * Z) * S - Y0) / PASO)
for j in range(GH - 1, -1, -1):
    for i in range(GW):
        k = i + j * GW
        h = alto[k]   # esquinas: abajo-izq, abajo-der, arriba-izq, arriba-der
        pts = [proy(i * 5, h[0], j * 5), proy(i * 5 + 5, h[1], j * 5), proy(i * 5 + 5, h[3], j * 5 + 5), proy(i * 5, h[2], j * 5 + 5)]
        borde = i < 5 or j < 5 or i >= GW - 5 or j >= GH - 5   # las orillas del mapa no se pisan
        dr.polygon(pts, fill=255 if tipo[k] in (0, 3) and not borde else 0)
m = (np.asarray(mask) > 127).astype(np.uint8)
mask.save('/tmp/colision_%s.png' % ID)
bits = np.packbits(m.reshape(-1))
# Punto de inicio: la casilla caminable más cercana al centro
ys, xs = np.nonzero(m)
c = np.argmin((xs - cw / 2) ** 2 + (ys - ch / 2) ** 2)
inicio = [int(xs[c] * PASO + PASO / 2), int(ys[c] * PASO + PASO / 2)]

datos = dict(ancho=ANCHO, alto=ALTO, tam=T, cols=J['cols'], filas=J['filas'], hojas=len(hojas), objetos=objetos,
             col=dict(paso=PASO, w=cw, h=ch, bits=base64.b64encode(bits.tobytes()).decode()), inicio=inicio)
with open(os.path.join(WWW, 'js', f'mapa-{ID}.js'), 'w') as f:
    f.write("'use strict';\n// Generado por tools/hacer_mapa.py desde el .gnd/.rsw/.gat originales. No editar a mano.\n")
    f.write(f"(window.MAPAS = window.MAPAS || {{}})['{ID}'] = ")
    json.dump(datos, f, separators=(',', ':')); f.write(';\n')
print(f'{len(objetos)} objetos ({len(unicas)} imágenes, {len(hojas)} hojas), colisión {cw}x{ch}, inicio {inicio}, caminable {m.mean():.0%}')
