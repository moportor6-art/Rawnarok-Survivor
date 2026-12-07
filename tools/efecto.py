"""Efectos de Ragnarok (.str): capas de texturas con cuadros clave, mezcla aditiva casi siempre.

Se hornean a cuadros sobre negro sumando luz; en el juego se dibujan con mezcla 'lighter' (aditiva),
así se ven igual que en RO.
"""
import struct, os, math
import numpy as np
from PIL import Image

def leer_str(d):
    assert d[:4] == b'STRM'
    ver, fps, maxk, nl = struct.unpack_from('<4I', d, 4)
    p = 4 + 16 + 16
    capas = []
    for _ in range(nl):
        nt, = struct.unpack_from('<i', d, p); p += 4
        texs = [d[p + i * 128:p + (i + 1) * 128].split(b'\0')[0].decode('cp949', 'replace') for i in range(nt)]; p += nt * 128
        nk, = struct.unpack_from('<i', d, p); p += 4
        ks = []
        for _ in range(nk):
            v = struct.unpack_from('<iI2f8f8ffIff4f3I', d, p); p += 124
            ks.append(dict(frame=v[0], tipo=v[1], pos=v[2:4], uv=v[4:12], xy=v[12:20], af=v[20], at=v[21], delay=v[22], ang=v[23],
                           color=v[24:28], src=v[28], dst=v[29]))
        capas.append(dict(texs=texs, ks=ks))
    return dict(fps=fps, maxk=maxk, capas=capas)

def cargar_tex(base, nombre):
    ruta = os.path.join(base, nombre)
    if not os.path.exists(ruta):
        # a veces el .bmp viene como .tga o al revés
        for alt in (os.path.splitext(ruta)[0] + e for e in ('.tga', '.bmp', '.TGA', '.BMP')):
            if os.path.exists(alt): ruta = alt; break
        else: return None
    im = Image.open(ruta).convert('RGBA')
    a = np.asarray(im).astype(np.float32) / 255
    mag = (a[:, :, 0] > 0.94) & (a[:, :, 1] < 0.06) & (a[:, :, 2] > 0.94)
    a[mag] = 0
    return a

def estado(capa, F):
    """Estado de una capa en el cuadro F (como roBrowser): None si no se dibuja."""
    ks = capa['ks']
    if not ks: return None
    ini = sig = -1; ult = ult_src = 0
    for i, k in enumerate(ks):
        if k['frame'] <= F:
            if k['tipo'] == 0: ini = i
            if k['tipo'] == 1: sig = i
        ult = max(ult, k['frame'])
        if k['tipo'] == 0: ult_src = max(ult_src, k['frame'])
    if ini < 0 or (sig < 0 and ult < F): return None
    a = ks[ini]
    if sig != ini + 1 or ks[sig]['frame'] != a['frame']:
        if sig >= 0 and ult_src <= F: return None
        return dict(pos=a['pos'], xy=a['xy'], uv=a['uv'], ang=a['ang'], color=a['color'], af=a['af'], src=a['src'], dst=a['dst'])
    b = ks[sig]; dlt = F - a['frame']
    nt = max(1, len(capa['texs']))
    af = a['af']
    if b['at'] == 1: af = a['af'] + b['af'] * dlt
    elif b['at'] == 2: af = min(a['af'] + b['delay'] * dlt, nt - 1)
    elif b['at'] == 3: af = (a['af'] + b['delay'] * dlt) % nt
    elif b['at'] == 4: af = (a['af'] - b['delay'] * dlt) % nt
    sumar = lambda x, y: [x[i] + y[i] * dlt for i in range(len(x))]
    return dict(pos=sumar(a['pos'], b['pos']), xy=sumar(a['xy'], b['xy']), uv=sumar(a['uv'], b['uv']), ang=a['ang'] + b['ang'] * dlt,
                color=sumar(a['color'], b['color']), af=af, src=a['src'], dst=a['dst'])

def homografia(src, dst):
    """Coeficientes para PIL PERSPECTIVE: mapea puntos de salida (dst) a entrada (src)."""
    A, B = [], []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); B.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); B.append(v)
    return np.linalg.lstsq(np.array(A, float), np.array(B, float), rcond=None)[0]

LIENZO = 640
_d = np.minimum.reduce([np.arange(LIENZO)[None, :].repeat(LIENZO, 0), np.arange(LIENZO)[::-1][None, :].repeat(LIENZO, 0),
                        np.arange(LIENZO)[:, None].repeat(LIENZO, 1), np.arange(LIENZO)[::-1][:, None].repeat(LIENZO, 1)])
BORDE = np.clip(_d / 90.0, 0, 1)[:, :, None].astype(np.float32)
def renderizar(efecto, base_tex, paso=2, escala=1.0):
    """Devuelve lista de imágenes RGB (luz sumada sobre negro) cada 'paso' cuadros, y ms por cuadro."""
    cache = {}
    def tex(n):
        if n not in cache: cache[n] = cargar_tex(base_tex, n)
        return cache[n]
    cuadros = []
    for F in range(0, efecto['maxk'] + 1, paso):
        acc = np.zeros((LIENZO, LIENZO, 3), np.float32)
        for capa in efecto['capas']:
            e = estado(capa, F)
            if not e or not capa['texs']: continue
            t = tex(capa['texs'][int(e['af']) % len(capa['texs'])])
            if t is None: continue
            col = np.clip(np.array(e['color'], np.float32) / 255, 0, 1)
            if col[3] <= 0.004: continue
            h, w = t.shape[:2]
            xy = e['xy']
            # esquinas en orden: arriba-izq, arriba-der, abajo-der, abajo-izq; giradas y llevadas a su posición
            pts = [(xy[i], xy[i + 4]) for i in range(4)]
            r = math.radians(e['ang'] / 1024 * 360)
            c, s = math.cos(r), math.sin(r)
            pts = [((x * c - y * s) * escala + e['pos'][0] - 320 + LIENZO / 2, (x * s + y * c) * escala + e['pos'][1] - 320 + LIENZO / 2) for x, y in pts]
            src = [(0, 0), (w, 0), (w, h), (0, h)]   # las texturas de efectos se usan completas
            try: coef = homografia(src, pts)
            except Exception: continue
            im = Image.fromarray((t * 255).astype(np.uint8), 'RGBA').transform((LIENZO, LIENZO), Image.PERSPECTIVE, coef, Image.BILINEAR)
            a = np.asarray(im).astype(np.float32) / 255
            luz = a[:, :, :3] * a[:, :, 3:4] * col[:3] * col[3]
            if e['dst'] == 6:   # mezcla normal (no aditiva): se aproxima sumando menos
                luz *= 0.8
            acc += luz
        acc *= BORDE   # la luz se apaga suave cerca del borde del lienzo (sin cortes rectos)
        cuadros.append(Image.fromarray((np.clip(acc, 0, 1) * 255).astype(np.uint8), 'RGB'))
    ms = 1000 / max(1, efecto['fps']) * paso
    return cuadros, ms
