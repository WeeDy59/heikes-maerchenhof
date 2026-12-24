import sys,json
from PIL import Image
R='/tmp/claude-0/s/238908589760/scratchpad/r3/'
RX0,RY1=-14.,10.5
class Mock:
    def __init__(s,k,ppu):
        b=Image.open(R+f'fin_zone_{k}.png').convert('RGB'); s.p=ppu; s.im=b.resize((int(28*ppu),int(19*ppu)),Image.LANCZOS).convert('RGBA'); s.L=[]
    def put(s,name,sx,sy,z=0,layer=0,off=(0,0)): s.L.append((layer,-sy,name,sx+off[0],sy+off[1]+z))
    def cell(s,name,gx,gy,layer=1,w=1,h=1): x,y=(gx+gy)*.70711,(gy-gx)*.35355; s.put(name,x,y+s.oy,layer=layer)
    oy=-2.6
    def done(s,out,crop=None):
        for l,_,n,x,y in sorted(s.L,key=lambda q:(q[0],q[1])):
            I=Image.open(R+f'raw/{n}.png').convert('RGBA'); m=json.load(open(R+f'raw/{n}.json')); f=s.p/m['ppu']; I=I.resize((max(1,round(I.width*f)),max(1,round(I.height*f))),Image.LANCZOS)
            px=(x-RX0)*s.p-m['px']*I.width; py=(RY1-y)*s.p-(1-m['py'])*I.height; s.im.alpha_composite(I,(max(0,round(px)),max(0,round(py)))) if px>=0 and py>=0 else None
        im=s.im.convert('RGB'); 
        if crop: x0,y0,x1,y1=crop; im=im.crop((int((x0-RX0)*s.p),int((RY1-y1)*s.p),int((x1-RX0)*s.p),int((RY1-y0)*s.p)))
        im.save(out)
