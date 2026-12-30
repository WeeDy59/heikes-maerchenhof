"""Packt die gemalten Bilder (Waren, Symbole, Bauwerke, Deko, Portraets) in wenige WebP-Tafeln und verkleinert die Schriften."""
import os,glob,json,math
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); A=os.path.join(H,'..','..','Assets','_Project','Art'); Z=os.path.join(H,'..','..','Browserspiel'); os.makedirs(Z+'/bilder',exist_ok=True)
C=112; N=18
def zelle(p):
    im=Image.open(p).convert('RGBA'); b=im.getchannel('A').point(lambda a:255 if a>12 else 0).getbbox(); im=im.crop(b) if b else im
    k=min((C-4)/im.width,(C-4)/im.height); im=im.resize((max(1,round(im.width*k)),max(1,round(im.height*k))),Image.LANCZOS); o=Image.new('RGBA',(C,C)); o.alpha_composite(im,((C-im.width)//2,(C-im.height)//2)); return o
def tafel(name,L):
    r=math.ceil(len(L)/N); T=Image.new('RGBA',(N*C,r*C)); pos={}
    for i,(k,p) in enumerate(L): T.alpha_composite(zelle(p),(i%N*C,i//N*C)); pos[k]=[i%N,i//N]
    T.save(f'{Z}/bilder/{name}.webp',quality=86,method=6); return dict(datei=f'{name}.webp',spalten=N,zeilen=r,orte=pos)
n=lambda p:os.path.basename(p)[:-4]
G=sorted(glob.glob(A+'/Generated/icon_*.png')); W=sorted(glob.glob(A+'/World/Waren/item_*.png')); B=[]
for p in sorted(sum((glob.glob(f'{A}/World/{o}/*.png') for o in('Gebaeude','Deko','Pflanzen','Figuren')),[])):
    k=n(p)
    if k.startswith(('heike','crop_','puenkt')) or 'blades' in k or k.endswith('_y') or 'heikestatue' in k or k.startswith('plot') and k.endswith('_wet'): continue
    if k.startswith('ani_') and not k.endswith('_1') or k.startswith('tree_') and not k.endswith('_1') or k.startswith('npc_') and not k.startswith(('npc_gast',)) or k.startswith('npc_') and not k.endswith('_idle_0') and not k in('npc_gast1_0','npc_gast2_0','npc_gast3_0'): continue
    if k.startswith('wild_') and k!='wild_1': continue
    B.append((k,p))
V=[tafel('tafel1',[(n(p),p) for p in G+W]),tafel('tafel2',B)]
P={}
for p in sorted(glob.glob(A+'/World/Portraits/portrait_*.png')):
    if 'heike' in p.split('/')[-1]: continue
    _,w,m=n(p).split('_')
    P.setdefault(w,[]).append((m,p))
for w,L in P.items():
    S=Image.new('RGBA',(264*len(L),300))
    for i,(m,p) in enumerate(L): S.alpha_composite(Image.open(p).convert('RGBA').resize((264,300),Image.LANCZOS),(264*i,0))
    S.save(f'{Z}/bilder/p_{w}.webp',quality=82,method=6)
json.dump(dict(tafeln=V,portraets={w:[m for m,_ in L] for w,L in P.items()}),open(Z+'/daten/bilder.json','w'),separators=(',',':'))
print(len(G+W),len(B),[k for k,_ in B if 'npc' in k])
from fontTools import subset
for a,b in(('Maerchenhof-Headline','titel'),('Nunito-Bold','text'),('Nunito-Black','fett')):
    subset.main([f'{A}/Fonts/{a}.ttf','--unicodes=U+0020-017F,U+2013,U+2014,U+2018-201E,U+2026,U+20AC,U+00D7','--flavor=woff2',f'--output-file={Z}/schrift/{b}.woff2'])
for f in('Merienda','Nunito'): open(f'{Z}/schrift/OFL-{f}.txt','w').write(open(f'{A}/Fonts/OFL-{f}.txt').read())
