"""Convierte los sprites de Ragnarok (extraídos del data.grf) a hojas PNG + datos para el juego.

  hacer_sprites.py <carpeta extraída del grf> <carpeta www del juego>
Escribe www/assets/sprites/<id>.png y www/js/sprites-datos.js (window.SPRITES).
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from spr import leer_spr, leer_act, exportar

SRC, WWW = sys.argv[1], sys.argv[2]
SP = os.path.join(SRC, 'data/sprite')
OUT = os.path.join(WWW, 'assets/sprites'); os.makedirs(OUT, exist_ok=True)

# id del juego -> archivo en data/sprite/몬스터
MONSTRUOS = {
    'poring': 'poring', 'lunatic': 'lunatic', 'fabre': 'fabre', 'drops': 'drops', 'chonchon': 'chocho',
    'pupa': 'pupa', 'rocker': 'rocker', 'poporing': 'poporing', 'savage': 'savage_babe', 'wolf': 'wolf',
    'angeling': 'angeling', 'deviling': 'deviling', 'baphomet': 'baphomet',
    'halcon': '../이팩트/매',   # el halcón del Cazador (Blitz Beat)
    'kafra': '../npc/4_f_kafra1',   # la Kafra de la tienda
    'wilow': 'wilow',
    'spore': 'spore',
    'smokie': 'smokie',
    'horn': 'horn',
    'bigfoot': 'bigfoot',
    'elder_wilow': 'elder_wilow',
    'vagabond_wolf': 'vagabond_wolf',
    'moonlight': 'moonlight',
    'eddga': 'eddga',
    'thief_bug_larva': 'thief_bug_larva',
    'thief_bug': 'thief_bug',
    'thief_bug_female': 'thief_bug_female',
    'thief_bug_male': 'thief_bug_male',
    'farmiliar': 'farmiliar',
    'tarou': 'tarou',
    'plankton': 'plankton',
    'poison_spore': 'poison_spore',
    'golden_bug': 'golden_bug',
    'orc_baby': 'orc_baby',
    'orc_lady': 'orc_lady',
    'ork_warrior': 'ork_warrior',
    'orc_archer': 'orc_archer',
    'high_orc': 'high_orc',
    'orc_skeleton': 'orc_skeleton',
    'orc_zombie': 'orc_zombie',
    'orc_lord': 'orc_lord',
    'ork_hero': 'ork_hero',
    'desert_wolf_b': 'desert_wolf_b',
    'desert_wolf': 'desert_wolf',
    'hode': 'hode',
    'scorpion': 'scorpion',
    'sand_man': 'sand_man',
    'muka': 'muka',
    'frilldora': 'frilldora',
    'pecopeco': 'pecopeco',
    'condor': 'condor',
    'osiris': 'osiris',
    'phreeoni': 'phreeoni',
    'wraith': 'wraith',
    'ghoul': 'ghoul',
    'evil_druid': 'evil_druid',
    'raydric': 'raydric',
    'khalitzburg': 'khalitzburg',
    'mummy': 'mummy',
    'bloody_knight': 'bloody_knight',
    'dark_lord': 'dark_lord',
}
# clase -> nombre coreano del cuerpo (masculino)
CLASES = {'novice': '초보자', 'swordman': '검사', 'mage': '마법사', 'archer': '궁수',
          'acolyte': '성직자', 'thief': '도둑', 'merchant': '상인',
          'knight': '기사', 'wizard': '위저드', 'hunter': '헌터', 'priest': '프리스트', 'assassin': '어세신', 'blacksmith': '제철공',
          'lordknight': '로드나이트', 'highwizard': '하이위저드', 'sniper': '스나이퍼', 'highpriest': '하이프리',
          'assassincross': '어쌔신크로스', 'whitesmith': '화이트스미스'}
CABEZA = '2'   # peinado por defecto


def cargar(base):
    spr = leer_spr(open(base + '.spr', 'rb').read())
    acc, ev, ms = leer_act(open(base + '.act', 'rb').read())
    return spr, acc, ev, ms


def por_direccion(lista):
    return [lista[i:i + 8] for i in range(0, len(lista) // 8 * 8, 8)]


def sonidos(acc, ev):
    return [[[ev[c['evento']] if 0 <= c['evento'] < len(ev) and ev[c['evento']].endswith('.wav') else None for c in cuadros]
             for cuadros in dirs] for dirs in por_direccion(acc)]


datos = {}
for id_, arch in MONSTRUOS.items():
    spr, acc, ev, ms = cargar(os.path.join(SP, '몬스터', arch))
    partes = [[[[(c, spr, 0, 0)] for c in cuadros] for cuadros in dirs] for dirs in por_direccion(acc)]
    datos[id_] = exportar(partes, ms[::8][:len(partes)], sonidos(acc, ev), os.path.join(OUT, id_ + '.webp'))
    print(id_, len(datos[id_]['cuadros']), 'cuadros')

hspr, hacc, _, _ = cargar(os.path.join(SP, '인간족/머리통/남', CABEZA + '_남'))
for id_, kr in CLASES.items():
    spr, acc, ev, ms = cargar(os.path.join(SP, '인간족/몸통/남', kr + '_남'))
    partes = []
    for a, cuadros in enumerate(acc):
        fila = []
        hc = hacc[a] if a < len(hacc) else hacc[0]
        for i, c in enumerate(cuadros):
            h = hc[i % len(hc)] if hc else None
            pz = [(c, spr, 0, 0)]
            if h and c['anclas'] and h['anclas']:   # la cabeza se pega al cuerpo por su punto de anclaje
                pz.append((h, hspr, c['anclas'][0][0] - h['anclas'][0][0], c['anclas'][0][1] - h['anclas'][0][1]))
            fila.append(pz)
        partes.append(fila)
    partes = por_direccion(partes)
    datos[id_] = exportar(partes, ms[::8][:len(partes)], sonidos(acc, ev), os.path.join(OUT, id_ + '.webp'))
    print(id_, len(datos[id_]['cuadros']), 'cuadros')

with open(os.path.join(WWW, 'js/sprites-datos.js'), 'w', encoding='utf-8') as f:
    f.write("'use strict';\n// Generado por tools/hacer_sprites.py a partir del data.grf. No editar a mano.\nwindow.SPRITES = ")
    json.dump(datos, f, separators=(',', ':'), ensure_ascii=False)
    f.write(';\n')

# Sonidos que usan las animaciones (.wav originales)
import shutil
WAV = os.path.join(WWW, 'assets/wav'); os.makedirs(WAV, exist_ok=True)
usados = {s for d in datos.values() for a in d['sonidos'] for dr in a for s in dr if s}
for s in usados:
    src = os.path.join(SRC, 'data/wav', s)
    if os.path.exists(src): shutil.copy(src, os.path.join(WAV, s))
    else: print('falta sonido', s)
print(len(usados), 'sonidos')
