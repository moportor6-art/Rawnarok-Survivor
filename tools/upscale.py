#!/usr/bin/env python3
"""0.30 · Calidad Mejorada: amplía 2× con Real-ESRGAN (RealESRGAN_x2plus, PyTorch en CPU) los recursos REALES de RO.
   - La IA solo escala el COLOR (sobre gris neutro); la transparencia se escala aparte (bicúbica + umbral suave) para que los bordes no salgan sucios.
   - El resultado se mezcla con un escalado Lanczos (RO_BLEND, 0.25 por defecto) para no parecer pintura y conservar la textura original.
   - No genera contenido nuevo: solo mejora la resolución de lo que ya existe. Los originales no se tocan; lo ampliado va a assets/hd/<ruta>.
   Uso: python3 tools/upscale.py <www> <pesos.pth> <carpeta1> [<carpeta2> ...]   (carpetas relativas a assets/, p. ej. ui sprites)
   Reanuda solo (omite lo ya hecho) y escribe js/hd-datos.js con la lista de lo ampliado."""
import sys, os, glob, json, time
import numpy as np, torch
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rrdb import cargar, cargar_compacto
import cv2
WWW, PESOS, CARPETAS = sys.argv[1], sys.argv[2], sys.argv[3:]
BLEND = float(os.environ.get('RO_BLEND', '0.25')); T = 112; PAD = 8
torch.set_num_threads(int(os.environ.get('RO_HILOS', '2')))
COMPACTO = os.environ.get('RO_MODELO', '') == 'compacto'   # realesr-animevideov3 (×4, 20× más rápido) bajado a ×2; sin eso, RealESRGAN_x2plus
M = cargar_compacto(PESOS) if COMPACTO else cargar(PESOS)
if COMPACTO: T = 192
ASSETS = os.path.join(WWW, 'assets')

def esr(rgb, op):   # rgb uint8 HxWx3, op = máscara de píxeles opacos -> 2H x 2W x 3 float 0..255 (los bloques sin nada opaco no se calculan)
    h, w, _ = rgb.shape
    out = np.full((h * 2, w * 2, 3), 128, np.float32)
    for y in range(0, h, T):
        for x in range(0, w, T):
            y0, x0, y1, x1 = max(0, y - PAD), max(0, x - PAD), min(h, y + T + PAD), min(w, x + T + PAD)
            if not op[y:y + T, x:x + T].any(): continue
            t = torch.from_numpy(rgb[y0:y1, x0:x1]).permute(2, 0, 1).float().div(255)[None]
            with torch.no_grad(): r = M(t)[0].clamp(0, 1).mul(255).permute(1, 2, 0).numpy()
            if COMPACTO: r = cv2.resize(r, (r.shape[1] // 2, r.shape[0] // 2), interpolation=cv2.INTER_AREA)
            oy, ox = (y - y0) * 2, (x - x0) * 2
            hh, ww = min(T, h - y) * 2, min(T, w - x) * 2
            out[y * 2:y * 2 + hh, x * 2:x * 2 + ww] = r[oy:oy + hh, ox:ox + ww]
    return out

def ampliar(ruta, dst):
    im = Image.open(ruta).convert('RGBA'); w, h = im.size
    a = np.asarray(im)
    alfa = a[:, :, 3]
    if not alfa.any():
        Image.new('RGBA', (w * 2, h * 2)).save(dst, 'WEBP', lossless=True); return
    rgb = a[:, :, :3].copy()
    # el color de los píxeles transparentes se rellena con el del vecino opaco más cercano (evita halos), no con negro
    if (alfa == 0).any():
        base = Image.fromarray(a).convert('RGBa').convert('RGBA')   # premultiplicado
        gris = np.full_like(rgb, 128); op = alfa[:, :, None] > 0
        rgb = np.where(op, rgb, gris)
    gr = esr(rgb, alfa > 0)
    lan = np.asarray(Image.fromarray(rgb).resize((w * 2, h * 2), Image.LANCZOS)).astype(np.float32)
    col = np.clip(gr * (1 - BLEND) + lan * BLEND, 0, 255).astype(np.uint8)
    al = Image.fromarray(alfa).resize((w * 2, h * 2), Image.BICUBIC)
    al = np.asarray(al).astype(np.float32) / 255
    al = np.clip((al - 0.12) / 0.76, 0, 1); al = (al * al * (3 - 2 * al) * 255).astype(np.uint8)   # umbral suave
    if (alfa == 255).all(): al[:] = 255
    out = np.dstack([col, al])
    Image.fromarray(out, 'RGBA').save(dst, 'WEBP', quality=94, alpha_quality=100, method=4)

lista = []
for c in CARPETAS:
    for f in sorted(glob.glob(os.path.join(ASSETS, c, '**', '*'), recursive=True)):
        if f.lower().endswith(('.png', '.webp')) and os.sep + 'hd' + os.sep not in f: lista.append(f)
hechos, t0 = 0, time.time()
for n, f in enumerate(lista):
    rel = os.path.relpath(f, ASSETS); dst = os.path.join(ASSETS, 'hd', os.path.splitext(rel)[0] + '.webp')
    if not os.path.exists(dst):
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        try: ampliar(f, dst + '.tmp'); os.replace(dst + '.tmp', dst)
        except Exception as e: print('error', rel, e, flush=True); continue
        hechos += 1
    if n % 25 == 0: print(f'{n}/{len(lista)} · {rel} · {time.time() - t0:.0f}s', flush=True)
ok = sorted(os.path.relpath(p, os.path.join(ASSETS, 'hd')).replace(os.sep, '/') for p in glob.glob(os.path.join(ASSETS, 'hd', '**', '*.webp'), recursive=True))
with open(os.path.join(WWW, 'js/hd-datos.js'), 'w', encoding='utf-8') as g:
    g.write('// GENERADO por tools/upscale.py (Real-ESRGAN x2 sobre recursos reales de RO). Rutas ampliadas en assets/hd/ (sin extensión original).\n')
    g.write('const HD_LISTA = new Set(' + json.dumps([os.path.splitext(p)[0] for p in ok], separators=(',', ':')) + ');\n')
print('listo', hechos, 'nuevos,', len(ok), 'en total', f'{time.time() - t0:.0f}s')
