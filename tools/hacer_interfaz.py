"""Saca del data.grf la interfaz original de RO para el juego: íconos de habilidades e ítems, ilustraciones de cartas y piezas de ventanas.

  hacer_interfaz.py <data.grf> <www>
Escribe www/assets/ui/... (el magenta de RO se vuelve transparente).
"""
import io, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from grf import indice, leer

GRF, WWW = sys.argv[1], sys.argv[2]
U = 'data/texture/유저인터페이스/'
OUT = os.path.join(WWW, 'assets/ui');
for d in ('hab', 'cartas', 'items'): os.makedirs(os.path.join(OUT, d), exist_ok=True)
f, _, ents = indice(GRF)

def img(ruta):
    e = ents.get(ruta.lower())
    if not e: raise FileNotFoundError(ruta)
    im = Image.open(io.BytesIO(leer(f, e))).convert('RGBA')
    a = np.asarray(im).copy()
    a[(a[:, :, 0] > 240) & (a[:, :, 1] < 16) & (a[:, :, 2] > 240)] = 0
    return Image.fromarray(a)

HABS = dict(golpe='nv_basic', primeros='nv_firstaid', bash='sm_bash', magnum='sm_magnum', maestria='sm_sword',
            firebolt='mg_firebolt', coldbolt='mg_coldbolt', firewall='mg_firewall', doble='ac_double', lluvia='ac_shower',
            carga='ac_chargearrow', luz='al_holylight', heal='al_heal', ruwach='al_ruwach', envenenar='tf_poison',
            doblegolpe='tf_double', piedra='tf_throwstone', mammonite='mc_mammonite', carro='mc_cartrevolution', descuento='mc_discount',
            bowling='kn_bowlingbash', brandish='kn_brandishspear', quicken='kn_twohandquicken', stormgust='wz_stormgust', meteor='wz_meteor',
            vermilion='wz_vermilion', blitz='ht_blitzbeat', landmine='ht_landmine', claymore='ht_claymoretrap', magnus='pr_magnus',
            sanctuary='pr_sanctuary', kyrie='pr_kyrie', sonic='as_sonicblow', venomdust='as_venomdust', katar='as_katar',
            hammerfall='bs_hammerfall', adrenaline='bs_adrenaline', maximize='bs_maximize',
            crossimpact='gc_crossimpact', rollingcutter='gc_rollingcutter',   # 0.17.0
            # pasivas de la 0.11.4
            recuperacion='sm_recovery', srecovery='mg_srecovery', owl='ac_owl', vulture='ac_vulture', demonbane='al_demonbane', divine='al_dp', overcharge='mc_overcharge')
for k, v in HABS.items(): img(U + f'item/{v}.bmp').save(os.path.join(OUT, 'hab', k + '.png'))

CARTAS = dict(poring='포링카드', fabre='파브르카드', lunatic='루나틱카드', andre='ill_andre_card', hydra='히드라카드',
              chonchon='촌촌카드', pupa='푸파카드', whisper='위스퍼카드', drops='드롭프스카드', rocker='로커카드',
              zerom='제롬카드', mantis='맨티스카드', marc='마르크카드', smokie='스모키카드')
for k, v in CARTAS.items():
    im = img(U + f'cardbmp/{v}.bmp').convert('RGB')
    im.thumbnail((180, 260), Image.LANCZOS)
    im.save(os.path.join(OUT, 'cartas', k + '.webp'), quality=85)

ITEMS = dict(jellopy='젤로피', pocion='빨간포션', caja='오래된파란상자', carta='이름없는카드')
for k, v in ITEMS.items(): img(U + f'item/{v}.bmp').save(os.path.join(OUT, 'items', k + '.png'))

# Piezas de ventana: se unen las de 3 partes (izq/medio/der) para usarlas con border-image
B = U + 'basic_interface/'
def tres(nombre, sal):
    partes = [img(B + f'{nombre}_{p}.bmp') for p in ('left', 'mid', 'right')]
    w = sum(p.width for p in partes); h = max(p.height for p in partes)
    o = Image.new('RGBA', (w, h)); x = 0
    for p in partes: o.paste(p, (x, 0)); x += p.width
    o.save(os.path.join(OUT, sal + '.png')); print(sal, [p.width for p in partes], h)
tres('titlebar', 'titulo'); tres('btn_out', 'boton'); tres('btn_press', 'boton_on')
tres('gze_bg', 'barra_fondo'); tres('gzeblue', 'barra_azul'); tres('gzered', 'barra_roja')
for n in ('shortcut_bg', 'statwin_bg', 'basewin_mini'): img(B + n + '.bmp').save(os.path.join(OUT, n + '.png'))
# Minimapas oficiales de cada mundo (para elegir mapa)
os.makedirs(os.path.join(OUT, 'minimapas'), exist_ok=True)
for m in ('prt_fild08', 'prt_sewb4', 'pay_fild08', 'gef_fild10', 'moc_fild17', 'glast_01', 'geffen', 'payon', 'morocc', 'alberta', 'moc_pryd01', 'pay_dun00', 'gef_dun00', 'cmd_fild01', 'payg_cas01'):
    im = img(U + f'map/{m}.bmp').convert('RGB'); im.thumbnail((160, 160), Image.LANCZOS)
    im.save(os.path.join(OUT, 'minimapas', m + '.webp'), quality=82)
# La Kafra (ilustración original) para la tienda
im = img(U + 'illust/kafra_01.bmp'); im.save(os.path.join(OUT, 'kafra.png'))
print('listo')
