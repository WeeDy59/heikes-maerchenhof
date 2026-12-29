from animals import *
MOSS=rgb('86a840')
def ground(g,x0,y0,x1,y1,col=rgb('8fbf4c'),edge=True,tufts=60,dirt=None):
    """leicht abgesetzte Weideflaeche"""
    n=26;V=[];F=[];C=[]
    for j in range(n+1):
        for i in range(n+1):
            u=i/n*2-1;v=j/n*2-1; k=1-.05*(math.sin(u*9)+math.sin(v*8+1)); x=(x0+x1)/2+u*(x1-x0)/2*k;y=(y0+y1)/2+v*(y1-y0)/2*k; e=max(abs(u),abs(v)); V.append((x,y,.015*(1-e**6))); c=mix(col,dark(col,.25),.5+.5*math.sin(u*7+v*4)); 
            if dirt is not None and (abs(u-dirt[0])/dirt[2])**2+(abs(v-dirt[1])/dirt[3])**2<1+.25*math.sin(u*20)*math.sin(v*17): c=mix(rgb('c69a62'),SOIL,.25*g.r.random())
            C.append(c)
    for j in range(n):
        for i in range(n): a=j*(n+1)+i; F.append((a,a+1,a+n+2,a+n+1))
    g.raw(V,F,np.array(C),'soil',True)
    for i in range(tufts): grass(g,rv(g,x0+.08,x1-.08),rv(g,y0+.08,y1-.08),.0,rv(g,.05,.11),4,spread=.04)
def pen(k):
    """Gehege 3x3 Felder: Haeuschen hinten links/oben, Trog, Zaun; die Tiere laufen im Spiel frei herum"""
    g=G(len(k)*3+7); s=1.42
    fence=WOODL; dirt=(.35,-.35,.62,.55)
    if k in('ente','schwan'): dirt=None
    ground(g,-s-.03,-s-.03,s+.03,s+.03,col=dict(biene=rgb('8cc152'),eule=rgb('7cab66'),einhorn=rgb('9bcf6a')).get(k,rgb('8fbf4c')),dirt=dirt,tufts=70)
    post=dict(einhorn=WHITE,pony=WHITE,schwan=rgb('dcebf3')).get(k,WOODL)
    for a,b in(((-s,s,0),(s,s,0)),((-s,-s,0),(-s,s,0))): railfence(g,a,b,.42,post)
    # vorne niedrig mit Tor
    railfence(g,(-s,-s,0),(-.35,-s,0),.34,post); railfence(g,(.35,-s,0),(s,-s,0),.34,post); railfence(g,(s,-s,0),(s,s,0),.34,post)
    def trough(x,y,c=rgb('a8d8ee'),rz=0):
        with g.at(x,y,0,rz=rz): g.box(0,0,.0,.52,.24,.14,WOOD,taper=1.12); g.box(0,0,.125,.50,.21,.02,c,'water' if c[2]>.5 else 'straw')
    def shed(L,W,h,rh,wall,roof,x=-.55,y=.72,ridge='x',dw=.30,dh=.30,kind='wood',ramp=False):
        gable_house(g,x,y,L,W,h,rh,wall,roof,size=.17,found=False,kind=kind,over=.13,timber=kind!='wood',beam=WOODD)
        if kind=='wood': planks(g,(x-L/2,y-W/2,0),(x+L/2,y-W/2,0),h,wall,.13); planks(g,(x+L/2,y-W/2,0),(x+L/2,y+W/2,0),h,wall,.13)
        yy=y-W/2-.035; g.box(x,yy,.02,dw,.05,dh*.75,rgb('452a1c'),'flat',jit=0); g.cyl(x,yy+.025,.02+dh*.75,dw/2,.05,rgb('452a1c'),'flat',M=R(90,0,0))
        for q in(-1,1): g.box(x+q*(dw/2+.02),yy-.01,0,.05,.07,dh*.78,CREAM)
        if .02+dh*.75+dw*.55<h-.06: g.tube([(x+dw*.55*math.cos(t),yy-.01,.02+dh*.75+dw*.55*math.sin(t)) for t in np.linspace(0,math.pi,7)],.028,.028,CREAM)
        for i in range(26): g.leaf((x+rv(g,-dw/2,dw/2),yy-rv(g,.0,.25),.02),(rv(g,-1,1),rv(g,-1,.2),.25),.15,.014,HONEY,kind='straw')
        if ramp: 
            for i in range(5): g.box(x,yy-.06-i*.07,.10-i*.02,dw*.9,.06,.02,WOODL)
    if k=='huhn':
        for q in(-1,1):
            for r in(-1,1): g.box(-.6+q*.4,.75+r*.28,0,.06,.06,.35,WOODD)
        g.push(T(0,0,.30)); shed(1.05,.75,.46,.44,rgb('f0c36a'),BERRY,x=-.6,y=.75); g.pop()
        with g.at(-.6,.36,.34,38,0,0): 
            g.box(0,-.30,0,.26,.62,.03,WOODL); [g.box(0,-.58+.1*i,.03,.26,.025,.02,WOOD) for i in range(6)]
        g.lathe([(.14,0),(.17,.08),(.15,.10)],WOOD,'straw',14,M=T(.75,.85,0)); [g.ball(.75+.05*math.cos(t),.85+.05*math.sin(t),.12,.035,.035,.045,col=rgb('fbe3c4'),kind='skin',n=8) for t in(0,2.1,4.2)]
        trough(.85,-.2,rgb('f3c04c'),90)
    elif k=='kaninchen':
        g.push(T(0,0,.12)); shed(1.15,.7,.42,.40,rgb('c99258'),rgb('6fa552')); g.pop()
        for i in range(3): g.tube([(.55+.2*i,.95,.0),(.5+.2*i,.93,.16)],.05,.02,rgb('f5832a'),'fruit'); grass(g,.5+.2*i,.93,.15,.14,6,LEAF)
        g.tube([(.95,.30,.10),(.95,-.35,.10)],.16,.16,WOOD,'wood',n=14); trough(.35,1.12,LEAFL)
        for i in range(7): grass(g,rv(g,-1,1),rv(g,-.9,.2),0,.13,6,LEAFL)
    elif k in('ente','schwan'):
        n=30;V=[(.42,-.28,.022)]+[(.42+(.86+.05*math.sin(3*t))*math.cos(t),-.28+(.90+.06*math.sin(2*t+1))*math.sin(t),.022) for t in np.linspace(0,2*math.pi,n,endpoint=False)]; g.raw(V,[(0,i+1,(i+1)%n+1) for i in range(n)],rgb('62bfe8') if k=='ente' else rgb('7cb6f0'),'water')
        for t in np.linspace(0,2*math.pi,24,endpoint=False): rock(g,.42+.95*math.cos(t)+rv(g,-.03,.03),-.28+.99*math.sin(t),-.02,rv(g,.07,.12),STONEL if g.r.random()<.5 else STONE)
        for i in range(5): t=rv(g,0,6.28);r=rv(g,.2,.6); lilypad(g,.42+r*math.cos(t),-.28+r*math.sin(t),.028,.13,i%2==0)
        for i in range(7): reed(g,1.18+rv(g,-.12,.12),.45+rv(g,-.15,.15),0,.62)
        shed(1.0,.75,.5,.42,rgb('b98a5a') if k=='ente' else rgb('e6eef6'),rgb('4f86b0') if k=='ente' else rgb('8b7fc8'),x=-.75,y=.85)
    elif k=='biene':
        for x,y in((-.85,.85),(-.15,1.0),(.6,.85)): 
            g.box(x,y,0,.5,.42,.12,WOOD); beehive(g,x,y,.12,.24)
        for i in range(120):
            x,y=rv(g,-1.2,1.2),rv(g,-1.25,.35); F_FLOW(g,(x,y,0),.52)
            if i%2: grass(g,x,y,0,.14,5)
        g.cyl(1.0,.3,0,.12,.3,WOODL,n=12); jar(g,1.0,.3,.3,.18,rgb('f8ab28'),WHITE)
    elif k=='eule':
        with g.at(-.45,.55,0): tree(g,2.0,.92,rgb('6d9fa4'),3,trunk=rgb('8a6650'),n=2600,bloom=rgb('fff0a0'))
        g.ball(-.36,.42,.62,.11,.06,.14,col=rgb('3a2430'),kind='flat',n=10)
        for i in range(6): mush(g,rv(g,-1.1,1.1),rv(g,-1.1,.0),.12,[BERRY,LAV,rgb('7cc0dc')][i%3])
        with g.at(.75,.75,0): g.cyl(0,0,0,.05,.95,WOODD); g.box(.0,-.0,.95,.5,.36,.04,WOOD); lantern(g,0,0,1.0)
        for i in range(9): grass(g,rv(g,-1.2,1.2),rv(g,-1.2,1.2),0,.16,7,rgb('5a9a7a'))
    elif k=='igel':
        for i in range(520): t=rv(g,0,6.28);r=math.sqrt(g.r.random()); g.leaf((-.6+.62*r*math.cos(t),.7+.5*r*math.sin(t),.42*(1-r*r)),(math.cos(t),math.sin(t),rv(g,-.3,.5)),.15,.11,[rgb('e58a2c'),rgb('d8562c'),rgb('f3b63a'),rgb('a85f2c')][i%4],bend=.3)
        g.ball(-.6,.22,.10,.16,.06,.14,col=rgb('3a2418'),kind='flat',n=10); g.tube([(.2,.95,.10),(1.1,.75,.10)],.13,.12,WOOD,'wood',n=12); [mush(g,.4+.25*i,.70-.05*i,.08,rgb('c9824a')) for i in range(3)]
        for i in range(26): g.leaf((rv(g,-1.2,1.2),rv(g,-1.2,.4),.02),(rv(g,-1,1),rv(g,-1,1),.1),.13,.10,[rgb('e58a2c'),rgb('d8562c'),rgb('f3b63a')][i%3])
        trough(.9,-.1,rgb('c97a3a'),90)
    elif k in('ziege','schaf','schwein','kuh','pony','alpaka','einhorn'):
        L,h=(1.35,.72) if k in('kuh','pony','einhorn') else (1.2,.58)
        wall={'ziege':rgb('b98a5a'),'schaf':rgb('d9b98a'),'schwein':rgb('d98a72'),'kuh':rgb('b5583c'),'pony':rgb('c49a68'),'alpaka':rgb('e2cba0'),'einhorn':rgb('fff3fa')}[k]
        roof={'ziege':rgb('7f9c54'),'schaf':rgb('8b7fc8'),'schwein':rgb('d8703a'),'kuh':rgb('5d6f94'),'pony':rgb('4f86b0'),'alpaka':rgb('c9545a'),'einhorn':rgb('f29ac4')}[k]
        shed(L,.95,h,.52,wall,roof,x=-.62,y=.80,dw=.40,dh=.50 if h>.6 else .36,kind='wood')
        if k=='schwein':
            n=24;V=[(.55,-.45,.024)]+[(.55+(.6+.05*math.sin(3*t))*math.cos(t),-.45+(.52+.05*math.sin(4*t))*math.sin(t),.024) for t in np.linspace(0,6.283,n,endpoint=False)]; g.raw(V,[(0,i+1,(i+1)%n+1) for i in range(n)],rgb('80573a'),'soil'); trough(.65,.75,rgb('e8c890'))
        elif k=='ziege':
            for i,(x,y,s_) in enumerate(((.8,.7,.34),(1.0,.35,.26),(.55,.95,.22))): rock(g,x,y,0,s_,STONE)
            trough(.0,-1.05,rgb('e8d080'))
        elif k in('pony','einhorn'):
            for x in(.45,1.05): g.cyl(x,.15,0,.04,.46,WHITE if k=='pony' else HONEY)
            for z,c in((.16,BERRY if k=='pony' else PINK),(.34,WHITE if k=='pony' else LAV)): g.beam((.42,.15,z),(1.08,.15,z),.045,c,h=.06)
            trough(.75,1.1,rgb('a8d8ee'))
            if k=='einhorn': 
                for i,c in enumerate(['ff6b7a','ffa94a','ffe05a','8ad66a','6ab8f2','b58af0']): g.tube([(.78+(.5-.055*i)*math.cos(t),1.28,.02+(.62-.055*i)*math.sin(t)) for t in np.linspace(0,math.pi,11)],.03,.03,rgb(c),'cloth')
                flowersline(g,(-1.2,-1.2,0),(-.4,-1.2,0),10)
        else: hay(g,.75,.95,0,rz=20); hay(g,1.02,.62,0,rz=80); trough(.0,-1.1,rgb('a8d8ee'))
    for i in range(10): flower(g,(rv(g,-1.3,1.3),rv(g,-1.3,1.3),.06),.035,[WHITE,PINK,HONEY][i%3],5)
    g.build()
def lilypad(g,x,y,z,r,fl=False):
    n=14;V=[(x,y,z)]+[(x+r*math.cos(t),y+r*math.sin(t),z+.004) for t in np.linspace(.3,6.1,n)]; g.raw(V,[(0,i+1,i+2) for i in range(n-1)],LEAF,'leaf')
    if fl: flower(g,(x,y,z+.02),r*.75,PINK,8,cup=.6,layers=2)
def reed(g,x,y,z,h):
    p=(x+rv(g,-.04,.04),y+rv(g,-.04,.04),z+h*rv(g,.8,1.1)); g.tube([(x,y,z),p],.010,.007,LEAF,'leaf',n=5); g.tube([(p[0],p[1],p[2]-.02),(p[0],p[1],p[2]+.10)],.022,.020,rgb('7a4a2c'),'cloth')
    for i in range(3): g.leaf((x,y,z),(rv(g,-.3,.3),rv(g,-.3,.3),1),h*rv(g,.7,1.0),.03,LEAFL,bend=.2)
def mush(g,x,y,s,col,z=0,spots=True):
    g.lathe([(s*.38,0),(s*.28,s*.5),(s*.26,s*1.1)],rgb('fff0d8'),'skin',12,M=T(x,y,z)); g.lathe([(s*.1,s*.95),(s*.95,s*.85),(s*1.0,s*1.0),(s*.85,s*1.4),(s*.5,s*1.72),(.001,s*1.85)],col,'skin',18,M=T(x,y,z))
    if spots:
        for k in range(9): t=k*2.4;e=.25+k*.13; g.ball(x+s*.97*math.cos(t)*math.cos(e),y+s*.97*math.sin(t)*math.cos(e),z+s*(.95+.90*math.sin(e)),s*.13,s*.13,s*.07,col=WHITE,kind='skin',n=6)
def F(c,r=.062,c2=None): return lambda g,p,i:(g.ball(*p,r,r,r*.95,col=c,col2=c2,kind='fruit',n=8),g.tube([p+np.array([0,0,r*.8]),p+np.array([.01,0,r*1.6])],.008,.006,WOODD,n=4))
def cherry(c): 
    def f(g,p,i):
        for q in(-1,1): g.ball(p[0]+q*.028,p[1]-.02,p[2]-.01*q,.036,col=c,n=7); g.tube([p+np.array([q*.028,-.02,.03]),p+np.array([0,0,.09])],.005,.005,LEAF,'leaf',n=4)
    return f
def pear(g,p,i): g.ball(*(p-np.array([0,0,.02])),.055,.055,.055,col=rgb('d8cf4a'),n=8); g.ball(*(p+np.array([0,0,.04])),.034,.034,.045,col=rgb('d8cf4a'),n=8); g.tube([p+np.array([0,0,.07]),p+np.array([.01,0,.11])],.007,.006,WOODD,n=4)
def bfruit(g,p,i): berry3(g,p,.075,rgb('ec4654'),rgb('ffe27c'))
def blossoms(c): return lambda g,p,i:[flower(g,p+np.array([rv(g,-.05,.05),rv(g,-.05,.05),rv(g,-.05,.03)]),.045,c,5) for _ in range(4)]
def starfruit(c): return lambda g,p,i:(g.raw([(p[0]+(.075 if k%2==0 else .035)*math.sin(k*.628),p[1]-.03,p[2]+(.075 if k%2==0 else .035)*math.cos(k*.628)) for k in range(10)]+[(p[0],p[1]-.065,p[2])],[((k+1)%10,k,10) for k in range(10)],c,'glow' if 0 else 'fruit'))
def cluster(c): return lambda g,p,i:[g.ball(p[0]+rv(g,-.05,.05),p[1]+rv(g,-.05,.05),p[2]-.03*k/4,.028,col=c,n=6) for k in range(11)]
def almond(g,p,i): g.ball(*p,.035,.030,.055,col=rgb('dfe6ee'),kind='metal',n=7)
C_=rgb
TREES={ # crown, bluete, frucht
 'apfelbaum':(C_('6aa83a'),C_('ffe3ea'),F(BERRY,.065,C_('f2b24a'))),'kirschbaum':(C_('5f9e44'),C_('ffc3d8'),cherry(C_('c8142f'))),'birnbaum':(C_('86b040'),C_('fffaf0'),pear),'walnussbaum':(C_('8a9e3a'),C_('dfe69a'),F(C_('b98a52'),.05)),
 'pflaumenbaum':(C_('55944a'),C_('f3eaff'),F(C_('7a45a8'),.055,C_('55308a'))),'honiglinde':(C_('a3c24a'),C_('ffe99a'),blossoms(C_('ffd860'))),'erdbeerbaum':(C_('5fae4a'),WHITE,bfruit),'goldapfelbaum':(C_('8fb84a'),C_('ffecb0'),F(C_('ffc832'),.068,C_('ffe89a'))),
 'sternenkirsche':(C_('f093c0'),C_('fff0fa'),starfruit(C_('ffd84a'))),'zauberholunder':(C_('5aa398'),C_('ece6ff'),cluster(C_('5a3fa8'))),
 'pfirsichbaum':(C_('7ab048'),C_('ffb0c4'),F(C_('ffb07a'),.066,C_('f7706a'))),'orangenbaum':(C_('3f8a3c'),WHITE,F(C_('ff9626'),.066)),'haselnuss':(C_('7a9e42'),C_('f3e08a'),cluster(C_('b5793a'))),'silbermandel':(C_('9dc4b8'),C_('ffffff'),almond)}
def treejob(id,ripe):
    c,b,f=TREES[id]; g=G(sum(map(ord,id))); tree(g,1.42 if id!='haselnuss' else 1.05,.68,c,sum(map(ord,id))%5,fruit=f if ripe else None,bloom=None if ripe else b,trunk=WOOD if id!='silbermandel' else rgb('c9c0b4'),n=2300)
    for i in range(8): grass(g,rv(g,-.22,.22),rv(g,-.22,.22),0,.11,6)
    g.build()
def weeds():
    g=G(3)
    for i in range(16): t=rv(g,0,6.28);r=rv(g,0,.24); x,y=r*math.cos(t),r*math.sin(t); g.leaf((x,y,0),(math.cos(t)*.8,math.sin(t)*.8,1),rv(g,.2,.38),.09,mix(MOSS,LEAFD,g.r.random()),bend=.6); grass(g,x,y,0,.25,6,MOSS)
    for i in range(7): t=i*.9;p=stem(g,.22*math.cos(t),.22*math.sin(t),rv(g,.26,.4),LEAF,.009); flower(g,p,.055,HONEY,12,HONEY,cup=.2,layers=2)
    g.build()
def stem(g,x,y,h,col,r):
    p=(x+rv(g,-.04,.04),y+rv(g,-.04,.04),h); g.tube([(x,y,0),p],r,r*.8,col,'leaf',n=5); return p
def stones():
    g=G(4)
    for x,y,s in((0,.05,.27),(.24,-.12,.16),(-.22,-.14,.14)):
        rock(g,x,y,0,s,STONE,.72)
        for i in range(int(420*s)): t=rv(g,0,6.28);r=s*rv(g,0,.75); g.leaf((x+r*math.cos(t),y+r*math.sin(t)*.85,s*.72*(.45+math.sqrt(max(0,1-(r/s)**2)))),(rv(g,-1,1),rv(g,-1,1),.5),.05,.03,MOSS)
    for i in range(6): grass(g,rv(g,-.35,.35),rv(g,-.35,-.2),0,.12,6)
    flower(g,(.05,-.28,.07),.045,WHITE,5); g.build()
def stump():
    g=G(5); g.lathe([(.30,0),(.24,.08),(.21,.24),(.215,.26)],WOODD,'wood',20); 
    for r,c in((.205,rgb('e8c28a')),(.16,rgb('d2a468')),(.11,rgb('e8c28a')),(.06,rgb('d2a468'))): g.cyl(0,0,.262+(.21-r)*.02,r,.003,c,'wood',n=20)
    for t in(.3,1.6,2.9,4.1,5.2): g.tube([(.18*math.cos(t),.18*math.sin(t),.10),(.32*math.cos(t),.32*math.sin(t),.03),(.42*math.cos(t+.1),.42*math.sin(t+.1),-.02)],.07,.03,WOODD)
    mush(g,.30,-.20,.07,BERRY); mush(g,.40,-.12,.05,BERRY); [grass(g,rv(g,-.3,.3),rv(g,-.4,-.2),0,.12,6) for _ in range(6)]; g.leaf((-.1,0,.26),(-.3,-.4,1),.16,.08,LEAFL); g.leaf((-.1,0,.26),(.3,-.2,1),.13,.07,LEAFL); g.build()
D={}
def deco(f): D[f.__name__[2:]]=f; return f
def B_(f):
    def w():
        g=G(sum(map(ord,f.__name__))); f(g); g.build()
    return w
def dd(name):
    def r(f): D[name]=B_(f); return f
    return r
@dd('holzzaun')
def _(g): picket(g,(-.5,0,0),(.5,0,0),.40,WOODL); grass(g,-.3,-.05,0,.12,6); grass(g,.25,-.05,0,.12,6)
@dd('holzzaun_y')
def _(g): picket(g,(0,-.5,0),(0,.5,0),.40,WOODL); grass(g,.05,-.2,0,.12,6)
@dd('rosenzaun')
def _(g): 
    picket(g,(-.5,0,0),(.5,0,0),.42,WHITE)
    for i in range(70): x=rv(g,-.5,.5); g.leaf((x,-.03,.05+.32*abs(math.sin(x*5+1))*rv(g,.2,1.1)),(rv(g,-1,1),-.6,rv(g,-.3,.8)),.09,.06,LEAF,up=(0,-1,.3))
    for i in range(11): x=-.45+i*.09; rose3(g,(x,-.07,.10+.28*abs(math.sin(x*5+1))),.06,PINK if i%3 else BERRY,WHITE,up=(0,-1,.6))
@dd('rosenzaun_y')
def _(g): 
    picket(g,(0,-.5,0),(0,.5,0),.42,WHITE)
    for i in range(70): x=rv(g,-.5,.5); g.leaf((.03,x,.05+.32*abs(math.sin(x*5+1))*rv(g,.2,1.1)),(.6,rv(g,-1,1),rv(g,-.3,.8)),.09,.06,LEAF,up=(1,0,.3))
    for i in range(11): x=-.45+i*.09; rose3(g,(.07,x,.10+.28*abs(math.sin(x*5+1))),.06,PINK if i%3 else BERRY,WHITE,up=(1,0,.6))
@dd('steinweg')
def _(g):
    for x,y,s in((-.3,.3,.16),(.05,.32,.17),(.34,.28,.13),(-.33,-.02,.15),(.0,-.01,.18),(.33,-.03,.16),(-.28,-.33,.17),(.06,-.34,.15),(.35,-.33,.14)): rock(g,x+rv(g,-.02,.02),y+rv(g,-.02,.02),-.035,s,mix(STONE,STONEL,g.r.random()),.28)
    [grass(g,rv(g,-.45,.45),rv(g,-.45,.45),0,.07,4) for _ in range(16)]
@dd('sandweg')
def _(g):
    n=14;V=[];F=[];C=[]
    for j in range(n+1):
        for i in range(n+1): u=i/n-.5;v=j/n-.5; V.append((u*1.04,v*1.04,.012+.008*math.sin(u*19)*math.sin(v*17))); C.append(rgb('c99f68')*(.86+.25*g.r.random()))
    for j in range(n):
        for i in range(n): a=j*(n+1)+i; F.append((a,a+1,a+n+2,a+n+1))
    g.raw(V,F,np.array(C),'soil',True); [rock(g,rv(g,-.45,.45),rv(g,-.45,.45),0,rv(g,.015,.035),STONEL) for _ in range(12)]
@dd('blumenbeet')
def _(g):
    for t in np.linspace(0,6.283,18,endpoint=False): rock(g,.42*math.cos(t),.42*math.sin(t),-.01,.085,STONEL)
    g.lathe([(.38,0),(.36,.05),(.001,.09)],SOIL,'soil',20)
    for i in range(60): t=i*2.4;r=.37*math.sqrt(i/60); F_FLOW(g,(r*math.cos(t),r*math.sin(t),.03),.62); g.leaf((r*math.cos(t),r*math.sin(t),.03),(rv(g,-1,1),rv(g,-1,1),1),.16,.05,LEAF)
@dd('hundehuette')
def _(g):
    planks(g,(-.30,-.26,0),(.30,-.26,0),.36,WOODL,.10); planks(g,(.30,-.26,0),(.30,.30,0),.36,WOODL,.10); g.box(0,.02,0,.58,.52,.36,WOOD); g.raw([(-.30,-.265,.36),(.30,-.265,.36),(0,-.265,.60),(-.30,.30,.36),(.30,.30,.36),(0,.30,.60)],[(0,1,2),(4,3,5)],WOODL,'wood')
    g.box(0,-.285,.0,.27,.03,.17,rgb('452a1c'),'flat',jit=0); g.cyl(0,-.27,.17,.135,.03,rgb('452a1c'),'flat',M=R(90,0,0)); shingles(g,(-.39,.34,.31),(-.39,-.34,.31),(0,-.34,.65),(0,.34,.65),BERRY,.12,.025); shingles(g,(.39,-.34,.31),(.39,.34,.31),(0,.34,.65),(0,-.34,.65),BERRY,.12,.025); g.beam((0,-.36,.655),(0,.36,.655),.05,WOODD)
    g.ball(-.05,-.30,.42,.030,.014,.030,col=WHITE,kind='skin',n=8); g.ball(.05,-.30,.42,.030,.014,.030,col=WHITE,kind='skin',n=8); g.ball(0,-.30,.42,.055,.013,.017,col=WHITE,kind='skin',n=8)
    g.lathe([(.12,0),(.10,.07),(.085,.07)],rgb('5a94c8'),'fruit',18,M=T(.40,-.42,0)); [g.ball(.40+.045*math.cos(t),-.42+.045*math.sin(t),.07,.028,col=rgb('b8743c'),kind='skin',n=7) for t in range(6)]; g.ball(-.34,-.44,.05,.05,col=BERRY,n=10); flowersline(g,(-.42,-.2,0),(-.42,.25,0),6)
@dd('katzenkorb')
def _(g):
    for k in range(5): g.tube([((.30+.022*k)*math.cos(t),(.25+.018*k)*math.sin(t),.04+.052*k+(.0 if k<3 or math.sin(t)>-.5 else -.05)) for t in np.linspace(0,6.283,25)],.034,.034,WOODL if k%2 else rgb('c99a5c'),'straw',n=8)
    g.ball(0,0,.10,.30,.25,.10,col=PINK,kind='cloth',n=16); [g.ball(.18*math.cos(t),.14*math.sin(t),.175,.018,.018,.010,col=WHITE,kind='cloth',n=6) for t in np.linspace(0,6,8)]
    g.ball(.30,-.36,.07,.075,col=rgb('6db1e6'),kind='cloth',n=12)
    for a in range(6): t=a*.5; g.tube([(.30+.078*math.cos(t)*math.cos(u),-.36+.078*math.sin(u),.07+.078*math.sin(t)*math.cos(u)) for u in np.linspace(-2.6,.2,7)],.005,.005,rgb('4a8ac0'),'cloth',n=4)
    g.tube([(.24,-.40,.02),(.10,-.44,.012),(-.02,-.38,.012),(-.14,-.43,.012)],.007,.007,rgb('6db1e6'),'cloth'); flowersline(g,(-.42,-.18,0),(-.30,-.38,0),4)
@dd('vogelhaus')
def _(g):
    g.cyl(0,0,0,.035,.85,WOOD); g.push(T(0,0,.85)); g.box(0,0,0,.36,.30,.04,WOODL); g.box(0,0,.04,.26,.22,.24,rgb('fbe3a8')); g.raw([(-.13,-.11,.28),(.13,-.11,.28),(0,-.11,.42),(-.13,.11,.28),(.13,.11,.28),(0,.11,.42)],[(0,1,2),(4,3,5)],rgb('fbe3a8'),'wood'); g.cyl(0,-.115,.17,.05,.01,EYE,'flat',M=R(90,0,0),n=14); g.tube([(0,-.11,.09),(0,-.17,.09)],.01,.01,WOODD)
    shingles(g,(-.20,.16,.24),(-.20,-.16,.24),(0,-.16,.45),(0,.16,.45),BERRY,.10,.02); shingles(g,(.20,-.16,.24),(.20,.16,.24),(0,.16,.45),(0,-.16,.45),BERRY,.10,.02); g.pop(); flowersline(g,(-.2,-.12,0),(.2,-.12,0),7)
@dd('laterne')
def _(g):
    g.lathe([(.12,0),(.10,.06),(.04,.10),(.03,.9),(.05,.93)],IRON,'metal',14); g.lathe([(.06,.93),(.10,1.0),(.115,1.22),(.10,1.23)],rgb('ffe09a'),'glow',12); g.lathe([(.14,1.22),(.11,1.28),(.03,1.38),(.01,1.44)],IRON,'metal',12); [g.tube([(.10*math.cos(t),.10*math.sin(t),.98),(.118*math.cos(t),.118*math.sin(t),1.23)],.009,.009,IRON,'metal') for t in np.linspace(.4,6.7,6,endpoint=False)]; flowersline(g,(-.2,-.1,0),(.2,-.15,0),6)
@dd('gartenzwerg')
def _(g):
    for q in(-1,1): g.ball(q*.08,-.04,.05,.075,.11,.055,col=WOODD,kind='skin',n=10)
    g.lathe([(.15,.05),(.17,.15),(.13,.32),(.08,.36)],rgb('4f86b0'),'cloth',18); g.lathe([(.175,.15),(.17,.19)],WOODD,'skin',18); g.box(0,-.175,.145,.06,.02,.055,HONEY,'metal')
    g.ball(0,0,.44,.115,.11,.10,col=rgb('fcd3ae'),kind='skin',n=12); wool(g,(0,-.07,.34),(.10,.06,.10),40,.034,WHITE); g.ball(0,-.115,.44,.026,col=rgb('f3a07e'),kind='skin',n=8)
    for q in(-1,1): eye(g,q*.042,-.10,.475,.020,False); g.tube([(q*.13,0,.30),(q*.20,-.08,.22)],.04,.035,rgb('4f86b0'),'cloth'); g.ball(q*.20,-.10,.21,.035,col=rgb('fcd3ae'),kind='skin',n=8)
    g.lathe([(.135,.49),(.12,.55),(.06,.72),(.015,.86)],BERRY,'cloth',18); g.lathe([(.14,.48),(.14,.52)],dark(BERRY,.15),'cloth',18); g.tube([(.20,-.11,.0),(.20,-.11,.36)],.008,.007,LEAF); flower(g,(.20,-.12,.37),.075,WHITE,10,up=(0,-.8,.6))
@dd('maerchenpilz')
def _(g): 
    mush(g,0,.05,.42,BERRY); door(g,.02,-.10,.0,.16,.28,'l',rgb('8a5a34')); mush(g,.36,-.18,.13,rgb('f0905a')); mush(g,-.34,-.12,.10,BERRY); [grass(g,rv(g,-.4,.4),rv(g,-.35,-.15),0,.12,6) for _ in range(7)]
@dd('heuballen')
def _(g): hay(g,-.05,.1,0,.6,.4,.36,15); hay(g,.12,-.25,0,.4,.28,.24,-10)
@dd('wegweiser')
def _(g):
    g.cyl(0,0,0,.04,.95,WOOD); 
    for z,d,c in((.72,1,BERRY),(.48,-1,rgb('5fa84a'))): V=[(-.28*d,-.05,z),(.24*d,-.05,z),(.36*d,-.05,z+.08),(.24*d,-.05,z+.16),(-.28*d,-.05,z+.16)]; V2=[(a,b-.04,c_) for a,b,c_ in V]; n=5; f=tuple(range(5)) if d>0 else tuple(range(5))[::-1]; g.raw(V+V2,[tuple(i+5 for i in f)]+[(i,(i+1)%5,(i+1)%5+5,i+5) for i in range(5)],WOODL,'wood'); heart3(g,(-.02,-.10,z+.08),.055,c)
    flowersline(g,(-.2,-.1,0),(.2,-.12,0),8)
@dd('vogelscheuche')
def _(g):
    g.cyl(0,0,0,.035,.55,WOOD); g.beam((-.42,0,.62),(.42,0,.62),.05,WOOD); g.lathe([(.19,.30),(.17,.45),(.14,.62),(.08,.70)],rgb('4f86b0'),'cloth',16); 
    for q in(-1,1): g.tube([(q*.10,0,.62),(q*.34,0,.60)],.075,.07,rgb('4f86b0'),'cloth',n=12); [g.leaf((q*.35,0,.60),(q,rv(g,-.6,.6),rv(g,-.6,.6)),.12,.014,HONEY,kind='straw') for _ in range(16)]
    [g.leaf((rv(g,-.15,.15),rv(g,-.12,.12),.32),(rv(g,-.3,.3),rv(g,-.3,.3),-1),.14,.014,HONEY,kind='straw') for _ in range(24)]; g.box(-.07,-.175,.42,.09,.02,.09,BERRY,'cloth'); g.ball(0,0,.82,.135,.13,.13,col=rgb('f2d9a4'),kind='cloth',n=12)
    for q in(-1,1): eye(g,q*.05,-.12,.84,.024,False); cheek(g,q*.085,-.105,.79,.022)
    smile(g,0,-.13,.78,.04); g.lathe([(.007,0),(.028,.0),(.002,.07)],rgb('f5832a'),'fruit',10,M=T(0,-.13,.81)@R(90,0,0)); hat(g,0,0,.90,.13)
def hat(g,x,y,z,r,band=BERRY,M=None):
    M=T(x,y,z) if M is None else M
    g.lathe([(r*2.0,.0),(r*1.95,r*.10),(r*1.0,r*.18),(r*.98,r*.55),(r*.80,r*.95),(.001,r*1.05)],rgb('f3d38a'),'straw',26,M=M); g.lathe([(r*1.03,r*.16),(r*1.02,r*.42)],band,'cloth',26,M=M,cap=False)
@dd('blumenkarren')
def _(g):
    planks(g,(-.42,-.2,.22),(.42,-.2,.22),.20,WOODL,.1,vertical=False); planks(g,(.42,-.2,.22),(.42,.2,.22),.20,WOODL,.1,vertical=False); g.box(0,0,.2,.84,.4,.18,WOOD); 
    for y in(-.26,): 
        g.push(T(-.18,y,.19)@R(90,0,0)); g.lathe([(.19,-.02),(.19,.02),(.15,.02),(.15,-.02)],BERRY,'wood',22,cap=False); [g.beam((0,0,0),(.16*math.cos(t),.16*math.sin(t),0),.025,BERRY) for t in np.linspace(0,6.28,6,endpoint=False)]; g.cyl(0,0,-.03,.04,.07,HONEY); g.pop()
    g.beam((.42,-.15,.30),(.80,-.15,.36),.04,WOODD); g.beam((.42,.15,.30),(.80,.15,.36),.04,WOODD); g.box(.36,-.15,0,.05,.05,.22,WOODD)
    for i in range(80): F_FLOW(g,(rv(g,-.38,.38),rv(g,-.17,.17),.36),.6); g.leaf((rv(g,-.38,.38),rv(g,-.2,.17),.38),(rv(g,-1,1),rv(g,-1,1),.7),.15,.06,LEAF)
@dd('gartenbank')
def _(g):
    c=rgb('5fb3a8')
    for q in(-1,1): g.box(q*.42,-.12,0,.06,.06,.24,c); g.box(q*.42,.14,0,.06,.06,.60,c); g.beam((q*.42,-.14,.38),(q*.42,.14,.40),.05,c)
    for i in range(4): g.box(0,-.13+.085*i,.24,.94,.075,.03,light(c,.1))
    for i in range(3): g.box(0,.14,.34+.09*i,.94,.035,.075,light(c,.1))
    g.ball(-.25,.05,.36,.12,.07,.11,col=PINK,kind='cloth',n=10); g.ball(.25,.06,.35,.11,.06,.10,col=HONEY,kind='cloth',n=10)
@dd('kleiner_teich')
def _(g):
    n=32;V=[(0,0,.02)]+[((.80+.06*math.sin(3*t))*math.cos(t),(.76+.06*math.sin(2*t+1))*math.sin(t),.02) for t in np.linspace(0,6.283,n,endpoint=False)]; g.raw(V,[(0,i+1,(i+1)%n+1) for i in range(n)],rgb('62bfe8'),'water')
    [rock(g,(.86+.05*math.sin(3*t))*math.cos(t),(.82+.05*math.sin(2*t+1))*math.sin(t),-.02,rv(g,.07,.13),mix(STONE,STONEL,g.r.random())) for t in np.linspace(0,6.283,26,endpoint=False)]; [lilypad(g,x,y,.026,.12,f) for x,y,f in((.2,.2,1),(-.3,.3,0),(-.1,-.3,1),(.42,-.15,0))]; [reed(g,.55+rv(g,-.15,.15),.62+rv(g,-.1,.1),0,.6) for _ in range(7)]
    with g.at(-.35,-.05,-.02): pass
@dd('rosenbogen')
def _(g):
    for y in(-.12,.12):
        for q in(-1,1): g.box(q*.42,y,0,.055,.055,.85,WHITE)
        g.tube([(.42*math.cos(t),y,.85+.36*math.sin(t)) for t in np.linspace(0,math.pi,11)],.03,.03,WHITE)
    [g.beam((q*.42,-.12,z),(q*.42,.12,z),.03,WHITE) for q in(-1,1) for z in(.2,.45,.7)]
    for i in range(420):
        t=rv(g,0,1); P=(-.42,2.4*.85*t) if t<.36 else (.42,(1-t)*2.4*.85) if t>.64 else (.44*math.cos(math.pi*(1-(t-.36)/.28)),.85+.38*math.sin(math.pi*(t-.36)/.28)); p=(P[0]+rv(g,-.06,.06),rv(g,-.19,.17),min(P[1],1.25)+rv(g,-.05,.05)); g.leaf(p,(rv(g,-1,1),rv(g,-1,.3),rv(g,-.6,.8)),.10,.065,mix(LEAF,LEAFL,g.r.random()))
        if i%7==0: rose3(g,(p[0],-.20,p[2]),.065,[PINK,BERRY,rgb('ffc9a8')][i%3],WHITE,up=(.3,-1,.5))
@dd('windrad')
def _(g):
    g.cyl(0,0,0,.022,.85,WOODL); 
    for k in range(8):
        t=k*.785; a=(.0,-.05,.88);b=(.27*math.cos(t),-.05,.88+.27*math.sin(t));c=(.20*math.cos(t+.62),-.11,.88+.20*math.sin(t+.62)); g.raw([a,b,c],[(0,1,2),(2,1,0)],[BERRY,HONEY,rgb('5fa8ea'),rgb('7ec95a')][k%4],'cloth')
    g.ball(0,-.09,.88,.035,col=WHITE,n=8); flowersline(g,(-.15,-.1,0),(.15,-.1,0),5)
@dd('schaukel')
def _(g):
    for q in(-1,1):
        for r in(-1,1): g.beam((q*.75,r*.32,0),(q*.68,0,1.35),.075,WOODL)
    g.beam((-.82,0,1.35),(.82,0,1.35),.09,WOOD); [g.tube([(q*.24,0,1.33),(q*.24,-.04,.38)],.012,.012,rgb('e2c98a'),'cloth') for q in(-1,1)]; g.box(0,-.04,.35,.62,.24,.04,BERRY)
    for i in range(110): x=rv(g,-.8,.8); g.leaf((x,rv(g,-.08,.08),1.38+rv(g,-.08,.06)),(rv(g,-1,1),-.7,rv(g,-.7,.6)),.12,.07,LEAF)
    [flower(g,(-.75+.12*i,-.10,1.36+rv(g,-.06,.06)),.06,[PINK,WHITE][i%2],5,up=(0,-1,.6)) for i in range(13)]
@dd('erdbeer_pavillon')
def _(g):
    g.cyl(0,0,0,.98,.10,WOODL,n=8,smooth=False); g.cyl(0,0,.10,.92,.03,CREAM,'wood',n=8,smooth=False)
    for i in range(6):
        t=i*math.pi/3+.3; x,y=.80*math.cos(t),.80*math.sin(t); g.cyl(x,y,.1,.04,1.0,WHITE,n=10); t2=t+math.pi/3
        if i not in(4,): picket(g,(x,y,.12),(.80*math.cos(t2),.80*math.sin(t2),.12),.28,WHITE,.11)
    prof=[(1.02,1.02),(1.08,1.10),(1.0,1.36),(.78,1.68),(.45,1.92),(.15,2.02),(.001,2.04)]; g.lathe([(r,z) for r,z in prof],BERRY,'fruit',40); g.lathe([(1.0,1.03),(.2,1.3)],dark(BERRY,.3),'cloth',30)
    for k,(r,z) in enumerate(((1.06,1.22),(.97,1.42),(.80,1.64),(.55,1.84))):
        m=[20,18,15,10][k]; [g.ball(r*math.cos(t),r*math.sin(t),z,.030,.030,.05,col=HONEY,kind='flat',n=6) for t in np.linspace(.15*k,6.283+.15*k,m,endpoint=False)]
    for i in range(9): t=i*.698; g.leaf((0,0,2.02),(math.cos(t),math.sin(t),.0),.62,.30,LEAF if i%2 else LEAFL,bend=.35)
    g.tube([(0,0,2.0),(.02,0,2.16),(.10,-.03,2.26)],.05,.035,LEAF,'leaf'); g.cyl(0,0,.13,.05,.3,WOODD); g.cyl(0,0,.43,.26,.03,WOODL,n=20); g.box(0,-1.02,0,.5,.18,.06,STONEL,'stone')
    for i in range(18): t=i*.349; g.ball(1.03*math.cos(t),1.03*math.sin(t),1.0,.028,col=[HONEY,WHITE][i%2],kind='glow',n=6)
@dd('feenbrunnen')
def _(g):
    m=rgb('ddd3ee'); g.lathe([(.78,0),(.82,.06),(.74,.14),(.76,.26),(.80,.29),(.72,.30),(.70,.18)],m,'plaster',30,cap=False); g.cyl(0,0,.21,.72,.01,rgb('6ccbf0'),'water',n=30); g.lathe([(.16,.1),(.10,.3),(.12,.52),(.08,.58)],m,'plaster',18); g.lathe([(.10,.56),(.40,.68),(.44,.74),(.40,.74),(.38,.70)],m,'plaster',26,cap=False); g.cyl(0,0,.71,.39,.01,rgb('6ccbf0'),'water',n=26); g.lathe([(.07,.7),(.05,.86),(.07,.92)],m,'plaster',14)
    [g.tube([(.38*math.cos(t),.38*math.sin(t),.73),(.50*math.cos(t),.50*math.sin(t),.62),(.56*math.cos(t),.56*math.sin(t),.24)],.022,.016,rgb('c8ecfb'),'water',n=6) for t in np.linspace(0,6.283,10,endpoint=False)]; star3(g,(0,0,1.06),.17,HONEY); [flower(g,(.86*math.cos(t),.86*math.sin(t),.08),.07,[LAV,PINK,WHITE][i%3],5) for i,t in enumerate(np.linspace(0,6.283,20,endpoint=False))]
def star3(g,p,s,col,kind='metal'):
    V=[(p[0]+(s if k%2==0 else s*.48)*math.sin(k*.628),p[1],p[2]+(s if k%2==0 else s*.48)*math.cos(k*.628)) for k in range(10)]+[(p[0],p[1]-s*.32,p[2]),(p[0],p[1]+s*.32,p[2])]
    g.push(T(*p)@R(0,0,24)@T(-p[0],-p[1],-p[2])); g.raw(V,[((k+1)%10,k,10) for k in range(10)]+[(k,(k+1)%10,11) for k in range(10)],col,kind); g.pop()
@dd('giesskanne_deko')
def _(g):
    c=rgb('6db3c4'); g.lathe([(.18,0),(.17,.30),(.18,.32)],c,'metal',20,cap=True); g.lathe([(.182,.06),(.182,.08)],WHITE,'metal',20); g.tube([(-.15,0,.08),(-.30,0,.24),(-.36,0,.36)],.04,.025,c,'metal'); g.lathe([(.025,0),(.06,.05)],c,'metal',14,M=T(-.35,0,.34)@R(0,-35,0)); g.tube([(.16,0,.28),(.30,0,.24),(.28,0,.10),(.16,0,.06)],.02,.02,c,'metal'); [F_FLOW(g,(rv(g,-.13,.13),rv(g,-.13,.13),.30),.75) for _ in range(22)]; [g.leaf((rv(g,-.13,.13),rv(g,-.13,.13),.30),(rv(g,-1,1),rv(g,-1,1),1),.18,.06,LEAF) for _ in range(20)]
@dd('schmetterlingsbusch')
def _(g):
    leaves(g,(0,0,.28),(.34,.34,.30),420,LEAF,.10,.05)
    for i in range(26):
        t=i*2.4;e=.25+.045*i; d=np.array([math.cos(t)*math.cos(e),math.sin(t)*math.cos(e),math.sin(e)]); [g.ball(*(np.array([0,0,.28])+d*(.32+.028*k)),.034-.004*k,col=mix(LAV,PINK,k/6),kind='cloth',n=6) for k in range(6)]
    for x,z,c in((-.25,.62,HONEY),(.2,.75,rgb('6ab8f2'))): bfly(g,(x,-.25,z),.09,c)
def bfly(g,p,s,c):
    for q in(-1,1): g.leaf(p,(q*1,-.2,.7),s*1.5,s*1.2,c,up=(0,-1,0),bend=0,kind='cloth',shape=[.2,.9,1.1,.8]); g.leaf(p,(q*1,-.2,-.5),s*1.0,s*.9,light(c,.3),up=(0,-1,0),bend=0,kind='cloth',shape=[.2,.9,1,.7])
    g.ball(p[0],p[1]-.01,p[2],s*.09,s*.09,s*.45,col=EYE,kind='flat',n=6)
@dd('sternenlaterne')
def _(g):
    c=rgb('6a5fb0'); g.lathe([(.14,0),(.12,.05),(.03,.09)],STONEL,'stone',14); g.tube([(0,0,.05),(0,0,.9),(.06,0,1.15),(.22,0,1.18),(.28,0,1.05)],.03,.022,c,'metal'); g.tube([(.28,0,1.05),(.28,0,.98)],.006,.006,HONEY,'metal'); star3(g,(.28,0,.84),.15,rgb('ffe07a'),'glow'); flowersline(g,(-.2,-.1,0),(.2,-.1,0),6,(LAV,WHITE))
@dd('erdbeer_statue')
def _(g):
    g.box(0,0,0,.8,.8,.16,STONE,'stone'); g.box(0,0,.16,.62,.62,.14,STONEL,'stone'); g.push(T(0,0,.72)); berry3(g,(0,0,0),.42,rgb('ffc22e'),rgb('fff6c8'),'metal'); g.pop(); flowersline(g,(-.42,-.46,0),(.42,-.46,0),12); flowersline(g,(.46,-.42,0),(.46,.42,0),12)
@dd('eulenstatue')
def _(g):
    c=rgb('c4bccb'); g.box(0,0,0,.44,.44,.18,STONE,'stone'); g.ball(0,0,.42,.17,.15,.25,col=c,kind='stone',n=14); g.ball(0,-.02,.62,.16,.14,.13,col=c,kind='stone',n=14); [(g.lathe([(.04,0),(.004,.10)],c,'stone',8,M=T(q*.09,0,.70)@R(0,q*18,0)),g.ball(q*.062,-.13,.64,.055,.03,.055,col=light(c,.4),kind='stone',n=10),g.ball(q*.062,-.155,.64,.026,.014,.026,col=rgb('6a5f80'),kind='stone',n=8),g.ball(q*.15,0,.42,.05,.12,.19,col=dark(c,.12),kind='stone',n=10)) for q in(-1,1)]; g.lathe([(.022,0),(.002,.06)],HONEY,'metal',8,M=T(0,-.15,.60)@R(130,0,0)); [g.leaf((rv(g,-.2,.2),rv(g,-.22,.1),.19),(rv(g,-1,1),-1,.3),.07,.05,MOSS) for _ in range(30)]
# Saison
@dd('osternest')
def _(g):
    [g.tube([(.30*math.cos(t+o)*(1-.1*l),.30*math.sin(t+o)*(1-.1*l),.05+.05*l+rv(g,-.02,.02)) for t in np.linspace(0,2.6,6)],.022,.018,mix(HONEY,WOOD,g.r.random()*.7),'straw') for l in range(3) for o in np.linspace(0,6.28,9)]; [g.ball(x,y,.16,.085,.085,.11,col=rgb(c),kind='skin',rot=(12,q,0),n=12) for x,y,c,q in((-.13,.05,'ff9ab8',10),(.10,.10,'8ac8f5',-8),(-.02,-.10,'ffe07a',4),(.17,-.06,'a8dc8a',-14))]; [F_FLOW(g,(.38*math.cos(t),.38*math.sin(t),0),.6) for t in np.linspace(0,6.28,12)]
@dd('erdbeerfahne')
def _(g):
    g.cyl(0,0,0,.025,1.15,WHITE); g.ball(0,0,1.18,.045,col=HONEY,kind='metal',n=8); n=10; V=[];F=[]
    for i in range(n+1):
        for j in range(5): V.append((.02+.56*i/n,-.05*math.sin(i*.7),.72+.36*j/4+.02*math.sin(i*.7)))
    for i in range(n):
        for j in range(4): a=i*5+j; F+=[(a,a+5,a+6,a+1),(a+1,a+6,a+5,a)]
    g.raw(V,F,WHITE,'cloth',True); g.push(T(.30,-.08,.90)); berry3(g,(0,0,-.01),.13,BERRY,HONEY); g.pop(); flowersline(g,(-.2,-.1,0),(.2,-.1,0),7)
@dd('kuerbislaterne')
def _(g):
    gourd(g,0,0,.24,.30,rgb('f0801f')); m=lambda x,z,a:g.raw([(x-a,-.31,z-a*.7),(x+a,-.31,z-a*.7),(x,-.30,z+a)],[(0,1,2)],rgb('ffd84a'),'glow'); g.push(R(0,0,20)); m(-.10,.30,.05); m(.10,.30,.05); V=[(.16*math.cos(t),-.318,.20-.075*math.sin(t)) for t in np.linspace(0,math.pi,9)]; g.raw(V,[tuple(range(9))[::-1]],rgb('ffd84a'),'glow'); g.pop(); [g.leaf((rv(g,-.35,.35),rv(g,-.38,-.2),.01),(rv(g,-1,1),-1,.2),.14,.10,[rgb('e58a2c'),rgb('d8562c')][i%2]) for i in range(9)]
@dd('schneemann')
def _(g):
    S=rgb('f7fbff'); [g.ball(0,0,z,r,r,r*.92,col=S,kind='cloth',n=16) for z,r in((.24,.28),(.58,.20),(.86,.155))]; [eye(g,q*.055,-.13,.90,.020,False) for q in(-1,1)]; [cheek(g,q*.09,-.115,.845,.02) for q in(-1,1)]; g.lathe([(.026,0),(.002,.14)],rgb('f5832a'),'fruit',10,M=T(0,-.14,.86)@R(95,0,0)); smile(g,0,-.148,.81,.04); g.lathe([(.17,.70),(.18,.74),(.16,.78)],BERRY,'cloth',18); g.box(.10,-.18,.50,.08,.04,.22,BERRY,'cloth',ry=8); [g.ball(0,-.195+.02*i,.64-.10*i,.018,col=EYE,kind='flat',n=6) for i in range(2)]; [g.tube([(q*.17,0,.62),(q*.36,-.04,.74),(q*.44,-.04,.84)],.016,.010,WOODD) for q in(-1,1)]; g.lathe([(.19,.97),(.19,.99),(.12,1.0),(.11,1.20),(.001,1.21)],rgb('4a4460'),'cloth',18); g.lathe([(.122,1.01),(.12,1.06)],BERRY,'cloth',18)
@dd('lichterbaum')
def _(g):
    g.cyl(0,0,0,.09,.2,WOOD); G1=rgb('2f7a46')
    for l in range(5):
        z=.18+l*.30;r=.62-.115*l
        for k in range(int(230*r+30)): t=rv(g,0,6.28);u=rv(g,.25,1); g.leaf((r*u*math.cos(t)*.6,r*u*math.sin(t)*.6,z+.30*(1-u)+.08),(math.cos(t),math.sin(t),-.42),.26,.055,mix(G1,LEAF,rv(g,0,.4)),bend=.15)
        g.lathe([(r*.80,z+.06),(.05,z+.42)],dark(G1,.3),'leaf',14)
        for k in range(int(20*r)+2): t=k*2*math.pi/(int(20*r)+2)+l; g.ball(r*1.02*math.cos(t),r*1.02*math.sin(t),z+.02,.035,col=[HONEY,BERRY,rgb('6ab8f2'),PINK][k%4],kind='glow' if k%2==0 else 'fruit',n=7)
    star3(g,(0,0,1.86),.16,rgb('ffe07a'),'glow')
# neue, groessere Dekorationen
@dd('picknick')
def _(g):
    [g.box(-.32+.16*i+.0,-.32+.16*j,0,.16,.16,.015,BERRY if (i+j)%2 else WHITE,'cloth',jit=.03) for i in range(5) for j in range(5)]; g.lathe([(.13,.02),(.16,.16),(.15,.18)],WOODL,'straw',16,M=T(.12,.12,0)); g.tube([(-.03,.12,.17),(.12,.12,.36),(.27,.12,.17)],.014,.014,WOOD); [F_APPLE(g,(.12+rv(g,-.08,.08),.12+rv(g,-.08,.08),.19),.42) for _ in range(6)]; bread(g,-.18,.05,.01,.10,30); jar(g,-.05,-.2,.015,.13,BERRY); g.lathe([(.09,.015),(.10,.025)],WHITE,'fruit',16,M=T(-.24,-.2,0))
@dd('teich_boot')
def _(g):
    c=rgb('e8605a'); 
    for i in range(9): t=i/8*2-1; w=.24*(1-t*t)**.5+.02; [g.tube([(t*.55,q*w,.22+.10*t*t),(t*.55,q*w*.6,.06+.05*t*t)],.05,.05,c if i%1==0 else WHITE,'wood',n=6) for q in(-1,1)]
    g.ball(0,0,.13,.50,.20,.10,col=WOOD,kind='wood',n=12); [g.box(x,0,.17,.08,.40,.03,WOODL) for x in(-.2,.2)]; [g.beam((-.1+.1*q,q*.15,.24),(.35,q*.45,.05),.025,WOODL) for q in(-1,1)]; g.cyl(0,0,-.0,.62,.012,rgb('62bfe8'),'water',n=30)
@dd('buecherkiste')
def _(g):
    g.box(0,0,0,.7,.32,.55,WOODL); g.box(0,-.05,.05,.62,.28,.21,WOODD); g.box(0,-.05,.30,.62,.28,.21,WOODD); shingles(g,(-.42,-.28,.52),(.42,-.28,.52),(.42,.2,.72),(-.42,.2,.72),rgb('5fa84a'),.12,.02)
    for z in(.06,.31):
        x=-.28
        while x<.27: w=rv(g,.035,.06); h=rv(g,.13,.18); g.box(x+w/2,-.10,z,w*.92,.16,h,[BERRY,rgb('4f86b0'),HONEY,LAV,rgb('5fa84a'),PINK][g.r.randrange(6)],'cloth'); x+=w
@dd('sonnenuhr')
def _(g): g.lathe([(.20,0),(.12,.08),(.09,.40),(.20,.48),(.26,.50),(.26,.55)],STONEL,'plaster',22); g.raw([(0,0,.55),(.20,0,.55),(0,0,.74),(0,.015,.55),(.20,.015,.55),(0,.015,.74)],[(0,1,2),(5,4,3),(1,4,5,2)],HONEY,'metal'); [g.ball(.21*math.cos(t),.21*math.sin(t),.553,.018,.018,.008,col=WOODD,kind='flat',n=5) for t in np.linspace(0,6.28,12,endpoint=False)]; flowersline(g,(-.25,-.2,0),(.25,-.2,0),10)
@dd('wunschbaum')
def _(g):
    tree(g,1.35,.62,rgb('e58ab8'),2,bloom=WHITE,n=1900); 
    for i in range(16): t=rv(g,-2.6,1.0);r=rv(g,.35,.60);z=rv(g,.78,1.0); x,y=r*math.cos(t),r*math.sin(t); g.tube([(x,y,z),(x,y,z-.22)],.004,.004,WHITE,'cloth',n=4); g.box(x,y,z-.34,.075,.012,.12,[HONEY,PINK,rgb('8ad0f0'),WHITE][i%4],'cloth',rz=rv(g,-30,30))
@dd('musikpavillon')
def _(g):
    g.cyl(0,0,0,.92,.16,STONEL,'stone',n=8,smooth=False); g.cyl(0,0,.16,.86,.03,WOODL,n=8,smooth=False); 
    for i in range(8): t=i*math.pi/4+.39; g.cyl(.76*math.cos(t),.76*math.sin(t),.18,.035,.95,WHITE,n=10)
    for i in range(8):
        t=i*math.pi/4+.39;t2=t+math.pi/4; a=(1.0*math.cos(t),1.0*math.sin(t),1.08);b=(1.0*math.cos(t2),1.0*math.sin(t2),1.08); shingles(g,a,b,(.02*math.cos(t2),.02*math.sin(t2),1.75),(.02*math.cos(t),.02*math.sin(t),1.75),rgb('5f8fd0') if i%2 else WHITE,.15,.02)
    g.ball(0,0,1.8,.06,col=HONEY,kind='metal',n=8); g.lathe([(.16,.0),(.17,.05),(.15,.40)],rgb('c98a4a'),'wood',18,M=T(.1,.1,.2)); g.tube([(-.25,-.1,.2),(-.28,-.1,.55)],.012,.012,IRON,'metal'); g.box(-.28,-.12,.55,.24,.03,.17,WOODD,rx=-15); [g.ball(1.0*math.cos(t),1.0*math.sin(t),1.02,.028,col=HONEY,kind='glow',n=6) for t in np.linspace(0,6.28,24,endpoint=False)]
@dd('erdbeer_ballon')
def _(g):
    g.box(0,0,.05,.36,.36,.28,WOODL,'straw'); g.box(0,0,.31,.40,.40,.05,WOOD,'straw'); [g.tube([(x*.17,y*.17,.34),(x*.26,y*.26,.86)],.009,.009,rgb('e2c98a'),'cloth') for x in(-1,1) for y in(-1,1)]; berry3(g,(0,0,1.48),.68,BERRY,HONEY,'cloth')
def wild(k):
    g=G(50+k); r=lambda a:rv(g,-a,a)
    if k==0: tree(g,1.25,.55,rgb('6f9a44'),2,n=1500)
    elif k==1:
        for x,y,s in((-.12,.1,.42),(.30,-.12,.32),(-.28,-.22,.28)): leaves(g,(x,y,s*.8),(s,s,s*.85),330,mix(LEAFD,MOSS,g.r.random()*.6),.12,.07)
        for i in range(16): t=rv(g,-2.8,.6); flower(g,(.42*math.cos(t),.40*math.sin(t)-.05,rv(g,.2,.5)),.05,[PINK,WHITE][i%2],5,up=(math.cos(t),math.sin(t),.6))
    elif k==2:
        for i in range(34): t=rv(g,0,6.28); [g.leaf((r(.06)+.18*math.cos(i),r(.06)+.18*math.sin(i),0),(math.cos(t),math.sin(t),rv(g,.7,1.8)),rv(g,.4,.75),.13,mix(LEAF,MOSS,g.r.random()),bend=.7)]
    elif k==3:
        rock(g,-.08,.08,0,.38,STONE,.85); rock(g,.32,-.16,0,.22,STONEL,.7); [g.leaf((-.08+r(.3),.08+r(.26),.30),(r(1),r(1),.4),.08,.05,MOSS) for _ in range(120)]; [grass(g,r(.45),-.3+r(.12),0,.22,7,MOSS) for _ in range(10)]
    elif k==4:
        g.tube([(-.55,.12,.13),(.45,-.10,.13)],.16,.14,WOODD); g.cyl(0,0,0,.14,.012,rgb('e8c28a'),M=T(.46,-.103,.13)@R(0,90,-12)); [g.leaf((rv(g,-.5,.4),r(.05),.27),(r(1),r(1),.5),.09,.06,MOSS) for _ in range(90)]; [mush(g,-.3+.22*i,-.18,.07,rgb('e0905a')) for i in range(3)]; [grass(g,r(.5),-.28+r(.08),0,.24,7,MOSS) for _ in range(12)]
    else:
        [grass(g,r(.42),r(.42),0,rv(g,.3,.55),7,mix(MOSS,HONEY,.25)) for _ in range(34)]; [flower(g,stem(g,r(.4),r(.4),rv(g,.3,.5),LEAF,.008),.05,[HONEY,LAV,WHITE][i%3],7) for i in range(9)]
    g.build()
BIG={'kleiner_teich','erdbeer_pavillon','feenbrunnen','musikpavillon','schaukel'}
def register(job):
    for k in('huhn','kaninchen','ente','ziege','schaf','schwein','kuh','biene','pony','eule','igel','alpaka','schwan','einhorn'): job('st_'+k,lambda k=k:pen(k),ppu=128,spp=40)
    for t in TREES:
        for r in(0,1): job(f'tree_{t}_{r}',lambda t=t,r=r:treejob(t,r),ppu=150,spp=36)
    for k in range(6): job(f'wild_{k}',lambda k=k:wild(k),ppu=140,spp=36)
    job('obst_unkraut',weeds,ppu=150,spp=36); job('obst_stein',stones,ppu=150,spp=36); job('obst_stumpf',stump,ppu=150,spp=36)
    for d,f in D.items(): job('deco_'+d,f,ppu=150,spp=36)
