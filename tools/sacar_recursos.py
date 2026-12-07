"""Fase R: saca del data.grf (y de la carpeta BGM) la materia prima de las fases B y C y la guarda en recursos/
(dentro del repo, fuera de la APK), para no volver a necesitar el .grf en esas fases.

  sacar_recursos.py <data.grf> <carpeta BGM> <rathena> <repo>

recursos/
  mapas/       prontera: .rsw/.gnd/.gat + modelos y texturas (lo que pide sacar_mapa.py)
  npc/         sprites .spr/.act de los NPCs de Prontera (rAthena pre-re) + Hollegren, estilista, maestros de clase
  ui/          basic_interface completo (ventanas originales) + login_interface
  item.zip     todos los íconos de ítems (유저인터페이스/item, ~10 800)
  lua/         datainfo del cliente (accname, accessoryid, iteminfo, npcidentity…; Lua 5.1 compilado)
  bgm/         música de Prontera (08.mp3, según mp3nametable.txt)
  rathena/     prontera_npcs.json (posición, dirección, nombre y sprite) y la base de datos pre-renewal usada
  FALTA.txt    lo que no se encontró
Las fases D y E (sombreros, escudos, efectos de MVP) se sacan en su momento: sus archivos pesan cientos de MB.
"""
import io, json, os, re, shutil, sys, zipfile
sys.path.insert(0, os.path.dirname(__file__))
from grf import indice, leer

GRF, BGM, RA, REPO = sys.argv[1:5]
OUT = os.path.join(REPO, 'recursos')
f, _, ents = indice(GRF)
falta = []

def sacar(ruta, dest):
    e = ents.get(ruta.lower())
    if not e: falta.append(ruta); return False
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, 'wb').write(leer(f, e)); return True

# --- Prontera (materia prima del mapa, igual que sacar_mapa.py) ---
os.system(f'python3 "{os.path.join(os.path.dirname(__file__), "sacar_mapa.py")}" "{GRF}" "{os.path.join(OUT, "mapas")}" prontera > /dev/null')

# --- NPCs: los de Prontera según rAthena pre-renewal + los nuestros ---
def jt_tabla():
    s = open(os.path.join(RA, 'src/map/npc.hpp'), encoding='latin1').read()
    a = s.index('enum e_job_types'); seg = s[s.index('{', a) + 1:s.index('};', a)]
    val, m2n, nombres = -1, {}, {}
    for l in seg.splitlines():
        l = l.split('//')[0].strip().rstrip(',')
        if not l or l.startswith('#'): continue
        if '=' in l:
            n, v = [x.strip() for x in l.split('=', 1)]
            try: val = int(v, 0)
            except ValueError: val = nombres.get(v, val + 1)
        else: n = l; val += 1
        nombres[n] = val
        if n.startswith('JT_'): m2n.setdefault(val, n[3:].lower())
    return m2n
def scripts_cargados():
    cargar = set()
    def conf(p):
        for l in open(os.path.join(RA, p), encoding='latin1'):
            m = re.match(r'(npc|import):\s*(\S+)', l.split('//')[0].strip())
            if not m: continue
            if m.group(1) == 'npc': cargar.add(m.group(2))
            elif os.path.exists(os.path.join(RA, m.group(2))): conf(m.group(2))
    conf('npc/pre-re/scripts_main.conf')
    return cargar
m2n = jt_tabla()
npcs, warps = [], []
rx = re.compile(r'^prontera,(\d+),(\d+),(\d+)\t(script|shop|cashshop|duplicate\([^)]*\)|warp|trader)\t([^\t]+)\t([^\t,{]+)')
for arch in sorted(scripts_cargados()):
    p = os.path.join(RA, arch)
    if not os.path.exists(p): continue
    for l in open(p, encoding='latin1'):
        m = rx.match(l)
        if not m: continue
        x, y, d, tipo, nombre, spr = m.groups()
        if tipo == 'warp':
            warps.append(dict(x=int(x), y=int(y), nombre=nombre, a=l.strip().split('\t')[-1])); continue
        spr = spr.strip(); spr = m2n.get(int(spr), '') if spr.isdigit() else spr.lower()
        if spr in ('hidden_npc', 'guild_flag', '4_npc_trap', ''): continue   # invisibles o de guerra de gremios
        npcs.append(dict(x=int(x), y=int(y), dir=int(d), tipo=tipo.split('(')[0], nombre=nombre.split('#')[0].split('::')[0].strip(), sprite=spr, script=arch))
PROPIOS = ['4_m_repair', '1_m_smith', '4_m_barber', '4_m_teleporter', '1_m_pastor', '1_m_merchant', '1_m_knightmaster', '2_m_thiefmaster', '2_f_magicmaster',
           '4_m_job_knight1', '4_m_job_knight2', '4_f_job_knight', '4_m_job_wizard', '4_m_job_hunter', '4_f_job_hunter', '4_m_job_assassin', '4_f_job_assassin',
           '4_m_job_blacksmith', '4_f_job_blacksmith', '4_f_kafra1']
for spr in sorted({n['sprite'] for n in npcs} | set(PROPIOS)):
    for ext in ('spr', 'act'): sacar(f'data/sprite/npc/{spr}.{ext}', os.path.join(OUT, 'npc', f'{spr}.{ext}'))
os.makedirs(os.path.join(OUT, 'rathena'), exist_ok=True)
json.dump(dict(fuente='rAthena pre-renewal (npc/pre-re/scripts_main.conf)', npcs=npcs, warps=warps),
          open(os.path.join(OUT, 'rathena', 'prontera_npcs.json'), 'w'), ensure_ascii=False, indent=1)
for yml in ('item_db_equip.yml', 'item_db_usable.yml', 'item_db_etc.yml', 'job_basepoints.yml', 'job_exp.yml', 'job_stats.yml', 'pet_db.yml', 'mob_db.yml'):
    src = os.path.join(RA, 'db/pre-re', yml)
    if os.path.exists(src): shutil.copy(src, os.path.join(OUT, 'rathena', yml))
    else: falta.append('rathena db/pre-re/' + yml)

# --- Interfaz: ventanas originales y login ---
n_ui = 0
for k, e in ents.items():
    for carpeta in ('유저인터페이스/basic_interface/', '유저인터페이스/login_interface/'):
        if carpeta in k and not k.endswith('thumbs.db'):
            dest = os.path.join(OUT, 'ui', carpeta.split('/')[1], k.split(carpeta)[1])
            os.makedirs(os.path.dirname(dest), exist_ok=True); open(dest, 'wb').write(leer(f, e)); n_ui += 1

# --- Íconos de ítems: un zip (son ~10 800 archivos chicos) ---
n_it, vistos = 0, set()
with zipfile.ZipFile(os.path.join(OUT, 'item.zip'), 'w', zipfile.ZIP_DEFLATED) as z:
    for k, e in ents.items():
        nombre = k.split('유저인터페이스/item/')[1] if '유저인터페이스/item/' in k else ''
        if nombre.endswith('.bmp') and nombre not in vistos:   # el .grf repite algunos con otra mayúscula
            vistos.add(nombre); z.writestr(nombre, leer(f, e)); n_it += 1

# --- Datos del cliente (Lua compilado): nombres de sombreros, ítems, NPCs ---
n_lua = 0
for k, e in ents.items():
    if k.startswith('data/luafiles514/lua files/datainfo/') and k.endswith('.lub'):
        dest = os.path.join(OUT, 'lua', 'datainfo', k.rsplit('/', 1)[1]); os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, 'wb').write(leer(f, e)); n_lua += 1
sacar('data/mp3nametable.txt', os.path.join(OUT, 'lua', 'mp3nametable.txt'))

# --- Música de Prontera ---
os.makedirs(os.path.join(OUT, 'bgm'), exist_ok=True)
if os.path.exists(os.path.join(BGM, '08.mp3')): shutil.copy(os.path.join(BGM, '08.mp3'), os.path.join(OUT, 'bgm', '08.mp3'))
else: falta.append('BGM/08.mp3')

open(os.path.join(OUT, 'FALTA.txt'), 'w').write('\n'.join(falta) + '\n')
print(f'NPCs de Prontera: {len(npcs)} ({len({n["sprite"] for n in npcs})} sprites) + {len(PROPIOS)} propios · portales: {len(warps)}')
print(f'interfaz: {n_ui} piezas · íconos de ítems: {n_it} · lua: {n_lua} · faltan: {len(falta)}')
