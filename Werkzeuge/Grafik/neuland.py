import sky,comp,json,sys
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
A='/home/user/heikes-maerchenhof/Assets/_Project/Art/World/'
def go(k):
    if str(k).startswith('karte'): comp.comp(k)
    else: sky.zone(k)
NEU=[11,12,'karte2']
if __name__=='__main__':
    with ProcessPoolExecutor(3) as e: list(e.map(go,NEU))
    m=json.load(open(A+'sprites.json')); K={x['key']:x for x in m['sprites']}
    for k in [x for x in NEU if type(x)==int]:
        n=f'zone_{k}'; i=Image.open(f'fin_{n}.png').convert('RGB').resize((2240,1520),Image.LANCZOS); i.save(A+f'Landschaft/{n}.jpg',quality=88); K[n]=dict(K['zone_1'],key=n)
    for n in [x for x in NEU if type(x)==str]:
        i=Image.open(f'fin_{n}.png').convert('RGB').resize((1760,1120),Image.LANCZOS); i.save(A+f'Landschaft/{n}.jpg',quality=88); K[n]=dict(K['karte'],key=n)
    i=Image.open('raw/angelmeer.png').convert('RGB').resize((1200,675),Image.LANCZOS); import numpy as np; Image.fromarray(np.clip(sky.grade(np.asarray(i,float)),0,255).astype('uint8')).save(A+'Landschaft/angelmeer.jpg',quality=90); K['angelmeer']=dict(key='angelmeer',ppu=100,px=.5,py=.5)
    json.dump(dict(sprites=list(K.values())),open(A+'sprites.json','w'),indent=0)
