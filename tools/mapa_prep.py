"""Prepara un mapa de Ragnarok para renderizarlo: geometría del suelo y de cada objeto en coordenadas del mundo,
texturas en PNG y la cámara fija (vista de RO desde el sur, inclinada).

  mapa_prep.py <carpeta extraída del grf (con data/)> <mapa> <salida>
Salida: geo.bin (floats), geo.json (grupos por textura, objetos con su caja en pantalla), tex/<n>.png, gat.json
Coordenadas del mundo de RO: X este, Y hacia abajo, Z norte. Pantalla del juego: 1 px = 1 unidad del juego.
"""
import struct, sys, os, json, math
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from mapa import leer_rsw, cad

SRC, MAPA, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
D = os.path.join(SRC, 'data')
os.makedirs(os.path.join(OUT, 'tex'), exist_ok=True)

S = 3.84                 # px de pantalla por unidad de RO (1 celda de 5 unidades = 19.2 px, igual que los sprites)
ELEV = math.radians(45)  # inclinación de la cámara
SE, CE = math.sin(ELEV), math.cos(ELEV)

def pantalla(p):
    """p: (n,3) en coordenadas de RO -> (sx, sy, profundidad). Mayor profundidad = más lejos."""
    p = np.asarray(p, np.float64)
    return np.stack([p[:, 0] * S, (CE * p[:, 1] - SE * p[:, 2]) * S, SE * p[:, 1] + CE * p[:, 2]], 1)

# ---------------- Texturas ----------------
TEX, TEX_IDX = [], {}
# El .grf no respeta mayúsculas (BACKSIDE.bmp vs backside.bmp); en Linux sí importan: se busca sin distinguir
_RUTAS = {}
for _r, _ds, _fs in os.walk(os.path.join(D, 'texture')):
    for _f in _fs:
        _p = os.path.join(_r, _f)
        _RUTAS[os.path.relpath(_p, os.path.join(D, 'texture')).replace(os.sep, '/').lower()] = _p
def textura(nombre):
    k = nombre.lower()
    if k in TEX_IDX: return TEX_IDX[k]
    ruta = _RUTAS.get(k.replace('\\', '/'), os.path.join(D, 'texture', nombre))
    i = len(TEX)
    try:
        if k.endswith('backside.bmp'): raise FileNotFoundError('cara trasera de pared: invisible (en negro tapaba el mapa)')
        im = Image.open(ruta).convert('RGBA')
        a = np.asarray(im).copy()
        mag = (a[:, :, 0] > 240) & (a[:, :, 1] < 16) & (a[:, :, 2] > 240)   # el magenta es transparente en RO
        a[mag] = 0
        Image.fromarray(a).save(os.path.join(OUT, 'tex', f'{i}.png'))
    except Exception as e:
        print('falta textura', nombre, e)
        Image.new('RGBA', (8, 8), (255, 0, 255, 0)).save(os.path.join(OUT, 'tex', f'{i}.png'))
    TEX.append(nombre); TEX_IDX[k] = i
    return i

# Cada vértice: x y z  u v  lu lv  nx ny nz  (10 floats)
GRUPOS = {}   # (capa, textura) -> lista de arrays
def agregar(capa, tex, verts):
    GRUPOS.setdefault((capa, tex), []).append(np.asarray(verts, np.float32))

def normal_tri(a, b, c):
    n = np.cross(b - a, c - a)
    l = np.linalg.norm(n)
    n = n / l if l else np.array([0, -1, 0.0])
    return n

# ---------------- GND (suelo) ----------------
g = open(os.path.join(D, MAPA + '.gnd'), 'rb').read()
W, H, ZOOM, NT, LT = struct.unpack_from('<IIfII', g, 6)
p = 26
texs_gnd = [textura(cad(g[p + i * LT:p + (i + 1) * LT])) for i in range(NT)]; p += NT * LT
n_lm, lmx, lmy, lmc = struct.unpack_from('<IIII', g, p); p += 16
lms = np.frombuffer(g, np.uint8, n_lm * 256, p).reshape(n_lm, 256); p += n_lm * 256
n_sf, = struct.unpack_from('<I', g, p); p += 4
sf = [struct.unpack_from('<4f4fhH4B', g, p + i * 40) for i in range(n_sf)]; p += n_sf * 40
celdas = np.frombuffer(g, np.dtype([('h', '<f4', 4), ('t', '<i4', 3)]), W * H, p)

# Atlas de lightmaps (sombras horneadas + color): 8x8 cada uno
lw = int(math.ceil(math.sqrt(n_lm))); lh = int(math.ceil(n_lm / lw))
AW, AH = lw * 8, lh * 8
atlas = np.zeros((AH, AW, 4), np.uint8)
for i in range(n_lm):
    br = lms[i, :64].reshape(8, 8); col = lms[i, 64:].reshape(8, 8, 3) & 0xF0
    y0, x0 = (i // lw) * 8, (i % lw) * 8
    atlas[y0:y0 + 8, x0:x0 + 8, :3] = col; atlas[y0:y0 + 8, x0:x0 + 8, 3] = br
Image.fromarray(atlas, 'RGBA').save(os.path.join(OUT, 'lightmap.png'))
def lm_uv(i):
    u1 = ((i % lw) * 8 + 1) / AW; v1 = ((i // lw) * 8 + 1) / AH
    return u1, v1, u1 + 6 / AW, v1 + 6 / AH

def quad(capa, s, pts, uvs, lmuv, normales=None):
    """pts: 4 esquinas (a, b, c, d) en orden: a-b abajo, c-d arriba -> dos triángulos a,b,d y d,c,a"""
    u, v, tex, lmi = s[0:4], s[4:8], s[8], s[9]
    if tex < 0 or tex >= len(texs_gnd): return
    P = [np.array(q, np.float64) for q in pts]
    n = normal_tri(P[0], P[1], P[3])
    if n[1] > 0: n = -n   # que apunte hacia arriba (Y negativa)
    out = []
    for k in (0, 1, 3, 3, 2, 0):
        nk = normales[k] if normales is not None else n
        out.append([*P[k], u[uvs[k]], v[uvs[k]], *lmuv[k], *nk])   # V tal cual: voltearla revolvía la textura por celda (arena a cuadros, acantilados mezclados)
    agregar(capa, texs_gnd[tex], out)

hh = celdas['h'].reshape(H, W, 4).astype(np.float64)
# normal de cada celda (desde su cara superior), apuntando hacia arriba (Y negativa)
d1 = np.stack([np.full((H, W), ZOOM), hh[:, :, 3] - hh[:, :, 0], np.full((H, W), ZOOM)], -1)
d2 = np.stack([np.full((H, W), -ZOOM), hh[:, :, 2] - hh[:, :, 1], np.full((H, W), ZOOM)], -1)
nc = np.cross(d1, d2); nc[nc[:, :, 1] > 0] *= -1
nc /= np.linalg.norm(nc, axis=2, keepdims=True)
nv = np.zeros((H + 1, W + 1, 3))
for dy in (0, 1):
    for dx in (0, 1): nv[dy:dy + H, dx:dx + W] += nc
nv /= np.linalg.norm(nv, axis=2, keepdims=True)
for y in range(H):
    for x in range(W):
        c = celdas[x + y * W]; h = c['h']; top, front, right = c['t']
        X0, X1, Z0, Z1 = x * ZOOM, (x + 1) * ZOOM, y * ZOOM, (y + 1) * ZOOM
        if top >= 0:
            s = sf[top]; a, b, cc, dd = lm_uv(s[9])[0], lm_uv(s[9])[1], lm_uv(s[9])[2], lm_uv(s[9])[3]
            quad('suelo', s, [(X0, h[0], Z0), (X1, h[1], Z0), (X0, h[2], Z1), (X1, h[3], Z1)], [0, 1, 2, 3],
                 [(a, b), (cc, b), (a, dd), (cc, dd)], [nv[y, x], nv[y, x + 1], nv[y + 1, x], nv[y + 1, x + 1]])
        if front >= 0 and y + 1 < H:   # pared hacia el norte (entre esta celda y la de arriba)
            s = sf[front]; hb = celdas[x + (y + 1) * W]['h']; l = lm_uv(s[9])
            quad('suelo', s, [(X0, h[2], Z1), (X1, h[3], Z1), (X0, hb[0], Z1), (X1, hb[1], Z1)], [2, 3, 0, 1],
                 [(l[0], l[3]), (l[2], l[3]), (l[0], l[1]), (l[2], l[1])])
        if right >= 0 and x + 1 < W:   # pared hacia el este
            s = sf[right]; hb = celdas[(x + 1) + y * W]['h']; l = lm_uv(s[9])
            quad('suelo', s, [(X1, h[1], Z0), (X1, h[3], Z1), (X1, hb[0], Z0), (X1, hb[2], Z1)], [0, 1, 2, 3],
                 [(l[0], l[3]), (l[2], l[3]), (l[0], l[1]), (l[2], l[1])])

# ---------------- RSW (agua, luz, objetos) ----------------
rsw = leer_rsw(open(os.path.join(D, MAPA + '.rsw'), 'rb').read())
lon, lat = math.radians(rsw['luz']['lon']), math.radians(rsw['luz']['lat'])
luz_dir = [-math.cos(lon) * math.sin(lat), -math.cos(lat), math.sin(lon) * math.sin(lat)]

# Agua: un plano a la altura del agua, con su textura repetida cada 4 celdas
agua = rsw['agua']
tex_agua = textura('워터/water%d00.jpg' % agua['tipo'])
if agua['nivel']:
    av = []
    for y in range(0, H, 4):
        for x in range(0, W, 4):
            if (celdas['t'].reshape(H, W, 3)[y:y + 4, x:x + 4, 0] < 0).all(): continue   # sin suelo en el bloque: fuera del mapa, sin agua
            X0, X1, Z0, Z1 = x * ZOOM, min(W, x + 4) * ZOOM, y * ZOOM, min(H, y + 4) * ZOOM
            P = [(X0, agua['nivel'], Z0, 0, 0), (X1, agua['nivel'], Z0, 1, 0), (X1, agua['nivel'], Z1, 1, 1),
                 (X1, agua['nivel'], Z1, 1, 1), (X0, agua['nivel'], Z1, 0, 1), (X0, agua['nivel'], Z0, 0, 0)]
            av += [[q[0], q[1], q[2], q[3], q[4], 0, 0, 0, -1, 0] for q in P]
    agregar('agua', tex_agua, av)

# ---------------- RSM (modelos) ----------------
def rot_eje(ang, eje):
    eje = np.asarray(eje, np.float64); l = np.linalg.norm(eje)
    M = np.eye(4)
    if l < 1e-9: return M
    x, y, z = eje / l; c, s = math.cos(ang), math.sin(ang); t = 1 - c
    M[:3, :3] = [[t * x * x + c, t * x * y - s * z, t * x * z + s * y],
                 [t * x * y + s * z, t * y * y + c, t * y * z - s * x],
                 [t * x * z - s * y, t * y * z + s * x, t * z * z + c]]
    return M
def rot_quat(q):
    x, y, z, w = q; M = np.eye(4)
    M[:3, :3] = [[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                 [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                 [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]
    return M
def tras(v): M = np.eye(4); M[:3, 3] = v; return M
def esc(v): return np.diag([v[0], v[1], v[2], 1.0])
def aplicar(M, v): return (np.c_[v, np.ones(len(v))] @ M.T)[:, :3]

CACHE_RSM = {}
def leer_rsm(arch):
    if arch in CACHE_RSM: return CACHE_RSM[arch]
    d = open(os.path.join(D, 'model', arch), 'rb').read()
    ver = d[4] + d[5] / 10
    p = 6 + 8 + (1 if ver >= 1.4 else 0) + 16
    nt, = struct.unpack_from('<i', d, p); p += 4
    texs = [textura(cad(d[p + i * 40:p + (i + 1) * 40])) for i in range(nt)]; p += nt * 40
    principal = cad(d[p:p + 40]); p += 40
    nn, = struct.unpack_from('<i', d, p); p += 4
    nodos = []
    for _ in range(nn):
        nd = dict(nombre=cad(d[p:p + 40]), padre=cad(d[p + 40:p + 80])); p += 80
        k, = struct.unpack_from('<i', d, p); p += 4
        nd['tex'] = struct.unpack_from(f'<{k}i', d, p); p += 4 * k
        nd['m3'] = np.array(struct.unpack_from('<9f', d, p)).reshape(3, 3).T; p += 36   # guardada por columnas
        nd['off'] = struct.unpack_from('<3f', d, p); p += 12
        nd['pos'] = struct.unpack_from('<3f', d, p); p += 12
        nd['ang'], = struct.unpack_from('<f', d, p); p += 4
        nd['eje'] = struct.unpack_from('<3f', d, p); p += 12
        nd['esc'] = struct.unpack_from('<3f', d, p); p += 12
        k, = struct.unpack_from('<i', d, p); p += 4
        nd['v'] = np.array(struct.unpack_from(f'<{3 * k}f', d, p), np.float64).reshape(k, 3); p += 12 * k
        k, = struct.unpack_from('<i', d, p); p += 4
        tv = np.array(struct.unpack_from(f'<{3 * k}f', d, p) if ver >= 1.2 else [0] * 3 * k, np.float64)
        if ver >= 1.2: nd['tv'] = tv.reshape(k, 3)[:, 1:]; p += 12 * k
        else: nd['tv'] = np.array(struct.unpack_from(f'<{2 * k}f', d, p)).reshape(k, 2); p += 8 * k
        k, = struct.unpack_from('<i', d, p); p += 4
        caras = []
        for _ in range(k):
            v3 = struct.unpack_from('<3H', d, p); t3 = struct.unpack_from('<3H', d, p + 6); tid, = struct.unpack_from('<H', d, p + 12)
            sg, = struct.unpack_from('<i', d, p + 20) if ver >= 1.2 else (0,)
            caras.append((v3, t3, tid, sg)); p += 24 if ver >= 1.2 else 20
        nd['caras'] = caras
        if ver >= 1.5:
            k, = struct.unpack_from('<i', d, p); p += 4 + 20 * k
        k, = struct.unpack_from('<i', d, p); p += 4
        nd['rotk'] = [struct.unpack_from('<4f', d, p + 20 * i + 4) for i in range(k)]; p += 20 * k
        nodos.append(nd)
    solo = len(nodos) == 1
    hijos = {}
    for nd in nodos: hijos.setdefault(nd['padre'], []).append(nd)
    raiz = next((nd for nd in nodos if nd['nombre'] == principal), nodos[0])
    def calc(nd, Mp):
        M = Mp @ tras(nd['pos'])
        M = M @ (rot_quat(nd['rotk'][0]) if nd['rotk'] else rot_eje(nd['ang'], nd['eje']))
        M = M @ esc(nd['esc'])
        nd['M'] = M
        L = M @ (np.eye(4) if solo else tras(nd['off']))
        L4 = np.eye(4); L4[:3, :3] = nd['m3']
        nd['L'] = L @ L4
        for h in hijos.get(nd['nombre'], []):
            if h is not nd: calc(h, M)
    calc(raiz, np.eye(4))
    todos = np.vstack([aplicar(nd['L'], nd['v']) for nd in nodos if 'L' in nd and len(nd['v'])])
    mn, mx = todos.min(0), todos.max(0); centro = (mn + mx) / 2
    base = tras([-centro[0], -mx[1], -centro[2]])
    piezas = []
    for nd in nodos:
        if 'L' not in nd: continue
        piezas.append((base @ nd['L'], nd))
    CACHE_RSM[arch] = (piezas, texs)
    return CACHE_RSM[arch]

def triangulos_modelo(m):
    piezas, texs = leer_rsm(m['arch'])
    I = tras([m['pos'][0] + W * ZOOM / 2, m['pos'][1], m['pos'][2] + H * ZOOM / 2])
    I = I @ rot_eje(math.radians(m['rot'][2]), (0, 0, 1)) @ rot_eje(math.radians(m['rot'][0]), (1, 0, 0)) @ rot_eje(math.radians(m['rot'][1]), (0, 1, 0)) @ esc(m['esc'])
    por_tex = {}
    for F, nd in piezas:
        V = aplicar(I @ F, nd['v'])
        # normales suaves por grupo de suavizado
        acum = {}
        nf = []
        for v3, t3, tid, sg in nd['caras']:
            n = normal_tri(V[v3[0]], V[v3[1]], V[v3[2]]); nf.append(n)
            for vi in v3: acum[(vi, sg)] = acum.get((vi, sg), 0) + n
        for (v3, t3, tid, sg), n0 in zip(nd['caras'], nf):
            t = texs[nd['tex'][tid]] if tid < len(nd['tex']) and nd['tex'][tid] < len(texs) else None
            if t is None: continue
            for vi, ti in zip(v3, t3):
                n = acum[(vi, sg)]; l = np.linalg.norm(n); n = n / l if l else n0
                por_tex.setdefault(t, []).append([*V[vi], nd['tv'][ti][0], nd['tv'][ti][1], 0, 0, *n])
    return por_tex

# El puente de Izlude se pisa: va pegado al suelo. El resto (árboles, rocas, murallas) son objetos con profundidad.
def es_suelo(arch): return '다리' in arch

objetos = []
for i, m in enumerate(rsw['modelos']):
    try: pt = triangulos_modelo(m)
    except Exception as e: print('modelo con error', m['arch'], e); continue
    if not pt: continue
    if es_suelo(m['arch']):
        for t, v in pt.items(): agregar('suelo_obj', t, v)
        continue
    capa = f'obj{len(objetos)}'
    pts = []
    for t, v in pt.items(): agregar(capa, t, v); pts.append(np.asarray(v)[:, :3])
    sp = pantalla(np.vstack(pts))
    base = pantalla([[m['pos'][0] + W * ZOOM / 2, m['pos'][1], m['pos'][2] + H * ZOOM / 2]])[0]
    objetos.append(dict(capa=capa, arch=m['arch'], x0=float(sp[:, 0].min()), x1=float(sp[:, 0].max()),
                        y0=float(sp[:, 1].min()), y1=float(sp[:, 1].max()), bx=float(base[0]), by=float(base[1])))

# ---------------- Salida ----------------
todos = []
grupos = []
off = 0
for (capa, t), lst in GRUPOS.items():
    arr = np.vstack(lst).astype(np.float32)
    grupos.append(dict(capa=capa, tex=t, ini=off, n=len(arr)))
    todos.append(arr); off += len(arr)
geo = np.vstack(todos)
geo.tofile(os.path.join(OUT, 'geo.bin'))
sp = pantalla(geo[:, :3])
sfz = pantalla(np.array([[0, 0, 0], [W * ZOOM, 0, H * ZOOM]], np.float64))
info = dict(texturas=len(TEX), grupos=grupos, objetos=objetos, luz=dict(dir=luz_dir, dif=rsw['luz']['dif'], amb=rsw['luz']['amb'], op=rsw['luz']['op']),
            cam=dict(S=S, sen=SE, cos=CE), pant=dict(x0=float(sp[:, 0].min()), x1=float(sp[:, 0].max()), y0=float(sp[:, 1].min()), y1=float(sp[:, 1].max()),
            z0=float(sp[:, 2].min()), z1=float(sp[:, 2].max())), lm=[AW, AH])
json.dump(info, open(os.path.join(OUT, 'geo.json'), 'w'))

# ---------------- GAT (por dónde se camina), proyectado a la pantalla ----------------
a = open(os.path.join(D, MAPA + '.gat'), 'rb').read()
GW, GH = struct.unpack_from('<II', a, 6)
gat = np.frombuffer(a, np.dtype([('h', '<f4', 4), ('t', '<u4')]), GW * GH, 14)
json.dump(dict(w=GW, h=GH, tipo=gat['t'].astype(int).tolist(), alto=gat['h'].round(2).tolist()), open(os.path.join(OUT, 'gat.json'), 'w'))
print(f'{len(geo)//3} triángulos, {len(objetos)} objetos, {len(TEX)} texturas, pantalla {info["pant"]}')
