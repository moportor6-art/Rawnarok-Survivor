"""Vista previa: primer cuadro de cada acción (dirección 0 y 6) de una hoja, sobre fondo verde. vista.py <www> <id>... <salida.png>"""
import json, sys, re
from PIL import Image
www, ids, sal = sys.argv[1], sys.argv[2:-1], sys.argv[-1]
txt = open(www + '/js/sprites-datos.js', encoding='utf-8').read()
S = json.loads(txt[txt.index('{'):txt.rindex('}') + 1])
filas = []
for i in ids:
    d = S[i]; hoja = Image.open(f'{www}/assets/sprites/{i}.png')
    ims = []
    for acc in d['acciones']:
        for dr in (0, 6):
            f = [x for x in acc[dr] if x >= 0]
            if not f: continue
            x, y, w, h, ox, oy = d['cuadros'][f[len(f) // 2]]
            c = Image.new('RGBA', (160, 170), (95, 150, 70, 255)); c.alpha_composite(hoja.crop((x, y, x + w, y + h)), (max(0, min(160 - w, 80 - ox)), max(0, min(170 - h, 150 - oy))))
            ims.append(c)
    filas.append(ims)
W = max(len(f) for f in filas) * 162; out = Image.new('RGBA', (W, len(filas) * 172), (30, 30, 30, 255))
for r, f in enumerate(filas):
    for c, im in enumerate(f): out.paste(im, (c * 162, r * 172))
out.save(sal)
