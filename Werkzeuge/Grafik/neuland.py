import sky,comp,json,sys
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
A='/home/user/heikes-maerchenhof/Assets/_Project/Art/World/'
def go(k):
    if k=='karte': comp.comp('karte')
    else: sky.zone(k)
if __name__=='__main__':
    with ProcessPoolExecutor(3) as e: list(e.map(go,[7,8,9,10,'karte']))
    m=json.load(open(A+'sprites.json')); K={x['key']:x for x in m['sprites']}
    for k in(7,8,9,10):
        n=f'zone_{k}'; i=Image.open(f'fin_{n}.png').convert('RGB'); assert i.size==Image.open('fin_zone_1.png').size,i.size; i.save(A+f'Landschaft/{n}.jpg',quality=88); K[n]=dict(K['zone_1'],key=n)
    i=Image.open('fin_karte.png').convert('RGB'); print(i.size,Image.open(A+'Landschaft/karte.jpg').size); i.save(A+'Landschaft/karte.jpg',quality=88)
    json.dump(dict(sprites=list(K.values())),open(A+'sprites.json','w'),indent=0)
    o=Image.new('RGB',(2000,1360+636))
    for j,k in enumerate((7,8,9,10)): o.paste(Image.open(f'fin_zone_{k}.png').convert('RGB').resize((1000,680)),(j%2*1000,j//2*680))
    o.paste(i.resize((1000,636)),(0,1360)); o.save('../b.png')
