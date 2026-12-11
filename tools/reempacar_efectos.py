#!/usr/bin/env python3
"""0.52: reempaca las hojas de efectos demasiado grandes (alto/ancho > 4096, p. ej. stormgust 1950×11736 = 91 MB descomprimidos)
   en hojas compactas de 2048 unidades de ancho (la GPU del celular dibuja mucho más rápido una textura que cabe).
   Mantiene los mismos cuadros (recortes idénticos); solo cambia su posición en la hoja. La hoja HD (2×) usa la misma disposición ×2.
   Uso: python3 tools/reempacar_efectos.py <www>"""
import sys, os, json
from PIL import Image

WWW = sys.argv[1]
P = os.path.join(WWW, 'js/efectos-datos.js')
t = open(P, encoding='utf-8').read()
i = t.index('window.EFECTOS = ') + len('window.EFECTOS = ')
j = t.index(';\n', i) if ';\n' in t[i:] else t.rindex(';')
EF = json.loads(t[i:j])
LIM, ANCHO, PAD = 4096, 2048, 2

def hojas(id):
    c, h = os.path.join(WWW, f'assets/efectos/{id}.webp'), os.path.join(WWW, f'assets/hd/efectos/{id}.webp')
    return c, (h if os.path.exists(h) else None)

hechos = 0
NUEVOS_HD = []
for id, D in EF.items():
    c, h = hojas(id)
    if not os.path.exists(c): continue
    ic = Image.open(c); ih = Image.open(h) if h else None
    if max(ic.size) <= LIM and (not ih or max(ih.size) <= LIM): continue
    z = (ih.width // ic.width) if ih else 1
    # rectángulos únicos (los cuadros repetidos o vacíos comparten posición); se recortan los bordes casi negros (con luz aditiva no suman nada)
    import numpy as np
    rects, recorte = {}, {}
    for q in D['cuadros']:
        if q[2] > 1: rects[(q[0], q[1], q[2], q[3])] = None
    for r in rects:
        a = np.asarray(ic.crop((r[0], r[1], r[0] + r[2], r[1] + r[3])).convert('RGBA')).astype(np.int16)
        vivo = (a[..., :3].max(axis=2) > 4) & (a[..., 3] > 4)
        ys, xs = np.where(vivo)
        recorte[r] = None if not len(xs) else (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
    util = [r for r in rects if recorte[r]]
    orden = sorted(util, key=lambda r: -(recorte[r][3] - recorte[r][1]))
    # varias páginas de 2048×2048 unidades (la hoja HD queda de 4096×4096): ninguna textura supera lo que la GPU del celular maneja rápido
    pag, pos = 0, {}
    x = y = fila = 0
    for r in orden:
        bb = recorte[r]; w, hh = bb[2] - bb[0] + PAD, bb[3] - bb[1] + PAD
        if x + w > ANCHO: x, y, fila = 0, y + fila, 0
        if y + hh > ANCHO: pag, x, y, fila = pag + 1, 0, 0, 0
        pos[r] = (pag, x, y); x += w; fila = max(fila, hh)
    npag = pag + 1
    alto = [0] * npag
    for r, (pg, px, py) in pos.items(): alto[pg] = max(alto[pg], py + recorte[r][3] - recorte[r][1] + PAD)
    pc = [Image.new('RGBA', (ANCHO, alto[k]), (0, 0, 0, 0)) for k in range(npag)]
    ph = [Image.new('RGBA', (ANCHO * z, alto[k] * z), (0, 0, 0, 0)) for k in range(npag)] if ih else None
    for r in util:
        pg, nx, ny = pos[r]; b = recorte[r]
        pc[pg].paste(ic.crop((r[0] + b[0], r[1] + b[1], r[0] + b[2], r[1] + b[3])), (nx, ny))
        if ih: ph[pg].paste(ih.crop(((r[0] + b[0]) * z, (r[1] + b[1]) * z, (r[0] + b[2]) * z, (r[1] + b[3]) * z)), (nx * z, ny * z))
    for q in D['cuadros']:
        r = (q[0], q[1], q[2], q[3])
        if q[2] > 1 and recorte.get(r):
            b = recorte[r]; pg, nx, ny = pos[r]
            q[:] = [nx, ny, b[2] - b[0], b[3] - b[1], q[4] - b[0], q[5] - b[1]] + ([pg] if pg else [])
        else: q[:] = [0, 0, 1, 1, 0, 0]
    if npag > 1: D['pag'] = npag
    base = os.path.splitext(c)[0]; baseh = os.path.splitext(h)[0] if h else None
    for k in range(npag):
        pc[k].save(c if k == 0 else f'{base}_{k}.webp', 'WEBP', quality=92, method=4)
        if ih: ph[k].save(h if k == 0 else f'{baseh}_{k}.webp', 'WEBP', quality=92, method=4)
        if ih and k: NUEVOS_HD.append(f'efectos/{id}_{k}')
    nc, nh = pc[0], (ph[0] if ph else None)
    hechos += 1
    print(id, ic.size, '->', npag, 'páginas de', ANCHO, 'x', max(alto), '| hd', ih.size if ih else '-')
if hechos:
    t = t[:i] + json.dumps(EF, separators=(',', ':')) + t[j:]
    open(P, 'w', encoding='utf-8').write(t)
if NUEVOS_HD:
    hp = os.path.join(WWW, 'js/hd-datos.js'); ht = open(hp, encoding='utf-8').read()
    for n in NUEVOS_HD:
        if '"' + n + '"' not in ht: ht = ht.replace('new Set([', 'new Set(["' + n + '",', 1)
    open(hp, 'w', encoding='utf-8').write(ht)
print(hechos, 'efectos reempacados')
