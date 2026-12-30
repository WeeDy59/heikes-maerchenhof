"""Landschaften: echte 3D-Wiesen mit Halmen, Bach, Feldern, Huegeln. Bildschirmkoordinaten (sx,sy) -> Welt."""
from people import *
import kit
RX0,RX1,RY0,RY1=-14.,14.,-8.5,10.5
def W2(sx,sy): return sx*.70711-sy*1.41421, sx*.70711+sy*1.41421
def noise(seed,scale):
    r=np.random.RandomState(seed); G_=r.rand(64,64)
    def f(x,y):
        x=np.asarray(x)*scale+17.3;y=np.asarray(y)*scale+9.1; o=0;a=.5
        for k in range(4):
            xi=np.floor(x).astype(int);yi=np.floor(y).astype(int);u=x-xi;v=y-yi;u=u*u*(3-2*u);v=v*v*(3-2*v); g=lambda i,j:G_[(xi+i)%64,(yi+j)%64]
            o=o+a*((g(0,0)*(1-u)+g(1,0)*u)*(1-v)+(g(0,1)*(1-u)+g(1,1)*u)*v); x=x*2.03;y=y*2.03;a*=.5
        return o/.9375
    return f
def sm(a,b,x): t=np.clip((np.asarray(x)-a)/(b-a),0,1); return t*t*(3-2*t)
def mesh(V,F,C,kind,smooth=True):
    me=bpy.data.meshes.new('m'); n=len(V); V=np.asarray(V,np.float32); F=np.asarray(F,np.int32); k=F.shape[1]
    me.vertices.add(n); me.vertices.foreach_set('co',V.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,k,dtype=np.int32)); me.update(calc_edges=True)
    a=me.attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.hstack([np.clip(C,0,1),np.ones((n,1))]).astype(np.float32).ravel()); t=me.attributes.new('Tex','FLOAT_VECTOR','POINT'); t.data.foreach_set('vector',V.ravel())
    me.materials.append(mat(kind)); me.polygons.foreach_set('use_smooth',[smooth]*len(me.polygons)); o=bpy.data.objects.new('m',me); bpy.context.scene.collection.objects.link(o); return o
def blades(P,h,col,seed,wd=.03,lean=.6):
    """viele Grashalme auf einmal; P: n x 3, h: n, col: n x 3"""
    r=np.random.RandomState(seed); n=len(P); a=r.rand(n)*6.283; b=r.rand(n)*6.283; l=r.rand(n)*lean; X=np.stack([np.cos(a),np.sin(a),0*a],1)*(wd*(.7+.6*r.rand(n)))[:,None]; D=np.stack([np.cos(b)*l,np.sin(b)*l,1+0*b],1)*np.asarray(h)[:,None]
    V=np.concatenate([P-X/2,P+X/2,P+D*.55-X*.36,P+D*.55+X*.36,P+D*np.array([1.25,1.25,.96])]); i=np.arange(n); F=np.concatenate([np.stack([i,i+n,i+3*n],1),np.stack([i,i+3*n,i+2*n],1),np.stack([i+2*n,i+3*n,i+4*n],1)]); C=np.concatenate([col*.72,col*.72,col*1.0,col*1.0,np.clip(col*1.22,0,1)]); return mesh(V,F,C,'leaf')
class Proto:
    def __init__(s,fn): g=G(4); g.r.seed(id(fn)%97 if 0 else 11); fn(g); s.o=g.build(); s.me=[o.data for o in s.o]; [bpy.data.objects.remove(o) for o in s.o]
    def put(s,x,y,z=0,sc=1,rz=0,M=None):
        for m in s.me: o=bpy.data.objects.new('i',m); o.matrix_world=Matrix((T(x,y,z)@R(0,0,rz)@Sc(sc) if M is None else M).tolist()); bpy.context.scene.collection.objects.link(o)
def fir(g,col=rgb('2f7a4a')):
    g.cyl(0,0,0,.08,.3,WOOD)
    for l in range(6):
        z=.2+l*.27;r=.62-.095*l; g.lathe([(r*.78,z+.06),(.03,z+.45)],dark(col,.3),'leaf',12)
        for k in range(int(170*r+20)): t=rv(g,0,6.28);u=rv(g,.3,1); g.leaf((r*u*math.cos(t)*.6,r*u*math.sin(t)*.6,z+.30*(1-u)+.08),(math.cos(t),math.sin(t),-.45),.26,.07,mix(col,LEAF,rv(g,0,.45)),bend=.15)
def willow(g):
    c=rgb('9dc25a'); g.tube([(0,0,0),(.05,0,.6),(-.04,0,1.2),(0,0,1.6)],.16,.08,WOOD); leaves(g,(0,0,1.75),(.85,.85,.5),1300,c,.16,.06)
    for i in range(95): t=rv(g,0,6.28);r=rv(g,.6,.98); x,y=r*math.cos(t),r*math.sin(t); L=rv(g,.7,1.35); [g.leaf((x*(1+.05*k),y*(1+.05*k),1.8-r*.25-k*L/9),(rv(g,-1,1),rv(g,-1,1),-1.4),.15,.045,mix(c,LEAFL,rv(g,0,.6)),bend=.1) for k in range(9)]
def sun(e=3.0,d=(-.45,-.85,1.75),col=(1,.95,.86),fill=.78,fc=(.72,.84,1)):
    for o in bpy.data.objects:
        if o.type=='LIGHT': o.data.energy=e; o.data.color=col; v=Vector(d); o.rotation_euler=v.to_track_quat('Z','Y').to_euler()
    w=bpy.context.scene.world; 
    for n in w.node_tree.nodes:
        if n.type=='BACKGROUND': n.inputs[1].default_value=fill; n.inputs[0].default_value=(*fc,1)
Z={ # Gras hell/dunkel, Baumkrone, Himmel-Thema
 1:dict(g=('9ccf45','6fae35'),tree='6aa83a',river=5.75,hill='8cc24a',fields=True),
 2:dict(g=('a9d14a','7cb23a'),tree='5f9e3a',river=None,hill='9cc84e',fields=False),
 3:dict(g=('7cc06a','4f9a5c'),tree='4a9a78',river=None,hill='6aa88a',fields=False),
 4:dict(g=('96d05a','68b04a'),tree='7ab84a',river=5.95,hill='8cc86a',fields=False),
 5:dict(g=('9ad06a','6cb05a'),tree='5aa04a',river=6.75,hill='7ab87a',fields=False),
 6:dict(g=('9fd08a','6fae86'),tree='7a7ac0',river=None,hill='8a86c4',fields=False),
 7:dict(g=('c0d24a','93b838'),tree='86ac38',river=None,hill='d0c050',fields=True),
 8:dict(g=('7ab858','4c8a4a'),tree='3f8048',river=5.95,hill='4f8c5a',fields=False),
 9:dict(g=('f6faff','d2e2f4'),tree='b8d4d8',river=None,hill='e2ecf8',fields=False),
 10:dict(g=('a8d850','78b83c'),tree='6cb03e',river=5.95,hill='98cc58',fields=False),
 11:dict(g=('ccd884','a6bc60'),tree='7fa04e',river=6.75,hill='d8cc90',fields=False),
 12:dict(g=('a8e09a','78c48c'),tree='e8a0c8',river=None,hill='c8a8dc',fields=False)}
def zone(k,dry=False):
    z=Z[k]; reset(); r=np.random.RandomState(k); g=G(k); N=noise(k,.35);N2=noise(k+20,1.6);Nh=noise(k+40,.16)
    gl,gd=[rgb(c)*(np.array([.56,.60,.52]) if k!=9 else np.array([.62,.67,.73])) for c in z['g']]; path=rgb({6:'b9a8b8',9:'8f9cb8',8:'a88a60',11:'b09a68',12:'b898b0'}.get(k,'c99f68')); FX=(-12.5,-6.2) if k==1 else (-13.8,13.8); hillc=rgb(z['hill']); rv0=z['river']; lake=k in(5,11); sea=k==11
    py_=4.85 if not lake else 4.2
    pc=lambda sx:py_+.12*np.sin(sx*.6+k)          # Dorfweg hinter dem Hof
    rc=lambda sx:(rv0 or 0)+.35*np.sin(sx*.42+k*1.3)+.12*np.sin(sx*1.1)
    rw=.42 if not lake else 1.25
    rd_=lambda sx,sy:np.abs(sy-rc(sx)) if not sea else np.where(np.asarray(sy)>rc(sx),0.,rc(sx)-np.asarray(sy))
    def H(sx,sy):
        h=.05*N(sx,sy)
        b=6.1 if not lake else 7.9
        if k==4: b=6.0
        hh=(.35+2.2*Nh(sx*1.0+k*7,0*sy))*(1 if not lake else .55)*(0 if sea else 1); 
        h=h+hh*sm(b,b+2.4,sy)*(1.0-.0*sy)
        if rv0: h=h-.38*(1-sm(rw*.72,rw*1.12,rd_(sx,sy)))
        # Rahmen: sanfte Erhebung ganz vorne
        return h
    def C(sx,sy):
        t=np.clip(N(sx,sy)*1.3-.15,0,1)[...,None]; c=gd*(1-t)+gl*t
        q=sm(.34,.12,np.abs(sy-pc(sx))+.22*(N2(sx,sy)-.5)); 
        if k==1:   # Weg ueber die Bruecke (Bruecke verlaeuft nach hinten links)
            for (ax,ay),(bx_,by) in(((4.35,4.8),(4.15,5.45)),((2.2,6.35),(1.4,7.1)),((1.4,7.1),(2.6,8.6))):
                dx,dy=bx_-ax,by-ay; t_=np.clip(((sx-ax)*dx+(sy-ay)*dy)/(dx*dx+dy*dy),0,1); q=np.maximum(q,sm(.28,.12,np.hypot(sx-ax-t_*dx,(sy-ay-t_*dy)*1.3)+.2*(N2(sx,sy)-.5)))
        c=c*(1-q[...,None])+path*(.85+.3*N2(sx*2,sy*2))[...,None]*q[...,None]
        if rv0:
            d=rd_(sx,sy); b=sm(rw*(1.22 if not sea else 1.80+.0),rw*(1.02 if not sea else 1.45),d+(.35*(N2(sx*.6,sy*.6)-.5) if sea else 0))[...,None]; c=c*(1-b)+rgb('f0dcaa' if sea else 'd8bf8c' if lake else 'b99a6a')*b*(1 if not sea else .60+.16*N2(sx*3,sy*3)[...,None]); b=sm(rw*.9,rw*.6,d)[...,None]; c=c*(1-b)+rgb('5f9a8a' if not dry else '8f7450')*b
        m=sm(6.2,8.5,sy)[...,None]*.55; c=c*(1-m)+hillc*m
        if z['fields']:
            f=(sm(FX[0],FX[0]+.3,sx)*sm(FX[1],FX[1]-.3,sx)*sm(6.75,6.85,sy)*sm(8.1,8.0,sy))[...,None]; c=c*(1-f)+rgb('e9bf4f')*(.85+.3*((sx*3)%1<.5))[...,None]*f
        return c
    nx,ny=420,330; SX,SY=np.meshgrid(np.linspace(RX0-1.5,RX1+1.5,nx),np.linspace(RY0-1.5,8.55 if not lake else 9.6,ny)); X,Y=W2(SX,SY); ZZ=H(SX,SY); V=np.stack([X,Y,ZZ],-1).reshape(-1,3); i=(np.arange(ny-1)[:,None]*nx+np.arange(nx-1)[None]).ravel(); mesh(V,np.stack([i,i+1,i+nx+1,i+nx],1),C(SX,SY).reshape(-1,3),'plaster')
    if rv0 and not dry:
        SX,SY=np.meshgrid(np.linspace(RX0-1.5,RX1+1.5,160),np.linspace(rv0-1.9,rv0+(1.9 if not sea else 3.6),40)); X,Y=W2(SX,SY); V=np.stack([X,Y,0*X-.055],-1).reshape(-1,3); i=(np.arange(39)[:,None]*160+np.arange(159)[None]).ravel(); mesh(V,np.stack([i,i+1,i+161,i+160],1),np.tile(rgb('55b6e4') if not lake else rgb('6fc3ee'),(len(V),1)) if not sea else (lambda q:rgb('8fe0e4')*(1-q)+rgb('3f9fe0')*q)(sm(5.4,8.2,SY).reshape(-1,1)),'water')
    # Gras
    n=230000; sx=r.uniform(RX0-.4,RX1+.4,n); sy=r.uniform(RY0-.4,8.55 if not lake else 9.6,n); ph=sm(.40,.16,np.abs(sy-pc(sx))+.2*(N2(sx,sy)-.5)); keep=r.rand(n)>ph*.97
    if rv0 and not sea: keep&=np.abs(sy-rc(sx))>rw*(1.02+.12*r.rand(n))
    if sea: keep&=rd_(sx,sy)+.35*(N2(sx*.6,sy*.6)-.5)>rw*(1.45+.35*r.rand(n)); keep&=r.rand(n)<.35+.75*N(sx,sy)
    if z['fields']: keep&=~((sx>FX[0]+.1)&(sx<FX[1]-.1)&(sy>6.8)&(sy<8.05))
    sx,sy=sx[keep],sy[keep]; X,Y=W2(sx,sy); c=C(sx,sy)*r.uniform(.86,1.16,len(sx))[:,None]; tall=N2(sx*.8+5,sy*.8); h=(.045+.075*tall**2)*(1.0); 
    blades(np.stack([X,Y,H(sx,sy)],1),h,c,k,wd=.026)
    if z['fields']:
        n=26000 if k==1 else 110000; sx=r.uniform(FX[0]+.1,FX[1]-.1,n); sy=6.8+np.floor(r.rand(n)*11)/11*1.22+r.uniform(0,.05,n); X,Y=W2(sx,sy); blades(np.stack([X,Y,H(sx,sy)],1),r.uniform(.24,.36,n),np.tile(rgb('f0c65a'),(n,1))*r.uniform(.8,1.15,n)[:,None],3,wd=.05,lean=.25)
    put=lambda P_,sx,sy,sc=1,dz=0:P_.put(*W2(sx,sy),float(H(np.array(sx),np.array(sy)))+dz,sc,r.uniform(-60,60))
    tc=rgb(z['tree'])
    trees=[Proto(lambda g,s=s:tree(g,1.55,.74,mix(tc*np.array([1.0,1.12,.8]),LEAFL,.2*s),s,n=1500)) for s in range(3)]
    if k==2: trees=[Proto(lambda g,s=s,f=f:tree(g,1.4,.70,[rgb('6aa83a'),rgb('5f9e44'),rgb('86b040')][s],s,fruit=f if s!=1 else None,bloom=None if s!=1 else rgb('ffc3d8'),n=1500)) for s,f in enumerate((TREES['apfelbaum'][2],None,TREES['pfirsichbaum'][2]))]
    if k==3: trees+=[Proto(lambda g:tree(g,1.7,.8,rgb('8f7fd0'),1,n=1500,bloom=rgb('e8dcff')))]
    if k==6: trees=[Proto(lambda g,s=s:tree(g,1.6,.76,c_,s,n=1500,bloom=rgb('f3ecff') if s else None)) for s,c_ in enumerate((rgb('6f7fc8'),rgb('a98fe0'),rgb('5a7aa8')))]
    if k==12: trees=[Proto(lambda g,s=s,c_=c_,b=b:tree(g,1.55+.2*s,.80,rgb(c_),s,n=1500,bloom=rgb(b))) for s,(c_,b) in enumerate((('f0a0c8','fff0f6'),('b89ae8','f4e8ff'),('f4b8d0','ffffff')))]
    if k==9: trees=[Proto(lambda g,s=s:tree(g,1.5,.72,rgb(['dcebf4','c4dce4','eef6fc'][s]),s,n=1500,bloom=rgb('ffffff'))) for s in range(3)]
    if k==10: trees=[Proto(lambda g,s=s,f=f,b=b:tree(g,1.45,.74,[rgb('6cb03e'),rgb('78b848'),rgb('86b040')][s],s,fruit=f,bloom=b,n=1600)) for s,(f,b) in enumerate(((TREES['apfelbaum'][2],None),(None,rgb('fff0f4')),(TREES['apfelbaum'][2],None)))]
    if k==8: trees=[Proto(lambda g,s=s:tree(g,2.1,.95,rgb(['3f8048','5a9450','2f6e50'][s]),s,n=2200)) for s in range(3)]
    firs=Proto(lambda g:fir(g,{6:rgb('3f5f8a'),9:rgb('d4e6ee'),8:rgb('2a6644'),11:rgb('4f8a4a')}.get(k,rgb('2f7a4a')))); bu=[Proto(lambda g,b=b:bush(g,0,0,.42,mix(tc,LEAF,.4) if k!=9 else rgb('dce9f4'),b)) for b in(None,PINK if k not in(6,9) else LAV if k==6 else BERRY,WHITE)]; rk=Proto(lambda g:rock(g,0,0,0,.3,STONE))
    fl=[Proto(lambda g,c=c:[flower(g,(0,0,.10),.055,c,5),g.tube([(0,0,0),(0,0,.10)],.007,.006,LEAF,'leaf',n=4)]) for c in((WHITE,PINK,HONEY,LAV) if k!=6 else (LAV,WHITE,rgb('8ab8ff'),PINK))]
    # Baumreihen auf den Huegeln, nach hinten kleiner
    back=8.5 if not lake else 9.5
    for i in range(0 if sea else 135 if k in(3,6,12) else 170 if k==8 else 105):
        a=r.uniform(-14.4,14.4); b=r.uniform(6.9 if not lake else 8.5,back)
        if k==1 and -13<a<-5.8 and b<8.45: continue
        if k==7 and b<8.2: continue
        if k in(4,8,10) and b<6.7: continue
        if k==10 and min(abs(a-q) for q in(-9.5,-6.4,5.2,8.6))<1.0 and b<8.0: continue
        s=(.95-.22*(b-6.9)) if not lake else .62; P_=firs if (r.rand()<(.45 if k in(1,3,5) else .62 if k==9 else .30 if k==8 else 0 if k in(7,10,12) else .18)) else trees[r.randint(len(trees))]; 
        if k==1 and (abs(a-10.5)<.9 and b<7.6 or abs(a-7.6)<.8 and b<8.2): continue
        put(P_,a,b,s*r.uniform(.85,1.15))
    # Rahmen links/rechts/vorne
    for side in(-1,1):
        for sy in np.linspace(-8.3,5.2,12):
            if rv0 and abs(sy-rc(side*13.2))<rw+.4: continue
            if sea and sy>4.3: continue
            if abs(sy-py_)<.6: continue
            put(trees[r.randint(len(trees))] if r.rand()<.75 or k==12 else firs,side*(13.3+r.uniform(-.3,.6)),sy+r.uniform(-.3,.3),r.uniform(1.05,1.4))
    for sx in np.arange(-12.4,12.7,.62):
        put(bu[r.randint(3)],sx+r.uniform(-.2,.2),-8.2+r.uniform(-.2,.15),r.uniform(.9,1.5))
    for i in range(20): put(rk,r.uniform(-13,13),[py_+r.uniform(.4,.7),r.uniform(-8.1,-7.8)][i%2],r.uniform(.3,.7))
    for i in range(230 if k!=4 else 380):
        a,b=r.uniform(-13.5,13.5),r.uniform(-8.2,8.6)
        if (-12<a<12 and -7.6<b<4.4 and r.rand()<.78) or abs(b-pc(a))<.35 or (rv0 and float(rd_(np.array(a),np.array(b)))<rw*(1.15 if not sea else 1.7)) : continue
        put(fl[r.randint(4)],a,b,r.uniform(.8,1.35))
    if rv0:
        for i in range(70): a=r.uniform(-14,14); s=1 if i%2 and not sea else -1; put(rk,a,float(rc(a))+s*rw*r.uniform(1.0,1.15),r.uniform(.2,.5),-.05)
        rd=Proto(lambda g:[reed(g,rv(g,-.16,.16),rv(g,-.16,.16),0,.7) for _ in range(6)]); lp=Proto(lambda g:lilypad(g,0,0,0,.17,True)); lp2=Proto(lambda g:lilypad(g,0,0,0,.15))
        for i in range(24 if lake else 12): a=r.uniform(-13.6,13.6); put(rd,a,float(rc(a))+(1 if i%3 and not sea else -1)*rw*(1.0 if not sea else 1.6),r.uniform(.8,1.1),.1 if not sea else 0)
        for i in range(0 if sea else 26 if lake else 9 if not dry else 0): a=r.uniform(-13,13); x,y=W2(a,float(rc(a))+r.uniform(-.6,.6)*rw); (lp if i%2 else lp2).put(x,y,-.045,r.uniform(.8,1.3),r.uniform(0,360))
    if k==1:
        with g.at(*W2(10.5,7.3),float(H(np.array(10.5),np.array(7.3)))-.02,sc=.62): gable_house(g,0,0,1.7,1.3,.9,.8,CREAM,BERRY)
        with g.at(*W2(7.6,8.0),float(H(np.array(7.6),np.array(8.0)))-.02,sc=.55): gable_house(g,0,0,1.6,1.3,.9,.8,rgb('f8dcc0'),rgb('5f86b8'))
        for a,b in((-12.6,6.6),): railfence(g,W2(a,b)+(.1,),W2(-6.1,6.6)+(.1,),.42)
    if k==2:
        bl=Proto(lambda g:[berry3(g,(rv(g,-.2,.2),rv(g,-.2,.2),rv(g,.06,.16)),.055,BERRY,HONEY) for _ in range(5)]+[g.leaf((0,0,.02),(rv(g,-1,1),rv(g,-1,1),.8),.22,.13,LEAF) for _ in range(16)]+[flower(g,(rv(g,-.2,.2),rv(g,-.2,.2),.2),.05,WHITE,5) for _ in range(3)])
        for i in range(120): put(bl,r.uniform(-13,13),[r.uniform(5.3,6.6),r.uniform(-8.4,-7.75)][i%4==0],r.uniform(.9,1.4))
    if k==7:
        import plants
        sf=Proto(lambda g:[(g.tube([(x,y,0),(x+.02,y,h)],.02,.016,LEAF,'leaf',n=5),flower(g,(x+.02,y-.03,h),.17,rgb('ffc31e'),13,up=(-.5,-.7,.55)),g.ball(x+.0,y-.05,h+.02,.07,col=rgb('6b4226'),n=8),[g.leaf((x,y,h*u),(rv(g,-1,1),rv(g,-1,1),.2),.24,.13,LEAF) for u in(.3,.5,.7)]) for x,y,h in((-.16,.05,.75),(.12,-.1,.62),(.05,.2,.9))])
        for i in range(120): put(sf,-13.4+26.8*i/119+r.uniform(-.1,.1),[5.75,6.25,-7.95][i%3]+r.uniform(-.2,.2),r.uniform(.8,1.1))
        for a,b in((-9.5,7.4),(-5,7.9),(1.8,7.2),(7,7.7),(11,7.2)): place(D['heuballen'],*W2(a,b),float(H(np.array(a),np.array(b))),.9)
        for a,b,c_ in((-2.2,7.9,rgb('c23b32')),(9.2,8.1,rgb('5f86b8'))):
            with g.at(*W2(a,b),float(H(np.array(a),np.array(b)))-.02,sc=.60): gable_house(g,0,0,1.7,1.3,.9,.8,CREAM,c_)
    if k==8:
        for i in range(70): a=r.uniform(-13.3,13.3);b=[r.uniform(6.75,7.8),r.uniform(-8.3,-7.8),r.uniform(5.25,5.45)][i%3]; x,y=W2(a,b); mush(g,x,y,r.uniform(.10,.42) if b>5.5 else r.uniform(.08,.18),[BERRY,rgb('e0a05a'),rgb('6ad0d8'),rgb('d8c8a0')][i%4],float(H(np.array(a),np.array(b))))
        fe=Proto(lambda g:[g.leaf((.1*math.cos(i),.1*math.sin(i),0),(math.cos(i*.7),math.sin(i*.7),1.1),rv(g,.5,.85),.14,mix(LEAFD,LEAF,g.r.random()),bend=.8) for i in range(22)])
        for i in range(70): put(fe,r.uniform(-13.3,13.3),[r.uniform(6.7,7.4),r.uniform(-8.3,-7.9),r.uniform(5.2,5.45)][i%3],r.uniform(.6,1.1))
    if k==9:
        for a,b in((-9,5.9),(-3.4,6.1),(6.2,5.8),(11.2,6.0)): place(D['schneemann'],*W2(a,b),float(H(np.array(a),np.array(b))),.95)
        for a,b in((-6.3,6.3),(1.4,6.4),(8.8,6.4)): place(D['lichterbaum'],*W2(a,b),float(H(np.array(a),np.array(b))),.95)
        for a,b,c_ in((-11.2,7.4,BERRY),(4.0,7.5,rgb('5f86b8'))):
            with g.at(*W2(a,b),float(H(np.array(a),np.array(b)))-.02,sc=.62): gable_house(g,0,0,1.7,1.3,.9,.8,rgb('f2e2cc'),rgb('f4f8ff'))
    if k==10:
        for a,b,c_ in((-9.5,7.4,BERRY),(-6.4,7.7,rgb('e09a3a')),(5.2,7.5,rgb('5f9e3a')),(8.6,7.3,BERRY)):
            with g.at(*W2(a,b),float(H(np.array(a),np.array(b)))-.02,sc=.62): gable_house(g,0,0,1.7,1.3,.9,.8,CREAM,c_)
        ap=Proto(lambda g:[g.ball(rv(g,-.22,.22),rv(g,-.22,.22),.06,.062,col=[BERRY,rgb('ffb84a')][i%2],n=9) for i in range(6)])
        for i in range(60): put(ap,r.uniform(-13,13),[r.uniform(5.25,5.42),r.uniform(-8.2,-7.8),r.uniform(6.6,7.2)][i%3],r.uniform(.8,1.2))
    if k in(3,6,12):
        for i in range(44 if k!=6 else 12):
            c_=[BERRY,LAV,rgb('6ad0d8'),PINK][i%4]; a=r.uniform(-13.3,13.3);b=[r.uniform(5.4,7.4),r.uniform(-8.2,-7.8)][i%3==0]; x,y=W2(a,b); mush(g,x,y,r.uniform(.10,.30)*(1 if k!=12 else 1.6),c_,float(H(np.array(a),np.array(b))))
        for i in range(12):
            a=r.uniform(-13,13);b=r.uniform(5.5,7.0);x,y=W2(a,b);zz=float(H(np.array(a),np.array(b))); [g.lathe([(.07*s,0),(.08*s,.28*s),(.002,.42*s)],[rgb('a8d8ff'),rgb('d8b8ff')][i%2],'glass',6,smooth=False,M=T(x+.12*j,y+.05*j,zz)@R(j*14-10,j*16-8,0)) for j,s in enumerate((1.2,.8,.6))]
    if k==4:
        for i in range(6): put(Proto(willow) if i==0 else trees[i%3],[-11.8,11.9,-7.6,7.4,1.2,3.4][i],6.85,1.05)
    if sea:
        import neu5
        for a,b,sc_,c_,sl in((-9.6,8.2,.95,BERRY,WHITE),(-3.2,8.75,.62,rgb('4f86b0'),rgb('ffe8c0')),(3.4,8.55,.70,rgb('c23b32'),rgb('e85a5a')),(10.4,8.1,.95,rgb('5f9e3a'),WHITE)):
            x,y=W2(a,b); g.push(T(x,y,-.03)@R(0,0,45)@Sc(sc_)); boat(g,c_); g.cyl(.0,0,.1,.03,1.35,WOOD); g.raw([(.05,0,.35),(.68,.08,.38),(.05,0,1.42)],[(0,1,2)],sl,'cloth'); g.raw([(-.05,0,.38),(-.50,.05,.42),(-.05,0,1.28)],[(0,1,2)],mix(sl,WHITE,.4),'cloth'); g.pop()
        x,y=W2(6.6,8.6); g.push(T(x,y,-.1)@Sc(.75)); rock(g,0,0,-.1,.75,STONE); rock(g,.5,.2,-.15,.5,STONE); [g.lathe([(.26-.03*i,.35+.32*i),(.23-.03*i,.67+.32*i)],[WHITE,BERRY][i%2],'plaster',14) for i in range(4)]; g.lathe([(.17,1.63),(.17,1.85)],rgb('ffe58a'),'glow',12); g.lathe([(.24,1.85),(.001,2.12)],BERRY,'plaster',12); g.pop()
        x,y=W2(-6.6,9.2); g.push(T(x,y,-.1)@Sc(.7)); rock(g,0,0,-.1,.8,STONE); tree(g,1.0,.5,rgb('6aa83a'),1,n=900); g.pop()
        for i in range(60):
            a,b=r.uniform(-13.8,13.8),r.uniform(5.9,9.3); x,y=W2(a,b); q=r.uniform(.18,.5); g.tube([(x-q*.7,y-q*.7,-.045),(x,y,-.03),(x+q*.7,y+q*.7,-.045)],.006,.012,WHITE,'plaster',n=5) if b>float(rc(a))-.6 else None
        for i in range(260):
            a=-14.2+28.4*i/259; b=float(rc(a))-rw*(.98+.05*math.sin(i*.9)); x,y=W2(a,b); g.ball(x,y,-.05,.085,.085,.018,col=WHITE,kind='plaster',n=7)
        sh=Proto(lambda g:neu5.muschel3(g,0,0,.02,.13,rgb('ffc0cc'),rgb('fff0ea'),20,-50))
        for i in range(60): a=r.uniform(-13.4,13.4); put(sh,a,float(rc(a))-rw*r.uniform(1.1,1.45),r.uniform(.8,1.4))
        dg=Proto(lambda g:[grass(g,rv(g,-.2,.2),rv(g,-.2,.2),0,.42,9,rgb('b8c878')) for _ in range(5)])
        for i in range(90): a=r.uniform(-13.6,13.6); b=[r.uniform(4.55,4.85),r.uniform(-8.3,-7.8)][i%3==0]; put(dg,a,b,r.uniform(.8,1.3))
        sr=Proto(lambda g:bush(g,0,0,.40,rgb('6f9a4a'),rgb('ff8fa8')))
        for i in range(26): a=r.uniform(-13.4,13.4); put(sr,a,[r.uniform(4.6,4.8),r.uniform(-8.3,-8.0)][i%2],r.uniform(.8,1.2))
    if k==12:
        import neu5
        for a,b in((-9.8,6.5),(-4.6,6.9),(4.6,6.6),(10.2,6.9)): place(D['feenhaus'],*W2(a,b),float(H(np.array(a),np.array(b))),.95)
        for i in range(90):
            a=r.uniform(-13,13);b=[r.uniform(5.4,8.0),r.uniform(-8.2,-7.8)][i%4==0];x,y=W2(a,b); g.ball(x,y,float(H(np.array(a),np.array(b)))+r.uniform(.3,1.6),r.uniform(.03,.06),col=[rgb('fff2a8'),rgb('ffd0f0'),rgb('d8f0ff')][i%3],kind='glow',n=7)
    if k==5:
        for a in(-6.0,6.4): x,y=W2(a,6.65); g.push(T(x,y,-.02)); boat(g,BERRY if a<0 else rgb('4f86b0')); g.pop()
        isl=Proto(lambda g:[rock(g,0,0,-.1,.55,STONE),tree(g,1.2,.6,rgb('6aa83a'),1,n=1300)]); isl.put(*W2(.6,7.0),-.05,1.0)
    if k==6:
        for a in np.linspace(-11,11,7): 
            b=5.6+.5*math.sin(a); x,y=W2(a,b); zz=float(H(np.array(a),np.array(b))); g.lathe([(.22,0),(.20,.5),(.15,.95),(.001,1.05)],rgb('b8b0cc'),'stone',7,smooth=False,M=T(x,y,zz-.05)@R(5*math.sin(a*3),6*math.cos(a*2),0)); star3(g,(x-.02,y-.24,zz+.55),.10,rgb('ffe58a'),'glow')
    g.build()
    if k==6: sun(2.3,(-.55,-.7,1.5),(.86,.84,1),.80,(.66,.68,1))
    elif k==3: sun(2.7,(-.45,-.85,1.6),(.98,1,.9),.80,(.70,.88,1))
    elif k==12: sun(2.6,(-.5,-.8,1.55),(1,.90,.94),.84,(.92,.80,1))
    elif k==11: sun(3.1,(-.45,-.85,1.75),(1,.96,.86),.82,(.74,.88,1))
    elif k==8: sun(2.5,(-.45,-.85,1.6),(1,1,.86),.74,(.72,.88,.92))
    elif k==9: sun(2.2,(-.55,-.75,1.45),(1,.95,.88),.72,(.74,.84,1))
    else: sun()
def boat(g,c):
    n=11
    for lv,(kk,zz) in enumerate(((.55,.02),(.85,.10),(1.0,.20))):
        for q in(-1,1): g.tube([(t*.62*(.8+.2*kk),q*.26*kk*math.sqrt(max(0,1-t*t)),zz+.10*t*t) for t in np.linspace(-1,1,n)],.045,.045,c if lv!=1 else WHITE,'wood',n=6)
    g.ball(0,0,.08,.50,.22,.05,col=WOOD,kind='wood',n=10); [g.box(x,0,.15,.09,.40,.03,WOODL) for x in(-.22,.22)]; g.beam((-.1,.1,.22),(.4,.55,-.02),.025,WOODL)
def bridge_in(g):
    L=2.0
    for i in range(18): t=i/17*2-1; g.box(t*L/2,0,.30*(1-t*t)+.06,.105,.9,.045,WOODL)
    for q in(-1,1):
        g.tube([(t*L/2,q*.42,.30*(1-t*t)+.38) for t in np.linspace(-1,1,9)],.035,.035,WOOD)
        for t in np.linspace(-1,1,6): g.box(t*L/2,q*.42,.30*(1-t*t)+.02,.06,.06,.42,WOOD)

def place(fn,x,y,z=0,sc=1,rz=0):
    old=set(bpy.data.objects); fn(); M=Matrix((T(x,y,z)@R(0,0,rz)@Sc(sc)).tolist()); bpy.context.view_layer.update()
    for o in [o for o in bpy.data.objects if o not in old]: o.matrix_world=M@o.matrix_world
MR=(-11.,-6.8,11.,7.2)
def karte():
    reset(); r=np.random.RandomState(5); g=G(5); N=noise(5,.4);N2=noise(25,1.8);Nh=noise(45,.3)
    X0,Y0,X1,Y1=MR; wob=lambda a:.35*np.sin(a*1.1)+.2*np.sin(a*2.3+1)
    river=lambda sy:3.6+.55*np.sin(sy*1.1+.6)+.10*sy+1.0*sm(.6,2.0,sy)
    lake=lambda x,y:((x-6.6)/2.7)**2+((y-2.3)/1.25)**2+.18*np.sin(x*2+y*3)
    hill=lambda x,y:np.exp(-(((x-.2)/2.5)**2+((y-4.0)/1.35)**2)**1.6)
    P=[[(-.2,-2.6),(-.1,-.9),(0,.7),(-.1,2.1),(.2,3.1)],[(-.2,-2.6),(-2.6,-3.0),(-5.4,-2.7),(-7.2,-2.4)],[(-.1,-.1),(-2.6,.3),(-4.4,1.3),(-6.2,1.7)],[(-.2,-2.6),(2.1,-2.9),(3.7,-2.7),(5.6,-2.4)],[(0,.7),(1.9,.45),(3.7,.12),(5.4,.05),(7.2,.10),(8.6,.55)],[(-.2,-2.6),(-2.4,-3.4),(-3.4,-4.6),(-3.6,-5.2)],[(5.6,-2.4),(5.2,-3.6),(6.2,-4.7)],[(-4.4,1.3),(-4.6,3.0),(-6.0,4.4),(-7.2,5.2)],[(.2,3.1),(2.6,4.2),(4.8,4.6),(7.4,5.0)]]
    S=[(np.array(a),np.array(b)) for p in P for a,b in zip(p,p[1:])]
    def pd(x,y):
        d=np.full(np.shape(x),9.)
        for a,b in S: ab=b-a; t=np.clip(((x-a[0])*ab[0]+(y-a[1])*ab[1])/(ab@ab),0,1); d=np.minimum(d,np.hypot(x-a[0]-t*ab[0],y-a[1]-t*ab[1]))
        return d+.10*(N2(x,y)-.5)
    wat=lambda x,y:np.minimum(np.abs(x-river(y))/.42+ sm(1.9,2.3,y)*9,lake(x,y))
    def H(x,y): 
        h=.10*N(x,y)+1.25*hill(x,y); e=sm(5.0,7.2,y)*(.4+1.6*Nh(x,0*y)); h=h+e; return h-.3*sm(1.12,.8,wat(x,y))
    def C(x,y):
        t=np.clip(N(x,y)*1.3-.15,0,1)[...,None]; K=np.array([.50,.52,.50]); c=rgb('6fae35')*K*(1-t)+rgb('9ccf45')*K*t
        def tint(c,cx,cy,rx,ry,col): m=np.exp(-(((x-cx)/rx)**2+((y-cy)/ry)**2)**2)[...,None]*.8; return c*(1-m)+rgb(col)*K*(.8+.4*t)*m
        c=tint(c,-6.4,1.9,3,1.7,'5aa86a'); c=tint(c,.2,3.9,2.8,1.4,'9a92c8'); c=tint(c,-7,-2.7,2.8,1.6,'b0cc4a'); c=tint(c,-4.0,-5.8,3.2,1.0,'e0c050'); c=tint(c,7.0,-5.6,3.4,1.2,'4f8c4a'); c=tint(c,7.5,6.0,3.6,1.3,'b0dc58'); m=np.exp(-(((x+7.6)/3.6)**2+((y-6.1)/1.35)**2)**2)[...,None]*.95; c=c*(1-m)+rgb('eaf2fc')*np.array([.80,.84,.88])*(.92+.12*t)*m
        w=wat(x,y); b=sm(1.45,1.12,w)[...,None]; c=c*(1-b)+rgb('cfae78')*.8*b; q=(sm(.22,.13,pd(x,y))*(w>1.2))[...,None]; return c*(1-q)+rgb('c99f68')*(.85+.3*N2(x*2,y*2))[...,None]*q
    nx,ny=460,320; SX,SY=np.meshgrid(np.linspace(X0-1,X1+1,nx),np.linspace(Y0-1,Y1+.0,ny)); X,Y=W2(SX,SY); V=np.stack([X,Y,H(SX,SY)],-1).reshape(-1,3); i=(np.arange(ny-1)[:,None]*nx+np.arange(nx-1)[None]).ravel(); mesh(V,np.stack([i,i+1,i+nx+1,i+nx],1),C(SX,SY).reshape(-1,3),'plaster')
    q=[(1.2,-8),(10.8,-8),(10.8,4.0),(1.2,4.0)]; mesh([W2(*p)+(-.07,) for p in q],[(0,1,2,3)],np.tile(rgb('55b6e4'),(4,1)),'water')
    n=170000; sx=r.uniform(X0-.4,X1+.4,n); sy=r.uniform(Y0-.4,Y1,n); k=(pd(sx,sy)>.19)&(wat(sx,sy)>1.3); sx,sy=sx[k],sy[k]; X,Y=W2(sx,sy); blades(np.stack([X,Y,H(sx,sy)],1),.03+.03*r.rand(len(sx)),C(sx,sy)*r.uniform(.86,1.16,len(sx))[:,None],5,wd=.02)
    z=lambda a,b:float(H(np.array(a),np.array(b)))
    at=lambda fn,a,b,sc,dz=.0:place(fn,*W2(a,b),z(a,b)+dz,sc*1.38)
    at(farmhouse,-1.35,-1.95,.52); at(barn,1.2,-1.95,.40); [at(lambda c=c:(plot_(),plants_crop(c)),a,b,.58,.05) for a,b,c in((-1.8,-3.9,'walderdbeere'),(-.6,-3.9,'weizen'),(.6,-3.9,'karotte'),(1.8,-3.9,'sonnenblume'),(-1.2,-4.55,'lavendel'),(0,-4.55,'kuerbis'),(1.2,-4.55,'tomate'))]
    at(lambda:mill(),-1.7,.85,.42); at(blades_,-1.7,.85,.42); at(lambda:workshop('baeckerei'),1.35,1.35,.36); at(lambda:workshop('binderei'),1.15,-.1,.33); at(lambda:stall(0),-3.1,-1.1,.34); at(lambda:workshop('teestube'),-3.35,1.75,.33)
    at(observatory,.2,4.05,.62); at(boathouse,8.95,1.0,.44); 
    for a,b,cc in((6.6,2.2,BERRY),(8.0,2.7,rgb('4f86b0'))): x,y=W2(a,b); g.push(T(x,y,-.05)@Sc(.7)); boat(g,cc); g.pop()
    x,y=W2(float(river(-2.75)),-2.75); g.push(T(x,y,-.03)@R(0,0,45)@Sc(.62)); bridge_in(g); g.pop(); x,y=W2(float(river(.10)),.10); g.push(T(x,y,-.03)@R(0,0,45)@Sc(.62)); bridge_in(g); g.pop()
    at(D['erdbeer_pavillon'],6.3,-2.3,.60); at(D['feenbrunnen'],7.8,-3.2,.48); at(D['rosenbogen'],5.1,-2.6,.55); at(D['musikpavillon'],8.7,-2.0,.45)
    x,y=W2(-7.0,-2.5); g.push(T(x,y,z(-7.0,-2.5)+.42)); berry3(g,(0,0,0),.55,rgb('ff3a45'),HONEY); g.pop()
    tr=[Proto(lambda g,s=s,f=f:tree(g,1.4,.70,c,s,fruit=f,n=900)) for s,(c,f) in enumerate(((rgb('6ab03a'),TREES['apfelbaum'][2]),(rgb('6fb44a'),None),(rgb('86b040'),TREES['pfirsichbaum'][2]),(rgb('7ab84a'),None)))]; bl=Proto(lambda g:tree(g,1.4,.70,rgb('5f9e44'),1,bloom=rgb('ffc3d8'),n=900)); pu=[Proto(lambda g:tree(g,1.6,.76,rgb('8f7fd0'),2,bloom=rgb('e8dcff'),n=900)),Proto(lambda g:tree(g,1.6,.76,rgb('4a9a88'),1,n=900))]; fi=Proto(lambda g:fir(g)); ff=Proto(lambda g:fir(g,rgb('3f5f9a')))
    put=lambda p,a,b,s:p.put(*W2(a,b),z(a,b)-.01,s*r.uniform(.85,1.15),r.uniform(0,360))
    ok=lambda a,b:pd(np.array(a),np.array(b))>.42 and wat(np.array(a),np.array(b))>1.75
    for i in range(46): 
        t=r.uniform(0,6.28);q=r.uniform(.42,1); a,b=-7+2.5*q*math.cos(t),-2.75+1.5*q*math.sin(t)
        if ok(a,b): put([tr[0],bl,tr[2]][i%3],a,b,.46)
    for i in range(60):
        t=r.uniform(0,6.28);q=r.uniform(.40,1); a,b=-6.5+2.7*q*math.cos(t),2.0+1.6*q*math.sin(t)
        if ok(a,b): put([pu[0],pu[1],fi][i%3],a,b,.52)
    for i in range(12): a,b=-6.5+r.uniform(-1,1),1.8+r.uniform(-.55,.55); x,y=W2(a,b); mush(g,x,y,r.uniform(.12,.30),[BERRY,LAV,rgb('6ad0d8')][i%3],z(a,b))
    for i in range(14): t=i/14*6.28; a,b=.2+2.1*math.cos(t),3.9+1.05*math.sin(t); put(ff,a,b,.45) if (b>3.4 or abs(a)>1.2) else None
    for i in range(330):
        a,b=r.uniform(X0,X1),r.uniform(Y0,Y1-.1)
        if not ok(a,b) or (abs(a)<4.6 and -5.0<b<3.0 and r.rand()<.93) or (3<a<10.2 and -4.2<b<4.2) or ((a+7)/2.3)**2+((b+2.7)/1.3)**2<1 or ((a+6.5)/2.6)**2+((b-1.9)/1.5)**2<1 or ((a-.2)/2.7)**2+((b-4)/1.3)**2<1 or (-7.2<a<-.6 and b<-4.7) or (3.6<a and b<-4.3) or (a<-3.8 and b>4.6) or (a>3.8 and b>4.5): continue
        put([tr[1],tr[3],fi,tr[1]][i%4],a,b,.5)
    fl=[Proto(lambda g,c=c:flower(g,(0,0,.06),.055,c,5)) for c in(WHITE,PINK,HONEY,LAV)]; [put(fl[i%4],a,b,.8) for i,(a,b) in enumerate(zip(r.uniform(X0,X1,420),r.uniform(Y0,Y1,420))) if ok(a,b)]
    rk=Proto(lambda g:rock(g,0,0,0,.3,STONE)); [rk.put(*W2(river(b)+(1 if i%2 else -1)*.47,b),-.02,r.uniform(.2,.4)) for i,b in enumerate(np.linspace(-6.8,.9,42))]
    KN(at,put,g,z,r,W2)
    g.build(); sun()
def KN(at,put,g,z,r,W2):
    """die vier neuen Gebiete auf der Karte"""
    for i in range(3):
        for j in range(9): at(lambda c=['weizen','sonnenblume','weizen'][i]:plants_crop(c),-6.4+j*.62+.31*(i%2),-5.35-i*.42,.52,.02)
    big=[Proto(lambda g,s=s:tree(g,2.0,.95,rgb(['3f8048','2f6e50','5a9450'][s]),s,n=1300)) for s in range(3)]
    for i in range(46): t=r.uniform(0,6.28);q=r.uniform(0,1)**.5; put(big[i%3],7.0+2.9*q*math.cos(t),-5.7+.95*q*math.sin(t),.50)
    for i in range(9): a,b=4.6+i*.62,-4.75+.12*math.sin(i*2); x,y=W2(a,b); mush(g,x,y,r.uniform(.14,.34),[BERRY,rgb('e0a05a'),rgb('6ad0d8')][i%3],z(a,b))
    sn=[Proto(lambda g:fir(g,rgb('d4e6ee'))),Proto(lambda g:tree(g,1.5,.72,rgb('e2eff8'),1,bloom=WHITE,n=900))]
    for i in range(34): t=r.uniform(0,6.28);q=r.uniform(.35,1)**.5; put(sn[i%2],-7.6+2.8*q*math.cos(t),6.0+1.0*q*math.sin(t),.50)
    at(D['schneemann'],-7.9,5.7,.8); at(D['lichterbaum'],-7.0,5.9,.62)
    aa=[Proto(lambda g,s=s,f=f,b=b:tree(g,1.4,.72,rgb('6cb03e'),s,fruit=f,bloom=b,n=1000)) for s,(f,b) in enumerate(((TREES['apfelbaum'][2],None),(None,rgb('fff0f4'))))]
    for i in range(3):
        for j in range(8): put(aa[(i+j)%3==0],4.7+j*.78+.3*(i%2),5.1+i*.75,.44) if not(i==1 and j in(3,4)) else None
    x,y=W2(7.5,5.75)
    with g.at(x,y,z(7.5,5.75)-.02,sc=.62): gable_house(g,0,0,1.7,1.3,.9,.8,CREAM,BERRY)
def plot_(): g=G(3); soil(g,-.5,-.5,.5,.5); g.build()
def plants_crop(c): import plants; plants.crop(c,3).build()
def blades_():
    import buildings; place(buildings.blades,0,-.88,1.86)
def cam_persp(eye,tgt,fov):
    s=bpy.context.scene; c=bpy.data.objects.get('cam') or bpy.data.objects.new('cam',bpy.data.cameras.new('cam'))
    if c.name not in s.collection.objects: s.collection.objects.link(c)
    s.camera=c; c.data.type='PERSP'; c.data.angle=math.radians(fov); c.data.clip_end=500; e=Vector(eye); c.location=e; c.rotation_euler=(Vector(tgt)-e).to_track_quat('-Z','Y').to_euler(); return c
def menu(W_=2560,H_=1200,spp=40):
    """Titelbild: warmer Abend auf dem Hof, perspektivisch"""
    reset(); r=np.random.RandomState(8); g=G(8); N=noise(8,.35);N2=noise(28,1.5);Nh=noise(48,.16)
    # lokale Achsen: a=rechts, d=Tiefe (in Blickrichtung)
    A=np.array([1,1])/S2;Dp=np.array([-1,1])/S2; L2=lambda a,d:(a*A[0]+d*Dp[0],a*A[1]+d*Dp[1])
    pth=lambda d:2.1+.9*np.sin(d*.42)*(d>-6)
    def H(a,d): return .08*N(a,d)+sm(9,26,d)*(.3+2.6*Nh(a,d*.35))+sm(26,60,d)*(.5+4.5*Nh(a*.5+9,0*d))
    def C(a,d):
        t=np.clip(N(a,d)*1.3-.15,0,1)[...,None]; K=np.array([.62,.62,.46]); c=rgb('6fae35')*K*(1-t)+rgb('a9cf45')*K*t; q=(sm(.62,.40,np.abs(a-pth(d))+.2*(N2(a,d)-.5))*(d<5.3))[...,None]; c=c*(1-q)+rgb('cfa468')*(.85+.3*N2(a*2,d*2))[...,None]*q; m=sm(16,60,d)[...,None]*.7; return c*(1-m)+rgb('8fae88')*.7*m
    u=np.linspace(0,1,320); d_=-7+u**2.2*75; nx=340; AA=np.linspace(-1,1,nx)[None]*(9+ (d_[:,None]+7)*.95); DD=np.tile(d_[:,None],(1,nx)); X,Y=L2(AA,DD); V=np.stack([X,Y,H(AA,DD)],-1).reshape(-1,3); i=(np.arange(319)[:,None]*nx+np.arange(nx-1)[None]).ravel(); mesh(V,np.stack([i,i+1,i+nx+1,i+nx],1),C(AA,DD).reshape(-1,3),'plaster')
    n=300000; d=-6.5+r.rand(n)**1.8*30; a=r.uniform(-1,1,n)*(8+(d+7)*.9); k=(np.abs(a-pth(d))+.2*(N2(a,d)-.5)>.48)|(d>5.3); a,d=a[k],d[k]; X,Y=L2(a,d); blades(np.stack([X,Y,H(a,d)],1),(.05+.09*N2(a*.8,d*.8)**2)*(1+.03*np.maximum(d,0)),C(a,d)*r.uniform(.85,1.2,len(a))[:,None],8,wd=.028)
    z=lambda a,d:float(H(np.array(float(a)),np.array(float(d))))
    at=lambda fn,a,d,sc=1,rz=0:place(fn,*L2(a,d),z(a,d)-.02,sc,rz)
    at(farmhouse,3.3,7.2,1.25); at(lambda:mill(),8.9,12.5,1.6); at(blades_,8.9,12.5,1.6); at(barn,-1.9,14.5,1.25); at(well,6.9,3.4,.95)
    at(lambda:person(dict(HEIKE,hat='stroh'),dict(arms=((14,14),(158,34)),mouth='lach',sway=6),yaw=33),3.15,-1.4,1.55)
    at(lambda:huhn(0),1.35,-1.9,1.1,15); at(lambda:kaninchen(0),4.75,-2.0,1.1,-10); at(lambda:huhn(2),.55,-.6,1.0,40)
    import plants
    for i in range(7):
        for j,c in enumerate(('walderdbeere','walderdbeere','sonnenblume')): a,d_=5.3+i*1.02+.35*j,-1.9+j*1.25; x,y=L2(a,d_); place(lambda:(soil_(),plants.crop(c,3).build()),x,y,z(a,d_),.98,45)
    g.push(T(*L2(1.35,5.2),z(1.35,5.2))@R(0,0,45)); picket(g,(-9.5,0,0),(-.2,0,0),.52,WHITE); picket(g,(1.6,0,0),(9,0,0),.52,WHITE); g.pop()
    at(D['rosenbogen'],2.3,5.1,1.15,45)
    tr=[Proto(lambda g,s=s,c=c,b=b,f=f:tree(g,1.6,.78,c,s,bloom=b,fruit=f,n=2400)) for s,(c,b,f) in enumerate(((rgb('6fb03a'),None,TREES['apfelbaum'][2]),(rgb('6fa84a'),rgb('ffc3d8'),None),(rgb('7ab03a'),None,None)))]; fi=Proto(lambda g:fir(g)); bu=[Proto(lambda g,b=b:bush(g,0,0,.42,rgb('6aa83a'),b)) for b in(PINK,WHITE,rgb('ffd36a'))]
    put=lambda p,a,d,s:p.put(*L2(a,d),z(a,d)-.03,s*r.uniform(.9,1.12),r.uniform(0,360))
    put(tr[0],-6.8,1.2,1.75); put(tr[1],-9.4,6.0,2.1); put(tr[0],12.2,5.4,2.1); put(tr[2],-5.4,8.4,1.6)
    for i in range(150):
        d=r.uniform(15,50);a=r.uniform(-1,1)*(9+d*.85)
        if (d<22 and (-5.5<a<14)) or r.rand()<.0 : continue
        put(fi if i%3==0 else tr[i%3],a,d,1.25)
    for i in range(26): a=r.uniform(-11,12); (put(bu[i%3],a,5.0+r.uniform(-.25,.1),1.15) if abs(a-2.3)>1.3 else None)
    for i in range(16): put(bu[i%3],[-7.2+i*.36,5.0+(i-8)*.75][i>7],-3.7+r.uniform(-.2,.2)+(0 if i>7 else .2*abs(i-3)*0),1.25)
    fl=[Proto(lambda g,c=c:[flower(g,(0,0,.14),.075,c,6),g.tube([(0,0,0),(0,0,.14)],.008,.007,LEAF,'leaf',n=4)]) for c in(WHITE,PINK,HONEY,LAV)]
    for i in range(420):
        d=-3.6+r.rand()**1.5*13;a=r.uniform(-1,1)*(7+d*.7)
        if abs(a-pth(d))<.75 and d<5.3 or (4.7<a and d<1.2): continue
        put(fl[i%4],a,d,r.uniform(.6,1.0))
    for (a,d) in((.9,1.9),(3.6,2.6)): at(D['laterne'],a,d,1.0)
    g.build(); sun(4.2,(-1.35,-.35,.86),(1,.74,.46),.62,(.80,.74,.98))
    c=cam_persp((*(np.array(L2(.6,-11.5))),4.1),(*(np.array(L2(.6,6))),1.5),58); s=bpy.context.scene; s.render.resolution_x=W_; s.render.resolution_y=H_; s.render.resolution_percentage=100; s.cycles.samples=spp; s.render.filepath=f'{OUT}/menu.png'; bpy.ops.render.render(write_still=True)
def karte2():
    """Zweites Kartenblatt: links die Muschelbucht, rechts das Feental."""
    import neu5
    reset(); r=np.random.RandomState(12); g=G(12); N=noise(12,.4);N2=noise(32,1.8);Nh=noise(52,.3)
    X0,Y0,X1,Y1=MR; sh=lambda y:-2.6+.9*np.sin(y*.55+.6)+.35*np.sin(y*1.7)+.10*y; fe=lambda x,y:np.exp(-(((x-5.8)/3.9)**2+((y-.6)/3.0)**2)**2)
    P=[[(1.4,-7.4),(1.3,-5.4),(1.0,-3.6),(-.2,-2.2),(-1.2,-1.6)],[(1.0,-3.6),(2.6,-2.6),(4.2,-1.8),(5.5,-1.0)]]; S=[(np.array(a),np.array(b)) for p in P for a,b in zip(p,p[1:])]
    def pd(x,y):
        d=np.full(np.shape(x),9.)
        for a,b in S: ab=b-a; t=np.clip(((x-a[0])*ab[0]+(y-a[1])*ab[1])/(ab@ab),0,1); d=np.minimum(d,np.hypot(x-a[0]-t*ab[0],y-a[1]-t*ab[1]))
        return d+.10*(N2(x,y)-.5)
    def H(x,y):
        h=.10*N(x,y)+sm(4.4,7.2,y)*(.5+1.7*Nh(x,0*y))*sm(-1,2,x-sh(y)); return h-.34*sm(.25,-.35,x-sh(y))
    def C(x,y):
        t=np.clip(N(x,y)*1.3-.15,0,1)[...,None]; K=np.array([.50,.52,.50]); c=rgb('7cb23a')*K*(1-t)+rgb('a9d14a')*K*t; m=fe(x,y)[...,None]*.9; c=c*(1-m)+(rgb('f0b8dc')*(1-t)+rgb('c8a8ec')*t)*K*1.15*m
        d=x-sh(y)+.5*(N2(x*.8,y*.8)-.5); b=sm(1.5,1.0,d)[...,None]; c=c*(1-b)+rgb('f0dcaa')*(.58+.16*N2(x*3,y*3)[...,None])*b; q=(sm(.24,.14,pd(x,y)))[...,None]*(1-b); return c*(1-q)+rgb('b88c58')*(.85+.3*N2(x*2,y*2))[...,None]*q
    nx,ny=460,320; SX,SY=np.meshgrid(np.linspace(X0-1,X1+1,nx),np.linspace(Y0-1,Y1,ny)); X,Y=W2(SX,SY); V=np.stack([X,Y,H(SX,SY)],-1).reshape(-1,3); i=(np.arange(ny-1)[:,None]*nx+np.arange(nx-1)[None]).ravel(); mesh(V,np.stack([i,i+1,i+nx+1,i+nx],1),C(SX,SY).reshape(-1,3),'plaster')
    SX,SY=np.meshgrid(np.linspace(X0-1,1.6,80),np.linspace(Y0-1,Y1,80)); X,Y=W2(SX,SY); V=np.stack([X,Y,0*X-.07],-1).reshape(-1,3); q=sm(.4,5.5,sh(SY)-SX).reshape(-1,1); i=(np.arange(79)[:,None]*80+np.arange(79)[None]).ravel(); mesh(V,np.stack([i,i+1,i+81,i+80],1),rgb('8fe0e4')*(1-q)+rgb('3f9fe0')*q,'water')
    n=170000; sx=r.uniform(X0-.4,X1+.4,n); sy=r.uniform(Y0-.4,Y1,n); k=(pd(sx,sy)>.20)&(sx-sh(sy)+.5*(N2(sx*.8,sy*.8)-.5)>1.35); sx,sy=sx[k],sy[k]; X,Y=W2(sx,sy); blades(np.stack([X,Y,H(sx,sy)],1),.03+.03*r.rand(len(sx)),C(sx,sy)*r.uniform(.86,1.16,len(sx))[:,None],12,wd=.02)
    z=lambda a,b:float(H(np.array(a),np.array(b))); at=lambda fn,a,b,sc,dz=0.:place(fn,*W2(a,b),z(a,b)+dz,sc*1.38)
    at(neu5.fischerhaus,-1.0,.7,.52); at(neu5.feenbaum,5.9,1.3,.62); at(D['feenhaus'],3.6,.9,.42); at(D['feenhaus'],8.3,.5,.46); at(D['sandburg'],-1.9,-3.3,.42); at(D['muschelbrunnen'],1.0,-.6,.30) if 0 else None
    for y in(-.1,):
        for i in range(9): x,yy=W2(-2.3-i*.27,y-.0); g.box(x,yy,.06,.33,.60,.04,WOODL,rz=45)
        for i in(1,4,7): 
            for q in(-.24,.24): x,yy=W2(-2.3-i*.27,y+q*.7); g.cyl(x,yy,-.1,.03,.34,WOOD,n=8)
    x,y=W2(-7.4,3.6); g.push(T(x,y,-.1)@Sc(1.15)); [rock(g,a,b,-.1,c,STONE) for a,b,c in((0,0,.75),(.6,.3,.5),(-.5,.4,.45))]; [g.lathe([(.28-.03*i,.35+.34*i),(.25-.03*i,.69+.34*i)],[WHITE,BERRY][i%2],'plaster',16) for i in range(5)]; g.lathe([(.16,2.05),(.16,2.30)],rgb('ffe58a'),'glow',12); g.lathe([(.24,2.30),(.001,2.60)],BERRY,'plaster',14); g.pop()
    for a,b,sc_,c_,sl in((-6.2,-.6,.85,BERRY,rgb('e85a5a')),(-8.8,-3.2,.75,rgb('4f86b0'),WHITE),(-5.0,-4.6,.62,rgb('5f9e3a'),rgb('ffe8c0')),(-9.4,1.2,.6,rgb('e09a3a'),WHITE),(-4.9,5.6,.5,rgb('4f86b0'),WHITE)):
        x,y=W2(a,b); g.push(T(x,y,-.05)@R(0,0,45)@Sc(sc_)); boat(g,c_); g.cyl(0,0,.1,.03,1.35,WOOD); g.raw([(.05,0,.35),(.68,.08,.38),(.05,0,1.42)],[(0,1,2)],sl,'cloth'); g.raw([(-.05,0,.38),(-.50,.05,.42),(-.05,0,1.28)],[(0,1,2)],mix(sl,WHITE,.4),'cloth'); g.pop()
    x,y=W2(-9.6,6.0); g.push(T(x,y,-.1)); rock(g,0,0,-.1,.9,STONE); tree(g,1.0,.6,rgb('6aa83a'),1,n=900); g.pop()
    for i in range(110):
        a,b=r.uniform(X0,-1),r.uniform(Y0,Y1); 
        if a>float(sh(b))-.6: continue
        x,y=W2(a,b); q=r.uniform(.12,.3); g.tube([(x-q*.7,y-q*.7,-.06),(x,y,-.045),(x+q*.7,y+q*.7,-.06)],.006,.012,WHITE,'plaster',n=5)
    for i in range(240): b=Y0-.3+14.4*i/239; a=float(sh(b))-.10+.05*math.sin(i*.8); x,y=W2(a,b); g.ball(x,y,-.06,.07,.07,.018,col=WHITE,kind='plaster',n=7)
    pk=[Proto(lambda g,c=c,b=b,s=s:tree(g,1.5,.74,rgb(c),s,bloom=rgb(b),n=900)) for s,(c,b) in enumerate((('f0a0c8','fff0f6'),('b89ae8','f4e8ff'),('f4b8d0','ffffff')))]; gr=[Proto(lambda g,s=s,c=c:tree(g,1.4,.70,rgb(c),s,n=900)) for s,c in enumerate(('6ab03a','86b040','7ab84a'))]+[Proto(lambda g:fir(g))]
    put=lambda p,a,b,s:p.put(*W2(a,b),z(a,b)-.01,s*r.uniform(.85,1.15),r.uniform(0,360))
    ok=lambda a,b:pd(np.array(a),np.array(b))>.45 and a-float(sh(b))>1.7
    for i in range(170):
        t=r.uniform(0,6.28);q=r.uniform(.50,1.08); a,b=5.8+4.0*q*math.cos(t),.6+3.2*q*math.sin(t)
        if ok(a,b) and a<X1+.2 and not(math.hypot(a-5.9,(b-1.0)*1.1)<1.5 or (abs(a-5.6)<1.3 and -2.2<b<0)): put(pk[i%3],a,b,.55)
    for i in range(330):
        a,b=r.uniform(-1,X1),r.uniform(Y0,Y1-.1)
        if not ok(a,b) or float(fe(np.array(a),np.array(b)))>.05 or (b>-5.0 and b<4.2 and r.rand()<.72): continue
        put(gr[i%4],a,b,.5)
    for i in range(30): a,b=5.8+r.uniform(-3,3),r.uniform(-1.7,2.6); x,y=W2(a,b); (mush(g,x,y,r.uniform(.14,.34),[BERRY,LAV,rgb('6ad0d8'),PINK][i%4],z(a,b)) if ok(a,b) else None)
    for i in range(60): a,b=5.8+r.uniform(-3.6,3.6),.6+r.uniform(-2.6,3.0); x,y=W2(a,b); g.ball(x,y,z(a,b)+r.uniform(.3,1.5),r.uniform(.03,.055),col=[rgb('fff2a8'),rgb('ffd0f0'),rgb('d8f0ff')][i%3],kind='glow',n=7)
    fl=[Proto(lambda g,c=c:[flower(g,(0,0,.10),.06,c,5),g.tube([(0,0,0),(0,0,.10)],.007,.006,LEAF,'leaf',n=4)]) for c in(WHITE,PINK,HONEY,LAV)]
    for i in range(260): 
        a,b=r.uniform(-1,X1),r.uniform(Y0,5); 
        if ok(a,b): put(fl[i%4],a,b,1.0)
    g.build(); sun()
def soil_(): g=G(4); soil(g,-.5,-.5,.5,.5); g.build()
def register(job):
    for k in Z: job(f'zone_{k}',lambda k=k:zone(k),ppu=int(os.environ.get('ZP','96')),shadow=False,rect=(RX0,RY0,RX1,RY1),spp=int(os.environ.get('ZS','28')))
    job('zone_4_alt',lambda:zone(4,True),ppu=int(os.environ.get('ZP','96')),shadow=False,rect=(RX0,RY0,RX1,RY1),spp=int(os.environ.get('ZS','28')))
    job('angelmeer',lambda:zone(11),ppu=110,shadow=False,rect=(-2.6,3.9,8.6,10.2),spp=24)
    job('karte2',karte2,ppu=int(os.environ.get('ZP','96')),shadow=False,rect=MR,spp=int(os.environ.get('ZS','28')))
    job('karte',karte,ppu=int(os.environ.get('ZP','96')),shadow=False,rect=MR,spp=int(os.environ.get('ZS','28')))
