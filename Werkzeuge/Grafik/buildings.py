from arch import *
from plants import berry3,gourd,rose3,CROPS
ROOF2=rgb('6d7fae'); TEAL=rgb('4f9c98'); BRICK=rgb('c06a50')
def flowersline(g,p,q,n,cols=(BERRY,PINK,WHITE,HONEY,LAV),r=.05,h=.12):
    p=np.array(p,float);q=np.array(q,float)
    for i in range(n):
        t=(i+rv(g,0,1))/n; x=p+(q-p)*t; x=x+np.array([rv(g,-.06,.06),rv(g,-.06,.06),0]); hh=h*rv(g,.7,1.4); g.tube([x,x+[0,0,hh]],.007,.006,LEAF,'leaf',n=4); flower(g,x+[0,0,hh],r,cols[i%len(cols)],5)
        for k in range(3): g.leaf(x,(rv(g,-1,1),rv(g,-1,1),.8),.12,.04,LEAF)
def bush(g,x,y,s,col=LEAF,bloom=None):
    leaves(g,(x,y,s*.7),(s,s,s*.85),int(260*s/.3),col,.085,.055)
    if bloom is not None:
        for k in range(16):
            t=rv(g,-2.9,1.2);e=rv(g,0,1.35); d=np.array([math.cos(t)*math.cos(e),math.sin(t)*math.cos(e),math.sin(e)]); flower(g,np.array([x,y,s*.7])+d*s*np.array([1.02,1.02,.88]),.045,bloom,5,up=d)
def climber(g,p,h,w,face,col):
    for k in range(int(130*h*w)):
        u=rv(g,-1,1);v=rv(g,0,1); 
        if abs(u)>1-.55*v+.0: continue
        q=np.array(p,float)+(np.array([u*w/2,-.04-rv(g,0,.05),v*h]) if face=='l' else np.array([.04+rv(g,0,.05),u*w/2,v*h])); g.leaf(q,(rv(g,-.8,.8),rv(g,-.8,.3),rv(g,-1,.1)),.10,.065,LEAF,up=(0,-1,.4) if face=='l' else (1,0,.4))
        if k%6==0: rose3(g,q+(np.array([0,-.03,0]) if face=='l' else np.array([.03,0,0])),.055,col,light(col,.5),up=(0,-1,.4) if face=='l' else (1,0,.4))
def lantern(g,x,y,z,col=IRON):
    g.box(x,y,z,.09,.09,.13,rgb('ffd98a'),'glow'); g.box(x,y,z-.02,.12,.12,.02,col,'metal'); g.box(x,y,z+.13,.13,.13,.07,col,'metal',taper=.2)
def farmhouse():
    g=G(4); L=LEAF
    gable_house(g,0,0,2.5,1.6,1.0,.85,CREAM,BERRY); gable_house(g,.55,-.9,1.0,.9,.95,.66,CREAM,BERRY,ridge='y')
    door(g,.55,-1.38,.1,.38,.64,'l',rgb('6f9e4a')); window(g,.55,-1.37,1.02,.2,.2,'l',box=False)
    window(g,-.55,-.83,.38,.44,.38,'l',shut=rgb('6f9e4a')); window(g,1.28,.12,.38,.46,.38,'r',shut=rgb('6f9e4a')); window(g,1.28,0,1.18,.26,.26,'r',box=False); window(g,1.07,-.95,.38,.3,.34,'r',box=True)
    chimney(g,-.65,.28,1.5,.6); climber(g,(-1.05,-.83,.1),.95,.5,'l',PINK)
    for i in range(8): rock(g,.55+rv(g,-.09,.09),-1.68-i*.16,-.05,.11,STONEL)
    lantern(g,.25,-1.42,.62); flowersline(g,(-1.15,-1.05,0),(-.05,-1.05,0),16); flowersline(g,(1.5,-.6,0),(1.5,.7,0),14); bush(g,1.0,-1.55,.2,bloom=PINK); bush(g,-1.35,-.75,.24); g.build()
def haus1():
    'Rosalies altes Haeuschen: klein, windschief, Strohdach'
    g=G(41); TH=rgb('d9a94e')
    gable_house(g,-.05,0,1.55,1.25,.82,.66,rgb('f3e2c2'),TH,size=.17); door(g,-.38,-.66,.05,.36,.60,'l',rgb('8a5a34')); window(g,.32,-.65,.32,.32,.32,'l',shut=rgb('6f9e4a'),box=True); window(g,.74,0,.34,.36,.34,'r'); chimney(g,-.35,.2,1.12,.48)
    for x,y in((-.62,-.42),(-.02,-.36),(.45,-.30)): g.box(x,y,1.06+.0,.24,.20,.03,WOODL,rx=46)
    for i in range(5): rock(g,-.38+rv(g,-.08,.08),-.92-i*.15,-.05,.10,STONEL)
    flowersline(g,(.0,-.85,0),(.6,-.82,0),6); sack(g,.95,-.55,0,.14); hay(g,1.0,.05,0,.34,.24,.2,80); [grass(g,rv(g,-.9,.9),-.8+rv(g,-.05,.05),0,.16,6) for _ in range(9)]; g.build()
def haus3():
    'das grosse Hofhaus mit Rosentuermchen'
    g=G(43); GR=rgb('6f9e4a')
    gable_house(g,-.12,.12,2.35,1.55,1.45,.85,CREAM,BERRY); gable_house(g,.42,-.78,1.0,.9,1.35,.66,CREAM,BERRY,ridge='y')
    door(g,.42,-1.26,.1,.42,.70,'l',GR); window(g,.42,-1.25,1.0,.30,.30,'l',box=True); window(g,-.62,-.68,.40,.44,.38,'l',shut=GR); window(g,-.62,-.68,1.0,.34,.30,'l',box=True); window(g,1.08,.24,.40,.46,.38,'r',shut=GR); window(g,1.08,.24,1.02,.34,.30,'r',box=True); window(g,1.08,.12,1.62,.24,.24,'r',box=False); window(g,.94,-.82,.38,.30,.34,'r',box=True)
    # Tuermchen hinten links
    tx,ty=-1.12,-.36; g.lathe([(.36,0),(.35,1.95)],CREAM,'plaster',20,M=T(tx,ty,0)); g.lathe([(.39,0),(.39,.16)],STONEL,'stone',20,M=T(tx,ty,0)); g.lathe([(.38,1.0),(.38,1.07)],WOODD,'wood',20,M=T(tx,ty,0)); g.lathe([(.40,1.90),(.40,1.98)],WOODD,'wood',20,M=T(tx,ty,0))
    for k in range(6):
        r0=.50-.085*k;z=1.94+.17*k; m=max(6,int(22*r0/.5))
        for i in range(m):
            t=(i+.5*(k%2))*2*math.pi/m; d=np.array([math.cos(t),math.sin(t),0]);X=np.array([-math.sin(t),math.cos(t),0]);w=2*math.pi*r0/m*.52; p=np.array([tx,ty,z])+d*(r0+.02); up=-d*.10+np.array([0,0,.21]); g.raw([p-X*w,p+d*.02-np.array([0,0,.03]),p+X*w,p+X*w*.9+up,p-X*w*.9+up],[(0,1,2,3,4)],g.j(rgb('7f6fc0'),.14),'shingle')
    g.lathe([(.44,1.95),(.02,2.95)],rgb('4f4386'),'shingle',18,M=T(tx,ty,0)); g.lathe([(.05,2.92),(.025,3.04),(.01,3.18)],HONEY,'metal',8,M=T(tx,ty,0)); g.ball(tx,ty,3.18,.04,col=HONEY,kind='metal',n=7)
    with g.at(tx,ty,0): window(g,0,-.36,.45,.26,.32,'l',box=False); window(g,0,-.36,1.28,.26,.32,'l',box=True)
    chimney(g,.35,.42,1.95,.6); climber(g,(-.95,-.70,.1),1.35,.35,'l',PINK); climber(g,(1.10,-.32,.1),1.2,.4,'r',PINK) if 0 else None
    for i in range(6): rock(g,.42+rv(g,-.09,.09),-1.5-i*.13,-.05,.11,STONEL)
    lantern(g,.12,-1.30,.70); lantern(g,.72,-1.30,.70); flowersline(g,(-1.35,-1.05,0),(-.15,-1.05,0),17); flowersline(g,(1.35,-.6,0),(1.35,.8,0),14); bush(g,.95,-1.42,.22,bloom=PINK); bush(g,-.12,-1.42,.20,bloom=WHITE); g.build()
def barn():
    g=G(6); RED=rgb('c25a3c'); CR=CREAM
    L,W,h=2.5,1.9,.95; a=L/2;b=W/2
    planks(g,(-a,-b,0),(a,-b,0),h,RED,.15); planks(g,(a,-b,0),(a,b,0),h,RED,.15)
    g.box(0,0,0,L-.02,W-.02,h,dark(RED,.4),'wood')
    P=[(-b-.12,h-.12),(-b*.62,h+.55),(0,h+.92)]
    prof=lambda y:np.interp(abs(y),[0,b*.62,b+.12],[h+.92,h+.55,h-.12])
    planks(g,(a-.01,-b,h),(a-.01,b,h),0,RED,.15,top=lambda t:max(.02,prof(-b+2*b*t)-h-.02))
    ax=a+.16
    for q in(-1,1):
        A=[(-ax,q*(b+.12),h-.12),(ax,q*(b+.12),h-.12),(ax,q*b*.62,h+.55),(-ax,q*b*.62,h+.55)]; B=[(-ax,q*b*.62,h+.55),(ax,q*b*.62,h+.55),(ax,0,h+.92),(-ax,0,h+.92)]
        for R_ in(A,B):
            if q>0: R_=[R_[1],R_[0],R_[3],R_[2]]
            shingles(g,*R_,rgb('e2b04a'),.17,.05,'straw',jit=.22)
        for sx in(-1,1): g.beam((sx*ax,q*(b+.14),h-.16),(sx*ax,q*b*.62,h+.56),.05,CR,h=.11); g.beam((sx*ax,q*b*.62,h+.56),(sx*ax,0,h+.93),.05,CR,h=.11)
    g.tube([(-ax,0,h+.94),(0,0,h+.95),(ax,0,h+.94)],.08,.08,rgb('d09a3c'),'straw')
    # Tor
    with g.at(a+.03,0,0,rz=90):
        for q in(-1,1):
            for i in range(4): g.box(q*(.09+i*.105),-.02,0,.10,.05,.78,light(RED,.12),'wood')
            x=q*.25
            for z in(.03,.72): g.box(x,-.055,z,.44,.03,.07,CR)
            for z in(-1,1): g.box(x+z*.19,-.055,.03,.06,.03,.74,CR)
            g.beam((x-q*.19,-.06,.08),(x+q*.19,-.06,.72),.03,CR,h=.06)
        g.box(0,-.03,1.02,.46,.05,.40,rgb('5a3826')); 
        for q in(-1,1): g.box(q*.25,-.05,.98,.06,.07,.46,CR)
        g.box(0,-.05,1.42,.6,.08,.06,CR); g.box(0,-.05,.96,.6,.08,.06,CR); g.beam((0,.05,1.56),(0,-.4,1.56),.07,WOODD); g.tube([(0,-.36,1.54),(0,-.36,1.2)],.012,.012,WOODL); 
        for k in range(60): g.leaf((rv(g,-.2,.2),-.06,rv(g,1.02,1.2)),(rv(g,-1,1),-.6,rv(g,-.3,1)),.14,.012,HONEY,kind='straw')
    heart3(g,(a+.02,0,0),0.0001,CR)
    window(g,-.55,-b-.03,.4,.34,.3,'l',box=False); window(g,.35,-b-.03,.4,.34,.3,'l',box=False); 
    for i in range(5): hay(g,-.9+(i%3)*.42+(.2 if i>2 else 0),-b-.42,.0 if i<3 else .24)
    for i in range(9): grass(g,rv(g,-1.2,1.2),-b-.12,0,.16,7)
    g.build()
def hay(g,x,y,z,L=.40,W=.26,H=.24,rz=0):
    with g.at(x,y,z,rz=rz):
        g.box(0,0,0,L,W,H,rgb('eec25a'),'straw')
        for q in(-.12,.12): g.box(q,0,-.003,.018,W+.012,H+.012,BERRY,'cloth')
        for k in range(60): g.leaf((rv(g,-L/2,L/2),rv(g,-W/2,W/2),H if k%2 else rv(g,0,H)),(rv(g,-1,1),rv(g,-1,.4),rv(g,0,.7)),.07,.010,rgb('f7d780'),kind='straw')
def mill(blades=True):
    g=G(8); n=8
    prof=[(.78,0),(.75,.45)]; g.lathe(prof,STONEL,'stone',24)
    for r in range(4):
        for i in range(26): t=(i+.5*(r%2))*2*math.pi/26; rock(g,math.cos(t)*(.76-.02*r),math.sin(t)*(.76-.02*r),r*.115,.10,STONE if (i+r)%3 else STONEL)
    # Holzturm achteckig
    for i in range(16):
        t0=i*2*math.pi/16;t1=(i+1)*2*math.pi/16
        for k in range(9):
            z0=.45+k*.135;r0=.72-k*.028;r1=r0-.024
            V=[(math.cos(t)*r,math.sin(t)*r,z) for t,r,z in((t0,r0+.02,z0),(t1,r0+.02,z0),(t1,r1,z0+.135),(t0,r1,z0+.135))]; g.raw(V,[(0,1,2,3)],g.j(CREAM if 1 else WOODL,.09),'shingle')
    g.lathe([(.80,.44),(.82,.50),(.76,.53)],WOODD,'wood',24); g.lathe([(.49,1.64),(.56,1.68),(.56,1.76),(.5,1.78)],WOODD,'wood',24)
    # Kappe
    for k in range(6):
        r0=.60*math.cos(k*.25);z=1.76+.62*math.sin(k*.25)*1.0; m=max(6,int(26*r0/.6))
        for i in range(m):
            t=(i+.5*(k%2))*2*math.pi/m; d=np.array([math.cos(t),math.sin(t),0]); X=np.array([-math.sin(t),math.cos(t),0]); w=2*math.pi*r0/m*.52; up=np.array([-math.cos(t)*.35*(1+k*.45),-math.sin(t)*.35*(1+k*.45),1]);up/=np.linalg.norm(up)
            p=d*(r0+.02)+np.array([0,0,z]); g.raw([p-X*w+up*.03,p-up*.01,p+X*w+up*.03,p+X*w*.95+up*.2-d*.03,p-X*w*.95+up*.2-d*.03],[(0,1,2,3,4)],g.j(BERRY,.15),'shingle')
    g.lathe([(.12,2.33),(.06,2.44),(.02,2.6)],HONEY,'metal',10); g.ball(0,0,2.62,.05,col=HONEY,kind='metal',n=8)
    g.lathe([(.58,1.74),(.45,2.05),(.2,2.3),(.05,2.38)],dark(BERRY,.4),'shingle',20)
    g.cyl(0,-.45,1.86,.075,.42,WOODD,M=R(90,0,0),n=10)
    door(g,0,-.80,.0,.36,.62,'l',rgb('8a5a34')); window(g,.52,-.42,.95,.2,.26,'l',box=False) if 0 else None
    with g.at(0,0,0,rz=45): window(g,0,-.64,.9,.24,.3,'l',box=True)
    with g.at(0,0,0,rz=80): window(g,0,-.78,.12,.24,.26,'l',box=False)
    for i in range(3): sack(g,-.62+.27*i,-1.0+(.07 if i==1 else 0),0,.15)
    flowersline(g,(.35,-.98,0),(.95,-.45,0),10); 
    if not blades: g.build(); return
    g.build()
def sack(g,x,y,z,s,col=rgb('d8bd8c'),mark=True):
    g.ball(x,y,z+s*.8,s*.82,s*.72,s*.9,col=col,kind='cloth',n=10); g.ball(x,y,z+s*1.72,s*.42,s*.4,s*.26,col=col,kind='cloth',n=8); g.lathe([(s*.33,z+s*1.52),(s*.33,z+s*1.62)],BERRY,'cloth',10,M=T(x,y,0))
    if mark: heart3(g,(x,y-s*.70,z+s*.8),s*.34,BERRY)
def blades(a0=18):
    # Fluegel liegen in der Ebene der linken Wand (Normale -y)
    g=G(9); g.cyl(0,.05,0,.10,.16,WOODD,M=R(90,0,0),n=12); g.ball(0,-.12,0,.07,col=HONEY,kind='metal',n=8)
    for q in range(4):
        with g.at(0,-.03,0,0,q*90+a0,0):
            g.box(0,0,0,.055,.05,1.42,WOODL)
            for z in range(7): g.box(.15,0,.28+z*.18,.34,.03,.03,WOODL)
            g.box(.31,0,.26,.03,.03,1.14,WOODL)
            V=[(.02,-.02,.27),(.31,-.02,.27),(.31,-.05,.85),(.31,-.02,1.38),(.02,-.02,1.38),(.02,-.05,.85),(.16,-.07,.8)]; g.raw(V,[(0,1,6),(1,2,6),(2,3,6),(3,4,6),(4,5,6),(5,0,6)],rgb('fff3d6') if q%2 else rgb('f7b9b4'),'cloth')
    g.build()
def well():
    g=G(3)
    for r in range(4):
        for i in range(16): t=(i+.5*(r%2))*2*math.pi/16; rock(g,math.cos(t)*.38,math.sin(t)*.38,r*.10,.105,STONEL if (i+r)%3 else STONE)
    g.lathe([(.44,.42),(.46,.45),(.46,.50),(.33,.50),(.33,.2)],STONEL,'stone',24,cap=False); g.cyl(0,0,.36,.34,.01,rgb('58b4dd'),'water',n=24)
    for q in(-1,1): g.box(q*.42,0,.0,.09,.09,1.15,WOOD)
    g.beam((-.42,0,.92),(.42,0,.92),.10,WOODD); g.cyl(0,0,0,.085,.4,WOODL,M=T(-.2,0,.92)@R(0,90,0),n=12); g.tube([(0,0,.88),(0,0,.62)],.012,.012,rgb('d9c08a'),'cloth'); 
    g.lathe([(.075,.47),(.10,.62)],WOODL,'wood',12); g.lathe([(.103,.58),(.103,.61)],IRON,'metal',12)
    shingles(g,(-.66,-.46,1.05),(.66,-.46,1.05),(.66,0,1.42),(-.66,0,1.42),BERRY,.15); shingles(g,(.66,.46,1.05),(-.66,.46,1.05),(-.66,0,1.42),(.66,0,1.42),BERRY,.15); g.box(0,0,1.40,1.36,.09,.05,dark(BERRY,.1),'shingle')
    g.tube([(.5,-.0,.92),(.62,0,.92),(.62,-.12,.92)],.018,.018,IRON,'metal')
    for i in range(12): t=rv(g,3.4,6.2); grass(g,math.cos(t)*.5,math.sin(t)*.5,0,.14,5)
    flowersline(g,(-.5,-.35,0),(-.1,-.55,0),5); g.lathe([(.10,0),(.13,.2)],WOODL,'wood',12,M=T(.45,-.55,0)); g.cyl(.45,-.55,.17,.115,.01,rgb('58b4dd'),'water',n=12); g.build()
def compost():
    g=G(5)
    for i in range(150):
        t=rv(g,0,6.28);r=math.sqrt(g.r.random())*.62; rock(g,math.cos(t)*r,math.sin(t)*r*.8,.42*(1-(r/.66)**2)-.03,rv(g,.06,.11),mix(SOIL,rgb('5a3a22'),g.r.random()))
    for i in range(90): t=rv(g,0,6.28);r=rv(g,0,.6); g.leaf((math.cos(t)*r,math.sin(t)*r*.8,.46*(1-(r/.66)**2)+.05),(rv(g,-1,1),rv(g,-1,1),.6),.12,.014 if i%3 else .06,HONEY if i%3 else LEAFL,kind='straw' if i%3 else 'leaf')
    n=22
    for i in range(n):
        t=i*2*math.pi/n; g.cyl(math.cos(t)*.82,math.sin(t)*.66,0,.05,rv(g,.36,.48),WOODL if i%2 else WOOD,r2=.042,n=8)
        t2=t+2*math.pi/n
        for z in(.14,.30): g.beam((math.cos(t)*.86,math.sin(t)*.70,z),(math.cos(t2)*.86,math.sin(t2)*.70,z),.03,WOOD,h=.05)
    g.tube([(.2,-.3,.35),(.55,-.75,.95)],.018,.018,WOODL); 
    for q in(-1,0,1): g.tube([(.2+q*.05,-.3-q*.03,.36),(.16+q*.05,-.22-q*.03,.2)],.008,.006,IRON,'metal')
    grass(g,-.7,-.6,0,.2,10); grass(g,.1,-.78,0,.2,10); g.build()
def stripes_awning(g,x0,x1,y0,y1,z0,z1,c1,c2,n=9):
    for i in range(n):
        a=x0+(x1-x0)*i/n;b=x0+(x1-x0)*(i+1)/n; c=c1 if i%2==0 else c2
        g.raw([(a,y0,z0),(b,y0,z0),(b,y1,z1),(a,y1,z1)],[(0,1,2,3),(3,2,1,0)],c,'cloth'); m=(a+b)/2;r=(b-a)/2
        V=[(a,y0,z0),(b,y0,z0)]+[(m+r*math.cos(t),y0-.01,z0-.02-r*1.1*math.sin(t)) for t in np.linspace(0,math.pi,7)]; g.raw(V,[tuple([0]+list(range(8,1,-1))+[1])[::-1]],c,'cloth')
def crate(g,x,y,z,s,fill):
    for q in(-1,1): 
        for k in range(2): g.box(x,y+q*s*.36,z+k*s*.26,s,.02,s*.22,WOODL); g.box(x+q*s*.49,y,z+k*s*.26,.02,s*.72,s*.22,WOODL)
    g.box(x,y,z,s*.95,s*.7,s*.36,WOODD)
    for i in range(14): fill(g,(x+rv(g,-.36,.36)*s,y+rv(g,-.24,.24)*s,z+s*(.42+rv(g,0,.12))),s)
F_BERRY=lambda g,p,s:berry3(g,p,s*.13,BERRY,HONEY)
F_APPLE=lambda g,p,s:g.ball(*p,s*.12,col=BERRY if g.r.random()<.6 else LEAFL,kind='fruit',n=7)
F_CARROT=lambda g,p,s:(g.ball(*p,s*.07,s*.17,s*.07,col=rgb('f5832a'),kind='fruit',rot=(0,0,rv(g,-30,30)),n=7),grass(g,p[0],p[1]+s*.15,p[2],s*.2,4))
F_EGG=lambda g,p,s:g.ball(*p,s*.09,s*.09,s*.115,col=rgb('fbe3c4'),kind='skin',n=7)
F_CAB=lambda g,p,s:leaves(g,p,s*.15,22,rgb('8fce4a'),s*.16,s*.16)
F_PUMP=lambda g,p,s:gourd(g,p[0],p[1],p[2],s*.15,rgb('f0801f'))
F_FLOW=lambda g,p,s:(g.tube([p,(p[0],p[1],p[2]+s*.25)],.008,.008,LEAF,'leaf',n=4),flower(g,(p[0],p[1],p[2]+s*.27),s*.14,[PINK,WHITE,LAV,HONEY][g.r.randrange(4)],6))
def stall(kind):
    g=G(12+kind); c=[BERRY,rgb('4f8fc9')][kind]
    for x in(-.85,.85):
        g.box(x,-.45,0,.07,.07,1.05,WOOD); g.box(x,.45,0,.07,.07,1.35,WOOD)
    planks(g,(-.85,.45,0),(.85,.45,0),.62,WOOD,.16); planks(g,(-.88,-.4,0),(.88,-.4,0),.42,WOODL,.17); planks(g,(.88,-.4,0),(.88,.0,0),.42,WOODL,.17); g.box(0,-.22,.42,1.86,.52,.05,WOOD)
    heart3(g,(0,-.43,.22),.13,c); fs=[F_BERRY,F_EGG,F_FLOW] if kind==0 else [F_PUMP,F_CARROT,F_CAB]
    for i,f in enumerate(fs): crate(g,-.58+.57*i,-.22,.47,.46,f)
    stripes_awning(g,-1.0,1.0,-.68,.55,1.0,1.42,c,WHITE,10); 
    for i in range(2): crate(g,1.2,-.35+.42*i,0,.38,[F_APPLE,F_CAB,F_PUMP,F_BERRY][i+kind*2])
    if kind==0: g.box(-1.15,-.5,0,.05,.05,.55,WOOD); g.box(-1.15,-.54,.35,.42,.04,.28,WOODD); heart3(g,(-1.15,-.57,.49),.08,WHITE)
    else: 
        for i in range(2): sack(g,-1.15,-.3+.3*i,0,.14)
    for k in range(7): 
        x=-.9+k*.3; g.tube([(x,-.69,.93),(x+.15,-.70,.86),(x+.3,-.69,.93)],.006,.006,WHITE,'cloth',n=4)
    g.build()
WS={'marmelade':(rgb('ffe4dc'),rgb('d8405a'),rgb('6f9e4a')),'baeckerei':(rgb('ffe9bd'),rgb('c9783c'),rgb('8a5a34')),'kaeserei':(rgb('fff6e2'),rgb('e9b440'),rgb('4f86b0')),'binderei':(rgb('eef3da'),rgb('8f73c4'),rgb('6f9e4a')),
    'teestube':(rgb('e2f1e4'),rgb('4fa58c'),rgb('b8644a')),'strickstube':(rgb('fbe3ee'),rgb('6d86c8'),rgb('b0567c')),'kerzen':(rgb('f4e6cc'),rgb('8a5a6e'),rgb('5d4a86')),'fischer':(rgb('d9ecf2'),rgb('3f78a8'),rgb('d8504a')),'gemuese':(rgb('f3ecc8'),rgb('6f9f45'),rgb('d8783a'))}
def jar(g,x,y,z,s,col,cap=BERRY):
    g.lathe([(s*.40,0),(s*.48,s*.08),(s*.48,s*.68),(s*.36,s*.80),(s*.36,s*.9)],col,'fruit',14,M=T(x,y,z)); g.lathe([(s*.42,s*.86),(s*.42,s*1.0),(s*.3,s*1.05)],cap,'cloth',14,M=T(x,y,z)); g.lathe([(s*.60,s*.80),(s*.42,s*.9)],cap,'cloth',14,M=T(x,y,z),cap=False)
def bread(g,x,y,z,s,rz=0):
    with g.at(x,y,z,rz=rz):
        g.ball(0,0,s*.4,s,s*.55,s*.48,col=rgb('d9923f'),kind='plaster',n=10)
        for k in(-.45,0,.45): g.ball(k*s,-.02*s,s*.80,s*.07,s*.34,s*.09,col=rgb('ffe3a8'),kind='plaster',rot=(0,0,25),n=6)
def cheese(g,x,y,z,s,col=rgb('ffd257')): g.lathe([(s*.92,0),(s,s*.1),(s,s*.5),(s*.92,s*.6)],col,'skin',18,M=T(x,y,z)); g.ball(x+s*.3,y-s*.9,z+s*.3,s*.12,col=dark(col,.2),kind='skin',n=6); g.ball(x-s*.3,y-s*.2,z+s*.6,s*.14,s*.14,s*.03,col=dark(col,.2),kind='skin',n=6)
def workshop(k):
    wall,roof,dr=WS[k]; g=G(len(k)+31)
    gable_house(g,0,.15,2.0,1.45,.95,.85,wall,roof,size=.19); door(g,-.45,-.60,.1,.40,.68,'l',dr); window(g,.40,-.60,.34,.5,.42,'l',shut=dr,frame=CREAM); window(g,1.03,.15,.36,.46,.4,'r',shut=dr); window(g,1.03,.15,1.12,.24,.26,'r',box=False); chimney(g,.45,.5,1.4,.55)
    lantern(g,-.12,-.64,.66)
    # Zunftschild
    g.beam((-.95,-.58,1.02),(-.95,-.98,1.02),.035,IRON,'metal'); g.tube([(-.95,-.86,1.0),(-.95,-.86,.94)],.008,.008,IRON,'metal')
    g.cyl(0,0,0,.21,.05,WOODL,M=T(-.97,-.86,.74)@R(0,90,0)@T(0,0,-.0),n=20)
    for i in range(6): rock(g,-.45+rv(g,-.08,.08),-.95-i*.13,-.05,.10,STONEL)
    bx,by=.45,-1.02
    if k=='marmelade':
        g.box(bx,by,0,.9,.32,.30,WOOD); 
        for i in range(4): jar(g,bx-.33+.22*i,by,.30,.17,[BERRY,rgb('7a3fa0'),HONEY,rgb('e0356c')][i],[WHITE,PINK,BERRY,WHITE][i])
        crate(g,1.25,-.75,0,.4,F_BERRY); berry3(g,(0,0,0),.001,BERRY)
    elif k=='baeckerei':
        g.box(bx,by,0,.9,.32,.28,WOOD)
        for i in range(3): bread(g,bx-.28+.28*i,by,.28,.12,70)
        for i in range(2): sack(g,1.2,-.85+.3*i,0,.16)
    elif k=='kaeserei':
        for i in range(3): g.lathe([(.10,0),(.12,.05),(.12,.24),(.06,.32),(.065,.38)],rgb('d3dbe0'),'metal',14,M=T(.15+.28*i,-1.0,0))
        g.box(1.2,-.75,0,.34,.44,.26,WOOD); cheese(g,1.2,-.75,.26,.16); cheese(g,1.2,-.75,.36,.12,rgb('fff0c0'))
    elif k=='binderei':
        g.box(bx,by,0,.95,.34,.22,WOOD); 
        for i in range(24): F_FLOW(g,(bx+rv(g,-.42,.42),by+rv(g,-.1,.1),.2),.42)
        crate(g,1.25,-.7,0,.4,F_FLOW)
    elif k=='teestube':
        g.cyl(bx,by,0,.05,.32,WOODD); g.lathe([(.30,.32),(.31,.35),(.30,.36)],WHITE,'wood',20,M=T(bx,by,0)); g.lathe([(.05,0),(.11,.04),(.12,.11),(.07,.17),(.02,.18)],PINK,'fruit',14,M=T(bx,by,.36)); g.tube([(bx+.1,by,.43),(bx+.17,by,.46),(bx+.2,by,.53)],.022,.014,PINK,'fruit'); g.ball(bx,by,.55,.02,col=BERRY,n=5)
        for q in(-1,1): g.lathe([(.03,0),(.055,.06)],WHITE,'fruit',10,M=T(bx+q*.19,by-.08,.36)); g.cyl(bx+q*.42,by,0,.13,.2,WOOD); g.lathe([(.13,.2),(.12,.25)],BERRY,'cloth',14,M=T(bx+q*.42,by,0))
        crate(g,1.25,-.7,0,.4,lambda g,p,s:rosette_(g,p,s))
    elif k=='strickstube':
        for i,(x,y,z,c) in enumerate([(.2,-1.0,.13,BERRY),(.48,-1.05,.13,rgb('6db1e6')),(.74,-.98,.13,HONEY),(.35,-1.02,.33,PINK),(.62,-1.0,.33,rgb('9ad07a'))]):
            g.ball(x,y,z,.13,col=c,kind='cloth',n=10)
            for a in range(7): t=a*.45; g.tube([(x+.135*math.cos(t)*math.cos(u),y+.135*math.sin(u),z+.135*math.sin(t)*math.cos(u)) for u in np.linspace(-2.6,.2,7)],.008,.008,dark(c,.12),'cloth',n=4)
        for q in(-1,1): g.beam((.62,-1.0,.36),(.62+q*.2,-1.05,.66),.014,WOODL)
        for i in range(8): g.box(1.13+.0,-.75+.0,.0+.05*i,.3,.22,.05,[WHITE,BERRY,rgb('6db1e6')][i%3],'cloth')
    elif k=='gemuese':
        g.lathe([(.16,.10),(.20,.14),(.21,.30),(.19,.40),(.205,.42)],IRON,'metal',20,M=T(bx-.12,by,0),cap=False); g.cyl(bx-.12,by,.35,.185,.02,rgb('f0a04a'),'fruit',n=20); [g.ball(bx-.12+.11*math.cos(t),by+.11*math.sin(t),.375,.032,col=c,kind='fruit',n=7) for t,c in((0,LEAFL),(1.6,BERRY),(3.1,rgb('f5832a')),(4.6,LEAF))]
        for t in range(3): a=t*2.09; g.tube([(bx-.12+.26*math.cos(a),by+.26*math.sin(a),0),(bx-.12+.13*math.cos(a),by+.13*math.sin(a),.16)],.02,.02,IRON,'metal')
        [g.leaf((bx-.12+rv(g,-.08,.08),by+rv(g,-.08,.08),.02),(rv(g,-.3,.3),rv(g,-.3,.3),1),.14,.06,c,kind='glow') for c in(rgb('ff9a2c'),rgb('ffd04a'),rgb('ff7a2c'))]; g.tube([(bx-.05,by,.36),(bx+.10,by-.02,.66)],.016,.016,WOODL)
        crate(g,1.25,-.72,0,.42,lambda g,p,s:g.ball(*p,s*.13,col=[BERRY,rgb('f5832a'),LEAFL,rgb('8a3f8f')][g.r.randrange(4)],kind='fruit',n=7)); crate(g,.88,-1.12,0,.34,lambda g,p,s:rosette_(g,p,s))
    elif k=='fischer':
        g.beam((bx-.42,by,0),(bx-.42,by,.62),.04,WOODD); g.beam((bx+.42,by,0),(bx+.42,by,.62),.04,WOODD); g.beam((bx-.50,by,.60),(bx+.50,by,.60),.03,WOODL)
        for i in range(4):
            x=bx-.30+.20*i; c=[rgb('9fc0cc'),rgb('d99a5a'),rgb('8fb8a8'),rgb('c9963e')][i]; g.tube([(x,by,.59),(x,by,.52)],.006,.006,CREAM,'cloth'); g.ball(x,by-.01,.38,.055,.035,.125,col=c,kind='skin',n=12); [g.leaf((x,by-.01,.27),(q*.7,0,-1),.10,.07,dark(c,.12),up=(0,-1,0),kind='fur',bend=0) for q in(-1,1)]; g.ball(x-.022,by-.045,.44,.014,.010,.015,col=rgb('2c1c1c'),kind='eye',n=7)
        g.lathe([(.17,0),(.19,.10),(.19,.28),(.17,.36)],WOOD,'wood',18,M=T(1.2,-.75,0)); [g.lathe([(.193,z),(.193,z+.03)],IRON,'metal',18,M=T(1.2,-.75,0)) for z in(.07,.26)]
        for i in range(7): t=i*.9; g.ball(1.2+.09*math.cos(t),-.75+.09*math.sin(t),.37,.05,.07,.035,col=[rgb('9fc0cc'),rgb('b8d0d8')][i%2],kind='skin',rot=(0,0,t*50),n=8)
        ring(g,-.02,-.64,1.02,.12); g.tube([(1.06,.0,.95),(1.10,.25,.80),(1.08,.55,.95),(1.10,.80,.78)],.02,.02,rgb('d8c08a'),'cloth')
    else:
        g.box(bx,by,0,.95,.32,.26,WOOD)
        for i in range(5): h=.12+.05*(i*3%4); g.cyl(bx-.36+.18*i,by,.26,.045,h,[WHITE,PINK,LAV,HONEY,rgb('a7dcc0')][i],'skin',n=12); g.ball(bx-.36+.18*i,by,.26+h+.045,.018,.018,.04,col=rgb('ffc040'),kind='glow',n=6)
        beehive(g,1.2,-.75,0,.2)
    flowersline(g,(1.2,.0,0),(1.2,.85,0),9); bush(g,-1.2,-.55,.21,bloom=PINK); g.build()
def rosette_(g,p,s): 
    for i in range(7): g.leaf(p,(rv(g,-1,1),rv(g,-1,1),1.2),s*.3,s*.16,rgb('63bd88'))
def beehive(g,x,y,z,s,col=rgb('eebc52')):
    P=[(1,0),(1.06,.25),(1.0,.5),(.9,.8),(.72,1.1),(.45,1.32),(.12,1.42)]
    for i in range(9):
        t=i/8; r=s*np.interp(t*1.4,[a[1] for a in P],[a[0] for a in P]); g.tube([(x+r*math.cos(a),y+r*math.sin(a),z+s*1.4*t+s*.1) for a in np.linspace(0,2*math.pi,15)],s*.105,s*.105,col,'straw',n=8)
    g.lathe([(a*s*.98,b*s) for a,b in P],dark(col,.3),'straw',16,M=T(x,y,z)); g.ball(x,y-s*1.05,z+s*.32,s*.24,s*.08,s*.2,col=rgb('4a2e1c'),kind='flat',n=7)
def silo():
    g=G(3); 
    for k in range(9): g.lathe([(.42,k*.16),(.43,k*.16+.02),(.43,k*.16+.14),(.42,k*.16+.16)],WOODL if k%2 else WOOD,'wood',24,cap=False)
    g.lathe([(.46,1.42),(.40,1.6),(.24,1.78),(.05,1.86)],rgb('8fb3c0'),'metal',24); g.ball(0,0,1.88,.04,col=HONEY,kind='metal',n=6); g.build()
def bridge(broken=False):
    g=G(2)
    for i in range(17):
        t=i/16; x=-1.3+2.6*t; z=.42*math.sin(t*math.pi)
        if broken and 6<i<11: continue
        g.box(x,0,z,.145,1.0,.05,WOODL,ry=-math.degrees(math.atan(.42*math.pi/2.6*math.cos(t*math.pi))))
    for s in(-.5,.5):
        for i in range(7):
            t=i/6
            if broken and 1<i<5 : continue
            g.box(-1.3+2.6*t,s,.42*math.sin(t*math.pi)-.1,.07,.07,.52,WOOD)
        for a,b in(((0,.36),(.66,1)) if broken else ((0,1),)): g.tube([(-1.3+2.6*t,s,.42*math.sin(t*math.pi)+.36) for t in np.linspace(a,b,6)],.035,.035,WOODL)
        for i in range(12): rock(g,-1.45+rv(g,-.12,.12),s*rv(g,.3,1.2),-.05,rv(g,.09,.16)); rock(g,1.45+rv(g,-.12,.12),s*rv(g,.3,1.2),-.05,rv(g,.09,.16))
    g.build()
def observatory():
    g=G(7); g.lathe([(.85,0),(.8,.2),(.74,1.0)],CREAM,'plaster',28)
    for r in range(2):
        for i in range(26): t=(i+.5*r)*2*math.pi/26; rock(g,math.cos(t)*.84,math.sin(t)*.84,r*.11,.11,STONE if i%2 else STONEL)
    g.lathe([(.80,.98),(.84,1.02),(.84,1.10),(.78,1.12)],WOODD,'wood',28); g.ball(0,0,1.1,.76,.76,.72,col=rgb('5a5fae'),kind='metal',n=16)
    for i in range(26): t=rv(g,-2.8,1.2);e=rv(g,.2,1.3); d=np.array([math.cos(t)*math.cos(e),math.sin(t)*math.cos(e),math.sin(e)]); flower(g,np.array([0,0,1.1])+d*np.array([.775,.775,.735]),.04,HONEY,5,HONEY,up=d,cup=0,kind='metal')
    with g.at(.1,-.45,1.5,40,0,8): g.lathe([(.13,0),(.13,.5),(.16,.52),(.16,.85),(.17,.88)],HONEY,'metal',16)
    door(g,0,-.85,.0,.38,.66,'l',rgb('5d4a86')); 
    with g.at(0,0,0,rz=62): window(g,0,-.79,.42,.28,.36,'l',box=True,lit=True)
    flowersline(g,(.35,-1.0,0),(1.0,-.5,0),10,(LAV,WHITE,HONEY)); g.build()
def boathouse():
    g=G(5); gable_house(g,0,0,1.5,1.2,.8,.7,rgb('cfe6ee'),rgb('4f86b0'),beam=WHITE,size=.18); door(g,-.2,-.62,.1,.36,.6,'l',BERRY); window(g,.77,0,.35,.4,.34,'r')
    for i in range(16): g.box(-.92-i*.15,.12+rv(g,-.01,.01),.02,.135,.72,.05,WOODL)
    for q in(-1,1):
        for i in range(4): g.cyl(-1.0-i*.72,.12+q*.39,-.12,.045,.42,WOODD,n=8)
    ring(g,.3,-.66,.55,.13)
    for i in range(6): rock(g,-.75+.28*i,-.95-.05*(i%2),-.02,.09,STONEL)
    flowersline(g,(.35,-.75,0),(.8,-.7,0),6); g.build()
def ring(g,x,y,z,r):
    for k in range(8): g.tube([(x+r*math.cos(a),y,z+r*math.sin(a)) for a in np.linspace(k*math.pi/4,(k+1)*math.pi/4,3)],.035,.035,BERRY if k%2 else WHITE,'cloth')
def quelle(ok=True):
    g=G(31)
    for x,y,s_ in((-.35,.35,.42),(.25,.40,.50),(.0,.55,.55),(.62,.12,.30),(-.70,.02,.28),(-.55,-.35,.17),(.55,-.35,.18),(.15,-.52,.15),(-.2,-.5,.16)): rock(g,x,y,-.03,s_,STONE if s_>.3 else STONEL,.75)
    if ok:
        [g.tube([(x_,.16,.60+.02*math.sin(i*2)),(x_,.0,.585),(x_*1.1,-.07-.015*(i%2),.42),(x_*1.25,-.09-.02*(i%2),.05)],.030,.036,[rgb('c4eafa'),rgb('8fd0f0')][i%2],'water',n=8) for i,x_ in enumerate(np.linspace(-.12,.16,8))]; n=24
        V=[(0,-.12,.05)]+[(.46*math.cos(t),-.12+.36*math.sin(t),.05) for t in np.linspace(0,6.283,n,endpoint=False)]; g.raw(V,[(0,i+1,(i+1)%n+1) for i in range(n)],rgb('55b6e4'),'water')
        for i in range(9): g.ball(.02+rv(g,-.16,.16),-.2+rv(g,-.05,.05),.08,.03,col=WHITE,kind='water',n=6)
        flowersline(g,(-.8,-.35,0),(-.3,-.75,0),8); flowersline(g,(.3,-.72,0),(.85,-.3,0),8)
    else:
        for i in range(90): t=rv(g,0,6.28);r_=rv(g,0,.42); g.leaf((r_*math.cos(t),-.12+r_*math.sin(t)*.8,.06+rv(g,0,.10)),(rv(g,-1,1),rv(g,-1,1),.2),.16,.10,[rgb('b8793c'),rgb('8f6a3a'),rgb('c99a4a')][i%3])
        for i in range(5): g.tube([(-.45+.1*i,-.35+.1*i,.10),(-.05+.05*i,-.15-.03*i,.17),(.45-.06*i,-.02-.09*i,.12)],.022,.012,WOODD)
    g.build()
def pilzhaus():
    g=G(33); g.lathe([(.62,0),(.55,.25),(.50,.7),(.52,1.05)],rgb('fff0d8'),'plaster',28)
    g.lathe([(.3,.98),(1.02,.92),(1.10,1.02),(1.02,1.28),(.78,1.62),(.42,1.86),(.001,1.95)],rgb('8f6fd0'),'skin',34)
    for k in range(16): t=k*2.4;e=.10+k*.078; g.ball(1.04*math.cos(t)*math.cos(e),1.04*math.sin(t)*math.cos(e),1.05+.88*math.sin(e),.11,.11,.05,col=WHITE,kind='skin',n=8)
    door(g,-.02,-.60,.0,.34,.56,'l',rgb('5fa36a'))
    with g.at(0,0,0,rz=70): window(g,0,-.53,.42,.24,.28,'l',box=True,lit=True)
    for x,y,s_,c in((.85,-.55,.20,BERRY),(1.05,-.25,.13,rgb('6ad0d8')),(-.80,-.35,.16,rgb('6ad0d8'))): g.lathe([(s_*.38,0),(s_*.28,s_*.5),(s_*.26,s_*1.1)],rgb('fff0d8'),'skin',12,M=T(x,y,0)); g.lathe([(s_*.1,s_*.95),(s_*.95,s_*.85),(s_,s_*1.0),(s_*.85,s_*1.4),(s_*.5,s_*1.72),(.001,s_*1.85)],c,'skin',18,M=T(x,y,0))
    g.box(-.02,-.85,0,.5,.3,.05,STONEL,'stone'); [rock(g,-.05+.06*(i%2),-1.08-.2*i,-.03,.10,STONEL,.3) for i in range(3)]
    flowersline(g,(.2,-.75,0),(.7,-.75,0),7,(LAV,WHITE,HONEY)); g.tube([(.30,.18,1.75),(.34,.2,2.05),(.32,.2,2.18)],.08,.07,rgb('b8644a'),'stone'); lantern(g,.42,-.72,.0) if 0 else None; g.build()
def obsthuette():
    g=G(35); gable_house(g,0,0,1.35,1.1,.8,.62,rgb('e8c898'),rgb('6fa552'),beam=WOODD,size=.18); door(g,-.25,-.58,.0,.34,.58,'l',rgb('8a5a34')); window(g,.34,-.56,.34,.26,.28,'l'); window(g,.69,0,.32,.34,.34,'r')
    for i,(x,y,f) in enumerate(((.95,-.45,'apfel'),(.62,-.95,'erdbeere'),(1.0,-.92,'apfel'))): crate(g,x,y,0,.3,F_APPLE if f=='apfel' else F_BERRY)
    g.beam((-.95,-.35,0),(-.72,-.10,1.05),.05,WOODL); g.beam((-.95,-.05,0),(-.72,.10,1.05),.05,WOODL)
    for i in range(6): t=.12+i*.14; g.beam((-.95+.23*t,-.35+.25*t,1.05*t),(-.95+.23*t,-.05+.15*t,1.05*t),.035,WOOD)
    flowersline(g,(-.1,-.78,0),(.35,-.72,0),6); g.build()
def alt(fn,r_,n=14):
    'verwilderte Fassung: Ranken, Unkraut und Bretter'
    fn(); g=G(77)
    for i in range(n):
        t=-2.7+2.9*i/(n-1); x,y=r_*math.cos(t),r_*math.sin(t)
        for k in range(9): a=rv(g,0,6.28); g.leaf((x+rv(g,-.08,.08),y+rv(g,-.08,.08),0),(math.cos(a)*.6,math.sin(a)*.6,1),rv(g,.18,.46),.07,[rgb('8f9a3a'),rgb('6f8a34'),rgb('b3a24a')][k%3],bend=.5)
    for i in range(3):
        t=-2.1+i*.9; x,y=(r_-.02)*math.cos(t),(r_-.02)*math.sin(t); g.tube([(x,y,0),(x*.97,y*.97,.35),(x*.99,y*.95,.7)],.022,.012,rgb('6a5a34'))
        for k in range(16): z_=rv(g,.05,.75); g.leaf((x*.98+rv(g,-.1,.1),y*.98+rv(g,-.03,.03),z_),(rv(g,-1,1),-.4,rv(g,-.3,.6)),.12,.09,rgb('6f8a34'),up=(math.cos(t),math.sin(t),.2))
    g.beam((-.30,-r_-.02,.14),(.30,-r_-.10,.52),.10,WOODD,h=.03); g.beam((-.30,-r_-.10,.50),(.30,-r_-.02,.16),.10,WOODD,h=.03); g.build()
def register(job):
    B=dict(ppu=128,spp=48)
    job('bld_farmhouse',farmhouse,**B); job('bld_haus_1',haus1,**B); job('bld_haus_3',haus3,**B); job('bld_barn',barn,**B); job('bld_windmill',mill,**B)
    for i in range(12): job(f'bld_blades_{i}',lambda i=i:blades(18+15*i),ppu=128,shadow=False,rect=(-1.6,-1.6,1.6,1.6),spp=30)
    job('bld_windmill_blades',blades,ppu=128,shadow=False,spp=40); job('bld_well',well,**B); job('bld_compost',compost,**B); job('bld_stand',lambda:stall(0),**B); job('bld_market',lambda:stall(1),**B); job('bld_silo',silo,**B)
    job('bld_bridge',bridge,**B); job('bld_quelle',quelle,**B); job('bld_quelle_alt',lambda:quelle(False),**B); job('bld_pilzhaus',pilzhaus,**B); job('bld_obsthuette',obsthuette,**B); job('bld_well_alt',lambda:alt(well,.78),**B); job('bld_windmill_alt',lambda:alt(mill,.98),**B); job('bld_observatory_alt',lambda:alt(observatory,1.08),**B); job('bld_boathouse_alt',lambda:alt(boathouse,.98),**B)
    job('bld_bridge_broken',lambda:bridge(True),**B); job('bld_observatory',observatory,**B); job('bld_boathouse',boathouse,**B)
    for k in WS: job('ws_'+k,lambda k=k:workshop(k),**B)
