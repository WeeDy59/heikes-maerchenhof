from kit import *
WOOD=rgb('b07a45'); WOODL=rgb('d9a768'); WOODD=rgb('7a4e2c'); CREAM=rgb('fbeccb'); BERRY=rgb('d8323a'); BERRYD=rgb('a81f2c')
STONE=rgb('b3aa9c'); STONEL=rgb('cfc7b8'); LEAF=rgb('5f9e33'); LEAFL=rgb('8fc248'); LEAFD=rgb('37702a'); HONEY=rgb('f5b83a'); SOIL=rgb('7d5232'); SKY=rgb('8cc6ea')
LAV=rgb('9a7bd0'); PINK=rgb('f59ab8'); WHITE=rgb('fffaf0'); IRON=rgb('4c4650')
def rv(g,a,b): return a+(b-a)*g.r.random()
def shingles(g,p0,p1,p2,p3,col,size=.2,th=.035,kind='shingle',jit=.16,back=True):
    """Dachflaeche: p0,p1 Traufe (links,rechts), p2,p3 First (rechts,links)"""
    p0,p1,p2,p3=[np.array(p,float) for p in(p0,p1,p2,p3)]
    n=np.cross(p1-p0,p3-p0); n/=np.linalg.norm(n)
    g.raw([p0,p1,p2,p3,p0-n*.05,p1-n*.05,p2-n*.05,p3-n*.05],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(3,2,6,7),(0,3,7,4)],dark(col,.45),kind)
    H=(np.linalg.norm(p3-p0)+np.linalg.norm(p2-p1))/2; rows=max(2,int(H/(size*.72)))
    for i in range(rows+1):
        t=i/(rows+.35); a=p0+(p3-p0)*t; b=p1+(p2-p1)*t; L=np.linalg.norm(b-a); X=(b-a)/L; up=np.cross(n,X)
        x=-size*.5*(i%2)
        while x<L-.01:
            w=size*rv(g,.86,1.08); x0=max(x,0); x1=min(x+w,L); 
            if x1-x0>.03:
                c=g.j(col,jit); h=size*1.0; lift=th*rv(g,.7,1.5)
                q=lambda u,v,z:a+X*u+up*v+n*z
                m=(x0+x1)/2; dy=rv(g,-.012,.012)
                pr=[(x0+.006,.03),(m,-.012),(x1-.006,.03),(x1-.006,h),(x0+.006,h)]
                top=[q(u,v+dy,.012+lift*(1-v/h)) for u,v in pr]; bot=[q(u,v+dy,0) for u,v in pr]
                g.raw(top+bot,[(0,1,2,3,4),(0,5,6,1),(1,6,7,2),(2,7,8,3),(4,9,5,0)],c,kind,tex=None)
            x+=w
def planks(g,p,q,h,col,w=.16,th=.05,vertical=True,jit=.1,top=None,kind='wood'):
    """Bretterwand von p nach q, Hoehe h (oder top(t))"""
    p=np.array(p,float);q=np.array(q,float);L=np.linalg.norm(q-p);X=(q-p)/L;Z=np.array([0,0,1.]);Y=np.cross(Z,X)
    M=np.eye(4);M[:3,0]=X;M[:3,1]=Y;M[:3,2]=Z;M[:3,3]=p; g.push(M)
    if vertical:
        n=max(1,round(L/w)); ww=L/n
        for i in range(n):
            x=(i+.5)*ww; hh=h if top is None else top(x/L)
            g.box(x,0,0,ww*.965,th*rv(g,.8,1.3),hh,col,kind,jit=jit)
    else:
        n=max(1,round(h/w)); ww=h/n
        for i in range(n): g.box(L/2,0,i*ww,L,th*rv(g,.8,1.3),ww*.96,col,kind,jit=jit)
    g.pop()
def window(g,x,y,z,w,h,face,frame=CREAM,glass=rgb('7fb7d8'),shut=None,box=True,lit=False,arch=False):
    """face 'l' = -y-Wand, 'r' = +x-Wand"""
    rz=0 if face=='l' else 90
    with g.at(x,y,z,0,0,rz):
        g.box(0,-.0,0,w,.05,h,rgb('ffd98a') if lit else glass,'glow' if lit else 'glass',jit=.02)
        t=.045
        for q in(-1,1): g.box(q*w/2,-.03,-t/2,t,.07,h+t,frame,'wood')
        g.box(0,-.03,-t/2,w+t,.07,t,frame,'wood'); g.box(0,-.035,h-t/2,w+t*2.4,.09,t*1.2,frame,'wood')
        g.box(0,-.03,0,t*.55,.055,h,frame,'wood'); g.box(0,-.03,h*.52,w,.055,t*.55,frame,'wood')
        if shut is not None:
            for q in(-1,1):
                g.box(q*(w/2+w*.27),-.03,-.01,w*.42,.04,h+.02,shut,'wood')
                for k in range(3): g.box(q*(w/2+w*.27),-.052,h*(.18+.28*k),w*.30,.015,.03,dark(shut,.2),'wood')
        if box:
            g.box(0,-.11,-.14,w*1.15,.14,.1,WOOD,'wood')
            for i in range(int(w/.035)): flower(g,(-w*.52+i*w*1.04/max(1,int(w/.035)-1),-.13+rv(g,-.05,.05),-.03+rv(g,-.02,.06)),.04,[BERRY,PINK,WHITE][i%3],5)
            for i in range(int(w/.03)): g.leaf((rv(g,-w*.55,w*.55),-.12,-.05),(rv(g,-.6,.6),-1,rv(g,-.6,.8)),.09,.05,LEAF)
def door(g,x,y,z,w,h,face,col,frame=WOODL,arch=True,heart=True):
    rz=0 if face=='l' else 90
    with g.at(x,y,z,0,0,rz):
        n=max(3,round(w/.12)); ww=w/n
        for i in range(n):
            t=(i+.5)/n*2-1; hh=h-(h*.22*(t*t) if arch else 0)
            g.box((i+.5)*ww-w/2,-.02,0,ww*.94,.05,hh,col,'wood',jit=.06)
        for k in(.2,.66): g.box(0,-.055,h*k,w*.9,.02,.055,dark(col,.25),'wood')
        for q in(-1,1): g.box(q*(w/2+.035),-.03,0,.075,.09,h*(.8 if arch else 1),frame,'wood')
        if arch:
            P=[(-w/2-.035,-.03,h*.76),(-w*.33,-.03,h*.96),(0,-.03,h*1.06),(w*.33,-.03,h*.96),(w/2+.035,-.03,h*.76)]; g.tube(P,.045,.045,frame,'wood')
        else: g.box(0,-.03,h,w+.2,.1,.08,frame,'wood')
        g.ball(w*.32,-.07,h*.45,.03,col=HONEY,kind='metal',n=6)
        if heart: heart3(g,(0,-.06,h*.72),.07,CREAM)
        g.box(0,-.13,-.02,w+.2,.24,.05,STONE,'stone')
def heart3(g,p,s,col,kind='flat',th=.02,axis='y'):
    V=[];n=22
    for i in range(n):
        t=2*math.pi*i/n; V.append((s*.062*16*math.sin(t)**3,s*.062*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))))
    f=[(p[0]+a,p[1]-th,p[2]+b) for a,b in V]; b=[(p[0]+a,p[1]+th,p[2]+c) for a,c in V]
    g.raw(f+b,[tuple(range(n)[::-1])]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],col,kind)
def flower(g,p,r,col,n=5,center=None,up=(0,-.35,1),kind='leaf',layers=1,cup=.35):
    p=np.array(p,float);u=np.array(up,float);u/=np.linalg.norm(u);a=np.cross(u,[.2,.9,.1]);a/=np.linalg.norm(a);b=np.cross(u,a);o=rv(g,0,6)
    for l in range(layers):
        for i in range(n):
            t=o+l*math.pi/n+2*math.pi*i/n; d=a*math.cos(t)+b*math.sin(t)+u*(cup*(1+l*.8)); g.leaf(p+u*.004*l,d,r*(1-l*.22),r*(1.25 if n<=6 else 2.7/n*1.5),col if l==0 else light(col,.15*l),up=u,bend=.25,kind=kind,fold=.1,jit=.07,shape=[.25,.9,1,.7])
    c=rgb('f8c43a') if center is None else center
    g.ball(*(p+u*r*.12),r*.26,r*.26,r*.2,col=c,kind='flat',n=5,jit=.1)
def leaves(g,c,rad,n,col,L=.13,w=.075,squash=1,jit=.2,inner=.55,down=.35):
    """Laubkugel aus Einzelblaettern"""
    c=np.array(c,float); rad=np.array(rad if hasattr(rad,'__len__') else (rad,)*3,float)
    g.ball(*c,*(rad*.80),col=dark(col,.55),kind='flat',n=8)
    for i in range(n):
        z=1-2*(i+.5)/n; t=i*2.39996+rv(g,-.3,.3); s=math.sqrt(1-z*z); d=np.array([s*math.cos(t),s*math.sin(t),z])
        k=rv(g,.80,1.03); p=c+d*rad*k
        sun=max(0,np.dot(d,[-.3,-.57,.76])); cc=mix(dark(col,.35),light(col,.16),min(1,.25+.75*sun+rv(g,-.15,.2)))
        o=d+np.array([rv(g,-.7,.7),rv(g,-.7,.7),rv(g,-.7,.4)-down]); g.leaf(p,o,L*rv(g,.75,1.25),w*rv(g,.8,1.2),cc,up=d,bend=.35,jit=jit*.6)
def grass(g,x,y,z,h,n,col=LEAF,spread=.06,w=.018):
    for i in range(n):
        a=rv(g,0,6.28); r=rv(g,0,spread); l=rv(g,.25,.8); g.leaf((x+math.cos(a)*r,y+math.sin(a)*r,z),(math.cos(a)*l,math.sin(a)*l,1),h*rv(g,.6,1.15),w,mix(col,LEAFL,rv(g,0,.7)),up=(math.cos(a),math.sin(a),.1),bend=-.3 if 0 else .3,fold=.4,shape=[1,.85,.5,.05])
def rock(g,x,y,z,s,col=STONE,flat=.65):
    n=7;V=[];F=[];m=12; o=[rv(g,0,9) for _ in range(6)]
    for i in range(n+1):
        t=math.pi*i/n
        for q in range(m):
            a=2*math.pi*q/m; k=1+.13*math.sin(a*2+o[0])*math.sin(t*2+o[1])+.1*math.sin(a*3+o[2])+.07*math.sin(t*4+o[3]); V.append((x+s*k*math.sin(t)*math.cos(a),y+s*k*math.sin(t)*math.sin(a)*.85,z+s*flat*k*math.cos(t)+s*flat*.45))
    for i in range(n):
        for q in range(m): F.append((i*m+q,(i+1)*m+q,(i+1)*m+(q+1)%m,i*m+(q+1)%m))
    g.raw(V,F,g.j(col,.12),'stone',True)
def picket(g,p,q,h=.34,col=WOODL,step=.13,rails=True,post=True):
    p=np.array(p,float);q=np.array(q,float);L=np.linalg.norm(q-p);X=(q-p)/L;a=math.degrees(math.atan2(X[1],X[0])); n=max(1,round(L/step))
    with g.at(*p,rz=a):
        for z in(.3,.72): g.box(L/2,.02,h*z-.02,L,.025,.045,col,'wood')
        for i in range(n+1):
            x=L*i/n; hh=h*rv(g,.94,1.06); w=.062
            g.box(x,0,0,w,.03,hh*.86,col,'wood',rx=rv(g,-2,2),ry=rv(g,-2.5,2.5)); g.box(x,0,hh*.85,w,.03,.055,col,'wood',taper=.15)
def railfence(g,p,q,h=.36,col=WOOD,step=.62):
    p=np.array(p,float);q=np.array(q,float);L=np.linalg.norm(q-p);X=(q-p)/L;a=math.degrees(math.atan2(X[1],X[0])); n=max(1,round(L/step))
    with g.at(*p,rz=a):
        for i in range(n+1): g.cyl(L*i/n,0,0,.036,h*rv(g,.95,1.12),col,r2=.03,n=8)
        for i in range(n):
            for z in(.36,.78): g.beam((L*i/n-.03,.03,h*(z+rv(g,-.05,.05))),(L*(i+1)/n+.03,.03,h*(z+rv(g,-.05,.05))),.035,light(col,.15),h=.055)
def gable_house(g,x,y,L,W,h,rh,wall,roofc,beam=WOODD,over=.16,size=.2,timber=True,ridge='x',found=True,kind='plaster',zo=0):
    """Haus mit Mittelpunkt x,y; First entlang 'x' oder 'y'."""
    rot=0 if ridge=='x' else 90
    with g.at(x,y,zo,rz=rot):
        if ridge=='y': L,W=W,L
        if found:
            n=int((L+W)*2/.22); 
            g.box(0,0,0,L+.08,W+.08,.13,STONE,'stone')
            for i in range(int(L/.2)): 
                for q in(-1,1): rock(g,-L/2+.1+i*.2,q*(W/2+.03),0,.1,STONEL if i%2 else STONE)
            for i in range(int(W/.2)): 
                for q in(-1,1): rock(g,q*(L/2+.03),-W/2+.1+i*.2,0,.1,STONEL if i%2 else STONE)
        z0=.1 if found else 0
        g.box(0,0,z0,L,W,h-z0,wall,kind,jit=.02)
        a,b=L/2,W/2
        g.raw([(-a,-b,h),(-a,b,h),(-a,0,h+rh),(a,-b,h),(a,b,h),(a,0,h+rh)],[(0,2,1),(3,4,5)],wall,kind)
        if timber:
            t=.075; e=.018
            for sx in(-1,1):
                for sy in(-1,1): g.box(sx*a,sy*b,z0,t*1.2,t*1.2,h-z0,beam)
            for sy in(-1,1):
                for z in(z0+.02,h*.55,h-.05): g.beam((-a,sy*(b+e),z),(a,sy*(b+e),z),t*.5,beam,h=t)
                n=max(2,round(L/.62))
                for i in range(1,n): g.beam((-a+L*i/n,sy*(b+e),z0),(-a+L*i/n,sy*(b+e),h),t*.5,beam,h=t*.9)
                for i in range(n): 
                    x0=-a+L*i/n;x1=x0+L/n
                    if i in(0,n-1): g.beam((x0 if i==0 else x1,sy*(b+e),h*.55),(x1 if i==0 else x0,sy*(b+e),z0),t*.45,beam,h=t*.8)
            for sx in(-1,1):
                for z in(z0+.02,h*.55,h-.03): g.beam((sx*(a+e),-b,z),(sx*(a+e),b,z),t*.5,beam,h=t)
                g.beam((sx*(a+e),0,h),(sx*(a+e),0,h+rh*.95),t*.5,beam,h=t)
                for q in(-1,1): g.beam((sx*(a+e),q*b*.62,h),(sx*(a+e),0,h+rh*.72),t*.5,beam,h=t*.8); g.beam((sx*(a+e),q*b*.45,z0),(sx*(a+e),q*b*.45,h),t*.5,beam,h=t*.8)
        k=over/b; lo=h-rh*k
        ax=a+over
        shingles(g,(-ax,-b-over,lo),(ax,-b-over,lo),(ax,0,h+rh),(-ax,0,h+rh),roofc,size)
        shingles(g,(ax,b+over,lo),(-ax,b+over,lo),(-ax,0,h+rh),(ax,0,h+rh),roofc,size)
        n=int(2*ax/.17)
        for i in range(n): g.box(-ax+(i+.5)*2*ax/n,0,h+rh-.02,2*ax/n*1.12,.13,.07,dark(roofc,.08),'shingle',jit=.14)
        for sx in(-1,1):
            for q in(-1,1): g.beam((sx*(ax+.01),q*(b+over+.02),lo-.05),(sx*(ax+.01),0,h+rh-.02),.05,CREAM if timber else WOODL,h=.12)
def chimney(g,x,y,z,h,s=.2,col=rgb('b8644a')):
    n=int(h/.075)
    for i in range(n):
        for q in range(2):
            for r in range(2):
                o=(i%2)*.012; g.box(x+(q-.5)*s*.52+o,y+(r-.5)*s*.52-o,z+i*h/n,s*.5,s*.5,h/n*.92,col,'stone',jit=.18)
    g.box(x,y,z+h,s*1.3,s*1.3,.05,STONE,'stone'); g.cyl(x,y,z+h+.05,s*.24,.12,rgb('c9764f'),'plaster',r2=.2*s,n=10)
def tree(g,h=1.5,crown=.72,col=LEAF,seed=0,fruit=None,bloom=None,trunk=WOOD,n=2600,nf=34):
    r=g.r; tw=.085
    g.tube([(0,0,-.03),(.02,.01,h*.22),(-.02,.02,h*.45),(0,0,h*.8)],tw*1.25,tw*.5,trunk)
    for a in range(5):
        t=a*1.256+.4; g.tube([(math.cos(t)*tw*2.3,math.sin(t)*tw*2.3,-.02),(math.cos(t)*tw*.9,math.sin(t)*tw*.9,.07),(0,0,.25)],.035,.05,trunk)
        g.tube([(0,0,h*.4),(math.cos(t+.5)*.25,math.sin(t+.5)*.25,h*.6),(math.cos(t+.5)*.45,math.sin(t+.5)*.45,h*.78)],.045,.015,trunk)
    bl=[(0,0,h*.86,crown*.78)]
    for a in range(6):
        t=a*1.047+seed; bl.append((math.cos(t)*crown*.52,math.sin(t)*crown*.52,h*(.70+.07*((a*7+seed)%3)),crown*.5))
    for a in range(3): t=a*2.09+seed+.5; bl.append((math.cos(t)*crown*.3,math.sin(t)*crown*.3,h*1.1,crown*.46))
    tot=sum(b[3]**2 for b in bl)
    for x,y,z,s in bl: leaves(g,(x,y,z),(s,s,s*.86),int(n*s*s/tot),col,L=.125,w=.078)
    # sichtbare Aussenpunkte fuer Fruechte und Blueten
    def surf(k):
        P=[]
        for i in range(4000):
            b=bl[r.randrange(len(bl))]; d=np.array([r.gauss(0,1) for _ in range(3)]); d/=np.linalg.norm(d)
            if d@CAMF>-.25: continue
            p=np.array(b[:3])+d*b[3]*np.array([1,1,.86])*1.04
            if any(np.linalg.norm((p-np.array(q[:3]))/np.array([1,1,.86]))<q[3]*1.0 for q in bl if q is not b): continue
            if any(np.linalg.norm(p-q[0])<k for q in P): continue
            P.append((p,d))
        return P
    if bloom is not None:
        for p,d in surf(.10): flower(g,p,.062,bloom,5,up=d,cup=.3)
    if fruit:
        for i,(p,d) in enumerate(surf(.20)): fruit(g,p+d*.02-np.array([0,0,.05]),i)
def soil(g,x0,y0,x1,y1,col=SOIL,wet=False,rows=True):
    c=dark(col,.42) if wet else col; L=x1-x0; W=y1-y0; m=.06
    nx=int(L*26);ny=int(W*26);V=[];F=[];C=[]
    for j in range(ny+1):
        for i in range(nx+1):
            x=x0+m+(L-2*m)*i/nx; y=y0+m+(W-2*m)*j/ny; e=min(i,nx-i,j,ny-j); k=min(1,e/3)
            z=k*(.035+.028*math.sin(y*math.pi*2*4)+.012*g.r.random())
            V.append((x+g.r.uniform(-.01,.01),y+g.r.uniform(-.01,.01),z)); C.append(c*(.86+.28*g.r.random())*(1+.5*(z-.035)/.035*.35))
    for j in range(ny):
        for i in range(nx): a=j*(nx+1)+i; F.append((a,a+1,a+nx+2,a+nx+1))
    g.raw(V,F,np.clip(C,0,1),'soil',True)
    for i in range(int(L*W*22)): rock(g,rv(g,x0+.1,x1-.1),rv(g,y0+.1,y1-.1),.03,rv(g,.012,.028),light(c,.15) if i%2 else dark(c,.2))
    n=int((L+W)*2/.05)
    for i in range(n):
        t=rv(g,0,2*(L+W)); 
        if t<L: x,y=x0+t,y0+.03
        elif t<L+W: x,y=x1-.03,y0+t-L
        elif t<2*L+W: x,y=x1-(t-L-W),y1-.03
        else: x,y=x0+.03,y1-(t-2*L-W)
        grass(g,x+rv(g,-.03,.03),y+rv(g,-.03,.03),0,rv(g,.05,.10),3,spread=.03,w=.016)
