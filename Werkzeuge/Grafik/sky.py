
import numpy as np,sys
from PIL import Image,ImageFilter
R='/tmp/claude-0/s/238908589760/scratchpad/r3/'
TH={1:('6fb9ec','dff2fb','8fbfa0'),2:('7cc0ee','fdf0d8','a3c48c'),3:('8fb8e0','e9e2f8','86a8b8'),4:('78c0f0','e8f6f4','98c4a4'),5:('62b0ea','e6f5fc','7fa9c4'),6:('5a5aa8','f3b8cc','7a78b4'),7:('6cb6ee','fff0c8','d8c070'),8:('7ab4c8','dcecd0','5f9078'),9:('8cc0ee','f4f8ff','b8cce4'),10:('6cbcf0','e8f6e8','98c880'),11:('5ab4f0','eaf8ff','a8d4e8'),12:('a8a0e8','ffe0ee','c8a0d0')}
h=lambda c:np.array([int(c[i:i+2],16) for i in(0,2,4)],float)
def fb(w,hh,seed,sx,sy):
    r=np.random.RandomState(seed);o=np.zeros((hh,w));a=.5
    for k in range(5):
        n=(max(2,int(hh/sy*2**k)+2),max(2,int(w/sx*2**k)+2)); o+=a*np.asarray(Image.fromarray((r.rand(*n)*255).astype(np.uint8)).resize((w,hh),Image.BICUBIC),float)/255; a*=.5
    return o/.97
def sky(w,hh,horizon,k,seed=3):
    t,b,m=[h(c) for c in TH[k]]; y=np.clip(np.arange(hh)/horizon,0,1)[:,None,None]; I=np.tile(t*(1-y)+b*y,(1,w,1)).astype(float)
    c=np.clip((fb(w,hh,seed+k,w/6,hh/9 if hh<700 else hh/14)-.50)*5,0,1)[...,None]*np.clip(1.25-y,0,1); I=I*(1-c*.85)+(np.array([255,252,246]) if k!=6 else np.array([255,214,226]))*c*.85
    if k==6:
        r=np.random.RandomState(2); 
        for _ in range(int(w*horizon/2600)): x=r.randint(6,w-6);yy=int(r.rand()**1.6*horizon*.8); rr=r.choice([1.2,1.7,2.4]); Y_,X_=np.mgrid[max(0,yy-5):yy+6,max(0,x-5):min(w,x+6)]; gg=np.exp(-((X_-x)**2+(Y_-yy)**2)/rr**2)[...,None]; I[max(0,yy-5):yy+6,max(0,x-5):min(w,x+6)]=I[max(0,yy-5):yy+6,max(0,x-5):min(w,x+6)]*(1-gg)+np.array([255,250,225])*gg
    X=np.arange(w)/w*28
    for j,(al,amp,off) in enumerate(((.55,.055,.13),(.8,.045,.05)) if k!=11 else ((.35,.02,.02),)):
        r=horizon*(1-off)-horizon*amp*4*(np.sin(X*.33+k+j*2)*.5+np.sin(X*.71+k*2+j)*.3+.3); M=np.clip(np.arange(hh)[:,None]-r[None],0,1)[...,None]*al; I=I*(1-M)+(m*(1-.12*j)+b*.25*(1-j))/ (1.0+.25*(1-j)) *M
    return I
def grade(I,sat=1.10,con=1.05):
    g=I.mean(-1,keepdims=True); I=g+(I-g)*sat; return np.clip((I-128)*con+128,0,255)
def paper(hh,w,s=2.2):
    r=np.random.RandomState(1); n=np.asarray(Image.fromarray((r.rand(hh,w)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.1)),float); return ((n-n.mean())/n.std()*s)[...,None]
def zone(k,src=None,dst=None):
    n=k; k=int(str(k).split('_')[0]); A=np.asarray(Image.open(src or R+f'raw/zone_{n}.png').convert('RGBA'),float); hh,w=A.shape[:2]; a=A[...,3:]/255; I=sky(w,hh,hh*.125 if k not in(5,11) else hh*.10,k); I=A[...,:3]*a+I*(1-a)
    # Dunst nach hinten
    y=np.clip(1-np.arange(hh)/(hh*.24),0,1)[:,None,None]**1.3*.28; I=I*(1-y*a)+h(TH[k][1])*y*a
    I=grade(I)+paper(hh,w); Image.fromarray(np.clip(I,0,255).astype(np.uint8)).save(dst or R+f'fin_zone_{n}.png')
if __name__=='__main__':
    for k in sys.argv[1:]: zone(k)
