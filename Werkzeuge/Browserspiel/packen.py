"""Fasst die einzelnen Modelle zu Paketen zusammen. Aufruf: python packen.py <Modellordner> <Zielordner>"""
import sys,os,json,struct,glob,gzip
src,dst=sys.argv[1:3]; D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Assets','_Project','Resources','Data'); L=lambda f:json.load(open(f'{D}/{f}.json'))
lv={}
for c in L('crops')['crops']:
    for s in range(4): lv[f"crop_{c['id']}_{s}"]=c['level'] if not c['storyOnly'] else 30
for t in L('trees')['trees']:
    for r in(0,1): lv[f"tree_{t['id']}_{r}"]=t['level']
for a in L('animals')['animals']: lv['st_'+a['id']]=lv[f"ani_{a['id']}_0"]=a['level']
for w in L('workshops')['workshops']: lv[w['id']]=w['level']
for d in L('decorations')['decorations']: lv['deco_'+d['id']]=lv['deco_'+d['id']+'_y']=d['level']
ZL={z['id']:z['level'] for z in L('zones')['zones']}
F=dict(bld_haus_1=0,bld_well=0,bld_well_alt=0,bld_barn=0,bld_bridge=0,bld_bridge_broken=0,bld_stand=1,bld_windmill=1,bld_blades_0=1,bld_market=1,bld_compost=3,bld_silo=8,bld_farmhouse=8,bld_haus_3=30,puenktchen_0=0,ani_hund_0=3,ani_katze_0=3,
 bld_obsthuette=ZL[2],bld_pilzhaus=ZL[3],bld_quelle=ZL[4],bld_quelle_alt=ZL[4],bld_boathouse=ZL[5],bld_boathouse_alt=ZL[5],bld_observatory=ZL[6],bld_observatory_alt=ZL[6],bld_sonnenhaus=ZL[7],bld_riesenbaum=ZL[8],bld_schneehuette=ZL[9],bld_apfelhaus=ZL[10],bld_fischerhaus=ZL[11],bld_fischerhaus_alt=ZL[11],bld_feenbaum=ZL[12],bld_feenbaum_alt=ZL[12])
F.update({f'wild_{k}':0 for k in range(6)}); F.update({f'plot_{a}{b}':0 for a in('1x1','1x2','2x1','2x2') for b in('','_wet')}); F.update(obst_unkraut=0,obst_stein=0,obst_stumpf=0,obst_fund=0,wald_tanne=0,wald_tanne_schnee=0,wald_fee=0,wald_blau=0,wald_weide=0,wald_schnee=0,wald_baum_0=0,wald_baum_1=0,wald_baum_2=0); lv.update(F)
M=[]
for p in glob.glob(src+'/*.m'):
    b=open(p,'rb').read(); i=b.index(b'\n'); h=json.loads(b[:i]); M.append((lv.get(h['name'],20),h['name'],h,b[i+1:]))
M.sort(key=lambda m:(m[0],m[1])); packs=[];cur=[];size=0
for m in M:
    if cur and size+len(m[3])>(3_000_000 if not packs else 1_600_000): packs.append(cur);cur=[];size=0
    cur.append(m); size+=len(m[3])
packs.append(cur); os.makedirs(dst,exist_ok=True); [os.remove(f) for f in glob.glob(dst+'/*.bin')]; V=[]; tot=0
for i,p in enumerate(packs):
    k=json.dumps([m[2] for m in p]).encode(); o=struct.pack('<I',len(k))+k; o+=b'\0'*(-len(o)%4)
    for m in p: o+=m[3]; o+=b'\0'*(-len(o)%4)
    n=f'p{i:02d}.bin'; o=gzip.compress(o,9,mtime=0); open(f'{dst}/{n}','wb').write(o); V.append(dict(datei=n,bytes=len(o),stufe=p[0][0],namen=[m[1] for m in p])); tot+=len(o)
json.dump(dict(pakete=V),open(dst+'/verzeichnis.json','w'),indent=0); print(len(M),'Modelle in',len(packs),'Paketen,',round(tot/1e6,1),'MB')
