#!/usr/bin/env python3
"""Combate de RO (0.14): elemento, tamaño, raza, DEF y MDEF de cada monstruo del juego según rAthena (recursos/rathena/mob_db.yml)
   -> js/combate-datos.js (MOB_RO). Uso: python3 tools/hacer_combate.py <www>"""
import sys, os, re, json, yaml
WWW = sys.argv[1]; AQUI = os.path.dirname(os.path.abspath(__file__))
mdb = yaml.safe_load(open(os.path.join(AQUI, '..', 'recursos/rathena/mob_db.yml'), encoding='utf-8'))['Body']
por = {m['AegisName'].lower(): m for m in mdb}
datos = open(os.path.join(WWW, 'js/datos.js'), encoding='utf-8').read()
spr = set(re.findall(r"^  ([a-z0-9_]+): *\{ *nombre", datos[datos.index('const MONSTRUOS'):], re.M)) | set(re.findall(r"spr: '([a-z0-9_]+)'", datos))
ALIAS = {'thief_bug_larva': 'thief_bug', 'thief_bug_female': 'thief_bug_', 'thief_bug_male': 'thief_bug__'}
out = {}
for s in sorted(spr):
    m = por.get(s) or por.get(ALIAS.get(s, s)) or por.get(s + '_')
    if not m: continue
    out[s] = {'e': m.get('Element', 'Neutral'), 'l': m.get('ElementLevel', 1), 't': m.get('Size', 'Medium'), 'r': m.get('Race', 'Formless'),
              'd': m.get('Defense', 0), 'm': m.get('MagicDefense', 0), 'a': m.get('AttackRange', 1)}
with open(os.path.join(WWW, 'js/combate-datos.js'), 'w', encoding='utf-8') as f:
    f.write('// GENERADO por tools/hacer_combate.py (rAthena pre-renewal). No editar a mano.\nconst MOB_RO = ' + json.dumps(out, separators=(',', ':')) + ';\n')
print(len(out), 'monstruos con datos de RO;', sorted(spr - set(out)))

# Íconos de las pociones de estado y las flechas (si se da el data.grf: python3 tools/hacer_combate.py <www> <data.grf> [temporal])
if len(sys.argv) > 2:
    import subprocess
    from PIL import Image
    GRF = sys.argv[2]; TMP = sys.argv[3] if len(sys.argv) > 3 else '/home/claude/ro_x'
    ICO = {'pocion_verde': 506, 'panacea': 525, 'flecha': 1750, 'flecha_plata': 1751, 'flecha_fuego': 1752, 'flecha_acero': 1753, 'flecha_cristal': 1754,
           'flecha_viento': 1755, 'flecha_piedra': 1756, 'flecha_veneno': 1763}
    res = {}
    for l in open(os.path.join(TMP, 'data/idnum2itemresnametable.txt'), 'rb').read().decode('cp949', 'replace').splitlines():
        m = re.match(r'(\d+)#([^#]*)#', l)
        if m: res[int(m.group(1))] = m.group(2)
    pref = [f'data/texture/유저인터페이스/item/{res[i]}.bmp' for i in ICO.values()]
    sal = os.path.join(TMP, 'iconos'); os.makedirs(sal, exist_ok=True)
    subprocess.run(['python3', os.path.join(AQUI, 'grf.py'), 'sacar', GRF, sal] + pref, check=True, stdout=subprocess.DEVNULL)
    dst = os.path.join(WWW, 'assets/ui/items')
    for k, i in ICO.items():
        im = Image.open(os.path.join(sal, 'data/texture/유저인터페이스/item', res[i] + '.bmp')).convert('RGBA'); px = im.load()
        for y in range(im.height):
            for x in range(im.width):
                r, g, b, a = px[x, y]
                if r > 240 and g < 20 and b > 240: px[x, y] = (0, 0, 0, 0)
        im.save(os.path.join(dst, k + '.png')); print('ícono', k)
