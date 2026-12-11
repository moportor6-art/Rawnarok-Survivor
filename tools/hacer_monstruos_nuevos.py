"""0.23: agrega monstruos nuevos a sprites-datos.js sin regenerar los demás (mismo formato que hacer_sprites.py).
  hacer_monstruos_nuevos.py <data.grf> <carpeta www>"""
import json, os, sys, io
sys.path.insert(0, os.path.dirname(__file__))
from grf import indice, leer
from spr import leer_spr, leer_act, exportar
GRF, WWW = sys.argv[1], sys.argv[2]
NUEVOS = ['matyr', 'drainliar', 'requiem', 'isis', 'anubis', 'pharaoh',
          'skeleton', 'zombie', 'munak', 'zombie_prisoner', 'skel_prisoner', 'nine_tail',
          'golem', 'whisper', 'giearth', 'geographer', 'stem_worm', 'marc', 'dracula', 'doppelganger',
          'kukre', 'cornutus', 'strouf', 'merman', 'pasana', 'drake']
# 0.24: homúnculos (carpeta homun/): id del juego -> ruta sin extensión
HOMUN = {'h_lif': 'homun/lif', 'h_amistr': 'homun/amistr', 'h_filir': 'homun/filir', 'h_vanilmirth': 'homun/vanilmirth'}
# 0.46: arqueros y magos de RO (`... arq`)
ARQ = ['goblin_archer', 'kobold_archer', 'raydric_archer', 'wootan_shooter', 'stone_shooter', 'gargoyle', 'penomena', 'evil_cloud_hermit', 'dark_priest']
if len(sys.argv) > 3 and sys.argv[3] == 'homun': NUEVOS = []
ARQ2 = ['mandragora', 'hydra', 'rotar_zairo', 'cruiser', 'mole', 'megalith', 'antique_firelock', 'live_peach_tree', 'parasite', 'drosera', 'kavac', 'gazeti', 'beholder', 'seeker', 'nepenthes', 'ragged_zombie']   # 0.47: el resto de los de rango de rAthena
if len(sys.argv) > 3 and sys.argv[3] == 'arq': NUEVOS = ARQ
if len(sys.argv) > 3 and sys.argv[3] == 'arq2': NUEVOS = ARQ2
MINI = ['violy', 'dimik', 'mavka']   # 0.51: minijefes que faltaban
if len(sys.argv) > 3 and sys.argv[3] == 'mini': NUEVOS = MINI
f, _, ents = indice(GRF)
pd = lambda l: [l[i:i + 8] for i in range(0, len(l) // 8 * 8, 8)]
p = os.path.join(WWW, 'js/sprites-datos.js'); t = open(p, encoding='utf-8').read()
i = t.index('window.SPRITES = ') + len('window.SPRITES = '); datos = json.loads(t[i:].rstrip().rstrip(';'))
WAV = os.path.join(WWW, 'assets/wav'); os.makedirs(WAV, exist_ok=True)
RUTAS = {n: f'몬스터/{n}' for n in NUEVOS}
if len(sys.argv) > 3 and sys.argv[3] == 'homun': RUTAS = dict(HOMUN)
for n, ruta in RUTAS.items():
    es, ea = ents.get(f'data/sprite/{ruta}.spr'), ents.get(f'data/sprite/{ruta}.act')
    if not es or not ea: print('FALTA', n); continue
    spr = leer_spr(leer(f, es)); acc, ev, ms = leer_act(leer(f, ea))
    partes = [[[[(c, spr, 0, 0)] for c in cuadros] for cuadros in dirs] for dirs in pd(acc)]
    son = [[[ev[c['evento']] if 0 <= c['evento'] < len(ev) and ev[c['evento']].endswith('.wav') else None for c in cuadros] for cuadros in dirs] for dirs in pd(acc)]
    datos[n] = exportar(partes, ms[::8][:len(partes)], son, os.path.join(WWW, 'assets/sprites', n + '.webp'))
    for s in {s for a in son for d in a for s in d if s}:
        e = ents.get('data/wav/' + s.lower())
        if e and not os.path.exists(os.path.join(WAV, s)): open(os.path.join(WAV, s), 'wb').write(leer(f, e))
    print(n, len(datos[n]['cuadros']), 'cuadros;', len(partes), 'acciones')
open(p, 'w', encoding='utf-8').write(t[:i] + json.dumps(datos, separators=(',', ':'), ensure_ascii=False) + ';\n')
