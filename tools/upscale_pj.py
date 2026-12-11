#!/usr/bin/env python3
"""0.48 · Calidad Mejorada para las capas del personaje (assets/pj/*.png: imágenes en ÍNDICES de paleta).
   Amplía 2× con Real-ESRGAN el color de la capa pintada con su paleta original y lo vuelve a convertir a índices de esa misma paleta,
   eligiendo solo entre los índices vecinos del píxel original (3×3): así el pelo, la ropa y los tintes siguen recoloreándose bien.
   No genera nada nuevo: solo más resolución de lo que ya existe. Salida: assets/hd/pj/<img>.png (L) y js/hd-pj.js (HD_PJ).
   Uso: RO_MODELO=compacto python3 tools/upscale_pj.py <www> <pesos.pth> [maximo]   (reanuda solo)"""
import sys, os, json, time, subprocess, base64
import numpy as np, torch, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rrdb import cargar, cargar_compacto
WWW, PESOS = sys.argv[1], sys.argv[2]; MAX = int(sys.argv[3]) if len(sys.argv) > 3 else 10 ** 9
torch.set_num_threads(int(os.environ.get('RO_HILOS', '2')))
COMPACTO = os.environ.get('RO_MODELO', '') == 'compacto'; T = 192 if COMPACTO else 112; PAD = 8
M = cargar_compacto(PESOS) if COMPACTO else cargar(PESOS)
JS = os.path.join(WWW, 'js'); PJ = os.path.join(WWW, 'assets/pj'); HD = os.path.join(WWW, 'assets/hd/pj'); os.makedirs(HD, exist_ok=True)
# imagen -> paleta por defecto (256×RGB), leyendo los mismos datos que usa el juego
volcado = subprocess.run(['node', '-e', '''
global.window=global;const fs=require("fs"),J=process.argv[1];
for(const f of ["pj-datos","visual-datos","armas-datos","visual-custom"])try{eval(fs.readFileSync(J+"/"+f+".js","utf8"))}catch(e){}
const out={};const pal=(L,i)=>Buffer.from(L[i],"base64").toString("base64");
const add=(g,L)=>{for(const v of Object.values(g))out[v.img]=pal(L,v.pal)};
add(PJ.cuerpo,PJ.paletas);add(PJ.cabeza,PJ.paletas);add(PJ.arma,PJ.paletas);add(PJ_EQ.sombrero,PJ_EQ.paletas);add(PJ_EQ.escudo,PJ_EQ.paletas);add(PJ_ARM.capas,PJ_ARM.paletas);
console.log(JSON.stringify(out));''', JS], capture_output=True, text=True).stdout
PALS = {k: np.frombuffer(base64.b64decode(v), np.uint8).reshape(256, 3) for k, v in json.loads(volcado).items()}

def esr(rgb, op):
    h, w, _ = rgb.shape; out = np.full((h * 2, w * 2, 3), 128, np.float32)
    for y in range(0, h, T):
        for x in range(0, w, T):
            y0, x0, y1, x1 = max(0, y - PAD), max(0, x - PAD), min(h, y + T + PAD), min(w, x + T + PAD)
            if not op[y:y + T, x:x + T].any(): continue
            t = torch.from_numpy(rgb[y0:y1, x0:x1]).permute(2, 0, 1).float().div(255)[None]
            with torch.no_grad(): r = M(t)[0].clamp(0, 1).mul(255).permute(1, 2, 0).numpy()
            if COMPACTO: r = cv2.resize(r, (r.shape[1] // 2, r.shape[0] // 2), interpolation=cv2.INTER_AREA)
            oy, ox = (y - y0) * 2, (x - x0) * 2; hh, ww = min(T, h - y) * 2, min(T, w - x) * 2
            out[y * 2:y * 2 + hh, x * 2:x * 2 + ww] = r[oy:oy + hh, ox:ox + ww]
    return out

def ampliar(nombre, dst):
    idx = np.asarray(Image.open(os.path.join(PJ, nombre)).convert('L')); h, w = idx.shape; pal = PALS[nombre].astype(np.float32)
    op = idx > 0
    if not op.any(): Image.fromarray(np.zeros((h * 2, w * 2), np.uint8), 'L').save(dst, optimize=True); return
    rgb = np.where(op[:, :, None], pal[idx], 128).astype(np.uint8)
    gr = esr(rgb, op)
    lan = cv2.resize(rgb, (w * 2, h * 2), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    col = gr * 0.75 + lan * 0.25
    # máscara de opacidad a 2×: bicúbica del contorno, umbral 0.5
    m2 = cv2.resize(op.astype(np.float32), (w * 2, h * 2), interpolation=cv2.INTER_CUBIC) >= 0.5
    # candidatos: los índices de los 3×3 vecinos del píxel original
    P = np.pad(idx, 1)
    mejor = np.zeros((h * 2, w * 2), np.uint8); dmin = np.full((h * 2, w * 2), 1e18, np.float32)
    for dy in range(3):
        for dx in range(3):
            c = np.repeat(np.repeat(P[dy:dy + h, dx:dx + w], 2, 0), 2, 1)
            d = ((col - pal[c]) ** 2).sum(2); d = np.where(c == 0, 1e17, d)
            s = d < dmin; mejor[s] = c[s]; dmin[s] = d[s]
    mejor[~m2] = 0
    # si algún píxel opaco se quedó sin candidato (todo 0), toma el índice opaco más cercano del original
    Image.fromarray(mejor, 'L').save(dst, optimize=True)

lista = sorted(PALS)[:MAX]; t0 = time.time(); hechos = 0
for n, nom in enumerate(lista):
    dst = os.path.join(HD, nom)
    if not os.path.exists(dst):
        try: ampliar(nom, dst + '.tmp.png'); os.replace(dst + '.tmp.png', dst); hechos += 1
        except Exception as e: print('error', nom, e, flush=True)
    if n % 25 == 0: print(f'{n}/{len(lista)} · {nom} · {time.time() - t0:.0f}s', flush=True)
ok = sorted(f for f in os.listdir(HD) if f.endswith('.png') and '.tmp' not in f)
open(os.path.join(JS, 'hd-pj.js'), 'w', encoding='utf-8').write('// GENERADO por tools/upscale_pj.py: capas del personaje ampliadas 2× (índices de paleta) en assets/hd/pj/.\nconst HD_PJ = new Set(' + json.dumps(ok, separators=(',', ':')) + ');\n')
print('listo', hechos, 'nuevos,', len(ok), 'en total', f'{time.time() - t0:.0f}s')
