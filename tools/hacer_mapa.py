"""Convierte un mapa renderizado (render_mapa.cjs) en recursos del juego.

  hacer_mapa.py <carpeta de mapa_prep> <carpeta de render_mapa> <www> <id del mapa> [puntos.json]
puntos.json (opcional): {"nombre": [celda_x, celda_y], ...} en celdas del .gat (las de rAthena) → datos.puntos en coordenadas del juego
Escribe www/assets/mapas/<id>/ (suelo i_j.webp, objetos hN.webp) y www/js/mapa-<id>.js (window.MAPAS[id]).
Coordenadas del juego: píxeles de pantalla, con (0,0) en la esquina superior izquierda del mapa renderizado.
"""
import json, os, sys, base64, math
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from spr import hoja

PREP, REN, WWW, ID = sys.argv[1:5]
HD = float(os.environ.get('RO_HD', '0'))   # 0.31: factor de la versión en alta definición (REN = carpeta de render_mapa con RO_K igual; REN1 = render normal)
REN1 = os.environ.get('RO_REN1', REN)
PUNTOS = json.load(open(sys.argv[5])) if len(sys.argv) > 5 else {}
J = json.load(open(os.path.join(REN, 'objetos.json')))
G = json.load(open(os.path.join(PREP, 'geo.json')))
GAT = json.load(open(os.path.join(PREP, 'gat.json')))
OUT = os.path.join(WWW, 'assets/mapas', ID); OUT1 = OUT
if HD: OUT = os.path.join(OUT, 'hd')
os.makedirs(OUT, exist_ok=True)
X0, Y0, T = J['X0'], J['Y0'], J['tam']
ANCHO, ALTO = J['cols'] * T, J['filas'] * T   # cuadrícula de mosaicos (la colisión la cubre completa)
# hasta dónde llega lo dibujado: la cámara no pasa de ahí (sin franjas vacías)
VIS_W, VIS_H = min(ANCHO, int(J['pant']['x1'] - X0)), min(ALTO, int(J['pant']['y1'] - Y0))

# Suelo: mosaicos webp (sin transparencia)
for i in range(J['cols']):
    for j in range(J['filas']):
        Image.open(os.path.join(REN, 'suelo', f'{i}_{j}.png')).convert('RGB').save(os.path.join(OUT, f'{i}_{j}.webp'), quality=70 if HD else 76, method=6)

# Objetos: imágenes iguales se guardan una sola vez, empacadas en hojas
unicas, idx, objs = [], {}, []
for o in J['objetos']:
    im = Image.open(os.path.join(REN1, 'obj', o['capa'] + '.png'))
    bb = im.getbbox()
    if not bb: continue
    k = im.crop(bb).tobytes()   # la identidad y la disposición salen SIEMPRE de la versión normal (1×)
    if HD:
        ih = Image.open(os.path.join(REN, 'obj', o['capa'] + '.png'))
        im = ih.crop((int(bb[0] * HD), int(bb[1] * HD), math.ceil(bb[2] * HD), math.ceil(bb[3] * HD))).resize((round((bb[2] - bb[0]) * HD), round((bb[3] - bb[1]) * HD)), Image.LANCZOS) if True else ih
        im1 = (bb[2] - bb[0], bb[3] - bb[1])
    else:
        im = im.crop(bb); im1 = im.size
    if k not in idx: idx[k] = len(unicas); unicas.append((im, im1))
    objs.append([idx[k], o['x'] - X0 + bb[0], o['y'] - Y0 + bb[1], round(o['by'] - Y0)])
# Repartir en hojas de hasta 2048x2048 (estantes, de más alto a más bajo; una hoja nueva cuando se llena)
# La disposición sale del tamaño normal (1×); la versión HD pega cada imagen en (x·K, y·K) de una hoja de 2048·K.
rects, hojas_img = [None] * len(unicas), []
hoja_act, x, y, alto = None, 0, 0, 0
KH = HD or 1; LADO = round(2048 * KH)
for n in sorted(range(len(unicas)), key=lambda k: -unicas[k][1][1]):
    im, (w1, h1) = unicas[n]
    if hoja_act is None or x + w1 > 2048:
        x, y, alto = 0, (y + alto + 1) if hoja_act is not None else 0, 0
    if hoja_act is None or y + h1 > 2048:
        hoja_act = Image.new('RGBA', (LADO, LADO)); hojas_img.append(hoja_act); x, y, alto = 0, 0, 0
    hoja_act.paste(im, (round(x * KH), round(y * KH))); rects[n] = [len(hojas_img) - 1, x, y, w1, h1]
    x += w1 + 1; alto = max(alto, h1)
for h, im in enumerate(hojas_img):
    bb = im.getbbox() or (0, 0, 1, 1)
    im.crop((0, 0, bb[2], bb[3])).save(os.path.join(OUT, f'h{h}.webp'), quality=80 if HD else 85, method=6)
if HD:   # el HD debe encajar con el mapa ya publicado: mismas hojas y mismos rectángulos
    objetos = sorted([rects[u] + [x, y, by] for u, x, y, by in objs], key=lambda o: o[7])
    js = open(os.path.join(WWW, 'js', f'mapa-{ID}.js'), encoding='utf-8').read(); pub = json.loads(js[js.index("] = ") + 4:].rstrip().rstrip(';'))
    if pub['objetos'] != objetos: print('ERROR: el render normal de hoy no coincide con el publicado; el HD no encajaría'); sys.exit(2)
    print(f'HD ×{HD}: {len(hojas_img)} hojas y {J["cols"] * J["filas"]} mosaicos en {OUT}'); sys.exit(0)
hojas = hojas_img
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

# Puntos con nombre (portales, NPCs): centro de la celda del .gat a su altura → coordenadas del juego (sin el /PASO)
puntos = {}
for nombre, (ci, cj) in PUNTOS.items():
    k = int(ci) + int(cj) * GW
    if not (0 <= ci < GW and 0 <= cj < GH): continue
    hm = sum(alto[k]) / 4
    px, py = proy(ci * 5 + 2.5, hm, cj * 5 + 2.5)
    puntos[nombre] = [round(px * PASO), round(py * PASO)]

datos = dict(ancho=VIS_W, alto=VIS_H, tam=T, cols=J['cols'], filas=J['filas'], hojas=len(hojas), objetos=objetos,
             col=dict(paso=PASO, w=cw, h=ch, bits=base64.b64encode(bits.tobytes()).decode()), inicio=inicio, puntos=puntos)
with open(os.path.join(WWW, 'js', f'mapa-{ID}.js'), 'w') as f:
    f.write("'use strict';\n// Generado por tools/hacer_mapa.py desde el .gnd/.rsw/.gat originales. No editar a mano.\n")
    f.write(f"(window.MAPAS = window.MAPAS || {{}})['{ID}'] = ")
    json.dump(datos, f, separators=(',', ':')); f.write(';\n')
print(f'{len(objetos)} objetos ({len(unicas)} imágenes, {len(hojas)} hojas), colisión {cw}x{ch}, inicio {inicio}, caminable {m.mean():.0%}')
