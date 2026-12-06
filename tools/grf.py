"""Lector de archivos .grf de Ragnarok Online (versiones 0x200 y 0x300).

  grf.py lista <data.grf> [filtro]          -> imprime ruta y tamaño
  grf.py sacar <data.grf> <salida> <prefijo>...  -> extrae los archivos cuya ruta empieza con algún prefijo
Los nombres internos vienen en cp949 (coreano); se guardan tal cual en UTF-8.
"""
import struct, sys, zlib, os

def indice(ruta):
    f = open(ruta, 'rb')
    cab = f.read(46)
    assert cab[:15] == b'Master of Magic' or cab[:13] == b'Event Horizon', 'no es un GRF'
    ver = struct.unpack_from('<I', cab, 42)[0]
    if ver == 0x300:
        off = struct.unpack_from('<Q', cab, 30)[0]
        n = struct.unpack_from('<I', cab, 38)[0]
        f.seek(off + 46 + 4)   # 0x300: 4 bytes extra antes de la tabla
    else:
        off, seeds, cnt = struct.unpack_from('<III', cab, 30)
        n = cnt - seeds - 7
        f.seek(off + 46)
    tc, tu = struct.unpack('<II', f.read(8))
    tabla = zlib.decompress(f.read(tc))
    assert len(tabla) == tu
    ents, p = {}, 0
    for _ in range(n):
        e = tabla.index(b'\0', p)
        nombre = tabla[p:e].decode('cp949', 'replace').replace('\\', '/')
        p = e + 1
        if ver == 0x300:
            cs, al, us, fl, o = struct.unpack_from('<IIIBQ', tabla, p); p += 21
        else:
            cs, al, us, fl, o = struct.unpack_from('<IIIBI', tabla, p); p += 17
        if fl & 1:
            ents[nombre.lower()] = (nombre, cs, al, us, fl, o + 46)
    return f, ver, ents

def leer(f, ent):
    nombre, cs, al, us, fl, o = ent
    if fl & 6:
        raise ValueError('cifrado DES: ' + nombre)
    f.seek(o)
    d = f.read(al)
    return zlib.decompress(d) if cs != us or us == 0 else d[:us]

if __name__ == '__main__':
    cmd, ruta = sys.argv[1], sys.argv[2]
    f, ver, ents = indice(ruta)
    if cmd == 'lista':
        filtro = sys.argv[3].lower() if len(sys.argv) > 3 else ''
        print(f'# versión 0x{ver:x}, {len(ents)} archivos')
        for k, e in ents.items():
            if filtro in k: print(e[0], e[3], 'CIFRADO' if e[4] & 6 else '')
    elif cmd == 'sacar':
        sal, pref = sys.argv[3], [p.lower() for p in sys.argv[4:]]
        ok = mal = 0
        for k, e in ents.items():
            if not any(k.startswith(p) for p in pref): continue
            try: d = leer(f, e)
            except Exception as ex: mal += 1; print('error', e[0], ex); continue
            dest = os.path.join(sal, e[0]); os.makedirs(os.path.dirname(dest), exist_ok=True)
            open(dest, 'wb').write(d); ok += 1
        print(f'{ok} extraídos, {mal} con error')
