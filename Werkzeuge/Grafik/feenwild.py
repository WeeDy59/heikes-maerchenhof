# Wildnis im Feental: faerbt die gruenen Straeucher der Wildnis rosa und fliederfarben
import json,numpy as np
from PIL import Image
A='/home/user/heikes-maerchenhof/Assets/_Project/Art/World/'
m=json.load(open(A+'sprites.json')); K={x['key']:x for x in m['sprites']}
for i in range(6):
    a=np.asarray(Image.open(A+f'Pflanzen/wild_{i}.png').convert('RGBA'),float)/255; r,g,b=a[...,0],a[...,1],a[...,2]; v=a[...,:3].max(-1); mn=a[...,:3].min(-1); s=(v-mn)/np.maximum(v,1e-4)
    gr=np.clip((g-np.maximum(r*.96,b*1.05))/.05,0,1)[...,None]
    c=np.array([[1.0,.62,.84],[.80,.70,1.0]][i%2]); l=np.clip(v*1.45+.10,0,1)[...,None]; t=c*l*(1-.25*s[...,None])+(l**2)*.22
    o=a.copy(); o[...,:3]=np.clip(a[...,:3]*(1-gr)*1.0+t*gr,0,1); n=f'wild_fee_{i}'; Image.fromarray((o*255).round().astype('uint8')).save(A+f'Pflanzen/{n}.png'); K[n]=dict(K[f'wild_{i}'],key=n)
json.dump(dict(sprites=list(K.values())),open(A+'sprites.json','w'),indent=0)
o=Image.new('RGB',(1500,600),(120,190,140)); 
for i in range(6):
    for j,n in enumerate((f'wild_{i}',f'wild_fee_{i}')): p=Image.open(A+f'Pflanzen/{n}.png'); p.thumbnail((240,290)); o.paste(p,(i*250,j*300),p)
o.save('/tmp/claude-0/s/238908589760/scratchpad/b.png')
