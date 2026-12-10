#!/usr/bin/env python3
"""Sombreros y escudos visibles (0.13): sprites de accesorios de cabeza y escudos por clase del data.grf, con el mismo formato por capas que el personaje.
   Necesita: pip install lupa (para leer accessoryid.lub y accname.lub del cliente) y js/items-datos.js ya generado.
   Uso: python3 tools/hacer_visual.py <data.grf> <www> [carpeta_temporal]
   Escribe www/assets/pj/hat_<vista>_<m|f>.png, esc_<clase>_<vista>_<m|f>.png y www/js/visual-datos.js (window.PJ_EQ)."""
import sys, os, re, json, base64, subprocess
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lub
from spr import leer_spr_indices, leer_act, exportar_capa
GRF, WWW = sys.argv[1], sys.argv[2]
TMP = sys.argv[3] if len(sys.argv) > 3 else '/home/claude/ro_x'
AQUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(WWW, 'assets/pj'); os.makedirs(OUT, exist_ok=True)
ACCIONES = {0, 1, 2, 4, 5, 6, 8, 10, 12}   # las que usa el juego
MAX_SPR = 150000   # se saltan los sombreros animados enormes
items = json.loads(re.search(r'ITEMS_EQ = (\{.*?\});\n', open(os.path.join(WWW, 'js/items-datos.js'), encoding='utf-8').read()).group(1))
vistas_sombrero = sorted({v['vw'] for v in items.values() if v['t'] == 'sombrero' and v.get('vw')})
vistas_escudo = sorted({v['vw'] for v in items.values() if v['t'] == 'escudo' and v.get('vw')})

# View -> nombre de archivo del sprite (tablas Lua del cliente, bytecode de 32 bits: se reconvierte para leerlo)
from lupa import lua51
L = lua51.LuaRuntime(encoding=None)
dl = os.path.join(TMP, 'luaf'); os.makedirs(dl, exist_ok=True)
base = 'data/luafiles514/lua files/datainfo/'
subprocess.run(['python3', os.path.join(AQUI, 'grf.py'), 'sacar', GRF, dl, base + 'accessoryid.lub', base + 'accname.lub'], check=True, stdout=subprocess.DEVNULL)
run = L.eval('function(s) local f = loadstring(s); pcall(f) end')
for f in ('accessoryid.lub', 'accname.lub'): run(lub.conv(open(os.path.join(dl, base, f), 'rb').read()))
g = L.globals(); ids = {k.decode(): v for k, v in g.ACCESSORY_IDs.items()}; nombres = {k: v.decode('cp949', 'replace') for k, v in g.AccNameTable.items()}
archivo = {v: nombres[v] for v in ids.values() if v in nombres}

SEXOS = {'m': '남', 'f': '여'}
rutas = {}
for v in vistas_sombrero:
    if v not in archivo: continue
    for s, sk in SEXOS.items(): rutas[(v, s)] = f'data/sprite/악세사리/{sk}/{sk}{archivo[v]}'
CLASES = {'novice': '초보자', 'swordman': '검사', 'mage': '마법사', 'archer': '궁수', 'acolyte': '성직자', 'thief': '도둑', 'merchant': '상인', 'knight': '기사',
          'wizard': '위저드', 'hunter': '헌터', 'priest': '프리스트', 'assassin': '어세신', 'blacksmith': '제철공'}
TRANS = {'lordknight': 'knight', 'highwizard': 'wizard', 'sniper': 'hunter', 'highpriest': 'priest', 'assassincross': 'assassin', 'whitesmith': 'blacksmith'}
ESC = {1: '가드', 2: '버클러', 3: '쉴드', 4: '미러쉴드', 5: '가드'}
rescudo = {}
for cl, kr in CLASES.items():
    for v in vistas_escudo:
        for s, sk in SEXOS.items():
            rescudo[(cl, v, s)] = [f'data/sprite/방패/{kr}/{kr}_{sk}_{ESC.get(v, "가드")}', f'data/sprite/방패/{kr}/{kr}_{sk}_가드']
# extraer todo lo que exista
lista = {l.split(' ')[0].lower() for l in open('/tmp/grf_lista.txt', encoding='utf-8', errors='replace')} if os.path.exists('/tmp/grf_lista.txt') else None
pref = []
for r in list(rutas.values()) + [x for l in rescudo.values() for x in l]: pref += [r + '.spr', r + '.act']
ex = os.path.join(TMP, 'visual'); os.makedirs(ex, exist_ok=True)
for k in range(0, len(pref), 200):
    subprocess.run(['python3', os.path.join(AQUI, 'grf.py'), 'sacar', GRF, ex] + ['x'] * 0 + pref[k:k + 200][:0], check=False, stdout=subprocess.DEVNULL) if False else None
for k in range(0, len(pref), 200):
    subprocess.run(['python3', os.path.join(AQUI, 'grf.py'), 'sacar', GRF, ex] + pref[k:k + 200], check=True, stdout=subprocess.DEVNULL)

PALETAS, PIDX = [], {}
def paleta(arr):
    k = base64.b64encode(np.asarray(arr, np.uint8)[:, :3].tobytes()).decode()
    if k not in PIDX: PIDX[k] = len(PALETAS); PALETAS.append(k)
    return PIDX[k]
def capa(ruta, png):
    sp, ac = os.path.join(ex, ruta + '.spr'), os.path.join(ex, ruta + '.act')
    if not (os.path.exists(sp) and os.path.exists(ac)) or os.path.getsize(sp) > MAX_SPR: return None
    imgs, pal = leer_spr_indices(open(sp, 'rb').read()); acc, ev, ms = leer_act(open(ac, 'rb').read())
    acc = [c if (i // 8) in ACCIONES else [] for i, c in enumerate(acc)]
    d = exportar_capa(acc, imgs, ms, os.path.join(OUT, png)); d['pal'] = paleta(pal); d['img'] = png
    return d
datos = {'sombrero': {}, 'escudo': {}}
for (v, s), r in rutas.items():
    d = capa(r, f'hat_{v}_{s}.png')
    if d: datos['sombrero'][f'{v}_{s}'] = d
for (cl, v, s), rs in rescudo.items():
    clave = f'{cl}_{v}_{s}'
    for r in rs:
        d = capa(r, f'esc_{cl}_{ESC.get(v, "가드") == "가드" and 1 or v}_{s}.png')
        if d: datos['escudo'][clave] = d; break
datos['paletas'] = PALETAS
with open(os.path.join(WWW, 'js/visual-datos.js'), 'w', encoding='utf-8') as f:
    f.write("'use strict';\n// Generado por tools/hacer_visual.py desde el data.grf. No editar a mano.\nwindow.PJ_EQ = "); json.dump(datos, f, separators=(',', ':')); f.write(';\n')
print('sombreros', len(datos['sombrero']), 'escudos', len(datos['escudo']), 'paletas', len(PALETAS))
