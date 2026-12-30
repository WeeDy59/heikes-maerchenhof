"""Macht aus dem Modellbaukasten (Werkzeuge/Grafik) schlanke 3D-Modelle fuer das Browserspiel.

Dieselben Bauplaene wie fuer die gerenderten Bilder, aber mit weniger Ecken, mit fest eingefaerbtem
Schatten in den Ecken und ohne die Flaechen, die nie jemand sieht.
Aufruf:  python modelle.py <Ausgabeordner> [Muster ...]      (PART/PARTS teilt die Arbeit auf)
"""
import sys,os,re,math,json,time
HIER=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HIER,'..','Grafik'))
os.environ.setdefault('OUT','/tmp/maerchenhof_leer')
import numpy as np, bpy
import kit
from mathutils.bvhtree import BVHTree
from mathutils import Vector
G=kit.G; STASH=[]; SC=[1.0]            # SC = Sparsamkeit (groesser = weniger Ecken)
# ---------------------------------------------------------------- Bausteine mit weniger Ecken
def rad(g,r): return r*abs(np.linalg.det(g.m[-1][:3,:3]))**(1/3)
_raw=G.raw
def raw(s,V,F,col,kind,smooth=False,tex=None,M=None,nrm=None):
    V=np.asarray(V,float); A=s.m[-1] if M is None else s.m[-1]@M
    W=V@A[:3,:3].T+A[:3,3]
    if np.linalg.det(A[:3,:3])<0: F=[f[::-1] for f in F]
    c=np.asarray(col,float); c=np.tile(c,(len(V),1)) if c.ndim==1 else c
    N=np.zeros((len(V),3))
    if nrm is not None:
        N=np.asarray(nrm,float); N=np.tile(N,(len(V),1)) if N.ndim==1 else N; N=N@np.linalg.inv(A[:3,:3]); N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
    b=s.d.setdefault((kind,smooth),dict(v=[],f=[],c=[],nr=[],n=0)); b['f'].extend([tuple(i+b['n'] for i in f) for f in F]); b['v'].append(W); b['c'].append(c); b['nr'].append(N); b['n']+=len(V)
G.raw=raw
def ball(s,x,y,z,rx,ry=None,rz=None,col=(1,1,1),kind='fruit',rot=(0,0,0),n=14,jit=.04,col2=None,M=None):
    ry=rx if ry is None else ry; rz=rx if rz is None else rz; r=rad(s,max(rx,ry,rz))
    n=min(n,max(2,round((2.1+r*17)/SC[0]))); m=max(4,round(n*1.75)); c0=s.j(col,jit); c1=c0 if col2 is None else s.j(col2,jit); V=[(0,0,1)];C=[c0];F=[]
    for i in range(1,n):
        t=math.pi*i/n
        for q in range(m): a=2*math.pi*(q+.5*(i%2))/m; V.append((math.sin(t)*math.cos(a),math.sin(t)*math.sin(a),math.cos(t))); C.append(kit.mix(c1,c0,.5+.5*math.cos(t)))
    V.append((0,0,-1)); C.append(c1); e=len(V)-1
    for q in range(m): F.append((0,1+q,1+(q+1)%m)); F.append((e,1+(n-2)*m+(q+1)%m,1+(n-2)*m+q))
    for i in range(n-2):
        for q in range(m): F.append((1+i*m+q,1+(i+1)*m+q,1+(i+1)*m+(q+1)%m,1+i*m+(q+1)%m))
    s.raw(np.array(V),F,np.array(C),kind,True,None,kit.T(x,y,z)@kit.R(*rot)@kit.Sc(rx,ry,rz)@(M if M is not None else np.eye(4)))
G.ball=ball
_lathe=G.lathe
def lathe(s,prof,col,kind='wood',n=20,smooth=True,M=None,cap=True,jit=.05):
    k=1 if M is None else abs(np.linalg.det(M[:3,:3]))**(1/3); r=rad(s,max(p[0] for p in prof))*k
    n2=n if n<=8 and not smooth else min(n,max(5,round((5+r*15)/SC[0]))); V=[];F=[];L=len(prof)
    for rr,z in prof:
        for i in range(n2): a=2*math.pi*i/n2; V.append((rr*math.cos(a),rr*math.sin(a),z))
    for i in range(L-1):
        for q in range(n2): F.append((i*n2+q,i*n2+(q+1)%n2,(i+1)*n2+(q+1)%n2,(i+1)*n2+q))
    if cap: F.append(tuple(range((L-1)*n2,L*n2))); F.append(tuple(range(n2-1,-1,-1)))
    s.raw(V,F,s.j(col,jit),kind,smooth,None,M)
G.lathe=lathe
_tube=G.tube
def tube(s,pts,r0,r1,col,kind='wood',n=8,smooth=True):
    P=[np.array(p,float) for p in pts]; r=rad(s,max(r0,r1)); n=min(n,3 if r<.011 else 4 if r<.03 else 5 if r<.06 else 7 if r<.14 else 10); st=2 if r<.012 else 3 if r<.05 else 4
    if len(P)>7: st=1
    if len(P)>2 and st>1:
        Q=[P[0]]+P+[P[-1]]; O=[]
        for i in range(1,len(Q)-2):
            for t in np.linspace(0,1,st,endpoint=False): a,b,c,d=Q[i-1],Q[i],Q[i+1],Q[i+2]; O.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
        P=O+[P[-1]]
    V=[];F=[];k=len(P); up=np.array([.13,.21,.97])
    for i,p in enumerate(P):
        d=P[min(i+1,k-1)]-P[max(i-1,0)]; d/=np.linalg.norm(d)+1e-9; X=np.cross(up,d); X/=np.linalg.norm(X)+1e-9; Y=np.cross(d,X); rr=r0+(r1-r0)*i/(k-1)
        for q in range(n): a=2*math.pi*q/n; V.append(p+(X*math.cos(a)+Y*math.sin(a))*rr)
    for i in range(k-1):
        for q in range(n): F.append((i*n+q,i*n+(q+1)%n,(i+1)*n+(q+1)%n,(i+1)*n+q))
    if r>.012: F+=[tuple(range((k-1)*n,k*n)),tuple(range(n-1,-1,-1))]
    s.raw(V,F,s.j(col,.05),kind,smooth)
G.tube=tube
BREIT=[1.0]; LN=[None]                                # vorgegebene Richtung fuer Laub (weiches Licht)
def leaf(s,p,d,L,w,col,up=(0,0,1),bend=.25,kind='leaf',fold=.25,jit=.14,seg=3,shape=None):
    p=np.array(p,float); d=np.array(d,float); d/=np.linalg.norm(d)+1e-9; u=np.array(up,float); X=np.cross(d,u); l=np.linalg.norm(X); X=np.array([1.,0,0]) if l<1e-3 else X/l; Z=np.cross(X,d)
    sh=shape or [.12,.85,1,.62,.04]; w=w*BREIT[0]; wm=max(sh)*w/2; im=sh.index(max(sh))/(len(sh)-1); im=min(.75,max(.3,im)); q=lambda t,k: p+d*L*t+Z*(-bend*L*t*t)+X*k
    big=rad(s,L)>.17/SC[0]; c=s.j(col,jit); tip=sh[-1]*w/2; root=sh[0]*w/2
    if not big: V=[q(0,0),q(im,-wm),q(im,wm),q(1,0)] if tip<w*.2 else [q(0,0),q(im,-wm),q(im,wm),q(1,-tip),q(1,tip)]; F=[(0,2,1),(1,2,3)] if len(V)==4 else [(0,2,1),(1,2,4,3)]; C=[c*.82]+[c]*(len(V)-1)
    else:
        a,b=im*.75,min(.92,im+.3); r2=np.interp(a,np.linspace(0,1,len(sh)),sh)*w/2; r3=np.interp(b,np.linspace(0,1,len(sh)),sh)*w/2; r2=max(r2,wm*.8)
        V=[q(0,-root),q(0,root),q(a,-r2),q(a,r2),q(b,-r3),q(b,r3),q(1,0)]; F=[(0,1,3,2),(2,3,5,4),(4,5,6)]; C=[c*.80,c*.80,c*.95,c*.95,c,c,c*1.05]
    n=LN[0]
    if n is None: ax=np.array([p[0],p[1],0]); n=np.array([0,0,1.])+.35*ax/(np.linalg.norm(ax)+.05)+.45*(Z if Z[2]>=0 else -Z)
    if kind not in('leaf','fur','cloth'): s.raw(V,F,np.clip(C,0,1),kind,True); return
    s.raw(V,F,np.clip(C,0,1),kind,True,nrm=n)
G.leaf=leaf
_build=G.build
def build(s,name='o'):
    if name!='o':
        for b in s.d.values(): b['t']=b['v']
        return _build(s,name)
    STASH.append(s.d); return []
G.build=build
_blob=kit.blob
VX=[2.0]
def blob(parts,col,kind='fur',voxel=.03,smooth=6,name='blob',colfn=None,M=None):
    h=min(min(q[3:6]) for q in parts); return _blob(parts,col,kind,min(max(voxel*VX[0],.012),h*.95),min(smooth,3),name,colfn,M)
kit.blob=blob
import arch
def leaves(g,c,rd,n,col,L=.13,w=.075,squash=1,jit=.2,inner=.55,down=.35):
    c=np.array(c,float); rd=np.array(rd if hasattr(rd,'__len__') else (rd,)*3,float); k=float(np.clip(LEAFK[0]*(260/max(n,30))**.45,.05,.8)); n2=max(8,int(n*k)); f=min(3.0,(1/k)**.5)*.92
    r_=rad(g,rd.max()); g.ball(*c,*(rd*.86),col=kit.dark(col,.42 if LEAFK[0]>.08 else .16),kind='leaf',n=6 if LEAFK[0]>.08 else 5)
    for i in range(n2):
        z=1-2*(i+.5)/n2; t=i*2.39996+arch.rv(g,-.3,.3); s=math.sqrt(1-z*z); d=np.array([s*math.cos(t),s*math.sin(t),z]); kk=arch.rv(g,.80,1.0); p=c+d*rd*kk
        cc=kit.mix(kit.dark(col,.30),kit.light(col,.14),min(1,max(0,.45+.45*d[2]+arch.rv(g,-.18,.22)))); o=d*.9+np.array([arch.rv(g,-.7,.7),arch.rv(g,-.7,.7),arch.rv(g,-.7,.4)-down]); LN[0]=d; g.leaf(p-kit.np.array(o)/np.linalg.norm(o)*L*f*.35,o,L*f*arch.rv(g,.75,1.25),w*f*1.12*arch.rv(g,.8,1.2),cc,up=d,bend=.35,jit=jit*.6); LN[0]=None
LEAFK=[.16]
arch.leaves=leaves
_grass=arch.grass
def grass(g,x,y,z,h,n,col=arch.LEAF,spread=.06,w=.018):
    n2=max(1,round(n*.45)); f=(n/n2)**.75
    for i in range(n2): a=arch.rv(g,0,6.28); r=arch.rv(g,0,spread); l=arch.rv(g,.25,.8); LN[0]=np.array([math.cos(a)*.3,math.sin(a)*.3,1]); g.leaf((x+math.cos(a)*r,y+math.sin(a)*r,z),(math.cos(a)*l,math.sin(a)*l,1),h*arch.rv(g,.6,1.15),w*f,kit.mix(col,arch.LEAFL,arch.rv(g,0,.7)),up=(math.cos(a),math.sin(a),.1),bend=.3,shape=[1,.8,.04]); LN[0]=None
arch.grass=grass
_flower=arch.flower
def flower(g,p,r,col,n=5,center=None,up=(0,-.35,1),kind='leaf',layers=1,cup=.35):
    u=np.array(up,float); u/=np.linalg.norm(u)
    if rad(g,r)<.11 and n>6: n=6
    LN[0]=u if kind=='leaf' else None; _flower(g,p,r,col,n,center,up,kind,min(layers,2),cup); LN[0]=None
arch.flower=flower
def shingles(g,p0,p1,p2,p3,col,size=.2,th=.035,kind='shingle',jit=.16,back=True):
    p0,p1,p2,p3=[np.array(p,float) for p in(p0,p1,p2,p3)]; size*=1.28; n=np.cross(p1-p0,p3-p0); n/=np.linalg.norm(n)
    g.raw([p0,p1,p2,p3,p0-n*.05,p1-n*.05,p2-n*.05,p3-n*.05],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(3,2,6,7),(0,3,7,4)],kit.dark(col,.45),kind)
    H=(np.linalg.norm(p3-p0)+np.linalg.norm(p2-p1))/2; rows=max(2,int(H/(size*.72)))
    for i in range(rows+1):
        t=i/(rows+.35); a=p0+(p3-p0)*t; b=p1+(p2-p1)*t; L=np.linalg.norm(b-a)
        if L<.05: continue
        X=(b-a)/L; up=np.cross(n,X); x=-size*.5*(i%2)
        while x<L-.01:
            w=size*arch.rv(g,.86,1.08); x0=max(x,0); x1=min(x+w,L)
            if x1-x0>.03:
                c=g.j(col,jit); h=size; lift=th*arch.rv(g,.8,1.6); q=lambda u_,v,z:a+X*u_+up*v+n*z; m=(x0+x1)/2; dy=arch.rv(g,-.012,.012)
                pr=[(x0+.008,.035),(m,-.018),(x1-.008,.035),(x1-.008,h),(x0+.008,h)]; top=[q(u_,v+dy,.012+lift*(1-v/h)) for u_,v in pr]; bot=[q(u_,v+dy,0) for u_,v in pr[:3]]
                g.raw(top,[(0,1,2,3,4)],c,kind); g.raw(top[:3]+bot,[(0,3,4,1),(1,4,5,2)],kit.dark(c,.25),kind)
            x+=w
arch.shingles=shingles
def tree(g,h=1.5,crown=.72,col=arch.LEAF,seed=0,fruit=None,bloom=None,trunk=arch.WOOD,n=2600,nf=34):
    r=g.r; tw=.085; g.tube([(0,0,-.03),(.02,.01,h*.22),(-.02,.02,h*.45),(0,0,h*.8)],tw*1.25,tw*.5,trunk)
    for a in range(4): t=a*1.57+.4; g.tube([(math.cos(t)*tw*2.3,math.sin(t)*tw*2.3,-.02),(math.cos(t)*tw*.9,math.sin(t)*tw*.9,.07),(0,0,.25)],.035,.05,trunk)
    for a in range(3): t=a*2.09+.4; g.tube([(0,0,h*.4),(math.cos(t+.5)*.45,math.sin(t+.5)*.45,h*.78)],.045,.015,trunk)
    bl=[(0,0,h*.86,crown*.78)]
    for a in range(6): t=a*1.047+seed; bl.append((math.cos(t)*crown*.52,math.sin(t)*crown*.52,h*(.70+.07*((a*7+seed)%3)),crown*.5))
    for a in range(3): t=a*2.09+seed+.5; bl.append((math.cos(t)*crown*.3,math.sin(t)*crown*.3,h*1.1,crown*.46))
    tot=sum(b[3]**2 for b in bl); mid=np.array([0,0,h*.84])
    for x,y,z,s in bl: leaves(g,(x,y,z),(s,s,s*.86),int(n*s*s/tot),col,L=.125,w=.078)
    def surf(k,mx):
        P=[]
        for i in range(2500):
            if len(P)>=mx: break
            b=bl[r.randrange(len(bl))]; d=np.array([r.gauss(0,1) for _ in range(3)]); d/=np.linalg.norm(d)
            if d[2]<-.35: continue
            p=np.array(b[:3])+d*b[3]*np.array([1,1,.86])*1.06
            if any(np.linalg.norm((p-np.array(q[:3]))/np.array([1,1,.86]))<q[3] for q in bl if q is not b) or any(np.linalg.norm(p-q[0])<k for q in P): continue
            P.append((p,d))
        return P
    if bloom is not None:
        for p,d in surf(.13,46): flower(g,p,.085,bloom,5,up=d,cup=.3)
    if fruit:
        for i,(p,d) in enumerate(surf(.24,26)): g.push(kit.T(*p)@kit.Sc(1.25)@kit.T(*-p)); fruit(g,p+d*.03-np.array([0,0,.04]),i); g.pop()
arch.tree=tree
def soil(g,x0,y0,x1,y1,col=arch.SOIL,wet=False,rows=True):
    c=kit.dark(col,.42) if wet else col; L=x1-x0;W=y1-y0;m=.05; nx=int(L*8);ny=int(W*16);V=[];F=[];C=[]
    for j in range(ny+1):
        for i in range(nx+1):
            y=y0+m+(W-2*m)*j/ny; e=min(i,nx-i,j/2,(ny-j)/2); k=min(1,e); z=k*(.045+.034*math.cos(j*math.pi/2)+.010*g.r.random()); V.append((x0+m+(L-2*m)*i/nx+g.r.uniform(-.012,.012),y+g.r.uniform(-.006,.006),z)); C.append(c*(.86+.28*g.r.random())*(1+.35*(z-.045)/.035))
    for j in range(ny):
        for i in range(nx): a=j*(nx+1)+i; F.append((a,a+1,a+nx+2,a+nx+1))
    g.raw(V,F,np.clip(C,0,1),'soil',True)
    for i in range(int(L*W*4)): ball(g,arch.rv(g,x0+.12,x1-.12),arch.rv(g,y0+.12,y1-.12),.05,.03,.026,.02,col=kit.light(c,.15) if i%2 else kit.dark(c,.2),kind='stone',n=2)
    n=int((L+W)*2/.13)
    for i in range(n):
        t=arch.rv(g,0,2*(L+W)); x,y=(x0+t,y0+.03) if t<L else (x1-.03,y0+t-L) if t<L+W else (x1-(t-L-W),y1-.03) if t<2*L+W else (x0+.03,y1-(t-2*L-W)); grass(g,x,y,0,arch.rv(g,.07,.13),3,spread=.03,w=.03)
arch.soil=soil
def rock(g,x,y,z,s,col=arch.STONE,flat=.65):
    o=[arch.rv(g,0,9) for _ in range(6)]; n=max(3,min(6,round(3+s*8))); m=max(5,min(10,round(5+s*12))); V=[];F=[]
    for i in range(n+1):
        t=math.pi*i/n
        for q in range(m): a=2*math.pi*q/m; k=1+.13*math.sin(a*2+o[0])*math.sin(t*2+o[1])+.1*math.sin(a*3+o[2])+.07*math.sin(t*4+o[3]); V.append((x+s*k*math.sin(t)*math.cos(a),y+s*k*math.sin(t)*math.sin(a)*.85,z+s*flat*k*math.cos(t)+s*flat*.45))
    for i in range(n):
        for q in range(m): F.append((i*m+q,(i+1)*m+q,(i+1)*m+(q+1)%m,i*m+(q+1)%m))
    g.raw(V,F,g.j(col,.12),'stone',s<.1)
arch.rock=rock
import plants
def berry3(g,p,s,col,seed=kit.rgb('ffd970'),kind='fruit'):
    x,y,z=p; r_=rad(g,s); gross=r_>.2; prof=[(0,-1),(.62,-.55),(.90,.05),(.84,.55),(.2,.86)] if not gross else [(0,-1),(.34,-.86),(.62,-.55),(.84,-.12),(.92,.28),(.82,.6),(.55,.8),(0,.86)]; m=14 if gross else 6 if r_<.12 else 9; V=[];F=[]
    for i,(r,h) in enumerate(prof):
        for q in range(m): a=2*math.pi*(q+.5*(i%2)*(not gross))/m; V.append((x+s*r*math.cos(a),y+s*r*math.sin(a),z+s*h))
    for i in range(len(prof)-1):
        for q in range(m): F.append((i*m+q,i*m+(q+1)%m,(i+1)*m+(q+1)%m,(i+1)*m+q))
    F.append(tuple(range((len(prof)-1)*m,len(prof)*m))); g.raw(V,F,g.j(col,.06),kind,True)
    for i,(r,h) in enumerate([(.62,-.52),(.90,-.02),(.88,.42)]):
        k=(5,7,6)[i] if gross else (3,4,3)[i]
        for q in range(k):
            a=2*math.pi*(q+.5*(i%2)+.2)/k; o=np.array([math.cos(a),math.sin(a),.1-.3*(i==0)]); t=np.array([-math.sin(a),math.cos(a),0]); c0=np.array([x+s*r*1.04*math.cos(a),y+s*r*1.04*math.sin(a),z+s*h]); u=s*.085
            g.raw([c0+np.array([0,0,-u*1.3]),c0+t*u,c0+np.array([0,0,u*1.3])+o*u*.2,c0-t*u],[(0,1,2,3)],seed,'flat',False,nrm=o)
    n=6 if gross else 4
    for q in range(n): a=q*2*math.pi/n; LN[0]=np.array([math.cos(a)*.4,math.sin(a)*.4,1]); g.leaf((x,y,z+s*.84),(math.cos(a),math.sin(a),.12),s*.95,s*.62,arch.LEAFL,bend=.45); LN[0]=None
    if r_>.08: g.tube([(x,y,z+s*.82),(x+s*.1,y,z+s*1.35)],s*.09,s*.07,arch.LEAF,'leaf',n=4)
plants.berry3=berry3
_grid=plants.grid
def grid(g,n,k=.40,j=.045): return _grid(g,n if n<6 else round(n*.72),k,j)
plants.grid=grid
import decos
def ground(g,x0,y0,x1,y1,col=kit.rgb('8fbf4c'),edge=True,tufts=60,dirt=None):
    n=12;V=[];F=[];C=[]
    for j in range(n+1):
        for i in range(n+1):
            u=i/n*2-1;v=j/n*2-1; k=1-.05*(math.sin(u*9)+math.sin(v*8+1)); e=max(abs(u),abs(v)); V.append(((x0+x1)/2+u*(x1-x0)/2*k,(y0+y1)/2+v*(y1-y0)/2*k,.03*(1-e**6)+.004)); c=kit.mix(col,kit.dark(col,.25),.5+.5*math.sin(u*7+v*4))
            if dirt is not None and (abs(u-dirt[0])/dirt[2])**2+(abs(v-dirt[1])/dirt[3])**2<1: c=kit.mix(kit.rgb('c69a62'),arch.SOIL,.25*g.r.random())
            C.append(c)
    for j in range(n):
        for i in range(n): a=j*(n+1)+i; F.append((a,a+1,a+n+2,a+n+1))
    g.raw(V,F,np.array(C),'soil',True); [grass(g,arch.rv(g,x0+.08,x1-.08),arch.rv(g,y0+.08,y1-.08),.02,arch.rv(g,.08,.15),4,spread=.04,w=.022) for i in range(tufts//2)]
decos.ground=ground
import jobs
J=jobs.J
# ---------------------------------------------------------------- Umwandeln
KIND=dict(leaf=1,fruit=2,eye=2,metal=3,glow=4,water=5,glass=6,skin=0,straw=0,hair=0)
def sammeln():
    """alle Flaechen: Dreiecke mit Eckfarbe, Richtung und Art"""
    parts=[]
    for d in STASH:
        for (kind,sm),b in d.items(): parts.append((np.concatenate(b['v']),b['f'],np.concatenate(b['c']),np.concatenate(b['nr']),kind,sm))
    for o in bpy.context.scene.objects:
        if o.type!='MESH': continue
        me=o.data; n=len(me.vertices); v=np.zeros(n*3); me.vertices.foreach_get('co',v); c=np.zeros(n*4); me.attributes['Col'].data.foreach_get('color',c); parts.append((v.reshape(-1,3),[tuple(p.vertices) for p in me.polygons],c.reshape(-1,4)[:,:3],np.zeros((n,3)),me.materials[0].name.split('.')[0],True))
    return parts
def modell(ao=22,weit=.55,boden=True,versteckt=True):
    P=sammeln(); tv=[];tn=[];tc=[];tk=[];ts=[]
    for V,F,C,N,kind,sm in P:
        T=[];
        for f in F:
            for i in range(1,len(f)-1): T.append((f[0],f[i],f[i+1]))
        if not T: continue
        T=np.array(T); a,b,c=V[T[:,0]],V[T[:,1]],V[T[:,2]]; fn=np.cross(b-a,c-a); A=np.linalg.norm(fn,axis=1); ok=A>1e-9; T=T[ok]; fn=fn[ok]; A=A[ok]
        if not len(T): continue
        un=fn/A[:,None]; cn=np.repeat(un,3,axis=0)
        if sm:                                                   # weich, aber scharfe Kanten bleiben scharf
            ci=T.ravel(); key=np.unique(np.round(V,5),axis=0,return_inverse=True)[1].ravel()[ci]; o=np.argsort(key,kind='stable'); ks=key[o]; st=np.flatnonzero(np.r_[True,ks[1:]!=ks[:-1]]); en=np.r_[st[1:],len(ks)]; fa=np.repeat(fn,3,axis=0); out=cn.copy()
            for s,e in zip(st,en):
                q=o[s:e]
                if len(q)>1: w=(cn[q]@cn[q].T)>.55; r=w@fa[q]; l=np.linalg.norm(r,axis=1,keepdims=True); out[q]=np.where(l>1e-9,r/np.maximum(l,1e-9),cn[q])
            cn=out
        gi=N[T.ravel()]; has=np.abs(gi).sum(1)>.5; cn=np.where(has[:,None],gi,cn)
        tv.append(V[T.ravel()]);tn.append(cn);tc.append(C[T.ravel()]);tk.append(np.full(len(T)*3,KIND.get(kind,0))); thin=kind in('leaf','glass') or (has.any()); ts.append(np.full(len(T),thin))
    V=np.concatenate(tv);N=np.concatenate(tn);C=np.concatenate(tc);K=np.concatenate(tk);S=np.concatenate(ts); n=len(V)//3
    tri=[(3*i,3*i+1,3*i+2) for i in range(n)]; bv=BVHTree.FromPolygons(V.tolist(),tri,all_triangles=True)
    rs=np.random.RandomState(5); D=rs.normal(size=(ao,3)); D/=np.linalg.norm(D,axis=1,keepdims=True)
    # gleiche Ecken nur einmal rechnen
    q=np.round(np.hstack([V*400,N*8])).astype(np.int64); uq,ix,inv=np.unique(q,axis=0,return_index=True,return_inverse=True); inv=inv.ravel(); A=np.zeros(len(uq)); hits=np.zeros(len(uq)); soft=np.repeat(S,3)[ix]
    for k,i in enumerate(ix):
        p=V[i]; nn=N[i]/(np.linalg.norm(N[i])+1e-9); d=D+nn*1.02; d/=np.linalg.norm(d,axis=1,keepdims=True); p0=Vector((p+nn*.012).tolist()); w=0; h=0
        for r in d:
            loc,_,_,dist=bv.ray_cast(p0,Vector(r.tolist()),2.5)
            if loc is not None: h+=1; w+=max(0,1-dist/weit)
            if boden and r[2]<-.05 and p[2]>=-.02:
                t=(p[2]+.01)/-r[2]
                if t<weit and (loc is None or t<dist): w+=.6*(1-t/weit)
        A[k]=1-w/len(d); hits[k]=h/len(d)
    if versteckt:
        fc=V.reshape(-1,3,3).mean(1); fn=np.cross(V[1::3]-V[0::3],V[2::3]-V[0::3]); fn/=np.linalg.norm(fn,axis=1,keepdims=True)+1e-12; keep=np.ones(n,bool)
        for i in range(n):
            if S[i]: continue
            if fc[i,2]<.004 and fn[i,2]<-.8 or fc[i,2]<-.03: keep[i]=False; continue
            if hits[inv[3*i:3*i+3]].min()<.8: continue
            d=D+fn[i]*1.02; p0=Vector((fc[i]+fn[i]*.006).tolist())
            if all(bv.ray_cast(p0,Vector((r/np.linalg.norm(r)).tolist()),6)[0] is not None for r in d): keep[i]=False
        m=np.repeat(keep,3); V,N,C,K,inv=V[m],N[m],C[m],K[m],inv[m]
    a=A[inv]; a=np.where(np.isin(K,(4,)),1,np.clip(.30+.78*a,0,1.03))[:,None]; C=np.clip(C*(a**np.array([.88,1.0,1.02])),0,1)
    return np.stack([V[:,0],V[:,2],-V[:,1]],1),np.stack([N[:,0],N[:,2],-N[:,1]],1),C,K
def packen(V,N,C,K):
    lo=V.min(0);hi=V.max(0); sz=np.maximum(hi-lo,1e-4); p=np.round((V-lo)/sz*65535).astype(np.uint16); nn=N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-9); q=np.round(nn*127).astype(np.int8); c=np.round(np.sqrt(np.clip(C,0,1))*255).astype(np.uint8)
    R=np.zeros(len(V),dtype=[('p','<u2',3),('x','<u2'),('n','i1',3),('k','i1'),('c','u1',3),('a','u1')]); R['p']=p;R['n']=(np.round(q/4)*4).clip(-127,127);R['k']=K;R['c']=(c//2)*2; u,inv=np.unique(R,return_inverse=True); I=inv.ravel(); t=I.reshape(-1,3); t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]
    # Ecken in Zeichenreihenfolge legen (packt sich besser)
    o=np.unique(t.ravel(),return_index=True); order=o[0][np.argsort(o[1])]; mp=np.zeros(len(u),int); mp[order]=np.arange(len(order)); return dict(lo=[round(float(x),4) for x in lo],sz=[round(float(x),4) for x in sz],v=len(order),t=len(t)),u[order].tobytes(),mp[t].astype('<u2' if len(order)<65536 else '<u4').tobytes()
def fertig(name,out,**kw):
    h,v,i=packen(*modell(**kw)); h['name']=name; open(f'{out}/{name}.m','wb').write(json.dumps(h).encode()+b'\n'+v+i); return h
SPAR={'wald_':(1.5,.075),'crop_':(1.45,.11),'item_':(1.3,.12),'tree_':(1.2,.2),'wild_':(1.2,.18),'st_':(1.15,.14),'deco_':(1.1,.16),'obst_':(1.25,.16),'bld_':(1.05,.16),'ws_':(1.1,.15),'plot':(1.2,.15),'ani_':(1.0,.16),'puenk':(1.0,.16)}
DECKEL={'crop_':3000,'deco_':4500,'tree_':4200,'st_':5200,'ani_':4600}
def machen(name,out):
    s,l=next((v for k,v in SPAR.items() if name.startswith(k)),(1,.16)); deckel=next((v for k,v in DECKEL.items() if name.startswith(k)),12000); br=1.3 if name.startswith('crop_') else 1
    for lauf in range(5):
        STASH.clear(); bpy.ops.wm.read_factory_settings(use_empty=True); kit.MATS.clear(); SC[0]=s; BREIT[0]=br; LEAFK[0]=l; J[name][0]()
        n=sum(sum(len(f)-2 for f in F) for _,F,_,_,_,_ in sammeln())
        if n<=deckel*1.25: break
        k=(n/deckel)**.4; s*=k; l/=k*1.15; br*=1.06
    return fertig(name,out,ao=14 if name.startswith('item_') else 22)
import neu5; neu5.ok=True
import land
def neu(n,f): J[n]=(f,{})
def einzeln(fn,seed=4):
    def f(): g=G(seed); fn(g); g.build()
    return f
def tanne(col,schnee=False):
    def f(g):
        g.cyl(0,0,0,.09,.35,arch.WOOD)
        for l in range(5):
            z=.22+l*.34; r=.70-.125*l; n=9; V=[(0,0,z+.62)]; C=[kit.light(col,.12)]; F=[]
            for i in range(n*2): a=math.pi*i/n+l*.3; k=r*(1 if i%2 else .74); V.append((k*math.cos(a),k*math.sin(a),z+(-.07 if i%2 else .05))); C.append(kit.mix(col,kit.rgb('ffffff'),.75) if schnee and i%2 else kit.dark(col,.05 if i%2 else .3))
            if schnee: C[0]=kit.rgb('f4f9ff')
            for i in range(n*2): F.append((0,1+i,1+(i+1)%(n*2)))
            g.raw(V,F,np.array(C),'leaf',True)
    return f
neu('wald_tanne',einzeln(tanne(kit.rgb('3f8a4c')))); neu('wald_tanne_schnee',einzeln(tanne(kit.rgb('7fb0a4'),True)))
for i,c in enumerate(('6aa83a','86b444','4f9242')): neu(f'wald_baum_{i}',einzeln(lambda g,c=c,i=i:arch.tree(g,1.7+.15*i,.85,kit.rgb(c),i,n=2400),4+i))
neu('wald_fee',einzeln(lambda g:arch.tree(g,1.7,.85,kit.rgb('eba4cc'),1,n=2400))); neu('wald_blau',einzeln(lambda g:arch.tree(g,1.75,.85,kit.rgb('5f9aa0'),2,n=2400))); neu('wald_weide',einzeln(land.willow)); neu('wald_schnee',einzeln(lambda g:arch.tree(g,1.6,.8,kit.rgb('dfeef6'),2,n=2400)))
if __name__=='__main__':
    out=sys.argv[1]; os.makedirs(out,exist_ok=True); pat=[re.compile(p) for p in sys.argv[2:]]; todo=[n for n in J if any(p.search(n) for p in pat)]; k=int(os.environ.get('PART','0'));n=int(os.environ.get('PARTS','1'))
    for x in todo[k::n]:
        if os.path.exists(f'{out}/{x}.m') and not os.environ.get('NEU'): continue
        t=time.time()
        try: h=machen(x,out); print(x,h['t'],'Dreiecke',h['v'],'Ecken',round(time.time()-t,1),'s',flush=True)
        except Exception as e: import traceback; print('FEHLER',x,repr(e),flush=True); traceback.print_exc()
