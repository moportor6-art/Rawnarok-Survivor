#!/usr/bin/env python3
"""0.10.4 · piezas originales de la Navegación de RO -> assets/ui/navegacion/*.png
Uso: python3 tools/hacer_navegacion.py <carpeta_con_data/texture> <www>
Las flechas navi_grid1_0..7 (S, SO, O, NO, N, NE, E, SE), los anillos location1-4 y los íconos salen de
data/texture/유저인터페이스/navigation_interface3 del data.grf (sacados con grf.py)."""
import os, sys
from PIL import Image
raiz, www = sys.argv[1], sys.argv[2]
base = os.path.join(raiz, 'data/texture/유저인터페이스')
sal = os.path.join(www, 'assets/ui/navegacion'); os.makedirs(sal, exist_ok=True)
def cargar(p):
    im = Image.open(p).convert('RGBA')
    if p.endswith('.bmp'):
        px = im.load()
        for y in range(im.height):
            for x in range(im.width):
                r, g, b, a = px[x, y]
                if r > 240 and g < 20 and b > 240: px[x, y] = (0, 0, 0, 0)
    return im
n = 0
def sacar(rel, nombre):
    global n
    cargar(os.path.join(base, rel)).save(os.path.join(sal, nombre + '.png')); n += 1
for d in range(8): sacar(f'navigation_interface3/navi_grid1_{d}.tga', f'flecha{d}')
for i in range(1, 5): sacar(f'navigation_interface3/location{i}.tga', f'anillo{i}')
for nom in ('ico_destination', 'ico_location', 'icon_list_npc', 'icon_list_map', 'icon_list_mob', 'icon_list_target', 'icon_list_start'):
    sacar(f'navigation_interface3/{nom}.bmp', nom)
for nom in ('player_1', 'party', 'guild', 'boss_1', 'i_object_1'): sacar(f'minimap/{nom}.bmp', 'mini_' + nom)
print(n, 'piezas ->', sal)
