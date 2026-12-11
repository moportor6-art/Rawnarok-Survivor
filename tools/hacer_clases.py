#!/usr/bin/env python3
"""Clases nuevas (0.20/0.21): 2-2, trascendentes de las 2-2 y clases extra. Agrega a pj-datos.js, armas-datos.js y sprites-datos.js
sin regenerar lo existente: cuerpo ♂/♀ por capas + paletas de ropa, y un sprite de arma por tipo (según el ítem de rAthena que lleva ese sprite).

  hacer_clases.py <data.grf> <www> [carpeta_temporal]
"""
import sys, os, re, json, base64
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from grf import indice, leer
from spr import leer_spr_indices, leer_spr, leer_act, exportar_capa, exportar
GRF, WWW = sys.argv[1], sys.argv[2]
OUTPJ = os.path.join(WWW, 'assets/pj'); os.makedirs(OUTPJ, exist_ok=True)
f, _, ents = indice(GRF)
def tomar(ruta):
    e = ents.get(ruta.lower()); return leer(f, e) if e else None

# clase -> (cuerpo ♂, cuerpo ♀, carpeta de armas ♂, ♀, preferencia de arma para la vista previa)
C = {
 'crusader':  ('크루세이더', '크루세이더', '크루세이더', '크루세이더', ['1hSword', '1hSpear', '2hSpear']),
 'sage':      ('세이지', '세이지', '세이지', '세이지', ['Book', 'Staff']),
 'bard':      ('바드', '무희', '바드', '무희', ['Musical', 'Whip', 'Dagger']),
 'monk':      ('몽크', '몽크', '몽크', '몽크', ['Knuckle']),
 'rogue':     ('로그', '로그', '로그', '로그', ['Dagger']),
 'alchemist': ('연금술사', '연금술사', '연금술사', '연금술사', ['1hAxe', 'Mace']),
 'paladin':   ('팔라딘', '팔라딘', None, None, []),
 'professor': ('프로페서', '프로페서', None, None, []),
 'clown':     ('클라운', '집시', None, None, []),
 'champion':  ('챔피온', '챔피온', None, None, []),
 'stalker':   ('스토커', '스토커', None, None, []),
 'creator':   ('크리에이터', '크리에이터', None, None, []),
 'supernovice': ('슈퍼노비스', '슈퍼노비스', '슈퍼노비스', '슈퍼노비스', ['1hSword', 'Dagger']),
 'taekwon':   ('태권소년', '태권소년', None, None, []),
 'soullinker': ('소울링커', '소울링커', '소울링커', '소울링커', ['Staff', 'Dagger']),
 'ninja':     ('닌자', '닌자', '닌자', '닌자', ['Shuriken', 'Dagger']),
 'gunslinger': ('건너', '건너', '건너', '건너', ['Gun']),
 # 0.36: terceras clases (solo cuerpo; las armas usan las de su clase anterior)
 'runeknight': ('룬나이트', '룬나이트', None, None, []), 'royalguard': ('가드', '가드', None, None, []), 'ranger': ('레인져', '레인져', None, None, []),
 'warlock': ('워록', '워록', None, None, []), 'sorcerer': ('소서러', '소서러', None, None, []), 'archbishop': ('아크비숍', '아크비숍', None, None, []),
 'mechanic': ('미케닉', '미케닉', None, None, []), 'guillotine': ('길로틴크로스', '길로틴크로스', None, None, []), 'shadowchaser': ('쉐도우체이서', '쉐도우체이서', None, None, []),
 'minstrel': ('민스트럴', '원더러', None, None, []), 'sura': ('슈라', '슈라', None, None, []), 'genetic': ('제네릭', '제네릭', None, None, []),
}
if len(sys.argv) > 3 and sys.argv[3] != '-': C = {k: v for k, v in C.items() if k in sys.argv[3].split(',')}   # 0.36: solo estas clases
TIPOS_KR = {'단검': 'Dagger', '검': '1hSword', '양손검': '2hSword', '창': '1hSpear', '양손창': '2hSpear', '도끼': '1hAxe', '양손도끼': '2hAxe', '클럽': 'Mace',
            '롯드': 'Staff', '활': 'Bow', '책': 'Book', '악기': 'Musical', '채찍': 'Whip', '카타르_카타르': 'Katar', '수리검': 'Shuriken'}
PAL_KR = {'royalguard': '로얄가드', 'ranger': '레인저'}
GUN_ID = '13150'   # la pistola del Pistolero (único tipo)
SEXOS = {'m': '남', 'f': '여'}
# subtipo de cada ítem de rAthena (para saber qué tipo de arma es cada sprite con número)
t = open(os.path.join(WWW, 'js/items-datos.js'), encoding='utf-8').read()
ITEMS = json.loads(re.search(r'ITEMS_EQ\s*=\s*(\{.*?\});\s*\n', t, re.S).group(1))
SUB = {k: d.get('s') for k, d in ITEMS.items() if d.get('t') == 'arma'}
SUB['13150'] = 'Gun'

# datos actuales
rp = os.path.join(WWW, 'js/pj-datos.js'); tp = open(rp, encoding='utf-8').read(); i0 = tp.index('window.PJ = ') + 12
PJ = json.loads(tp[i0:].rstrip().rstrip(';'))
ra = os.path.join(WWW, 'js/armas-datos.js'); ta = open(ra, encoding='utf-8').read(); j0 = ta.index('window.PJ_ARM = ') + 16
ARM = json.loads(ta[j0:].rstrip().rstrip(';'))
def pal_de(lista):
    idx = {k: i for i, k in enumerate(lista)}
    def paleta(arr):
        k = base64.b64encode(np.asarray(arr, np.uint8)[:, :3].tobytes()).decode()
        if k not in idx: idx[k] = len(lista); lista.append(k)
        return idx[k]
    return paleta
pal_cuerpo, pal_arma = pal_de(PJ['paletas']), pal_de(ARM['paletas'])
def capa(raw_spr, raw_act, png, paleta):
    imgs, pal = leer_spr_indices(raw_spr); acc, ev, ms = leer_act(raw_act)
    d = exportar_capa(acc, imgs, ms, os.path.join(OUTPJ, png)); d['pal'] = paleta(pal); d['img'] = png
    return d
def pal_archivo(raw): return np.frombuffer(raw[:1024], np.uint8).reshape(256, 4)
B = 'data/sprite/인간족/'
for cl, (km, kf, wm, wf, pref) in C.items():
    for s, sk in SEXOS.items():
        kr = km if s == 'm' else kf
        if cl == 'taekwon': kr = '태권소년'
        sp, ac = tomar(f'{B}몸통/{sk}/{kr}_{sk}.spr'), tomar(f'{B}몸통/{sk}/{kr}_{sk}.act')
        if not sp or not ac: print('FALTA cuerpo', cl, s, kr); continue
        d = capa(sp, ac, f'cuerpo_{cl}_{s}.png', pal_cuerpo)
        d['ropa'] = []
        for n in range(1, 9):
            p = tomar(f'data/palette/몸/{kr}_{sk}_{n}.pal') or tomar(f'data/palette/몸/{PAL_KR.get(cl, kr)}_{sk}_{n}.pal')   # 0.51: Royal Guard y Ranger usan otro nombre en las paletas
            if p: d['ropa'].append(pal_cuerpo(pal_archivo(p)))
        PJ['cuerpo'][f'{cl}_{s}'] = d
        print(cl, s, kr, len(d['cuadros']), 'cuadros', len(d['ropa']), 'ropas')
        # armas
        carpeta = wm if s == 'm' else wf
        if not carpeta: continue
        hallados = {}
        base = f'data/sprite/인간족/{carpeta}/{carpeta}_{sk}_'
        for k in ents:
            if not k.startswith(base.lower()) or not k.endswith('.spr'): continue
            nombre = ents[k][0][len(base):-4]
            if '검광' in nombre: continue
            tipo = TIPOS_KR.get(nombre) or SUB.get(nombre)
            if cl == 'gunslinger': tipo = SUB.get(nombre)
            if not tipo or tipo in hallados: continue
            if cl == 'gunslinger' and nombre != GUN_ID: continue
            hallados[tipo] = nombre
        for tipo, nombre in hallados.items():
            a, c = tomar(base + nombre + '.spr'), tomar(base + nombre + '.act')
            if not a or not c: continue
            png = f'arm_{cl}_{tipo}_{s}.png'
            ARM['capas'][f'{cl}_{tipo}_{s}'] = capa(a, c, png, pal_arma)
        if 'Staff' in hallados: ARM['capas'][f'{cl}_2hStaff_{s}'] = ARM['capas'][f'{cl}_Staff_{s}']
        for t2 in ('Staff',):
            pass
        elegido = next((t for t in pref if t in hallados), next(iter(hallados), None))
        if elegido:   # el arma clásica de la vista previa usa la tabla de paletas del cuerpo (PJ), no la de armas
            o = dict(ARM['capas'][f'{cl}_{elegido}_{s}']); b64 = ARM['paletas'][o['pal']]
            if b64 not in PJ['paletas']: PJ['paletas'].append(b64)
            o['pal'] = PJ['paletas'].index(b64); PJ['arma'][f'{cl}_{s}'] = o
        print('   armas', s, sorted(hallados), '→', elegido)
# las armas clásicas viven en el paleta de armas (otra tabla): se marca para que el cliente sume el desplazamiento
open(rp, 'w', encoding='utf-8').write(tp[:i0] + json.dumps(PJ, separators=(',', ':')) + ';\n')
open(ra, 'w', encoding='utf-8').write(ta[:j0] + json.dumps(ARM, separators=(',', ':')) + ';\n')
print('pj-datos y armas-datos actualizados;', len(PJ['paletas']), 'paletas de cuerpo,', len(ARM['paletas']), 'de arma')

# sprites armados (respaldo y miniaturas): cuerpo ♂ + cabeza 2, como las otras clases
from spr import leer_spr as _ls
rs = os.path.join(WWW, 'js/sprites-datos.js'); ts = open(rs, encoding='utf-8').read(); k0 = ts.index('window.SPRITES = ') + 17
SPRD = json.loads(ts[k0:].rstrip().rstrip(';'))
OUTS = os.path.join(WWW, 'assets/sprites')
hs, ha = tomar(B + '머리통/남/2_남.spr'), tomar(B + '머리통/남/2_남.act')
hspr, hacc, _, _ = _ls(hs), *leer_act(ha)[0:1], None, None
hspr = _ls(hs); hacc = leer_act(ha)[0]
pd = lambda l: [l[i:i + 8] for i in range(0, len(l) // 8 * 8, 8)]
for cl, (km, kf, *_r) in C.items():
    sp, ac = tomar(f'{B}몸통/남/{km}_남.spr'), tomar(f'{B}몸통/남/{km}_남.act')
    if not sp: continue
    spr = _ls(sp); acc, ev, ms = leer_act(ac)
    partes = []
    for a, cuadros in enumerate(acc):
        fila = []; hc = hacc[a] if a < len(hacc) else hacc[0]
        for i, c in enumerate(cuadros):
            h = hc[i % len(hc)] if hc else None; pz = [(c, spr, 0, 0)]
            if h and c['anclas'] and h['anclas']: pz.append((h, hspr, c['anclas'][0][0] - h['anclas'][0][0], c['anclas'][0][1] - h['anclas'][0][1]))
            fila.append(pz)
        partes.append(fila)
    partes = pd(partes)
    son = [[[ev[c['evento']] if 0 <= c['evento'] < len(ev) and ev[c['evento']].endswith('.wav') else None for c in cu] for cu in dirs] for dirs in pd(acc)]
    SPRD[cl] = exportar(partes, ms[::8][:len(partes)], son, os.path.join(OUTS, cl + '.webp'))
open(rs, 'w', encoding='utf-8').write(ts[:k0] + json.dumps(SPRD, separators=(',', ':'), ensure_ascii=False) + ';\n')
print('sprites armados listos')
