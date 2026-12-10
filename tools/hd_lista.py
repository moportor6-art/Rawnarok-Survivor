#!/usr/bin/env python3
"""0.31: js/mapa-hd.js = mapas que tienen carpeta hd/ (factor de render). Uso: python3 tools/hd_lista.py <www> [factor=1.5]"""
import sys, os, json
WWW = sys.argv[1]; K = float(sys.argv[2]) if len(sys.argv) > 2 else 1.5
ids = sorted(d for d in os.listdir(os.path.join(WWW, 'assets/mapas')) if os.path.isdir(os.path.join(WWW, 'assets/mapas', d, 'hd')))
open(os.path.join(WWW, 'js/mapa-hd.js'), 'w').write("'use strict';\n// Generado por tools/hd_lista.py: mapas con versión en alta definición (assets/mapas/<id>/hd/, factor %s).\nwindow.MAPAS_HD = %s;\n" % (K, json.dumps({i: K for i in ids})))
print(ids)
