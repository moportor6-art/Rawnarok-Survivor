"""Íconos de habilidades y sonidos de las clases nuevas (0.20/0.21), desde el data.grf.
  hacer_iconos_clases.py <data.grf> <www>"""
import io, os, sys, shutil
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from grf import indice, leer
GRF, WWW = sys.argv[1], sys.argv[2]
f, _, ents = indice(GRF)
U = 'data/texture/유저인터페이스/item/'
ICONOS = dict(shieldcharge='cr_shieldcharge', holycross='cr_holycross', grandcross='cr_grandcross', trust='cr_trust',
  magicrod='sa_magicrod', volcano='sa_volcano', deluge='sa_deluge', violentgale='sa_violentgale', dragonology='sa_dragonology',
  musicalstrike='ba_musicalstrike', appleidun='ba_appleidun', sunset='ba_assassincross', musicallesson='ba_musicallesson',
  fingeroffensive='mo_fingeroffensive', investigate='mo_investigate', extremityfist='mo_extremityfist', ironhand='mo_ironhand',
  backstab='rg_backstap', raid='rg_raid', intimidate='rg_intimidate', snatcher='rg_snatcher',
  acidterror='am_acidterror', demonstration='am_demonstration', potionpitcher='am_potionpitcher', axemastery='am_axemastery',
  turnkick='tk_turnkick', stormkick='tk_stormkick', downkick='tk_downkick', tkdodge='tk_dodge',
  estin='sl_stin', eswoo='sl_swoo', esma='sl_sma', kaina='sl_kaina',
  syuriken='nj_syuriken', kouenka='nj_kouenka', hyousensou='nj_hyousensou', ninpou='nj_ninpou',
  tripleaction='gs_tripleaction', rapidshower='gs_rapidshower', desperado='gs_desperado', snakeeye='gs_snakeeye')

# 0.36: terceras clases (el id de la habilidad es el nombre del ícono)
for _n in ['rk_hundredspear', 'rk_ignitionbreak', 'rk_dragonbreath', 'rk_dragontraining', 'lg_cannonspear', 'lg_overbrand', 'lg_moonslasher', 'lg_prestige', 'ra_aimedbolt', 'ra_arrowstorm', 'ra_clusterbomb', 'ra_wugmastery', 'wl_chainlightning', 'wl_comet', 'wl_crimsonrock', 'wl_soulexpansion', 'so_varetyr_spear', 'so_diamonddust', 'so_earthgrave', 'so_el_control', 'ab_adoramus', 'ab_judex', 'ab_renovatio', 'ab_oratio', 'nc_pilebunker', 'nc_armscannon', 'nc_flamelauncher', 'nc_trainingaxe', 'gc_crossripperslasher', 'gc_counterslash', 'gc_venompressure', 'gc_poisoningweapon', 'sc_triangleshot', 'sc_feintbomb', 'sc_maelstrom', 'sc_autoshadowspell', 'wm_severe_rainstorm', 'wm_metalicsound', 'wm_frigg_song', 'wm_lesson', 'sr_skynetblow', 'sr_tigercannon', 'sr_earthshaker', 'sr_powervelocity', 'gn_cart_tornado', 'gn_cartcannon', 'gn_demonic_fire', 'gn_s_pharmacy']: ICONOS[_n] = _n
OUT = os.path.join(WWW, 'assets/ui/hab'); os.makedirs(OUT, exist_ok=True)
for k, v in ICONOS.items():
    e = ents.get((U + v + '.bmp').lower())
    if not e: print('FALTA ícono', k, v); continue
    a = np.asarray(Image.open(io.BytesIO(leer(f, e))).convert('RGBA')).copy()
    a[(a[:, :, 0] > 240) & (a[:, :, 1] < 16) & (a[:, :, 2] > 240)] = 0   # el magenta de RO es transparente
    Image.fromarray(a).save(os.path.join(OUT, k + '.png'))
WAV = os.path.join(WWW, 'assets/wav'); os.makedirs(WAV, exist_ok=True)
for n in ['effect/cru_grand cross.wav', 'effect/cru_shield boomerang.wav', 'effect/sage_magic rod.wav', 'effect/sage_spell breake.wav', 'gunfire.wav']:
    e = ents.get(('data/wav/' + n).lower())
    if not e: print('FALTA sonido', n); continue
    open(os.path.join(WAV, os.path.basename(n)), 'wb').write(leer(f, e))
print(len(ICONOS), 'íconos listos')
