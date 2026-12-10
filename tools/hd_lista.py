#!/usr/bin/env python3
"""0.31: js/mapa-hd.js = mapas que tienen carpeta hd/ (factor de render). Uso: python3 tools/hd_lista.py <www> [factor=1.5]"""
import sys, os, json
WWW = sys.argv[1]; K = float(sys.argv[2]) if len(sys.argv) > 2 else 1.5
import re
def completo(d):   # solo los mapas cuya carpeta hd/ tiene TODOS los mosaicos y hojas (hacer_mapa los escribe poco a poco)
    h = os.path.join(WWW, 'assets/mapas', d, 'hd')
    if not os.path.isdir(h): return False
    js = open(os.path.join(WWW, 'js', f'mapa-{d}.js'), encoding='utf-8').read(); m = json.loads(js[js.index('] = ') + 4:].rstrip().rstrip(';'))
    return all(os.path.exists(os.path.join(h, f'{i}_{j}.webp')) for i in range(m['cols']) for j in range(m['filas'])) and all(os.path.exists(os.path.join(h, f'h{k}.webp')) for k in range(m['hojas']))
ids = sorted(d for d in os.listdir(os.path.join(WWW, 'assets/mapas')) if completo(d))
open(os.path.join(WWW, 'js/mapa-hd.js'), 'w').write("'use strict';\n// Generado por tools/hd_lista.py: mapas con versión en alta definición (assets/mapas/<id>/hd/, factor %s).\nwindow.MAPAS_HD = %s;\n" % (K, json.dumps({i: K for i in ids})))
print(ids)
