#!/usr/bin/env python3
"""0.33 fase 2 · Cartas del servidor del dueño (iteminfo_esp.lua) -> js/cartas-custom.js
   CARTAS_EQ[id] = {nombre, mods, desc, en:[tipos de pieza]}; DROPS_CARTAS[spr] = [[id, %]]. Solo se aceptan efectos que se entienden
   (estadísticas, ATK/MATK, vida/SP, crítico, ASPD, esquiva, daño contra elemento/raza/tamaño); bonos de refinamiento, set y habilidades se omiten.
   Uso: python3 tools/hacer_cartas_custom.py <iteminfo_esp.lua> <www>"""
import sys, os, re, json, math, hashlib, collections, yaml
LUA, WWW = sys.argv[1:3]
AQUI = os.path.dirname(os.path.abspath(__file__)); REC = os.path.join(AQUI, '..', 'recursos')
col = lambda s: re.sub(r'\^[0-9A-Fa-f]{6}', '', s)
fuente = open(os.path.join(AQUI, 'hacer_items_custom.py'), encoding='utf-8').read()
ns = {'re': re, 'math': math, 'collections': collections}
exec(fuente[fuente.index('STAT = {'):fuente.index('items, falta')], ns)   # STAT, FIN, estadisticas (mismas reglas que el equipo)
estadisticas, omit, FIN = ns['estadisticas'], ns['omit'], ns['FIN']
raw = open(LUA, 'rb').read()
try: t = raw.decode('utf-8')
except Exception: t = raw.decode('cp949', errors='replace')
bl = re.split(r'\n\s*\[(\d+)\]\s*=\s*\{', t)
def campo(b, k):
    m = re.search(r'(?<!un)' + k + r'\s*=\s*"((?:[^"\\]|\\.)*)"', b); return m.group(1) if m else ''
def lineas(b):
    m = re.search(r'(?<!un)identifiedDescriptionName = \{(.*?)\n\s*\},', b, re.S)
    return [col(x).strip() for x in re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(1))] if m else []
ELE = {'neutral': 'Neutral', 'water': 'Water', 'earth': 'Earth', 'fire': 'Fire', 'wind': 'Wind', 'poison': 'Poison', 'holy': 'Holy', 'dark': 'Dark', 'shadow': 'Dark', 'ghost': 'Ghost', 'undead': 'Undead'}
RAZ = {'formless': 'Formless', 'undead': 'Undead', 'brute': 'Brute', 'plant': 'Plant', 'insect': 'Insect', 'fish': 'Fish', 'demon': 'Demon', 'demi-human': 'Demihuman', 'demihuman': 'Demihuman', 'angel': 'Angel', 'dragon': 'Dragon'}
TAM = {'small': 'Small', 'medium': 'Medium', 'large': 'Large'}
NOM = {'Neutral': 'Neutro', 'Water': 'Agua', 'Earth': 'Tierra', 'Fire': 'Fuego', 'Wind': 'Viento', 'Poison': 'Veneno', 'Holy': 'Sagrado', 'Dark': 'Sombra', 'Ghost': 'Fantasma', 'Undead': 'No-muerto',
       'Formless': 'Amorfo', 'Brute': 'Bestia', 'Plant': 'Planta', 'Insect': 'Insecto', 'Fish': 'Pez', 'Demon': 'Demonio', 'Demihuman': 'Semihumano', 'Angel': 'Ángel', 'Dragon': 'Dragón', 'Small': 'Pequeño', 'Medium': 'Mediano', 'Large': 'Grande'}
EN = {'weapon': ['arma'], 'armor': ['armadura'], 'shoes': ['zapatos'], 'footgear': ['zapatos'], 'headgear': ['sombrero'], 'garment': ['capa'], 'shield': ['escudo'], 'accessory': ['acc'],
      'all': ['arma', 'armadura', 'zapatos', 'sombrero', 'capa', 'escudo', 'acc']}
def extra(L):
    """daño contra elemento/raza/tamaño y penalizaciones de vida/SP"""
    m = {}
    for x in L:
        if FIN.match(x) or re.match(r'^_+$', x) or x.startswith('<'): 
            if FIN.match(x): break
            continue
        if re.match(r'(refine level|for each|for every|up to|when equipped with|if )', x.strip(), re.I): break   # 0.51: lo demás depende de refinar o de otra pieza
        for p in re.split(r'[;,]\s*|\.\s+', x.rstrip('.')):
            q = p.lower().strip()
            n0 = re.search(r'(\d+) *%', q); pc = int(n0.group(1)) / 100 if n0 else 0
            ws0 = re.findall(r'[a-z-]+', q); els = [ELE[w] for w in ws0 if w in ELE]
            if re.search(r'(variable )?cast(ing)? time', q) and pc and re.search(r'(reduc|decreas|-)', q) and not re.search(r'(increas|per |refine)', q):
                m['aspd'] = round(m.get('aspd', 0) + min(pc, 0.3) * 0.5, 3); continue
            if re.search(r'sp (consumption|cost)', q) and pc and not re.search(r'(heal|per |recover)', q):
                m['spCoste'] = round(m.get('spCoste', 0) + (-1 if re.search(r'(reduc|decreas)', q) else 1) * min(pc, 0.5) * 0.8, 3); continue
            if re.search(r'boss', q) and 'damage' in q and re.search(r'(increas|against)', q) and not re.search(r'(reduc|decreas|receiv|taken)', q) and pc:
                m['jefe'] = round(m.get('jefe', 0) + min(pc * 0.5, 0.3), 3); continue
            if re.search(r'(reduc|decreas)\w* .*(damage (taken|received)|damage from)', q) and not re.search(r'(critical|status|refine)', q) and els and pc:
                for e_ in set(els): m['res_' + e_] = round(m.get('res_' + e_, 0) + min(pc * 0.5, 0.4), 3)
                continue
            if re.search(r'magic', q) and 'damage' in q and re.match(r'(increas|raise|additional|damage dealt|water|fire|wind|earth)', q) and not re.search(r'(reduc|decreas|taken|received|against|cast|variable|skill|heal|resist)', q) and els and pc:
                for e_ in set(els): m['atk_' + e_] = round(m.get('atk_' + e_, 0) + min(pc * 0.4, 0.25), 3)
                continue
            r2 = re.match(r'(?:increases?|additional) ([a-z\' -]{3,40}?) damage (?:by )?(\d+) *%$', q)
            if r2 and not re.search(r'(physical|magic|melee|range|critical|damage|monster|race|element|property|size|boss|variable|heal|status|taken|received|skill)', r2.group(1)):
                m['dano'] = round(m.get('dano', 0) + int(r2.group(2)) / 100 * 0.3, 3); continue
            r = re.match(r'max(hp|sp) *- *(\d+) *%', q)
            if r: m['vidaPct' if r.group(1) == 'hp' else 'spPct'] = m.get('vidaPct' if r.group(1) == 'hp' else 'spPct', 0) - int(r.group(2)) / 100; continue
            if 'damage' not in q: continue
            n = re.search(r'(\d+) *%', q)
            if not n or re.search(r'(reduce|decrease|received|taken|from |variable|cast|critical|skill|bolt|heal|per |refine|status)', q): continue
            v = round(int(n.group(1)) / 100 * 0.6, 3)
            ws = re.findall(r'[a-z-]+', q); hit = False
            if re.search(r'against|to |on ', q):
                for w in ws:
                    if w in ELE and re.search(r'element|property|monster|enem', q): m['ele_' + ELE[w]] = round(m.get('ele_' + ELE[w], 0) + v, 3); hit = True
                    elif w in RAZ and re.search(r'race|monster|enem', q): m['raza_' + RAZ[w]] = round(m.get('raza_' + RAZ[w], 0) + v, 3); hit = True
                    elif w in TAM and re.search(r'size|monster|enem', q): m['tam_' + TAM[w]] = round(m.get('tam_' + TAM[w], 0) + v, 3); hit = True
            if not hit and re.match(r'(increases?|raises?) (melee |and |long[- ]?range[d]? |ranged |hit |physical |magic[a-z]* )+damage( with by| by)? *(additional )?\d+ *%$', q.replace('additional ', '')):
                m['dano'] = round(m.get('dano', 0) + int(n.group(1)) / 100 * 0.5, 3)
    return m
def txt(m):
    P = {'str': 'FUE', 'agi': 'AGI', 'vit': 'VIT', 'int': 'INT', 'dex': 'DES', 'luk': 'SUE', 'vidaMax': 'vida', 'spMax': 'SP', 'def': 'DEF', 'mdef': 'MDEF'}
    Q = {'spCoste': 'coste de SP', 'jefe': 'daño a jefes', 'vidaPct': 'vida máx.', 'spPct': 'SP máx.', 'aspd': 'vel. de ataque', 'crit': 'crítico', 'esquiva': 'esquiva', 'dano': 'daño'}
    l = []
    for k, v in m.items():
        if k in P: l.append(f'{v:+d} {P[k]}')
        elif k in Q: l.append(f'{v * 100:+.0f}% {Q[k]}')
        elif k.startswith('atk_'): l.append(f'{v * 100:+.0f}% daño de {NOM[k[4:]]}')
        elif k.startswith('res_'): l.append(f'{v * 100:+.0f}% resist. a {NOM[k[4:]]}')
        elif k.startswith('ele_'): l.append(f'{v * 100:+.0f}% daño a {NOM[k[4:]]}')
        elif k.startswith('raza_'): l.append(f'{v * 100:+.0f}% daño a {NOM[k[5:]]}')
        elif k.startswith('tam_'): l.append(f'{v * 100:+.0f}% daño a tamaño {NOM[k[4:]].lower()}')
    return ', '.join(l)
cartas, sinefecto = {}, 0
for i in range(1, len(bl), 2):
    k, b = int(bl[i]), bl[i + 1]; L = lineas(b)
    if not any(re.match(r'Type\s*:\s*Card', x) for x in L): continue
    nombre = campo(b, 'identifiedDisplayName').strip()
    if not nombre or 'costume = true' in b: continue
    lug = ' '.join(x for x in L if re.match(r'(Compounds? on|Equip|Location)\s*:', x, re.I)).lower()
    en = sorted({v for w, vs in EN.items() if re.search(r'\b' + w + r'\b', lug) for v in vs}) or None
    if not en: continue
    if 'accessory(' in lug.replace(' ', '') or 'accessory' in lug: pass
    m = estadisticas(L); m.update({a: b_ for a, b_ in extra(L).items()})
    for kk, tope in (('dano', 0.3), ('vidaPct', 0.4), ('spPct', 0.4), ('aspd', 0.15), ('crit', 0.15), ('esquiva', 0.12)):
        if kk in m: m[kk] = min(m[kk], tope)
    for a in list(m):
        if a.startswith(('ele_', 'raza_', 'tam_', 'atk_', 'res_')): m[a] = min(m[a], 0.25)
    m = {a: v for a, v in m.items() if v}
    if not any(v > 0 or k == 'spCoste' for k, v in m.items()): sinefecto += 1; continue
    nom = re.sub(r'\s*\bCard\b\s*', ' ', nombre).strip()
    cartas['c%d' % k] = {'nombre': 'Carta ' + nom, 'mods': m, 'desc': txt(m), 'en': en}
print('cartas', len(cartas), 'sin efecto interpretable', sinefecto)
# ---- botín: cada carta cae de monstruos de nivel parecido a su "poder"
mdb = yaml.safe_load(open(os.path.join(REC, 'rathena/mob_db.yml'), encoding='utf-8'))['Body']
mobs = {x['AegisName'].lower(): x for x in mdb}
datos = open(os.path.join(WWW, 'js/datos.js'), encoding='utf-8').read()
spr = sorted(set(re.findall(r"^  ([a-z0-9_]+): *\{ *nombre", datos[datos.index('const MONSTRUOS'):], re.M)) | set(re.findall(r"spr: '([a-z0-9_]+)'", datos)))
niv = {s: mobs[s].get('Level', 1) for s in spr if s in mobs and mobs[s].get('Level', 1) >= 10}
mvp = {s for s in niv if mobs[s].get('MvpDrops')}
def poder(m):
    return sum(abs(v) * (100 if isinstance(v, float) else 4) for v in m.values())
drops = collections.defaultdict(list)
for cid, c in sorted(cartas.items()):
    po = poder(c['mods']); L = max(10, min(95, round(10 + po * 1.3)))
    h = int(hashlib.md5(cid.encode()).hexdigest(), 16)
    cand = sorted([s for s in niv if abs(niv[s] - L) <= 12 and s not in mvp], key=lambda s: (abs(niv[s] - L), s)) or sorted(niv, key=lambda s: (abs(niv[s] - L), s))[:4]
    for s in dict.fromkeys([cand[(h >> (8 * i)) % len(cand)] for i in range(2)]): drops[s].append([cid, round(max(0.04, 0.3 - L * 0.0027), 3)])
    if po >= 25:
        mv = sorted(mvp, key=lambda s: (abs(niv[s] - L), s))[:5]
        if mv: drops[mv[h % len(mv)]].append([cid, 1.5])
with open(os.path.join(WWW, 'js/cartas-custom.js'), 'w', encoding='utf-8') as f:
    f.write('// GENERADO por tools/hacer_cartas_custom.py (iteminfo del servidor del dueño). No editar a mano.\n// Cartas de EQUIPO: solo se insertan en ranuras (no entran en las mejoras de la partida).\n')
    f.write('const CARTAS_EQ = ' + json.dumps(cartas, separators=(',', ':'), ensure_ascii=False) + ';\n')
    f.write('const DROPS_CARTAS = ' + json.dumps(drops, separators=(',', ':')) + ';\n')
print('monstruos con carta', len(drops), 'tipos', collections.Counter(k.split('_')[0] if '_' in k else 'base' for c in cartas.values() for k in c['mods']).most_common(12))
