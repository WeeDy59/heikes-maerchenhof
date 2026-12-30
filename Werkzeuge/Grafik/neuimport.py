import json,os,re,glob,sys
sys.path.insert(0,'/home/user/heikes-maerchenhof/Werkzeuge/Grafik')
from copyart import clean,groups
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
S='/tmp/claude-0/s/238908589760/scratchpad/'; A='/home/user/heikes-maerchenhof/Assets/_Project/Art/World/'
if __name__=='__main__':
    m=json.load(open(A+'sprites.json')); have={x['key']:x for x in m['sprites']}; todo=[]
    force=re.compile(sys.argv[1]) if len(sys.argv)>1 else None
    for f in sorted(glob.glob(S+'r3/raw/*.png')):
        n=f.split('/')[-1][:-4]
        if re.match(r'^(zone_|karte|angel|menu|demo|bg_)',n) or n=='heike_ganz': continue
        if n in have and not(force and force.match(n)): continue
        g=[x for x,r in groups if re.match(r,n)]
        if not g: print('?',n); continue
        j=json.load(open(f[:-4]+'.json')); have[n]=dict(key=n,ppu=j['ppu'],px=j['px'],py=j['py']); todo.append((f,A+g[0]+'/'+n+'.png'))
    with ProcessPoolExecutor(3) as ex: list(ex.map(clean,*zip(*todo),chunksize=8)) if todo else 0
    for n in('angelbach','angelsee'):
        Image.open(S+n+'.jpg').save(A+f'Landschaft/{n}.jpg',quality=90); have[n]=dict(key=n,ppu=100,px=.5,py=.5)
    json.dump(dict(sprites=list(have.values())),open(A+'sprites.json','w'),indent=0); print(len(todo),'neu',len(have))
