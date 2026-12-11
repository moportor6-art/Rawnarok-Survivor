#!/usr/bin/env python3
"""0.54: materiales de artesanía (objetos Etc reales de RO) -> js/materiales-datos.js y assets/ui/items/mat/<id>.png
   Los comunes (Iron Ore, Iron, Steel, Coal, Oridecon, Elunium, Star Crumb, Crystal Blue, Star Dust) los suelta cualquier monstruo (tabla en js/artesania.js);
   los de jefes/MVP salen de sus drops reales de rAthena (mob_db.yml, sin cartas ni variantes con '_' al final).
   Uso: python3 tools/hacer_materiales.py <data.grf> <www> [carpeta_temporal]"""
import sys, os, re, json, subprocess, yaml
from PIL import Image
GRF, WWW = sys.argv[1], sys.argv[2]
TMP = sys.argv[3] if len(sys.argv) > 3 else '/home/claude/ro_x'
AQUI = os.path.dirname(os.path.abspath(__file__)); REC = os.path.join(AQUI, '..', 'recursos', 'rathena')
etc = {i['AegisName']: i for i in yaml.safe_load(open(os.path.join(REC, 'item_db_etc.yml'), encoding='utf-8'))['Body']}
mob = {m['AegisName'].lower(): m for m in yaml.safe_load(open(os.path.join(REC, 'mob_db.yml'), encoding='utf-8'))['Body']}
COMUN = ['Iron_Ore', 'Iron', 'Coal', 'Steel', 'Oridecon', 'Elunium', 'Star_Crumb', 'Crystal_Blue', 'Sparkling_Dust']
datos = open(os.path.join(WWW, 'js/datos.js'), encoding='utf-8').read()
jefes = {}
for m in re.finditer(r"^\s{2}(\w+):\s+\{([^\n]*)\}", datos, re.M):
    k, cuerpo = m.group(1), m.group(2)
    if 'jefe: true' not in cuerpo: continue
    sp = re.search(r"spr: '(\w+)'", cuerpo)
    exp = re.search(r"exp: (\d+)", cuerpo)
    jefes[k] = (sp.group(1) if sp else k, int(exp.group(1)) if exp else 100, 'mvp: true' in cuerpo)
mats, drops = {}, {}
def agregar(n):
    i = etc[n]; mats[i['Id']] = {'n': i['Name'].replace('_', ' '), 'c': 1 if n in COMUN else 0}; return i['Id']
for n in COMUN: agregar(n)
for k, (sp, exp, mvp) in jefes.items():
    m = mob.get(k) or mob.get(sp) or mob.get(re.sub(r'_j$', '', k)) or mob.get(re.sub(r'_j$', '', sp))
    if not m: print('sin mob_db:', k); continue
    vistos, l = set(), []
    for d in (m.get('MvpDrops') or []) + (m.get('Drops') or []):
        n = d['Item']
        if n not in etc or n.endswith('_Card') or n.endswith('_') or n in COMUN or n in vistos: continue
        vistos.add(n); l.append(agregar(n))
    if l: drops[k] = l[:4]
print('materiales', len(mats), 'jefes con materiales', len(drops))
res = {}
for l in open(os.path.join(TMP, 'data/idnum2itemresnametable.txt'), 'rb').read().decode('cp949', 'replace').splitlines():
    m = re.match(r'(\d+)#([^#]*)#', l)
    if m: res[int(m.group(1))] = m.group(2)
pref = [f'data/texture/유저인터페이스/item/{res[i]}.bmp' for i in mats if i in res]
out = os.path.join(TMP, 'iconos_mat'); os.makedirs(out, exist_ok=True)
for k in range(0, len(pref), 100):
    subprocess.run(['python3', os.path.join(AQUI, 'grf.py'), 'sacar', GRF, out] + pref[k:k + 100], check=True, stdout=subprocess.DEVNULL)
dst = os.path.join(WWW, 'assets/ui/items/mat'); os.makedirs(dst, exist_ok=True); ok = 0
for i in mats:
    p = os.path.join(out, 'data/texture/유저인터페이스/item', res.get(i, '?') + '.bmp')
    if not os.path.exists(p): mats[i]['sin'] = 1; continue
    im = Image.open(p).convert('RGBA'); px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if r > 240 and g < 20 and b > 240: px[x, y] = (0, 0, 0, 0)
    im.save(os.path.join(dst, f'{i}.png'), optimize=True); ok += 1
print('íconos', ok, 'de', len(mats))
jf = {k: {'exp': v[1], 'mvp': v[2]} for k, v in jefes.items() if k in drops}
open(os.path.join(WWW, 'js/materiales-datos.js'), 'w', encoding='utf-8').write(
    '// GENERADO por tools/hacer_materiales.py (no editar a mano)\nconst MATERIALES = ' + json.dumps(mats, ensure_ascii=False, separators=(',', ':')) +
    ';\nconst DROPS_MAT = ' + json.dumps(drops, separators=(',', ':')) + ';\nconst JEFES_MAT = ' + json.dumps(jf, separators=(',', ':')) + ';\n')
