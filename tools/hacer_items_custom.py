#!/usr/bin/env python3
"""0.33 · Ítems custom del servidor del dueño (iteminfo_esp.lua + ragnarock.grf) -> js/items-custom.js y assets/ui/items/eq/<id>.png
   Las estadísticas salen del TEXTO de la descripción (el servidor no trae item_db): solo se aceptan líneas que se entienden;
   lo demás (habilidades, bonos de set, de refinamiento, tiempo de lanzamiento) se omite y queda en tools/omitidos_custom.txt.
   Uso: python3 tools/hacer_items_custom.py <iteminfo_esp.lua> <ragnarock.grf> <data.grf> <www> [carpeta_temporal]"""
import sys, os, re, io, json, math, hashlib, collections, yaml
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import grf
from PIL import Image
LUA, G_RAG, G_DATA, WWW = sys.argv[1:5]
TMP = sys.argv[5] if len(sys.argv) > 5 else '/home/claude/ro_custom_x'
AQUI = os.path.dirname(os.path.abspath(__file__)); REC = os.path.join(AQUI, '..', 'recursos')
col = lambda s: re.sub(r'\^[0-9A-Fa-f]{6}', '', s)

# ---------------- 1. leer el catálogo
raw = open(LUA, 'rb').read()
try: t = raw.decode('utf-8')
except Exception: t = raw.decode('cp949', errors='replace')
bl = re.split(r'\n\s*\[(\d+)\]\s*=\s*\{', t)
cat = {int(bl[i]): bl[i + 1] for i in range(1, len(bl), 2)}
def campo(b, k):
    m = re.search(r'(?<!un)' + k + r'\s*=\s*"((?:[^"\\]|\\.)*)"', b); return m.group(1) if m else ''
def lineas(b):
    m = re.search(r'(?<!un)identifiedDescriptionName = \{(.*?)\n\s*\},', b, re.S)
    return [col(x).strip() for x in re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(1))] if m else []

ARMAS = {'Dagger': 'Dagger', 'One-Handed Sword': '1hSword', 'Sword': '1hSword', 'Two-Handed Sword': '2hSword', 'One-Handed Staff': 'Staff', 'One-handed Staff': 'Staff',
         'Two-Handed Staff': 'Staff', 'Bow': 'Bow', 'Mace': 'Mace', 'Book': 'Book', 'Knuckle': 'Knuckle', 'Katar': 'Katar', 'Whip': 'Whip', 'Musical Instrument': 'Musical',
         'Instrument': 'Musical', 'One-Handed Spear': '1hSpear', 'Two-Handed Spear': '2hSpear', 'One-Handed Axe': '1hAxe', 'Two-Handed Axe': '2hAxe'}
D2 = {'2hSword': 1, 'Katar': 1, '2hAxe': 1, '2hSpear': 1, 'Bow': 1}
OTROS = {'Armor': ('armadura', ['armor']), 'Shield': ('escudo', ['leftHand']), 'Garment': ('capa', ['garment']), 'Shoes': ('zapatos', ['shoes']),
         'Accessory': ('acc', ['acc']), 'Accessory (Left)': ('acc', ['acc']), 'Accessory (Right)': ('acc', ['acc']), 'Accessory(Left)': ('acc', ['acc']), 'Headgear': ('sombrero', None)}
POS = {'upper': 'headTop', 'top': 'headTop', 'topper': 'headTop', 'middle': 'headMid', 'mid': 'headMid', 'lower': 'headLow', 'low': 'headLow'}
FAM = {'novice': ['novice'], 'swordman': ['swordman', 'knight'], 'knight': ['swordman', 'knight'], 'crusader': ['swordman', 'knight'], 'mage': ['mage', 'wizard'], 'wizard': ['mage', 'wizard'],
       'sage': ['mage', 'wizard'], 'archer': ['archer', 'hunter'], 'hunter': ['archer', 'hunter'], 'bard': ['archer', 'hunter'], 'dancer': ['archer', 'hunter'],
       'acolyte': ['acolyte', 'priest'], 'priest': ['acolyte', 'priest'], 'monk': ['acolyte', 'priest'], 'thief': ['thief', 'assassin'], 'assassin': ['thief', 'assassin'],
       'rogue': ['thief', 'assassin'], 'merchant': ['merchant', 'blacksmith'], 'blacksmith': ['merchant', 'blacksmith'], 'alchemist': ['merchant', 'blacksmith']}
STAT = {'str': 'str', 'agi': 'agi', 'vit': 'vit', 'int': 'int', 'dex': 'dex', 'luk': 'luk', 'pow': 'str', 'sta': 'vit', 'wis': 'int', 'spl': 'int', 'con': 'dex', 'crt': 'luk'}
FIN = re.compile(r'^([^\x00-\x7f]+ *)?(Refine Level|\[|Set Bonus|For each|For every|Every|If |When|Base Level at least|Grade|When combined)', re.I)
omit = collections.Counter()
comp = lambda n, cap, esc: round(cap * (1 - math.exp(-n / esc)), 3)

def estadisticas(L):
    m = {}
    for x in L:
        if FIN.match(x): break
        if re.match(r'^(Type|Defense|Weight|Weapon Level|Attack|Position|Requirement|Armor Level|Compound|Class|Base Level)\b', x) or set(x) <= set('_ '): continue
        for p in re.split(r'[,;]\s*|\.\s+', x.rstrip('.')):
            p = p.strip(); q = p.lower()
            if not p or len(p) > 70: continue
            r = re.match(r'(str|agi|vit|int|dex|luk|pow|sta|wis|spl|con|crt) *\+ *(\d+)$', q)
            if r: m[STAT[r.group(1)]] = m.get(STAT[r.group(1)], 0) + int(r.group(2)); continue
            r = re.match(r'(?:p\.atk|s\.matk|atk|matk) *\+ *(\d+) *%$', q)
            if r: m['dano'] = round(m.get('dano', 0) + int(r.group(1)) / 100 * 0.5, 3); continue
            r = re.match(r'(?:p\.atk|s\.matk|atk|matk) *\+ *(\d+)$', q)
            if r: m['dano'] = round(m.get('dano', 0) + comp(int(r.group(1)), 0.45, 220), 3); continue
            q = re.sub(r'^(mhp|max hp)', 'maxhp', q); q = re.sub(r'^(msp|max sp)', 'maxsp', q); q = re.sub(r'^cri ', 'critical ', q); q = re.sub(r'^(all stats|all basic stat(?:us|s)|all talent status) ', 'allstats ', q)
            r = re.match(r'allstats *\+ *(\d+)$', q)
            if r:
                for s_ in ('str', 'agi', 'vit', 'int', 'dex', 'luk'): m[s_] = m.get(s_, 0) + int(r.group(1))
                continue
            r = re.match(r'increases attack speed.*?(\d+) *%', q)
            if r: m['aspd'] = round(m.get('aspd', 0) + min(int(r.group(1)), 30) / 100, 3); continue
            r = re.match(r'(?:atk and matk|p\.atk and s\.matk) *\+ *(\d+)$', q)
            if r: m['dano'] = round(m.get('dano', 0) + comp(int(r.group(1)), 0.45, 220), 3); continue
            r = re.match(r'maxhp *\+ *(\d+) *%$', q)
            if r: m['vidaPct'] = round(m.get('vidaPct', 0) + int(r.group(1)) / 100, 3); continue
            r = re.match(r'maxhp *\+ *(\d+)$', q)
            if r: m['vidaMax'] = m.get('vidaMax', 0) + round(min(int(r.group(1)), 3000) * 0.3); continue
            r = re.match(r'maxsp *\+ *(\d+) *%$', q)
            if r: m['spPct'] = round(m.get('spPct', 0) + int(r.group(1)) / 100, 3); continue
            r = re.match(r'maxsp *\+ *(\d+)$', q)
            if r: m['spMax'] = m.get('spMax', 0) + round(min(int(r.group(1)), 1000) * 0.3); continue
            r = re.match(r'aspd *\+ *(\d+) *%$', q)
            if r: m['aspd'] = round(m.get('aspd', 0) + min(int(r.group(1)), 30) / 100, 3); continue
            r = re.match(r'aspd *\+ *(\d+)$', q)
            if r: m['aspd'] = round(m.get('aspd', 0) + min(int(r.group(1)) * 0.012, 0.25), 3); continue
            r = re.match(r'critical *\+ *(\d+)$', q)
            if r: m['crit'] = round(m.get('crit', 0) + min(int(r.group(1)) * 0.01, 0.3), 3); continue
            r = re.match(r'flee *\+ *(\d+)$', q)
            if r: m['esquiva'] = round(m.get('esquiva', 0) + min(int(r.group(1)) * 0.003, 0.2), 3); continue
            r = re.match(r'def *\+ *(\d+)$', q)
            if r: m['def'] = m.get('def', 0) + round(int(r.group(1)) ** 0.82); continue
            r = re.match(r'mdef *\+ *(\d+)$', q)
            if r: m['mdef'] = m.get('mdef', 0) + round(int(r.group(1)) ** 0.82); continue
            r = re.match(r'increases (?:melee|ranged|long range|magical) (?:physical )?damage(?: with every element)? by (?:additional )?(\d+) *%$', q)
            if r: m['dano'] = round(m.get('dano', 0) + int(r.group(1)) / 100 * 0.5, 3); continue
            if re.search(r'\d', p) and not re.match(r'^(a |the |an )', q): omit[re.sub(r'\d+', 'N', p)[:60]] += 1
    return {k: v for k, v in m.items() if v}

items, falta = {}, []
for k, b in cat.items():
    L = lineas(b)
    if 'costume = true' in b: continue
    tipo = None
    for x in L:
        r = re.match(r'Type\s*:\s*(.*)', x)
        if r: tipo = r.group(1).strip(); break
    if tipo not in ARMAS and tipo not in OTROS: continue
    g = lambda key: next((re.match(key + r'\s*:\s*(.*)', x).group(1) for x in L if re.match(key + r'\s*:\s*', x)), '')
    num = lambda s: int(re.match(r'\d+', s).group(0)) if re.match(r'\d+', s or '') else 0
    nombre = campo(b, 'identifiedDisplayName') or campo(b, 'unidentifiedDisplayName'); res = campo(b, 'identifiedResourceName')
    sl = re.search(r'slotCount\s*=\s*(\d+)', b); sl = int(sl.group(1)) if sl else 0
    lvq = [num(x.split(':')[-1]) for x in L if re.match(r'(Required Level|Base Level)\b', x)] + [num(m.group(1)) for x in L for m in [re.match(r'Base Level (\d+)', x)] if m]
    lv = min(99, max(lvq) if lvq else 0)
    # jobs
    req = ' '.join(L[L.index(next(x for x in L if x.startswith('Requirement'))) + 1:][:2]) if any(x.startswith('Requirement') for x in L) else g('Class')
    jobs = None
    if req and not re.search(r'all (jobs|classes)|todas', req, re.I):
        s = set()
        for w in re.findall(r'[A-Za-z]+', req.lower()):
            for j in FAM.get(w, []): s.add(j)
        if s: jobs = sorted(s)
    it = {'n': nombre.strip(), 'sl': min(sl, 4), 'lv': lv, 'res': res}
    if tipo in ARMAS:
        a = num(g('Attack')) or num(next((x for x in L if re.match(r'ATK \+\d+$', x)), '0').split('+')[-1])
        if not a: falta.append((k, nombre, 'arma sin ATK')); continue
        it.update(t='arma', l=['rightHand'], s=ARMAS[tipo], a=max(8, min(330, round(a * 0.8))), w=max(1, min(4, num(g('Weapon Level')) or 1)))
        if ARMAS[tipo] in D2: it['d2'] = True
        it['d2'] = bool(D2.get(ARMAS[tipo])) or None
        if not it['d2']: del it['d2']
    else:
        ty, loc = OTROS[tipo]
        if loc is None:
            pp = g('Position') or ''; loc = sorted({POS[w] for w in re.findall(r'[a-z]+', pp.lower()) if w in POS}) or None
            if not loc:
                mm = re.search(r'Headgear Defense', ' '.join(L)); loc = ['headTop']
        d = num(g('Defense')) or num(next((x for x in L if re.match(r'DEF \+\d+$', x)), '0').split('+')[-1])
        it.update(t=ty, l=loc, d=round(d ** 0.82) if d else 0, m=0)
    mod = estadisticas(L)
    for kk, tope in (('dano', 0.6), ('vidaPct', 0.5), ('spPct', 0.5), ('aspd', 0.3), ('crit', 0.3), ('esquiva', 0.25)):
        if kk in mod: mod[kk] = min(mod[kk], tope)
    if mod: it['mod'] = mod
    if jobs: it['j'] = jobs
    it['r'] = 1
    # estimar nivel si no lo trae
    pot = it.get('a', it.get('d', 0) * 1.6) + 40 * len(mod)
    if not it['lv']: it['lv'] = max(1, min(95, round(8 + pot / 3.2)))
    it['p'] = max(500, round((pot + 20 * it['lv']) * 90 / 100) * 100)   # precio de referencia (vender paga el 30%)
    items[k] = it
print('candidatos', len(items), 'sin ATK', len(falta))

# ---------------- 2. íconos
fr, _, er = grf.indice(G_RAG); fd, _, ed = grf.indice(G_DATA)
os.makedirs(os.path.join(WWW, 'assets/ui/items/eq'), exist_ok=True)
ok = {}
for k, it in list(items.items()):
    ruta = ('data/texture/유저인터페이스/item/%s.bmp' % it['res']).lower()
    src = (fr, er) if ruta in er else (fd, ed) if ruta in ed else None
    if not src: continue
    try: im = Image.open(io.BytesIO(grf.leer(src[0], src[1][ruta]))).convert('RGBA')
    except Exception: continue
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if r > 240 and g < 20 and b > 240: px[x, y] = (0, 0, 0, 0)
    im.save(os.path.join(WWW, 'assets/ui/items/eq/%d.png' % k), optimize=True); ok[k] = 1
for k in [k for k in items if k not in ok]: del items[k]
for it in items.values(): del it['res']
print('con ícono', len(items))

# ---------------- 3. botín: cada ítem cae de monstruos de nivel parecido
mdb = yaml.safe_load(open(os.path.join(REC, 'rathena/mob_db.yml'), encoding='utf-8'))['Body']
mobs = {m['AegisName'].lower(): m for m in mdb}
datos = open(os.path.join(WWW, 'js/datos.js'), encoding='utf-8').read()
spr = sorted(set(re.findall(r"^  ([a-z0-9_]+): *\{ *nombre", datos[datos.index('const MONSTRUOS'):], re.M)) | set(re.findall(r"spr: '([a-z0-9_]+)'", datos)))
niv = {s: mobs[s].get('Level', 1) for s in spr if s in mobs and mobs[s].get('Level', 1) >= 8}   # los monstruos de nivel 1-7 (Poring, Lunático…) no sueltan equipo custom
mvp = {s for s in niv if mobs[s].get('MvpDrops')}
drops = collections.defaultdict(list)
for k, it in sorted(items.items()):
    L = it['lv']; h = int(hashlib.md5(str(k).encode()).hexdigest(), 16)
    cand = sorted([s for s in niv if abs(niv[s] - L) <= 14 and s not in mvp], key=lambda s: (abs(niv[s] - L), s))
    if not cand: cand = sorted(niv, key=lambda s: (abs(niv[s] - L), s))[:4]
    elegidos = [cand[(h >> (8 * i)) % len(cand)] for i in range(3)]
    for s in dict.fromkeys(elegidos): drops[s].append([k, round(max(0.03, 0.22 - L * 0.0018), 3)])
    if L >= 40:
        mv = sorted(mvp, key=lambda s: (abs(niv[s] - L), s))[:5]
        if mv: drops[mv[h % len(mv)]].append([k, round(min(3.0, 0.8 + L * 0.02), 2)])
with open(os.path.join(WWW, 'js/items-custom.js'), 'w', encoding='utf-8') as f:
    f.write('// GENERADO por tools/hacer_items_custom.py (iteminfo + ragnarock.grf del servidor del dueño). No editar a mano.\n')
    f.write('const ITEMS_CUSTOM = ' + json.dumps({str(k): v for k, v in items.items()}, separators=(',', ':'), ensure_ascii=False) + ';\n')
    f.write('const DROPS_CUSTOM = ' + json.dumps(drops, separators=(',', ':')) + ';\n')
    f.write("if (typeof ITEMS_EQ !== 'undefined') { Object.assign(ITEMS_EQ, ITEMS_CUSTOM); for (const s in DROPS_CUSTOM) DROPS_EQ[s] = (DROPS_EQ[s] || []).concat(DROPS_CUSTOM[s]); }\n")
with open(os.path.join(AQUI, 'omitidos_custom.txt'), 'w', encoding='utf-8') as f:
    f.write('Líneas de estadísticas que no se interpretaron (cantidad  texto):\n')
    for k, v in omit.most_common(300): f.write(f'{v}\t{k}\n')
    f.write('\nSin ATK:\n' + '\n'.join(f'{a} {b} {c}' for a, b, c in falta) + '\n')
print('monstruos con botín custom', len(drops), 'tipos', collections.Counter(v['t'] for v in items.values()))
