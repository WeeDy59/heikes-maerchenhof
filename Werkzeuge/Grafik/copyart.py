import glob,json,os,shutil,re,sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw
S='/tmp/claude-0/s/238908589760/scratchpad/'; A='/home/user/HeikesMaerchenhof/Assets/_Project/Art/'
groups=[('Gebaeude',r'^(bld_|st_|ws_|plot_)'),('Pflanzen',r'^(crop_|tree_|wild_|obst_)'),('Deko',r'^deco_'),('Figuren',r'^(heike_|npc_|puenktchen_|ani_)'),('Portraits',r'^portrait_'),('Waren',r'^item_')]
def clean(f,out):
    a=np.array(Image.open(f).convert('RGBA')).astype(np.float32); h,w=a.shape[:2]
    if out.split('/')[-1].startswith('portrait_'): shutil.copy(f,out); return
    al=a[...,3]; dark=a[...,:3].max(2)<75; sh=dark&(al<215)
    yy,xx=np.mgrid[0:h,0:w]; d=np.minimum(np.minimum(xx,w-1-xx),np.minimum(yy,h-1-yy)).astype(np.float32)
    R=max(10,min(w,h)*.10); ramp=np.clip(d/R,0,1); ramp=ramp*ramp*(3-2*ramp)
    al2=np.where(sh,np.clip(al-22,0,None)*(1+22/215.)*ramp,al)
    soft=np.clip(d/3,0,1); al2=np.minimum(al2,255*np.clip(soft+.0,0,1)) if al[[0,-1],:].max()>12 or al[:,[0,-1]].max()>12 else al2
    a[...,3]=np.clip(al2,0,255); Image.fromarray(a.astype('uint8')).save(out,optimize=False,compress_level=7)
def job(t): clean(*t)
if __name__=='__main__':
    meta=[];jobs=[]
    for f in sorted(glob.glob(S+'r3/raw/*.png')):
        n=f.split('/')[-1][:-4]
        if re.match(r'^(zone_|karte|menu|demo|bg_)',n) or n=='heike_ganz': continue
        g=[x for x,r in groups if re.match(r,n)]
        if not g: print('?',n); continue
        j=json.load(open(f[:-4]+'.json')); jobs.append((f,A+'World/'+g[0]+'/'+n+'.png')); meta.append(dict(key=n,ppu=j['ppu'],px=j['px'],py=j['py']))
    with ProcessPoolExecutor(3) as ex: list(ex.map(job,jobs,chunksize=16))
    for n in ['zone_1','zone_2','zone_3','zone_4','zone_4_alt','zone_5','zone_6','karte','menu']:
        if n=='menu' and not os.path.exists(S+'r3/fin_menu.png'): continue
        Image.open(S+f'r3/fin_{n}.png').convert('RGB').save(A+f'World/Landschaft/{n}.jpg',quality=93,subsampling=0)
        if os.path.exists(A+f'World/Landschaft/{n}.png'): os.remove(A+f'World/Landschaft/{n}.png')
        z=n.startswith('zone'); meta.append(dict(key=n,ppu=80 if z else 100,px=.5,py=8.5/19 if z else .5))
    json.dump(dict(sprites=meta),open(A+'World/sprites.json','w'),indent=0); print(len(meta))
    # App-Symbol
    N=432; yy,xx=np.mgrid[0:N,0:N]/N
    c0=np.array([255,214,120]);c1=np.array([255,246,214]);d=np.clip(np.hypot(xx-.5,yy-.42)/.62,0,1)[...,None]
    bg=c1*(1-d)+c0*d; ang=np.arctan2(yy-.42,xx-.5); ray=(np.sin(ang*14)>0)[...,None]*0.10; bg=bg*(1-ray)+np.array([255,196,92])*ray
    hill=(yy>0.74+0.05*np.sin(xx*5))[...,None]; bg=np.where(hill,np.array([122,190,72])*(1.05-0.25*(yy[...,None]-.74)/.26),bg)
    B=Image.fromarray(np.clip(bg,0,255).astype('uint8')); B.save(A+'AppIcon/icon_background.png')
    p=Image.open(S+'r3/raw/portrait_heike_hut_froehlich.png').convert('RGBA'); p=p.crop(p.getbbox()); H=358; k=H/p.height; p=p.resize((int(p.width*k),H),Image.LANCZOS)
    F=Image.new('RGBA',(N,N)); F.paste(p,((N-p.width)//2,N-H)); 
    st=Image.open(S+'r3/raw/item_walderdbeere.png').convert('RGBA'); st=st.crop(st.getbbox()); st.thumbnail((104,104)); F.alpha_composite(st,(258,262)); F.save(A+'AppIcon/icon_foreground.png')
    L=B.convert('RGBA'); L.alpha_composite(F); L=L.crop((54,54,378,378)).resize((512,512),Image.LANCZOS); m=Image.new('L',(1024,1024)); ImageDraw.Draw(m).rounded_rectangle((8,8,1016,1016),210,fill=255); L.putalpha(m.resize((512,512),Image.LANCZOS)); L.save(A+'AppIcon/icon_legacy.png')
