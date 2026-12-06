"""Lectura de mapas de Ragnarok: .rsw (objetos), .gnd (suelo), .gat (celdas) y lista de modelos .rsm usados.

  mapa.py lista <carpeta data> <mapa>   -> texturas y modelos que hacen falta (para sacarlos del grf)
"""
import struct, sys, os, json

def cad(b): return b.split(b'\0')[0].decode('cp949', 'replace').replace('\\', '/')

def leer_rsw(d):
    assert d[:4] == b'GRSW'
    ver = d[4] + d[5] / 10
    p = 6 + 40 * 3 + (40 if ver >= 1.4 else 0)
    agua = dict(nivel=0.0, tipo=0, alto=1.0, vel=2.0, paso=50.0, anim=3)
    if ver >= 1.3: agua['nivel'], = struct.unpack_from('<f', d, p); p += 4
    if ver >= 1.8: agua['tipo'], agua['alto'], agua['vel'], agua['paso'] = struct.unpack_from('<iiff', d, p) if False else struct.unpack_from('<ifff', d, p); p += 16
    if ver >= 1.9: agua['anim'], = struct.unpack_from('<i', d, p); p += 4
    luz = dict(lon=45, lat=45, dif=[1, 1, 1], amb=[0.3, 0.3, 0.3], op=1.0)
    if ver >= 1.5:
        luz['lon'], luz['lat'] = struct.unpack_from('<ii', d, p); p += 8
        luz['dif'] = list(struct.unpack_from('<3f', d, p)); p += 12
        luz['amb'] = list(struct.unpack_from('<3f', d, p)); p += 12
    if ver >= 1.7: luz['op'], = struct.unpack_from('<f', d, p); p += 4
    if ver >= 1.6: p += 16
    n, = struct.unpack_from('<i', d, p); p += 4
    modelos = []
    for _ in range(n):
        t, = struct.unpack_from('<i', d, p); p += 4
        if t == 1:
            if ver >= 1.3: p += 40 + 12
            arch = cad(d[p:p + 80]); p += 80 + 80
            pos = struct.unpack_from('<3f', d, p); rot = struct.unpack_from('<3f', d, p + 12); esc = struct.unpack_from('<3f', d, p + 24); p += 36
            modelos.append(dict(arch=arch, pos=pos, rot=rot, esc=esc))
        elif t == 2: p += 108
        elif t == 3: p += 192 if ver >= 2.0 else 184
        elif t == 4: p += 116
        else: raise ValueError('objeto desconocido %d' % t)
    return dict(ver=ver, agua=agua, luz=luz, modelos=modelos)

def texturas_gnd(d):
    assert d[:4] == b'GRGN'
    w, h, zoom, n, l = struct.unpack_from('<IIfII', d, 6)
    return [cad(d[26 + i * l:26 + (i + 1) * l]) for i in range(n)]

def texturas_rsm(d):
    assert d[:4] == b'GRSM'
    ver = d[4] + d[5] / 10
    p = 6 + 8 + (1 if ver >= 1.4 else 0) + 16
    n, = struct.unpack_from('<i', d, p); p += 4
    return [cad(d[p + i * 40:p + (i + 1) * 40]) for i in range(n)], ver

if __name__ == '__main__' and sys.argv[1] == 'lista':
    base, m = sys.argv[2], sys.argv[3]
    rsw = leer_rsw(open(f'{base}/{m}.rsw', 'rb').read())
    tex = set(texturas_gnd(open(f'{base}/{m}.gnd', 'rb').read()))
    mods = sorted({x['arch'] for x in rsw['modelos']})
    print(json.dumps(dict(ver=rsw['ver'], agua=rsw['agua'], luz=rsw['luz'], n_obj=len(rsw['modelos']), modelos=mods, tex=sorted(tex)), ensure_ascii=False))
