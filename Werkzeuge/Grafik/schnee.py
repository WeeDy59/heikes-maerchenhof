import json,numpy as np
from PIL import Image,ImageFilter
A='/home/user/heikes-maerchenhof/Assets/_Project/Art/World/'; m=json.load(open(A+'sprites.json')); K={x['key']:x for x in m['sprites']}
for k in range(6):
    i=Image.open(A+f'Pflanzen/wild_{k}.png').convert('RGBA'); a=np.asarray(i,float).copy(); al=a[...,3]/255; h,w=al.shape
    L=a[...,:3].max(-1); solid=(al>.8)&(L>60)
    # Schnee liegt dort, wo es hell ist und oben nichts darüber hängt
    g=np.asarray(Image.fromarray((np.clip(L,0,255)).astype('uint8')).filter(ImageFilter.GaussianBlur(3)),float)
    ys=np.where(solid.any(1))[0]; y0,y1=ys[0],ys[-1]; hoch=1-np.clip((np.arange(h)[:,None]-y0)/(y1-y0),0,1)*.45
    t=np.clip((L-60)/70+ (L-g)/60,0,1)*hoch; t=np.where(solid,np.clip(t*1.15,0,.94),0)[...,None]
    sn=np.stack([214+.17*L,226+.13*L,240+.07*L],-1); a[...,:3]=np.where(solid[...,None],a[...,:3]*(1-t)+np.clip(sn,0,255)*t,a[...,:3])
    n=f'wild_schnee_{k}'; Image.fromarray(np.clip(a,0,255).astype('uint8')).save(A+f'Pflanzen/{n}.png'); K[n]=dict(K[f'wild_{k}'],key=n)
json.dump(dict(sprites=list(K.values())),open(A+'sprites.json','w'),indent=0)
o=Image.new('RGB',(1500,300),(225,234,246)); x=0
for k in range(6): i=Image.open(A+f'Pflanzen/wild_schnee_{k}.png'); i.thumbnail((250,300)); o.paste(i,(x,0),i); x+=250
o.save('/tmp/claude-0/s/238908589760/scratchpad/b.png')
