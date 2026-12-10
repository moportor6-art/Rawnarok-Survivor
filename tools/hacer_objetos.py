import re,os,subprocess
from PIL import Image
GRF='/home/claude/ro_raw/Ragnarok Online recursos/data.grf'; TMP='/home/claude/ro_x'
ICO={'pollo':517,'iman':611,'bomba':7135}
res={}
for l in open(TMP+'/data/idnum2itemresnametable.txt','rb').read().decode('cp949','replace').splitlines():
    m=re.match(r'(\d+)#([^#]*)#',l)
    if m: res[int(m.group(1))]=m.group(2)
pref=[f'data/texture/유저인터페이스/item/{res[i]}.bmp' for i in ICO.values()]
sal=TMP+'/iconos'
subprocess.run(['python3','tools/grf.py','sacar',GRF,sal]+pref,check=True,stdout=subprocess.DEVNULL)
for k,i in ICO.items():
    im=Image.open(f'{sal}/data/texture/유저인터페이스/item/{res[i]}.bmp').convert('RGBA');px=im.load()
    for y in range(im.height):
        for x in range(im.width):
            r,g,b,a=px[x,y]
            if r>240 and g<20 and b>240: px[x,y]=(0,0,0,0)
    im.save(f'app/src/main/assets/www/assets/ui/items/{k}.png');print(k,res[i])
