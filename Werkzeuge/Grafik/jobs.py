import sys,re,time
from kit import *
import plants
J={}
def job(name,fn,**kw): J[name]=(fn,kw)
for c in plants.CROPS:
    for s in range(4): job(f'crop_{c}_{s}',lambda c=c,s=s:plants.crop(c,s).build(),ppu=150,shadow=False,rect=(-.86,-.44,.86,1.02 if s>1 else .56),spp=28)
def plot(w,h,wet):
    g=plants.G(w*3+h); plants.soil(g,-w/2,-h/2,w/2,h/2,wet=wet); g.build()
for w,h in((1,1),(1,2),(2,1),(2,2)):
    for wet in(0,1): job(f'plot_{w}x{h}'+('_wet' if wet else ''),lambda w=w,h=h,wet=wet:plot(w,h,wet),ppu=128,shadow=False,spp=32)
for m in('buildings','animals','people','decos','items','land','neu2','neu3','neu4','neu5'):
    try: __import__(m).register(job)
    except ModuleNotFoundError as e:
        if e.name!=m: raise
if __name__=='__main__':
    pat=[re.compile(p) for p in sys.argv[1:]]; todo=[n for n in J if any(p.search(n) for p in pat)]
    k=int(os.environ.get('PART','0'));n=int(os.environ.get('PARTS','1')); todo=todo[k::n]
    for x in todo:
        reset(); f,kw=J[x]; f(); render(x,**kw)
