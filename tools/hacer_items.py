#!/usr/bin/env python3
"""Equipo (0.12): rAthena pre-renewal (recursos/rathena/item_db_equip.yml, mob_db.yml) + íconos del data.grf
   -> js/items-datos.js (ITEMS_EQ, DROPS_EQ) y assets/ui/items/eq/<id>.png.
   Uso: python3 tools/hacer_items.py <data.grf> <www> [carpeta_temporal]"""
import sys, os, re, io, json, subprocess, yaml
from PIL import Image
GRF, WWW = sys.argv[1], sys.argv[2]
TMP = sys.argv[3] if len(sys.argv) > 3 else '/home/claude/ro_x'
AQUI = os.path.dirname(os.path.abspath(__file__)); REC = os.path.join(AQUI, '..', 'recursos')
db = yaml.safe_load(open(os.path.join(REC, 'rathena/item_db_equip.yml'), encoding='utf-8'))['Body']
res = {}
for l in open(os.path.join(TMP, 'data/idnum2itemresnametable.txt'), 'rb').read().decode('cp949', 'replace').splitlines():
    m = re.match(r'(\d+)#([^#]*)#', l)
    if m: res[int(m.group(1))] = m.group(2)

MALOS = re.compile(r'_C$|_TW$|_I$|_B$|_F$|_M$|Coin|Certificate|Passport|Figure|Fishing|Anniversary|Directive|Hyper_Changer|^Lure|Gusli|Handcuff|Event_|Costume|Censor|Ragnarok_Limited|Lab_|Wedding|Bride|Bunch_Of|Nile_Rose|Cool_Towel|Marvelous|Chinese_Handicraft|Academy_Badge|Praxinus|Small_Fishing|Just_Got|Vesper|Republic|Krieger|Ayam$|Satto|Weird_Goatee')
ARMAS_OK = {'Dagger', '1hSword', '2hSword', 'Bow', 'Staff', '2hStaff', 'Mace', '1hSpear', '2hSpear', '1hAxe', '2hAxe', 'Katar', 'Knuckle', 'Book', 'Whip', 'Musical'}
def elegido(i):
    n, id_ = i['AegisName'], i['Id']
    if n.endswith('_') or MALOS.search(n): return False
    if i.get('EquipLevelMin', 0) > 70 or 'Costume' in str(i.get('Locations')): return False
    if i['Type'] == 'Weapon':
        return 1100 <= id_ < 2000 and i.get('SubType') in ARMAS_OK and i.get('WeaponLevel', 1) <= 3
    if i['Type'] == 'Armor':
        return (2100 <= id_ <= 2136 or 2201 <= id_ <= 2299 or 2301 <= id_ <= 2399 or 2401 <= id_ <= 2450 or 2501 <= id_ <= 2553 or 2601 <= id_ <= 2700 or 5001 <= id_ <= 5234)
    return False
base = [i for i in db if elegido(i)]
nombres = {i['Name'] for i in base}
variantes = [i for i in db if i['AegisName'].endswith('_') and i['Name'] in {b['Name'] for b in base} and i['Type'] == next((b['Type'] for b in base if b['Name'] == i['Name']), None)
             and i['Id'] - 1 <= 99999 and any(b['AegisName'] + '_' == i['AegisName'] or b['AegisName'] + '__' == i['AegisName'] or b['AegisName'] + '___' == i['AegisName'] for b in base)]
sel = {i['Id']: i for i in base + variantes}
print('elegidos', len(base), '+ variantes', len(variantes))

# Íconos
prefs = [f'data/texture/유저인터페이스/item/{res[i]}.bmp' for i in sel if i in res]
out = os.path.join(TMP, 'iconos'); os.makedirs(out, exist_ok=True)
for k in range(0, len(prefs), 120):
    subprocess.run(['python3', os.path.join(AQUI, 'grf.py'), 'sacar', GRF, out] + prefs[k:k + 120], check=True, stdout=subprocess.DEVNULL)
dst = os.path.join(WWW, 'assets/ui/items/eq'); os.makedirs(dst, exist_ok=True)
ok = {}
for i in sel:
    p = os.path.join(out, 'data/texture/유저인터페이스/item', res.get(i, '?') + '.bmp')
    if not os.path.exists(p): continue
    im = Image.open(p).convert('RGBA'); px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if r > 240 and g < 20 and b > 240: px[x, y] = (0, 0, 0, 0)
    im.save(os.path.join(dst, f'{i}.png'), optimize=True); ok[i] = True
print('íconos', len(ok), 'de', len(sel))

JOBS = {'Novice': 'novice', 'Swordman': 'swordman', 'Mage': 'mage', 'Archer': 'archer', 'Acolyte': 'acolyte', 'Thief': 'thief', 'Merchant': 'merchant',
        'Knight': 'knight', 'Wizard': 'wizard', 'Hunter': 'hunter', 'Priest': 'priest', 'Assassin': 'assassin', 'Blacksmith': 'blacksmith'}
BON = {'bStr': 'str', 'bAgi': 'agi', 'bVit': 'vit', 'bInt': 'int', 'bDex': 'dex', 'bLuk': 'luk', 'bMaxHP': 'vidaMax', 'bMaxSP': 'spMax'}
SLOT = {'Right_Hand': 'rightHand', 'Both_Hand': 'rightHand', 'Left_Hand': 'leftHand', 'Armor': 'armor', 'Garment': 'garment', 'Shoes': 'shoes',
        'Head_Top': 'headTop', 'Head_Mid': 'headMid', 'Head_Low': 'headLow', 'Both_Accessory': 'acc'}
def mods(sc):
    m = {}
    if not sc or re.search(r'\bif\b|autobonus|skill|getrefine|\bset\b|heal|sc_start|itemheal', sc): return m
    for k, v in re.findall(r'bonus (\w+),(-?\d+);', sc):
        v = int(v)
        if k in BON: m[BON[k]] = m.get(BON[k], 0) + v
        elif k == 'bAllStats':
            for s in ('str', 'agi', 'vit', 'int', 'dex', 'luk'): m[s] = m.get(s, 0) + v
        elif k == 'bMaxHPrate': m['vidaPct'] = round(m.get('vidaPct', 0) + v / 100, 3)
        elif k == 'bMaxSPrate': m['spPct'] = round(m.get('spPct', 0) + v / 100, 3)
        elif k == 'bAspdRate': m['aspd'] = round(m.get('aspd', 0) + v / 100, 3)
        elif k == 'bCritical': m['crit'] = round(m.get('crit', 0) + v * 0.01, 3)
        elif k == 'bFlee': m['esquiva'] = round(m.get('esquiva', 0) + v * 0.003, 3)
        elif k in ('bBaseAtk', 'bAtk'): m['dano'] = round(m.get('dano', 0) + v * 0.004, 3)
        elif k == 'bMatkRate': m['dano'] = round(m.get('dano', 0) + v / 100 * 0.5, 3)
        elif k == 'bDef': m['def'] = m.get('def', 0) + v
        elif k == 'bMdef': m['mdef'] = m.get('mdef', 0) + v
        elif k == 'bSPrecovRate': m['spRegen'] = round(m.get('spRegen', 0) + v / 100, 3)
        elif k == 'bHPrecovRate': m['hpRegen'] = round(m.get('hpRegen', 0) + v / 100 * 0.5, 3)
    for k, x, v in re.findall(r'bonus2 (bAddRace|bAddSize),(?:RC_|Size_)(\w+),(-?\d+);', sc):
        if x == 'All': continue
        key = ('raza_' if k == 'bAddRace' else 'tam_') + {'DemiHuman': 'Demihuman', 'NonDemiHuman': 'NonDemi'}.get(x, x)
        m[key] = round(m.get(key, 0) + int(v) / 100, 3)
    return {k: v for k, v in m.items() if v}
def tipo(i):
    if i['Type'] == 'Weapon': return 'arma'
    L = list((i.get('Locations') or {}).keys())
    if 'Left_Hand' in L: return 'escudo'
    if 'Armor' in L: return 'armadura'
    if 'Garment' in L: return 'capa'
    if 'Shoes' in L: return 'zapatos'
    if 'Both_Accessory' in L: return 'acc'
    return 'sombrero'
items = {}
for id_, i in sorted(sel.items()):
    if id_ not in ok: continue
    jobs = i.get('Jobs') or {}
    if jobs.get('All'): j = None
    else:
        j = sorted({JOBS[k] for k, v in jobs.items() if v and k in JOBS})
        if len(j) >= 13: j = None
    L = [SLOT[k] for k in (i.get('Locations') or {}) if k in SLOT]
    it = {'n': i['Name'], 't': tipo(i), 'p': int(i.get('Buy', (i.get('Sell', 0) or 0) * 2) or 0), 'sl': i.get('Slots', 0), 'lv': i.get('EquipLevelMin', 0), 'l': L}
    if i['Type'] == 'Weapon':
        it.update(s=i.get('SubType'), a=i.get('Attack', 0), w=i.get('WeaponLevel', 1), d2=i.get('Location') == 'Both_Hand' or 'Both_Hand' in (i.get('Locations') or {}))
        if not it['d2']: del it['d2']
    else:
        it.update(d=i.get('Defense', 0), m=i.get('MagicDefense', 0))
    if i.get('Refineable'): it['r'] = 1
    if i.get('View') and it['t'] in ('sombrero', 'escudo'): it['vw'] = i['View']   # aspecto en el personaje (sombrero: accesorio del cliente; escudo: 1 Guard, 2 Buckler, 3 Shield, 4 Mirror)
    if i['AegisName'].endswith('_'): it['v'] = 1   # variante con más ranuras
    if i.get('Buy'): it['b'] = 1   # la vende algún NPC
    if j: it['j'] = j
    m = mods(i.get('Script'))
    if m: it['mod'] = m
    items[id_] = it
print('items', len(items), {t: sum(1 for v in items.values() if v['t'] == t) for t in {v['t'] for v in items.values()}})

# Botín por monstruo (rAthena): solo equipo que tenemos; la probabilidad va en %
mdb = yaml.safe_load(open(os.path.join(REC, 'rathena/mob_db.yml'), encoding='utf-8'))['Body']
por_aegis = {i['AegisName']: i['Id'] for i in db}
mobs = {m['AegisName'].lower(): m for m in mdb}
datos = open(os.path.join(WWW, 'js/datos.js'), encoding='utf-8').read()
spr = set(re.findall(r"^  ([a-z0-9_]+): *\{ *nombre", datos[datos.index('const MONSTRUOS'):], re.M)) | set(re.findall(r"spr: '([a-z0-9_]+)'", datos))
drops = {}
for s in sorted(spr):
    m = mobs.get(s)
    if not m: continue
    l = []
    for d in (m.get('Drops') or []) + (m.get('MvpDrops') or []):
        i = por_aegis.get(d['Item'])
        if i in items and d.get('Rate'): l.append([i, round(d['Rate'] / 100, 2)])
    if l: drops[s] = l
print('monstruos con botín de equipo', len(drops))
with open(os.path.join(WWW, 'js/items-datos.js'), 'w', encoding='utf-8') as f:
    f.write('// GENERADO por tools/hacer_items.py (rAthena pre-renewal + íconos del data.grf). No editar a mano.\n')
    f.write('const ITEMS_EQ = ' + json.dumps(items, separators=(',', ':'), ensure_ascii=False) + ';\n')
    f.write('const DROPS_EQ = ' + json.dumps(drops, separators=(',', ':')) + ';\n')
print('listo')
