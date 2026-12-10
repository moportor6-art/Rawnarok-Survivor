#!/usr/bin/env python3
"""0.33 fase 2 · Sombreros y escudos custom visibles en el personaje.
   ClassNum (iteminfo del servidor) -> accessoryid.lub/accname.lub de ragnarock.grf -> sprite de accesorio -> capas como hacer_visual.py.
   Escribe assets/pj/hatc_<ClassNum>_<m|f>.png y js/visual-custom.js (PJ_EQ.sombrero['c<ClassNum>_m'], paletas añadidas al final, VW_CUSTOM[id]).
   Los escudos custom con ClassNum 1-3 reutilizan los sprites de escudo ya existentes.
   Uso: python3 tools/hacer_visual_custom.py <iteminfo_esp.lua> <ragnarock.grf> <data.grf> <www> [carpeta_temporal]"""
import sys, os, re, json, base64, subprocess, tempfile
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lub, grf
from spr import leer_spr_indices, leer_act, exportar_capa
LUA, G_RAG, G_DATA, WWW = sys.argv[1:5]
TMP = sys.argv[5] if len(sys.argv) > 5 else '/home/claude/ro_vc'
AQUI = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(WWW, 'assets/pj'); os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True)
ACCIONES = {0, 1, 2, 4, 5, 6, 8, 10, 12}; MAX_SPR = 150000
t = open(LUA, 'rb').read().decode('cp949', 'replace')
bl = re.split(r'\n\s*\[(\d+)\]\s*=\s*\{', t)
cn = {int(bl[i]): int(re.search(r'ClassNum\s*=\s*(\d+)', bl[i + 1]).group(1)) for i in range(1, len(bl), 2) if re.search(r'ClassNum\s*=\s*(\d+)', bl[i + 1])}
items = json.loads(re.search(r'ITEMS_CUSTOM = (\{.*?\});\n', open(os.path.join(WWW, 'js/items-custom.js'), encoding='utf-8').read()).group(1))
base_pal = len(json.loads(re.search(r'"paletas":(\[.*?\])\}?;', open(os.path.join(WWW, 'js/visual-datos.js'), encoding='utf-8').read(), re.S).group(1))) if False else None
# --- tablas Lua del cliente
from lupa import lua51
L = lua51.LuaRuntime(encoding=None); base = 'data/luafiles514/lua files/datainfo/'; dl = os.path.join(TMP, 'luaf'); os.makedirs(dl, exist_ok=True)
subprocess.run(['python3', os.path.join(AQUI, 'grf.py'), 'sacar', G_DATA, dl, base + 'accessoryid.lub', base + 'accname.lub'], check=True, stdout=subprocess.DEVNULL)
run = L.eval('function(s) local f = loadstring(s); pcall(f) end')
for f in ('accessoryid.lub', 'accname.lub'): run(lub.conv(open(os.path.join(dl, base, f), 'rb').read()))
g = L.globals(); ids = {k.decode('cp949', 'replace'): v for k, v in g.ACCESSORY_IDs.items()}; nombres = {k: v.decode('cp949', 'replace') for k, v in g.AccNameTable.items()}
archivo = {v: nombres[v] for v in ids.values() if v in nombres}
vistas = sorted({cn[int(k)] for k, v in items.items() if v['t'] == 'sombrero' and cn.get(int(k), 0) > 0})
print('vistas de sombrero', len(vistas), 'con archivo', sum(1 for v in vistas if v in archivo))
# --- localizar los sprites (primero ragnarock.grf, luego data.grf)
fd, _, ed = grf.indice(G_DATA)
def buscar(ruta):
    for fh, ent in ((fd, ed),):   # ragnarock.grf viene cifrado (no se puede leer): solo sprites que también estén en el data.grf
        if ruta.lower() in ent: return fh, ent[ruta.lower()]
    return None
PALETAS, PIDX = [], {}
def paleta(arr):
    k = base64.b64encode(np.asarray(arr, np.uint8)[:, :3].tobytes()).decode()
    if k not in PIDX: PIDX[k] = len(PALETAS); PALETAS.append(k)
    return PIDX[k]
SEXOS = {'m': '남', 'f': '여'}; datos = {}
for v in vistas:
    if v not in archivo: continue
    for s, sk in SEXOS.items():
        r = f'data/sprite/악세사리/{sk}/{sk}{archivo[v]}'
        a, b = buscar(r + '.spr'), buscar(r + '.act')
        if not a or not b: continue
        sp, ac = grf.leer(*a), grf.leer(*b)
        if len(sp) > MAX_SPR: continue
        try:
            imgs, pal = leer_spr_indices(sp); acc, ev, ms = leer_act(ac)
            acc = [c if (i // 8) in ACCIONES else [] for i, c in enumerate(acc)]
            png = f'hatc_{v}_{s}.png'; d = exportar_capa(acc, imgs, ms, os.path.join(OUT, png)); d['pal'] = paleta(pal); d['img'] = png
            datos[f'c{v}_{s}'] = d
        except Exception as e: print('fallo', v, s, e)
vw = {}
for k, v in items.items():
    k = int(k); c = cn.get(k, 0)
    if v['t'] == 'sombrero' and f'c{c}_m' in datos: vw[k] = f'c{c}'
    elif v['t'] == 'escudo' and c in (1, 2, 3): vw[k] = c
print('sombreros visibles', sum(1 for x in vw.values() if isinstance(x, str)), 'escudos', sum(1 for x in vw.values() if isinstance(x, int)), 'capas', len(datos))
with open(os.path.join(WWW, 'js/visual-custom.js'), 'w', encoding='utf-8') as f:
    f.write("'use strict';\n// Generado por tools/hacer_visual_custom.py (ragnarock.grf). No editar a mano. Se carga después de items-custom.js y de visual-datos.js.\n")
    f.write('(function () {\n  const E = window.PJ_EQ, off = E.paletas.length, D = ' + json.dumps(datos, separators=(',', ':')) + ', P = ' + json.dumps(PALETAS) + ', VW = ' + json.dumps({str(k): v for k, v in vw.items()}, separators=(',', ':')) + ';\n')
    f.write("  E.paletas.push(...P); for (const k in D) { D[k].pal += off; E.sombrero[k] = D[k]; }\n  for (const id in VW) if (ITEMS_EQ[id]) VW_CUSTOM[id] = VW[id];\n})();\n")
