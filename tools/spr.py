"""Lectura de sprites de Ragnarok (.spr + .act) y armado de hojas de sprites (PNG + JSON) para el juego.

Formato de salida (JSON):
  cuadros:   [[x, y, w, h, ox, oy], ...]  posición en la hoja y origen (los pies) dentro del cuadro
  acciones:  acciones[a][d] = [índices de cuadro]   a = acción, d = dirección (0 abajo, 1 abajo-izq, ... 7 abajo-der)
  ms:        milisegundos por cuadro de cada acción
  sonidos:   sonidos[a][d] = [nombre de .wav por cuadro o null]
"""
import struct, math
import numpy as np
from PIL import Image


def leer_spr(d):
    assert d[:2] == b'SP'
    ver = struct.unpack_from('<H', d, 2)[0]
    n_pal, = struct.unpack_from('<H', d, 4)
    p = 6
    n_rgba = 0
    if ver >= 0x200:
        n_rgba, = struct.unpack_from('<H', d, 6); p = 8
    crudos = []
    for _ in range(n_pal):
        w, h = struct.unpack_from('<HH', d, p); p += 4
        if ver >= 0x201:   # RLE: el 0 va seguido de cuántos ceros
            tam, = struct.unpack_from('<H', d, p); p += 2
            src, out, i = d[p:p + tam], bytearray(), 0
            while i < len(src):
                b = src[i]; i += 1
                if b == 0:
                    out += b'\0' * src[i]; i += 1
                else:
                    out.append(b)
            p += tam
            idx = bytes(out[:w * h]).ljust(w * h, b'\0')
        else:
            idx = d[p:p + w * h]; p += w * h
        crudos.append((w, h, idx))
    rgba = []
    for _ in range(n_rgba):
        w, h = struct.unpack_from('<HH', d, p); p += 4
        a = np.frombuffer(d, np.uint8, w * h * 4, p).reshape(h, w, 4)[::-1, :, ::-1]   # ABGR guardado de abajo hacia arriba
        rgba.append(Image.fromarray(np.ascontiguousarray(a), 'RGBA')); p += w * h * 4
    pal = np.frombuffer(d[-1024:], np.uint8).reshape(256, 4).copy()
    pal[:, 3] = 255; pal[0, 3] = 0   # el índice 0 es transparente
    indexadas = [Image.fromarray(pal[np.frombuffer(idx, np.uint8).reshape(h, w)], 'RGBA') if w and h else None for w, h, idx in crudos]
    return indexadas, rgba


def leer_act(d):
    assert d[:2] == b'AC'
    ver, n_acc = struct.unpack_from('<HH', d, 2)
    p = 16
    acciones = []
    for _ in range(n_acc):
        n_fr, = struct.unpack_from('<I', d, p); p += 4
        cuadros = []
        for _ in range(n_fr):
            p += 32
            n_cap, = struct.unpack_from('<I', d, p); p += 4
            capas = []
            for _ in range(n_cap):
                x, y, spr, esp = struct.unpack_from('<iiiI', d, p); p += 16
                c = dict(x=x, y=y, spr=spr, espejo=esp, color=(255, 255, 255, 255), sx=1.0, sy=1.0, rot=0, tipo=0)
                if ver >= 0x200:
                    c['color'] = tuple(d[p:p + 4]); p += 4
                    c['sx'], = struct.unpack_from('<f', d, p); c['sy'] = c['sx']; p += 4
                    if ver >= 0x204: c['sy'], = struct.unpack_from('<f', d, p); p += 4
                    c['rot'], c['tipo'] = struct.unpack_from('<ii', d, p); p += 8
                    if ver >= 0x205: p += 8
                capas.append(c)
            evento = -1
            if ver >= 0x200: evento, = struct.unpack_from('<i', d, p); p += 4
            anclas = []
            if ver >= 0x203:
                n_an, = struct.unpack_from('<I', d, p); p += 4
                for _ in range(n_an):
                    ax, ay = struct.unpack_from('<ii', d, p + 4); anclas.append((ax, ay)); p += 16
            cuadros.append(dict(capas=capas, evento=evento, anclas=anclas))
        acciones.append(cuadros)
    eventos = []
    if ver >= 0x201:
        n_ev, = struct.unpack_from('<I', d, p); p += 4
        for _ in range(n_ev):
            eventos.append(d[p:p + 40].split(b'\0')[0].decode('cp949', 'replace')); p += 40
    ms = [100] * n_acc
    if ver >= 0x202:
        ms = [round(struct.unpack_from('<f', d, p + 4 * i)[0] * 25) for i in range(n_acc)]
    return acciones, eventos, ms


def capa_img(c, spr):
    ind, rgba = spr
    lista = rgba if c['tipo'] == 1 else ind
    if c['spr'] < 0 or c['spr'] >= len(lista) or lista[c['spr']] is None: return None
    im = lista[c['spr']]
    if c['espejo']: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    w, h = max(1, round(im.width * abs(c['sx']))), max(1, round(im.height * abs(c['sy'])))
    if (w, h) != im.size: im = im.resize((w, h), Image.NEAREST)
    if c['color'] != (255, 255, 255, 255):
        a = np.asarray(im).astype(np.float32) * (np.array(c['color'], np.float32) / 255)
        im = Image.fromarray(a.astype(np.uint8), 'RGBA')
    if c['rot']: im = im.rotate(-c['rot'], resample=Image.NEAREST, expand=True)
    return im


def componer(partes):
    """partes: lista de (cuadro, spr, dx, dy). Devuelve (imagen recortada, ox, oy) o None si está vacío."""
    piezas = []
    for cuadro, spr, dx, dy in partes:
        for c in cuadro['capas']:
            im = capa_img(c, spr)
            if im is None: continue
            piezas.append((im, c['x'] + dx - im.width // 2, c['y'] + dy - im.height // 2))
    if not piezas: return None
    x0 = min(p[1] for p in piezas); y0 = min(p[2] for p in piezas)
    x1 = max(p[1] + p[0].width for p in piezas); y1 = max(p[2] + p[0].height for p in piezas)
    lienzo = Image.new('RGBA', (x1 - x0, y1 - y0))
    for im, x, y in piezas: lienzo.alpha_composite(im, (x - x0, y - y0))
    bb = lienzo.getbbox()
    if not bb: return None
    return lienzo.crop(bb), -x0 - bb[0], -y0 - bb[1]


def hoja(cuadros_img, ancho=2048):
    """Empaqueta imágenes en una hoja (por estantes). Devuelve (Image, posiciones)."""
    orden = sorted(range(len(cuadros_img)), key=lambda i: -cuadros_img[i].height)
    pos, x, y, alto = [None] * len(cuadros_img), 0, 0, 0
    for i in orden:
        im = cuadros_img[i]
        if x + im.width > ancho: x, y, alto = 0, y + alto + 1, 0
        pos[i] = (x, y); x += im.width + 1; alto = max(alto, im.height)
    w = max((pos[i][0] + cuadros_img[i].width for i in range(len(pos))), default=1)
    h = max((pos[i][1] + cuadros_img[i].height for i in range(len(pos))), default=1)
    out = Image.new('RGBA', (w, h))
    for i, im in enumerate(cuadros_img): out.paste(im, pos[i])
    return out, pos


def exportar(acciones_partes, ms, sonidos, png, escala=1.0):
    """acciones_partes[a][d] = lista de 'partes' por cuadro (ver componer). Repite cuadros idénticos una sola vez."""
    imgs, meta, vistos, acc_out = [], [], {}, []
    for a, dirs in enumerate(acciones_partes):
        fila = []
        for d, cuadros in enumerate(dirs):
            idxs = []
            for partes in cuadros:
                r = componer(partes)
                if r is None: idxs.append(-1); continue
                im, ox, oy = r
                if escala != 1:
                    im = im.resize((max(1, round(im.width * escala)), max(1, round(im.height * escala))), Image.LANCZOS); ox *= escala; oy *= escala
                clave = (im.tobytes(), im.size, round(ox), round(oy))
                if clave not in vistos:
                    vistos[clave] = len(imgs); imgs.append(im); meta.append((round(ox), round(oy)))
                idxs.append(vistos[clave])
            fila.append(idxs)
        acc_out.append(fila)
    sheet, pos = hoja(imgs) if imgs else (Image.new('RGBA', (1, 1)), [])
    sheet.save(png, lossless=True, method=6) if png.endswith('.webp') else sheet.save(png, optimize=True)
    return dict(cuadros=[[pos[i][0], pos[i][1], imgs[i].width, imgs[i].height, meta[i][0], meta[i][1]] for i in range(len(imgs))],
                acciones=acc_out, ms=ms, sonidos=sonidos)


# ---------------- Capas indexadas (para recolorear con paletas, como RO) ----------------
def leer_spr_indices(d):
    """Como leer_spr pero devuelve los cuadros como imágenes 'L' con el índice de paleta (0 = transparente) y la paleta."""
    assert d[:2] == b'SP'
    ver = struct.unpack_from('<H', d, 2)[0]
    n_pal, = struct.unpack_from('<H', d, 4)
    p = 8 if ver >= 0x200 else 6
    out = []
    for _ in range(n_pal):
        w, h = struct.unpack_from('<HH', d, p); p += 4
        if ver >= 0x201:
            tam, = struct.unpack_from('<H', d, p); p += 2
            src, buf, i = d[p:p + tam], bytearray(), 0
            while i < len(src):
                b = src[i]; i += 1
                if b == 0: buf += b'\0' * src[i]; i += 1
                else: buf.append(b)
            p += tam; idx = bytes(buf[:w * h]).ljust(w * h, b'\0')
        else:
            idx = d[p:p + w * h]; p += w * h
        out.append(Image.frombytes('L', (w, h), idx) if w and h else None)
    pal = np.frombuffer(d[-1024:], np.uint8).reshape(256, 4)[:, :3].copy()
    return out, pal


def componer_idx(cuadro, imgs, dx=0, dy=0):
    """Une las capas indexadas de un cuadro (solo las de paleta). Devuelve (L recortada, ox, oy) o None."""
    piezas = []
    for c in cuadro['capas']:
        if c['tipo'] == 1 or c['spr'] < 0 or c['spr'] >= len(imgs) or imgs[c['spr']] is None: continue
        im = imgs[c['spr']]
        if c['espejo']: im = im.transpose(Image.FLIP_LEFT_RIGHT)
        w, h = max(1, round(im.width * abs(c['sx']))), max(1, round(im.height * abs(c['sy'])))
        if (w, h) != im.size: im = im.resize((w, h), Image.NEAREST)
        if c['rot']: im = im.rotate(-c['rot'], resample=Image.NEAREST, expand=True, fillcolor=0)
        piezas.append((im, c['x'] + dx - im.width // 2, c['y'] + dy - im.height // 2))
    if not piezas: return None
    x0 = min(p[1] for p in piezas); y0 = min(p[2] for p in piezas)
    x1 = max(p[1] + p[0].width for p in piezas); y1 = max(p[2] + p[0].height for p in piezas)
    lienzo = Image.new('L', (x1 - x0, y1 - y0), 0)
    for im, x, y in piezas: lienzo.paste(im, (x - x0, y - y0), im.point(lambda v: 255 if v else 0))
    bb = lienzo.getbbox()
    if not bb: return None
    return lienzo.crop(bb), -x0 - bb[0], -y0 - bb[1]


def exportar_capa(acc, imgs, ms, png):
    """Hoja 'L' de una capa (cuerpo, cabeza o arma). cuadros: [x, y, w, h, ox, oy, ax, ay] con el anclaje relativo al origen."""
    lista, meta, vistos, acc_out = [], [], {}, []
    for a in range(len(acc) // 8):
        fila = []
        for d in range(8):
            idxs = []
            for c in acc[a * 8 + d]:
                r = componer_idx(c, imgs)
                if r is None: idxs.append(-1); continue
                im, ox, oy = r
                an = c['anclas'][0] if c['anclas'] else (0, 0)
                clave = (im.tobytes(), im.size, ox, oy, an)
                if clave not in vistos:
                    vistos[clave] = len(lista); lista.append(im); meta.append((ox, oy, an[0], an[1]))
                idxs.append(vistos[clave])
            fila.append(idxs)
        acc_out.append(fila)
    sheet, pos = hoja([im.convert('RGBA') for im in lista], 1024) if lista else (Image.new('RGBA', (1, 1)), [])
    # la hoja guarda el índice de paleta como gris (el juego lo cambia por el color)
    gris = Image.new('L', sheet.size, 0)
    for im, p in zip(lista, pos): gris.paste(im, p)
    gris.save(png, optimize=True)
    return dict(cuadros=[[pos[i][0], pos[i][1], lista[i].width, lista[i].height, *meta[i]] for i in range(len(lista))],
                acciones=acc_out, ms=[ms[a * 8] for a in range(len(acc) // 8)])
