from people import *
import plants
C=rgb; I={}
def it(n):
    def d(f): I[n]=f; return f
    return d
def fl_stem(g,x,y,h,fn,lean=0): g.tube([(x*.35,y*.35,0),(x*.7+lean*.4,y*.7,h*.55),(x+lean,y,h)],.018,.013,LEAF,'leaf',n=6); fn((x+lean,y,h)); g.leaf((x*.5,y*.5,h*.3),(x+.3*(1 if x>=0 else -1),-.4,.7),.28,.10,LEAF)
def bunch(g,fn,n=5,h=.62,tie=BERRY,R_=.20):
    for i in range(n): t=-1.57+i*6.283/n if i else 0; r=R_ if i else 0; fl_stem(g,r*math.cos(t),r*math.sin(t),h*(1.0 if i else 1.12),fn)
    g.lathe([(.075,.12),(.085,.16),(.075,.20)],tie,'cloth',12); [g.leaf((0,-.07,.16),(q,-.5,.35),.17,.09,tie,kind='cloth',bend=.3) for q in(-1,1)]
def pile(g,fn,pts):
    for i,p in enumerate(pts): fn(p,i)
P5=[(-.22,.12,.0),(.22,.14,.0),(-.02,-.16,.0),(.0,.06,.24)]
# --- Feld
def berries(a,b): 
    def f(g): [(g.push(T(x,y,z+.21)@R(-20 if i%2 else 14,18*(-1)**i,0)),berry3(g,(0,0,0),.24,a,b),g.pop()) for i,(x,y,z) in enumerate(((-.24,.06,0),(.24,.08,0),(0,-.22,.02)))]
    return f
def sheaf(a,b):
    def f(g):
        for i in range(34): t=i*2.4;r=.055*math.sqrt(i)*.62; x,y=r*math.cos(t),r*math.sin(t); p=(x*2.1,y*2.1,.66+.06*math.sin(i)); g.tube([(x*1.5,y*1.5,0),(x*.55,y*.55,.30),p],.010,.008,b,'straw',n=5); [g.ball(p[0]*(1+.05*k)+.018*(-1)**k,p[1]*(1+.05*k),p[2]+.042*k,.022,.022,.032,col=a,kind='straw',n=6) for k in range(6)]
        g.lathe([(.10,.26),(.115,.30),(.10,.34)],BERRY,'cloth',14)
    return f
def root(a,b,round_=False):
    def f(g):
        for i,(x,rz) in enumerate(((-.20,-16),(.20,15),(0,0))):
            with g.at(x,.08-.16*(i==2),.0,-14,rz,0):
                if round_: g.lathe([(.004,-.02),(.03,.06),(.14,.18),(.155,.28),(.09,.38),(.02,.40)],a,'fruit',18); g.lathe([(.004,-.03),(.03,.06),(.09,.135)],WHITE,'fruit',14,M=T(0,0,-.005)@Sc(1.05))
                else: g.lathe([(.004,-.06),(.05,.10),(.085,.28),(.105,.42),(.07,.48),(.01,.49)],a,'fruit',16); [g.tube([(.09*math.cos(q),.09*math.sin(q),z),(.09*math.cos(q+.6),.09*math.sin(q+.6),z)],.004,.004,dark(a,.25),'fruit',n=4) for q,z in((-1.9,.34),(-1.2,.25),(-1.6,.18))]
                z=.40 if round_ else .48; [g.leaf((0,0,z),(math.cos(k)*.55,math.sin(k)*.55,1),.34,.11 if round_ else .06,b,bend=.4) for k in np.linspace(0,6.28,9)]
    return f
@it('salat')
def _(g):
    for l,(n,el,L) in enumerate(((8,.15,.40),(8,.55,.38),(7,1.1,.34),(5,2.2,.28))):
        for i in range(n): t=i*6.283/n+l*.4; g.leaf((.05*math.cos(t),.05*math.sin(t),.10),(math.cos(t),math.sin(t),el),L,.30,mix(C('7cc043'),C('d8f29a'),l/3.2),bend=-.35 if l else .1,shape=[.4,.95,1.1,.85,.3])
@it('mais')
def _(g):
    for x,rz in((-.16,-14),(.17,13)):
        with g.at(x,.0,.0,-12,rz,0):
            for r in range(13):
                z=.12+r*.045; rr=.115*math.sin(min(1.57,.55+r*.18))*(1 if r<8 else 1-(r-8)*.13); [g.ball(rr*math.cos(t),rr*math.sin(t),z,.028,.028,.027,col=C('ffcf3e'),n=6) for t in np.linspace(0,6.283,13,endpoint=False)]
            [g.leaf((.05*math.cos(t),.05*math.sin(t),.0),(math.cos(t)*.42,math.sin(t)*.42,1),.55,.24,C('86ba4c'),up=(math.cos(t),math.sin(t),0),bend=.25) for t in(-2.6,-.5,1.2,2.8)]
@it('kartoffel')
def _(g): [g.ball(x,y,.15+z,.20,.15,.15,col=C('d8ac6a'),kind='skin',rot=(0,10*i,40*i),n=14) for i,(x,y,z) in enumerate(((-.24,.1,0),(.22,.12,0),(0,-.2,.0),(.0,.05,.22)))]; [g.ball(rv(g,-.35,.35),rv(g,-.36,-.25),rv(g,.1,.25),.012,.008,.01,col=C('9a6c3c'),kind='flat',n=5) for _ in range(9)]
@it('tomate')
def _(g):
    for x,y,z in((-.24,.08,0),(.24,.1,0),(0,-.22,0)): g.ball(x,y,z+.20,.22,.22,.195,col=C('e8352b'),n=16); [g.leaf((x,y,z+.385),(math.cos(t),math.sin(t),.1),.17,.05,LEAF) for t in np.linspace(0,6.28,6,endpoint=False)]; g.tube([(x,y,z+.38),(x+.02,y,z+.46)],.016,.013,LEAF,'leaf')
def squash(col,rib=9,flat=.8,stripe=None): return lambda g:gourd(g,0,0,.02,.44,col,rib,flat,stripe)
def cluster_b(a,b,s=.115):
    def f(g):
        for i,(x,y,z) in enumerate(((-.24,.12,0),(0,.16,0),(.24,.12,0),(-.14,-.1,0),(.14,-.1,0),(0,.02,.18),(-.2,0,.17),(.2,.02,.17),(0,-.12,.17))): g.ball(x,y,z+s,s,col=a,col2=b,n=12); g.lathe([(s*.34,0),(s*.2,s*.12)],dark(a,.35),'fruit',8,M=T(x,y-.02,z+s*1.93))
        [g.leaf((0,.05,.34),(q,-.3,.4),.34,.18,LEAF) for q in(-1,1)]
    return f
@it('himbeere')
def _(g):
    for i,(x,y,z) in enumerate(((-.22,.08,0),(.22,.08,0),(0,-.2,0))):
        for l in range(6): r=[.05,.11,.14,.145,.12,.07][l]; [g.ball(x+r*math.cos(t+l*.3),y+r*math.sin(t+l*.3),z+.05+l*.06,.042,col=C('e0356c'),n=7) for t in np.linspace(0,6.283,max(3,int(r*62)),endpoint=False)]
        [g.leaf((x,y,z+.38),(math.cos(t),math.sin(t),.25),.15,.06,LEAF) for t in np.linspace(0,6.28,5,endpoint=False)]
def meadow(col,cen,n=12,s=.15,layers=2): return lambda g:bunch(g,lambda p:flower(g,p,s,col,n,cen,cup=.25,layers=layers),6,.58)
def clover(col): return lambda g:bunch(g,lambda p:([g.leaf((p[0],p[1],p[2]-.02),(math.cos(t)*math.cos(e),math.sin(t)*math.cos(e),math.sin(e)+.35),.13,.035,mix(col,WHITE,.15+.3*(e<.2)),bend=-.1) for e in(.0,.5,1.0) for t in np.linspace(0,6.28,11,endpoint=False)]),6,.52)
def sun_(a,b): return lambda g:(g.tube([(0,.05,0),(.02,.03,.35),(0,0,.62)],.030,.024,LEAF,'leaf'),[g.leaf((0,.04,.2),(q,-.2,.45),.34,.20,LEAF) for q in(-1,1)],flower(g,(0,0,.66),.33,a,18,b,up=(-.15,-.9,.55),cup=.12,layers=2),g.ball(-.01,-.05,.69,.155,.155,.10,col=b,kind='soil',rot=(58,0,0)))
def spike(a,b): return lambda g:bunch(g,lambda p:[g.ball(p[0]*(1+.18*k/8)+.022*math.cos(t+k),p[1]*(1+.18*k/8)+.022*math.sin(t+k),p[2]-.14+.040*k,.026-.0012*k,col=mix(a,b,k/9),kind='leaf',n=6) for k in range(9) for t in(0,2.1,4.2)],7,.60,LAV,.19)
def rosen(a,b): return lambda g:bunch(g,lambda p:rose3(g,p,.17,a,b,up=(p[0],p[1]-.5,1)),5,.56,a,.21)
def tulips(cols): 
    def f(g):
        k=[0]
        def h(p):
            c=cols[k[0]%len(cols)];k[0]+=1; [g.leaf((p[0],p[1],p[2]-.02),(math.cos(t)*.42,math.sin(t)*.42,1),.25,.15,c,up=(math.cos(t),math.sin(t),0),bend=-.35,shape=[.5,1,.95,.25]) for t in np.linspace(0,6.283,6,endpoint=False)]
        bunch(g,h,6,.55,C('6cba48'),.20)
    return f
def star_f(a,b): return lambda g:bunch(g,lambda p:(flower(g,p,.19,a,5,b,cup=.3,layers=2),),5,.55,LAV)
def poppy(a,b): return lambda g:bunch(g,lambda p:([g.leaf(p,(math.cos(t),math.sin(t),.75),.20,.23,a,up=(math.cos(t),math.sin(t),.5),bend=-.35,shape=[.3,1,1.15,.9]) for t in np.linspace(0,6.283,6,endpoint=False)],g.ball(p[0],p[1],p[2]+.05,.05,col=b,kind='glass',n=8)),5,.52)
def lily(a,b): return lambda g:bunch(g,lambda p:([g.leaf(p,(math.cos(t),math.sin(t),.95),.28,.12,a,up=(math.cos(t),math.sin(t),.4),bend=.45) for t in np.linspace(0,6.283,6,endpoint=False)],[g.ball(p[0]+.04*math.cos(t),p[1]+.04*math.sin(t),p[2]+.14,.016,col=b,kind='glow',n=5) for t in(0,2,4)]),5,.52,LAV)
def herb(a,b): return lambda g:bunch(g,lambda p:[g.leaf((p[0],p[1],p[2]-.30+.08*k),(math.cos(t+k*1.57),math.sin(t+k*1.57),.45),.20-.018*k,.12-.01*k,mix(a,b,k/5)) for k in range(5) for t in(0,3.14)],7,.52,C('6cba48'),.20)
def cloudf(a,b): return lambda g:bunch(g,lambda p:wool(g,p,(.11,.11,.09),16,.055,a),6,.50,C('9ac4f0'),.22)
def orchid(a,b): return lambda g:(g.tube([(0,.1,0),(-.06,.08,.4),(.10,.0,.78),(.34,-.05,.80)],.022,.014,LEAF,'leaf'),[g.leaf((0,.1,.02),(q,-.2,.35),.42,.13,LEAF) for q in(-1,.8)],[(lambda p:([g.leaf(p,(math.cos(t),-.35,math.sin(t)),.15,.12,a,up=(0,-1,0),bend=.1) for t in(1.57,2.9,.24,3.9,5.5)],g.ball(p[0],p[1]-.05,p[2]-.02,.04,.045,.035,col=b,n=8)))(q) for q in((-.02,-.02,.44),(.05,-.05,.64),(.20,-.08,.76),(.36,-.10,.74))])
PC=plants.CROPS
I.update({'walderdbeere':berries(BERRY,C('ffd970')),'gold_erdbeere':berries(C('ffb826'),C('fff3c0')),'weizen':sheaf(C('ffd965'),C('d9a83c')),'hafer':sheaf(C('fbeec0'),C('cdb878')),'traumweizen':sheaf(C('cfbdff'),C('9d89ea')),
 'karotte':root(C('f5832a'),C('5fae42')),'radieschen':root(C('e8366a'),C('6cba48'),True),'klee':clover(C('f291bb')),'honigklee':clover(C('ffb52e')),'sonnenblume':sun_(C('ffc31e'),C('6b4226')),'kamille':meadow(C('fffdf4'),C('fbc02d')),
 'vergissmeinnicht':meadow(C('62a8f2'),C('fbe05c'),5,.12,1),'lavendel':spike(C('8f5fd0'),C('b98cec')),'zauberlavendel':spike(C('5f86f2'),C('d694f8')),'kuerbis':squash(C('f0801f')),'gluehkuerbis':squash(C('ffb03c')),'sonnenmelone':squash(C('ffd83f'),12,.92),
 'wassermelone':squash(C('3f8f3c'),12,.9,C('a6d868')),'blaubeere':cluster_b(C('4a63bf'),C('8199e0')),'mondbeere':cluster_b(C('dfe6ff'),C('9fb0ff'),.125),'rose':rosen(C('df3a58'),C('f79aa2')),'pfingstrose':rosen(C('f78fb8'),C('ffd9e6')),
 'sternenblume':star_f(C('7f8df5'),C('ffe985')),'kristallmohn':poppy(C('ef5f9c'),C('b0e4fb')),'feenorchidee':orchid(C('f08ade'),C('ffe27c')),'tulpe':tulips([C('ee4d6a'),C('ffb03c'),C('ee4d6a')]),'regenbogentulpe':tulips([C(x) for x in('ee5a5a','ffa040','ffd84a','7ecb5a','5aa8f0','a87cf0')]),
 'pfefferminze':herb(C('3f9f69'),C('9ae0a4')),'wolkenwolle':cloudf(WHITE,None),'mondlilie':lily(C('d8d0ff'),C('fff0a0'))})
@it('goldene_erdbeere')
def _(g): g.push(T(0,0,.42)); berry3(g,(0,0,0),.46,C('ffcf30'),C('fffbe0'),'metal'); g.pop(); [star3(g,(x,-.35,z),s,C('fff0a0'),'glow') for x,z,s in((-.48,.72,.09),(.50,.30,.07),(.42,.82,.06))]
# --- Baumfruechte
def fruit(col,col2=None,s=.24,leafy=True,squish=.94,cleft=False):
    def f(g):
        for i,(x,y) in enumerate(((-.25,.1),(.25,.12),(0,-.2))):
            g.ball(x,y,s*squish,s,s,s*squish,col=col,col2=col2,n=16); g.tube([(x,y,s*1.8),(x+.02,y,s*2.15)],.014,.012,WOODD); g.leaf((x,y,s*1.95),(.8*(-1)**i,-.3,.5),.20,.11,LEAF) if leafy else None
            if cleft: g.tube([(x-.02,y-s*.70,s*1.55),(x-.05,y-s*.99,s*.95),(x-.02,y-s*.80,s*.35)],.008,.008,dark(col,.25),'fruit',n=5)
    return f
I.update(apfel=fruit(C('e23a34'),C('f2b24a')),pflaume=fruit(C('8a50b8'),C('5a3590'),.21,squish=1.1,cleft=True),orange=fruit(C('ff9626')),pfirsich=fruit(C('ffb07a'),C('f7706a'),cleft=True),goldapfel=fruit(C('ffc832'),C('ffe89a')))
@it('birne')
def _(g): [(g.lathe([(.01,0),(.13,.03),(.20,.14),(.19,.26),(.12,.38),(.075,.48),(.03,.54)],C('d8cf4a'),'fruit',20,M=T(x,y,0)@R(0,q,0)),g.tube([(x+.01*q*.9,y,.52),(x+.012*q,y,.62)],.013,.012,WOODD),g.leaf((x+.008*q,y,.56),(q,-.3,.4),.2,.1,LEAF)) for x,y,q in((-.21,.08,-7),(.21,.08,7),(0,-.18,3))]
@it('kirsche')
def _(g): 
    for x,y,s in((-.24,.0,.2),(.2,.03,.2),(.02,-.24,.19)): g.ball(x,y,s,s,col=C('c8142f'),n=16); g.tube([(x,y,s*1.95),(x*.7,y*.6,.58),(.04,.02,.82)],.014,.012,LEAF,'leaf')
    g.leaf((.04,.02,.80),(1,-.3,.1),.34,.17,LEAF); g.leaf((.04,.02,.80),(-1,-.2,.15),.30,.15,LEAFL)
def nuts(a,b,kind=0):
    def f(g):
        for i,(x,y,z) in enumerate(((-.23,.1,0),(.23,.1,0),(0,-.16,0),(0,.06,.24))):
            if kind==0: g.ball(x,y,z+.17,.19,.17,.17,col=a,kind='wood',n=14); g.tube([(x+.17*math.cos(t),y+.175*math.sin(t)*.98,z+.17) for t in np.linspace(3.2,6.2,8)],.012,.012,b,'wood',n=5)
            else: g.ball(x,y,z+.17,.16,.16,.18,col=a,kind='fruit' if kind==1 else 'metal',n=14); g.lathe([(.165,z+.15),(.15,z+.30),(.05,z+.36)],b,'fur' if kind==1 else 'metal',14,M=T(x,y,-.05 if kind==1 else -.08)) if kind==1 else None
        [g.leaf((0,.1,.05),(q,-.4,.35),.40,.17,LEAF) for q in(-1,1)]
    return f
I.update(walnuss=nuts(C('c99a62'),C('8a5f34')),haselnuss=nuts(C('b5733a'),C('dcc48e'),1))
@it('silbermandel')
def _(g): [(g.push(T(x,y,z+.12)@R(0,0,r_)),g.ball(0,0,0,.24,.13,.10,col=C('e6ecf4'),kind='metal',n=14),g.pop()) for x,y,z,r_ in((-.2,.12,0,30),(.22,.1,0,-30),(0,-.18,0,5),(.0,.04,.18,-15))]; [g.leaf((0,.1,.05),(q,-.3,.4),.42,.12,C('9dc4b8')) for q in(-1,1)]; star3(g,(.36,-.2,.52),.07,WHITE,'glow')
@it('lindenbluete')
def _(g): g.tube([(-.1,.1,.75),(0,0,.5),(.06,-.05,.3)],.014,.012,LEAF,'leaf'); g.leaf((-.1,.1,.74),(-.6,-.6,-.6),.5,.30,LEAFL); g.leaf((-.08,.1,.74),(1,-.3,-.2),.45,.26,LEAF); [(g.tube([(.0,0,.5),(x,y,z)],.007,.006,LEAFL,'leaf',n=4),flower(g,(x,y,z),.11,C('ffe27a'),6,C('f5b83a'),cup=.4,layers=2)) for x,y,z in((-.22,-.2,.18),(.0,-.25,.10),(.22,-.18,.18),(.12,-.1,.34),(-.1,-.12,.32),(.32,0,.34))]
@it('baumerdbeere')
def _(g): berries(C('ff5a52'),C('ffe9a0'))(g); [g.leaf((0,.1,.35),(q,.1,.8),.36,.2,LEAF) for q in(-1,1)]; g.tube([(0,.1,.2),(.05,.12,.72)],.02,.015,WOOD)
@it('sternkirsche')
def _(g): I['kirsche'](g) if 0 else None; [ (star3(g,(x,y,z),s,C('ffd84a'),'fruit'),g.tube([(x,y,z+s*.9),(x*.6,y*.4,.62),(.04,.02,.84)],.012,.011,LEAF,'leaf')) for x,y,z,s in((-.24,0,.24,.23),(.24,.02,.24,.23),(.02,-.2,.22,.22))]; g.leaf((.04,.02,.82),(1,-.3,.1),.32,.16,C('f093c0')); g.leaf((.04,.02,.82),(-1,-.2,.15),.28,.14,C('f7b6d6'))
@it('holunderbeere')
def _(g): 
    for i in range(46): t=i*2.4;r=.055*math.sqrt(i); x,y=r*math.cos(t),r*math.sin(t); z=.36+.15*(1-r*2.2)-.0*r; g.ball(x,y,z,.062,col=C('5a3fa8') if i%4 else C('8a70d8'),n=8); g.tube([(x,y,z),(0,0,.02)],.006,.008,C('b0567c'),'leaf',n=4) if i%3==0 else None
    [g.leaf((0,0,.08),(q,-.4,.3),.42,.18,C('5aa398')) for q in(-1,1)]
# --- Tierprodukte
@it('ei')
def _(g): [g.tube([(.36*math.cos(t+o),.32*math.sin(t+o),.05+.045*l+rv(g,-.02,.02)) for t in np.linspace(0,2.6,6)],.024,.018,mix(HONEY,WOOD,g.r.random()*.6),'straw') for l in range(3) for o in np.linspace(0,6.28,8)]; [g.ball(x,y,.22,.14,.14,.185,col=c,kind='skin',rot=(14,q,0),n=16) for x,y,c,q in((-.16,.08,C('fbe3c4'),12),(.16,.08,WHITE,-10),(0,-.12,C('f0c8a0'),3))]
@it('flauschwolle')
def _(g): wool(g,(0,0,.30),(.30,.26,.24),90,.075,C('ffe9ea'))
@it('schafwolle')
def _(g): yarn(g,0,0,.32,.33,C('fff3dc')); needles(g)
@it('alpakawolle')
def _(g): yarn(g,-.12,.05,.27,.28,C('e8c9a0')); yarn(g,.26,-.1,.19,.19,C('c99a6c'))
def yarn(g,x,y,z,r,col):
    g.ball(x,y,z,r*.95,col=dark(col,.12),kind='cloth',n=14)
    for a in range(3):
        M=R([20,80,-30][a],[30,-20,70][a],a*50)[:3,:3]
        for k in range(7): h=(k-3)*.26; rr=math.sqrt(max(.05,1-h*h)); g.tube([np.array([x,y,z])+M@np.array([rr*math.cos(t),rr*math.sin(t),h])*r*1.0 for t in np.linspace(a,a+4.2,9)],r*.085,r*.085,col,'cloth',n=6)
def needles(g): [(g.tube([(x0,.1,.8),(x1,-.15,.12)],.016,.012,WOODL),g.ball(x0,.1,.82,.04,col=BERRY,n=8)) for x0,x1 in((-.36,.28),(.36,-.28))]
def feather(a,b,glow=False):
    def f(g):
        pts=[(-.28,.0,.02),(-.12,-.02,.28),(.08,-.03,.56),(.36,0,.86)]; g.tube(pts,.018,.008,WHITE,'skin')
        for i in range(44):
            t=i/43; p=np.array([np.interp(t,[0,.33,.66,1],[q[j] for q in pts]) for j in range(3)]) if i>6 else None
            if p is None: continue
            w=.24*math.sin(math.pi*min(1,t*.85+.12)); d=np.array([.62,0,.78]); n=np.array([.78,0,-.62]); [g.leaf(p,d*.8+n*q,w*1.25,.045,mix(a,b,abs(t-.45)*1.5),up=(0,-1,0),bend=0,kind='fur') for q in(-1,1)]
        if glow: [star3(g,(x,-.12,z),s,HONEY,'glow') for x,z,s in((-.22,.62,.08),(.34,.28,.07),(-.05,.86,.05))]
    return f
I.update(entenfeder=feather(C('5ab08a'),C('fff3dc')),sternenfeder=feather(C('6f6fd8'),C('d8d0ff'),True),schwanenfeder=feather(WHITE,C('cfe0f4')))
def bottle(col,lab):
    def f(g): g.lathe([(.18,0),(.20,.03),(.20,.42),(.10,.56),(.09,.66),(.10,.68)],col,'fruit',22); g.lathe([(.105,.67),(.105,.75),(.09,.77)],lab,'cloth',18); g.lathe([(.203,.12),(.203,.32)],lab,'cloth',22,cap=False); heart3(g,(0,-.21,.22),.06,WHITE); g.lathe([(.11,0),(.12,.02),(.12,.22),(.105,.23)],C('e8f4fa'),'fruit',18,M=T(.32,-.12,0)); g.cyl(.32,-.12,.2,.105,.02,WHITE,'skin')
    return f
I.update(milch=bottle(WHITE,C('5e98cc')),ziegenmilch=bottle(C('fff6e2'),C('76aa60')))
@it('trueffel')
def _(g): [rock(g,x,y,-.02,s,C('6a4a38'),.85) for x,y,s in((-.2,.08,.25),(.22,.05,.21),(.02,-.2,.18))]; [g.leaf((rv(g,-.3,.3),.1,.3),(rv(g,-1,1),-.4,.8),.24,.12,LEAF) for _ in range(3)]
@it('honig')
def _(g): jar(g,-.05,0,0,.62,C('f8ab28'),WHITE); g.tube([(.30,-.15,.05),(.42,-.02,.55)],.02,.02,WOODL); [g.lathe([(.05,0),(.065,.012),(.05,.024)],WOOD,'wood',14,M=T(.30,-.15,.0+.034*k)) for k in range(4)]
@it('glueckshufeisen')
def _(g): 
    pts=[(-.24,0,.05),(-.31,0,.38),(-.22,0,.66),(0,0,.76),(.22,0,.66),(.31,0,.38),(.24,0,.05)]; g.tube(pts,.085,.085,C('b8c0cc'),'metal',n=10); [g.ball(x,-.08,z,.018,col=EYE,kind='flat',n=6) for x,z in((-.26,.2),(-.30,.40),(-.20,.62),(.20,.62),(.30,.40),(.26,.2))]; flower(g,(0,-.10,.74),.13,PINK,6,up=(0,-1,.3)); [g.leaf((0,-.08,.74),(q,-.1,.1),.22,.10,LEAF,up=(0,-1,0)) for q in(-1,1)]
@it('waldpilz')
def _(g): mush(g,-.12,.05,.30,C('c98a4a'),spots=False); mush(g,.24,-.12,.18,C('d99a56'),spots=False); [grass(g,rv(g,-.3,.3),-.1,0,.15,5) for _ in range(5)]
@it('regenbogenstaub')
def _(g):
    g.lathe([(.20,0),(.25,.05),(.27,.22),(.20,.40),(.10,.48),(.10,.58),(.12,.60)],C('e6f2fb'),'glass',22); g.lathe([(.095,.56),(.10,.68)],C('c99a62'),'wood',14); [g.ball(rv(g,-.17,.17),-.17-rv(g,0,.06),.08+.045*k,.045,col=C(c),kind='glow',n=7) for k,c in enumerate(('ff6b7a','ffa94a','ffe05a','8ad66a','6ab8f2','b58af0')) for _ in range(5)]; star3(g,(.32,-.1,.62),.09,HONEY,'glow'); star3(g,(-.33,-.1,.45),.06,PINK,'glow')
# --- Muehle
def feed(col,mark,cb): 
    def f(g): sack(g,0,.05,0,.36,C('e6cfa0'),mark=False); g.cyl(0,-.215,.29,.15,.012,WHITE,'cloth',M=R(90,0,0),n=20); cb(g,(0,-.235,.29)); [g.ball(rv(g,-.35,.35),-.32+rv(g,-.06,.06),.03,.032,col=col,kind='flat',n=6,jit=.2) for _ in range(20)]
    return f
I.update(futter_koerner=feed(HONEY,None,lambda g,p:[g.ball(p[0]+.05*math.cos(t)*k,p[1],p[2]+.05*math.sin(t)*k,.024,.015,.035,col=C('e2a23a'),n=6) for k in(0,1.2) for t in np.linspace(0,6.28,6)]),
 futter_klee=feed(C('8fc24a'),None,lambda g,p:[g.leaf(p,(math.cos(t),0,math.sin(t)),.13,.12,LEAF,up=(0,-1,0),bend=0,shape=[.2,.9,1.1,.8]) for t in(.8,2.35,3.9,5.5)]),
 futter_heu=feed(C('e8cf7a'),None,lambda g,p:[g.leaf((p[0],p[1],p[2]-.1),(rv(g,-.7,.7),0,1),.23,.025,HONEY,up=(0,-1,0),bend=0,kind='straw') for _ in range(14)]),
 futter_ruebe=feed(C('f59a4a'),None,lambda g,p:(g.lathe([(.004,-.1),(.045,.02),(.03,.06)],C('f5832a'),'fruit',12,M=T(*p)),[g.leaf((p[0],p[1],p[2]+.05),(q*.5,0,1),.10,.035,LEAF,up=(0,-1,0)) for q in(-1,0,1)])),
 futter_blueten=feed(PINK,None,lambda g,p:flower(g,p,.12,PINK,6,up=(0,-1,0),cup=.05)),futter_stern=feed(C('b8a8ff'),None,lambda g,p:star3(g,p,.12,C('8f7ff0'),'cloth')))
# --- Werkstuben
def glas(col,deco):
    def f(g): jar(g,0,0,0,.72,col,WHITE); deco(g)
    return f
def tag(fn): return lambda g:(g.push(T(.20,-.40,.12)),fn(g),g.pop())
b1=lambda a,b:tag(lambda g:(g.push(T(0,0,0)@Sc(1)),berry3(g,(0,0,0),.16,a,b),g.pop()))
I.update(erdbeermarmelade=glas(C('d8242e'),b1(BERRY,HONEY)),goldkonfituere=glas(C('ffb41e'),b1(C('ffc22e'),WHITE)),
 apfelmus=glas(C('f2d678'),tag(lambda g:(g.ball(0,0,0,.14,col=C('e23a34'),n=12),g.leaf((0,0,.13),(1,-.2,.4),.14,.08,LEAF)))),
 waldbeergelee=glas(C('7a2f9a'),tag(lambda g:[g.ball(x,y,0,.075,col=c,n=9) for x,y,c in((-.1,.0,C('e0356c')),(.07,.03,C('4a63bf')),(0,-.1,C('e0356c')))])),
 sternengelee=glas(C('9a8af5'),tag(lambda g:star3(g,(0,0,.03),.16,C('ffd84a')))))
def cake(base,ice,top,sl=True):
    def f(g):
        g.lathe([(.46,0),(.48,.025),(.44,.04)],C('f2f6fa'),'fruit',28); g.lathe([(.36,.04),(.37,.10),(.36,.18)],base,'cloth',28,cap=True); g.lathe([(.365,.17),(.37,.21)],BERRY,'cloth',28); g.lathe([(.36,.21),(.37,.30),(.36,.36)],base,'cloth',28); g.lathe([(.385,.34),(.39,.39),(.33,.43),(.01,.44)],ice,'skin',30)
        for k in range(16): t=k*.3927; g.ball(.375*math.cos(t),.375*math.sin(t),.335-.035*(k%3),.042,.035,.06,col=ice,kind='skin',n=8)
        top(g)
    return f
I.update(erdbeerkuchen=cake(C('f2cf96'),WHITE,lambda g:[(g.push(T(x,y,.54)),berry3(g,(0,0,0),.115,BERRY,HONEY),g.pop()) for x,y in((0,0),(-.22,.08),(.2,.12),(-.08,-.22),(.18,-.14),(-.04,.25))]),
 kuerbistorte=cake(C('d98a42'),C('ffc98a'),lambda g:(gourd(g,0,0,.42,.13,C('f0801f')),[g.ball(.25*math.cos(t),.25*math.sin(t),.46,.045,col=WHITE,kind='cloth',n=8) for t in np.linspace(0,6.28,8,endpoint=False)])),
 mondtorte=cake(C('8f7fd8'),C('4f4a9a'),lambda g:([g.ball(.03+.17*math.cos(t),-.02,.62+.17*math.sin(t),.05*math.sin((t-1)/4.3*3.14)+.012,col=C('ffe58a'),kind='metal',n=8) for t in np.linspace(1.0,5.3,15)],[star3(g,(x,y,.49),.06,HONEY) for x,y in((-.24,-.1),(.25,-.12),(.2,.18),(-.2,.18),(0,-.26))])))
@it('bauernbrot')
def _(g): g.ball(0,0,.22,.42,.30,.22,col=C('d99a50'),col2=C('b8702c'),kind='skin',n=18); [g.tube([(x-.05,-.24,.24),(x,-.10,.425),(x+.04,.12,.41)],.022,.016,C('f7dda8'),'skin') for x in(-.22,-.02,.18)]; [g.ball(rv(g,-.3,.3),rv(g,-.15,.1),.43-rv(g,0,.02),.014,.02,.008,col=C('fff0c8'),kind='flat',n=5) for _ in range(14)]; g.box(0,0,-.03,1.0,.66,.05,WOODL)
@it('honigkuchen')
def _(g):
    def hz(s,y,c,k): V=[((16*math.sin(t)**3)/17*s,y,(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/17*s+.42) for t in np.linspace(0,6.283,40,endpoint=False)]; return V
    A=hz(.42,-.05,0,0);B=hz(.42,.08,0,0); g.raw(A+B,[tuple(range(40))[::-1]]+[(i,(i+1)%40,(i+1)%40+40,i+40) for i in range(40)][::1]+[tuple(range(40,80))],C('b8743c'),'cloth'); g.raw(A+B,[tuple(range(40)),tuple(range(79,39,-1))]+[(i+40,(i+1)%40+40,(i+1)%40,i) for i in range(40)],C('b8743c'),'cloth')
    D_=hz(.36,-.07,0,0); g.tube(D_[::3]+[D_[0]],.016,.016,WHITE,'skin',n=6); flower(g,(0,-.08,.44),.12,PINK,6,up=(0,-1,0),cup=.05); [g.ball(q*.2,-.07,.52,.03,.02,.03,col=BERRY,n=7) for q in(-1,1)]
@it('beerentoertchen')
def _(g): 
    for x,y in((-.25,.1),(.25,.1),(0,-.22)): g.lathe([(.14,0),(.22,.14),(.23,.16),(.19,.16)],C('dba35c'),'straw',18,M=T(x,y,0)); g.cyl(x,y,.14,.19,.03,C('fff0c8'),'skin'); [g.ball(x+.10*math.cos(t),y+.10*math.sin(t),.21,.06,col=c,n=8) for t,c in zip(np.linspace(0,6.28,6),[C('4a63bf'),C('e0356c')]*3)]; g.ball(x,y,.25,.065,col=C('4a63bf'),n=8); g.leaf((x,y,.29),(.6,-.3,.8),.10,.06,LEAF)
@it('butter')
def _(g): g.lathe([(.48,0),(.52,.04),(.46,.05)],C('dcecf4'),'fruit',28,M=Sc(1,.78,1)); g.box(-.03,.02,.05,.56,.32,.26,C('ffe37e'),'skin'); g.box(.33,-.02,.05,.05,.32,.22,C('ffeb9e'),'skin',ry=24); flower(g,(-.05,-.0,.33),.10,WHITE,8,up=(0,-.3,1))
I['kraeuterkaese']=lambda g:(cheese(g,0,.05,0,.44,C('ffe08a')),[g.leaf((rv(g,-.28,.28),rv(g,-.2,.28),.27),(rv(g,-1,1),rv(g,-1,1),.25),.11,.05,LEAF) for _ in range(16)],flower(g,(.02,-.05,.29),.09,WHITE,8))
@it('ziegenkaese')
def _(g): [g.lathe([(.23,0),(.245,.03),(.245,.17),(.22,.20)],C('fffaf0'),'skin',22,M=T(x,y,z)) for x,y,z in((-.2,.1,0),(.24,.08,0),(.02,-.05,.20))]; [g.leaf((.02,-.05,.40),(math.cos(t),math.sin(t),.3),.16,.08,LEAF) for t in(-.6,-1.6,-2.6)]; g.ball(.02,-.05,.44,.045,col=C('b5733a'),n=8)
@it('sahneeis')
def _(g): g.lathe([(.12,0),(.05,.04),(.05,.16),(.20,.26),(.27,.44),(.26,.45)],C('dff0fa'),'fruit',24); [g.ball(x,y,z,.165,col=c,kind='cloth',n=14) for x,y,z,c in((-.13,0,.52,WHITE),(.13,.02,.52,C('f79aac')),(0,.03,.70,C('ffe9b0')))]; g.push(T(0,-.0,.90)); berry3(g,(0,0,0),.10,BERRY,HONEY); g.pop(); g.tube([(.16,.1,.6),(.26,.12,.98)],.035,.035,C('d9a050'),'straw')
I['fruehlingsstrauss']=lambda g:(lambda k:bunch(g,lambda p:(k.append(1),flower(g,p,.17,[PINK,HONEY,WHITE,C('ee4d6a'),LAV,C('8ac8f5')][len(k)%6],[5,12,8][len(k)%3],layers=2))[-1],8,.55,PINK,.24))([])
@it('lavendelsaeckchen')
def _(g): sack(g,0,0,0,.34,C('d9c4f2'),mark=False); heart3(g,(0,-.25,.27),.10,C('8f5fd0')); [[g.ball(x*(1+.1*k),.02,.66+.04*k,.022,col=C('9a6cd8'),kind='leaf',n=6) for k in range(6)] for x in(-.1,0,.1)]
def wreath(cols,extra=None):
    def f(g):
        R0=.33; c=np.array([0,0,.42]); g.tube([(R0*math.cos(t),0,.42+R0*math.sin(t)) for t in np.linspace(0,6.283,17)],.05,.05,WOOD,'straw')
        for i in range(150): t=rv(g,0,6.28);a=rv(g,0,6.28); d=np.array([math.cos(t),0,math.sin(t)]); p=c+d*(R0+.06*math.cos(a))+np.array([0,-abs(.07*math.sin(a)),0]); g.leaf(p,d*rv(g,-.6,1)+np.array([rv(g,-1,1),-.5,rv(g,-1,1)]),.14,.07,LEAF,up=(0,-1,0))
        for i,t in enumerate(np.linspace(0,6.283,11,endpoint=False)): p=c+np.array([math.cos(t)*R0,-.10,math.sin(t)*R0]); cols(g,p,i)
        if extra: extra(g)
    return f
I['rosenkranz']=wreath(lambda g,p,i:rose3(g,p,.10,[C('df3a58'),C('f78fb8'),WHITE][i%3],C('ffd9e6'),up=(0,-1,.2)))
I['sternenkranz']=wreath(lambda g,p,i:flower(g,p,.115,[C('7f8df5'),C('b8a0ff')][i%2],5,C('ffe985'),up=(0,-1,.1),cup=.15) if i%3 else star3(g,p,.10,C('ffe27c'),'glow'))
def cup(tea,cupc,deco):
    def f(g): g.lathe([(.42,0),(.45,.03),(.38,.04)],cupc,'fruit',28); g.lathe([(.14,.03),(.24,.10),(.30,.28),(.31,.38),(.29,.38),(.27,.28)],cupc,'fruit',28,cap=False); g.cyl(0,0,.33,.285,.012,tea,'water',n=26); g.tube([(.28,0,.33),(.42,0,.30),(.40,0,.17),(.26,0,.14)],.028,.026,cupc,'fruit'); heart3(g,(-.02,-.305,.24),.07,WHITE if cupc[1]<.8 else BERRY); deco(g); [g.tube([(x,0,.42),(x+.04,0,.54),(x-.03,0,.66),(x+.03,0,.78)],.013,.006,WHITE,'cloth',n=6) for x in(-.08,.08)]
    return f
I.update(kamillentee=cup(C('f2c84e'),C('fff6dc'),lambda g:[flower(g,(x,y,.35),.08,WHITE,10,cup=.05) for x,y in((-.08,-.06),(.10,.04))]+[flower(g,(-.36,-.26,.06),.10,WHITE,10)]),pfefferminztee=cup(C('b8d86a'),C('7cc4a0'),lambda g:[g.leaf((0,0,.35),(math.cos(t),math.sin(t),.2),.15,.09,C('4fb079')) for t in(-.5,-1.6,-2.7)]),
 apfelpunsch=cup(C('e08a3a'),C('d8504a'),lambda g:(g.cyl(.05,.0,.345,.13,.02,C('ffb03c'),'fruit',n=18),g.tube([(-.12,.0,.32),(-.22,.05,.56)],.024,.024,C('a0602c'),'wood'))),mondscheintee=cup(C('a89cf5'),C('4f4a9a'),lambda g:(flower(g,(.02,0,.36),.13,C('e6e0ff'),6,HONEY,cup=.1),star3(g,(-.33,-.22,.12),.09,HONEY,'glow'))))
def socke(g,x,c1,c2,rz=0):
    with g.at(x,0,0,0,0,rz):
        for k in range(9): z=.18+k*.055; g.lathe([(.105,z),(.115,z+.027),(.105,z+.055)],c1 if k%2 else c2,'cloth',16)
        g.ball(0,.0,.13,.115,.12,.12,col=c1,kind='cloth',n=12); g.ball(0,-.15,.085,.10,.15,.085,col=c2,kind='cloth',n=12); g.ball(0,-.26,.08,.085,.06,.075,col=BERRY,kind='cloth',n=10); g.lathe([(.12,.66),(.13,.70),(.12,.75)],WHITE,'cloth',16)
I['kuschelsocken']=lambda g:(socke(g,-.17,C('ffd9e0'),C('f58fa8'),8),socke(g,.19,C('ffd9e0'),C('f58fa8'),-6))
@it('wollschal')
def _(g): 
    [g.tube([(.30*math.cos(t),.24*math.sin(t),.16+.13*k+.02*math.sin(3*t)) for t in np.linspace(0,6.283,13)],.10,.10,[C('e8604a'),C('fff0d0')][k%2],'cloth',n=10) for k in range(3)]
    for x,c in((-.10,C('e8604a')),(.12,C('fff0d0'))): g.box(x,-.33,.03,.17,.06,.34,c,'cloth',rx=-8); [g.tube([(x-.07+.035*j,-.36,.05),(x-.07+.035*j,-.40,-.05)],.010,.008,c,'cloth',n=5) for j in range(5)]
def folded(c1,c2,pat):
    def f(g): [g.box(0,0,.0+.13*k,.80-.03*k,.56-.02*k,.125,[c1,c2][k%2],'cloth') for k in range(4)]; [g.ball(.40-.015*k,0,.0625+.13*k,.05,.28,.062,col=[c1,c2][k%2],kind='cloth',n=10) for k in range(4)]; pat(g)
    return f
I['alpakadecke']=folded(C('e8c9a0'),C('b8794a'),lambda g:(g.box(0,-.0,.52,.12,.56,.012,BERRY,'cloth'),heart3(g,(0,-.29,.32),.09,BERRY),[g.tube([(-.36+.08*i,-.28,.04),(-.36+.08*i,-.33,-.03)],.010,.008,C('fff0d0'),'cloth',n=5) for i in range(10)]))
@it('wolkenpulli')
def _(g):
    c=C('cfe2ff'); blobs=[(0,0,.36,.25,.13,.30)]; g.ball(0,0,.38,.27,.15,.30,col=c,kind='cloth',n=16); g.lathe([(.26,.10),(.27,.15),(.25,.18)],WHITE,'cloth',22,M=Sc(1,.6,1)); g.lathe([(.12,.62),(.13,.68),(.12,.73)],WHITE,'cloth',18,M=Sc(1,.75,1)); g.cyl(0,0,.70,.10,.01,dark(c,.6),'flat')
    for q in(-1,1): g.tube([(q*.20,0,.56),(q*.36,-.03,.38),(q*.40,-.06,.18)],.10,.075,c,'cloth',n=12); g.lathe([(.08,0),(.085,.05)],WHITE,'cloth',14,M=T(q*.405,-.065,.12))
    wool(g,(0,-.15,.40),(.10,.03,.055),12,.045,WHITE); star3(g,(.12,-.17,.54),.05,HONEY)
def candle(col,n,deco):
    def f(g):
        for i,(x,y,h,r) in enumerate(((-.18,.08,.55,.13),(.16,.10,.40,.13),(.0,-.18,.28,.14))[:n]): g.lathe([(r*1.05,0),(r,.03),(r,h-.02),(r*.85,h)],col,'skin',20,M=T(x,y,0)); g.tube([(x,y,h),(x,y,h+.05)],.008,.008,EYE,'flat',n=5); g.lathe([(.012,0),(.036,.05),(.022,.11),(.002,.17)],C('ffd84a'),'glow',12,M=T(x,y,h+.04)); 
        g.lathe([(.44,-.03),(.46,0),(.40,.012)],WOODL,'wood',24); deco(g)
    return f
I.update(honigkerze=candle(C('ffc542'),3,lambda g:[flower(g,(.32,-.2,.05),.08,WHITE,8),flower(g,(-.33,-.18,.05),.08,HONEY,8)]),lavendelkerze=candle(C('c4a4ee'),3,lambda g:[[g.ball(-.36+.05*k,-.22-.012*k,.05+.012*k,.026,col=C('8f5fd0'),kind='leaf',n=6) for k in range(6)],[g.ball(.30+.035*k,-.10-.04*k,.05,.026,col=C('8f5fd0'),kind='leaf',n=6) for k in range(5)]]))
@it('rosenseife')
def _(g): g.box(-.06,.08,0,.62,.40,.17,C('ffc4d4'),'skin'); g.box(.08,-.10,.17,.54,.34,.15,C('fff0f2'),'skin',rz=-12); rose3(g,(.08,-.10,.34),.14,C('f0607e'),C('ffc0cc'),up=(0,-.4,1)); [g.ball(rv(g,-.4,.42),-.36+rv(g,-.04,.05),.06,rv(g,.03,.07),col=C('dff2ff'),kind='glass',n=9) for _ in range(9)]
@it('sternenlicht')
def _(g): g.lathe([(.20,0),(.24,.03),(.24,.44),(.17,.52)],C('dcebff'),'glass',24); star3(g,(0,-.10,.27),.20,C('ffe98a'),'glow'); g.lathe([(.18,.50),(.18,.57),(.06,.62)],C('5d4a86'),'metal',20); g.tube([(-.14,0,.58),(-.10,0,.76),(.10,0,.76),(.14,0,.58)],.014,.014,HONEY,'metal'); [star3(g,(x,-.28,z),s,WHITE,'glow') for x,z,s in((-.13,.12,.04),(.14,.40,.045),(.13,.13,.03))]
# --- Besonderes
@it('hofmist')
def _(g): g.lathe([(.42,0),(.34,.10),(.22,.24),(.10,.36),(.001,.42)],C('6a4a30'),'soil',24); [rock(g,.36*math.cos(t)*rv(g,.4,1),.3*math.sin(t)*rv(g,.4,1),.02,.09,C('7a5636')) for t in np.linspace(0,6.28,12)]; [g.leaf((rv(g,-.25,.25),rv(g,-.3,.1),.22),(rv(g,-1,1),rv(g,-1,1),.6),.2,.016,HONEY,kind='straw') for _ in range(26)]; g.tube([(0,0,.38),(.0,0,.56)],.014,.012,LEAF,'leaf'); [g.leaf((0,0,.54),(q,-.2,.6),.18,.10,LEAFL) for q in(-1,1)]
@it('feenduenger')
def _(g): sack(g,0,0,0,.36,C('c8b4f5'),mark=False); star3(g,(0,-.28,.30),.15,C('ffe27c'),'metal'); [star3(g,(x,-.2,z),s,WHITE,'glow') for x,z,s in((-.36,.62,.07),(.36,.55,.06),(.28,.80,.045))]
def kanne(c,mag):
    def f(g):
        g.lathe([(.23,0),(.25,.03),(.22,.34),(.23,.38)],c,'metal',24); g.lathe([(.236,.08),(.236,.11)],light(c,.4),'metal',24); g.tube([(-.20,0,.08),(-.40,0,.30),(-.50,0,.50)],.05,.03,c,'metal'); g.lathe([(.03,0),(.10,.07),(.10,.085)],c,'metal',18,M=T(-.485,0,.48)@R(0,-42,0)); g.tube([(.20,0,.34),(.40,0,.32),(.42,0,.14),(.21,0,.07)],.026,.026,c,'metal'); g.tube([(-.16,0,.38),(-.06,0,.60),(.10,0,.60),(.17,0,.38)],.024,.024,c,'metal'); heart3(g,(0,-.235,.21),.08,BERRY if not mag else WHITE)
        if mag: [star3(g,(x,-.22,z),s,C('ffe27c'),'glow') for x,z,s in((-.30,.66,.08),(.34,.62,.07),(-.14,.10,.05),(.12,.30,.05))]
    return f
I.update(giesskanne=kanne(C('d9824a'),False),zaubergiesskanne=kanne(C('8f86f0'),True))
@it('schluessel')
def _(g): g.tube([(.15*math.cos(t)-.0,0,.72+.15*math.sin(t)) for t in np.linspace(0,6.283,13)],.035,.035,HONEY,'metal'); g.tube([(0,0,.57),(0,0,.06)],.034,.034,HONEY,'metal'); [g.box(.08,0,z,.14,.05,.07,HONEY,'metal') for z in(.08,.22)]; heart3(g,(0,-.03,.72),.07,BERRY)
@it('tagebuch')
def _(g): g.push(R(-52,0,0)@T(0,0,0)); g.pop(); g.box(0,0,0,.62,.80,.03,BERRY,'cloth'); g.box(.01,0,.03,.58,.76,.10,C('fff3d8'),'cloth'); g.box(0,0,.13,.62,.80,.03,BERRY,'cloth'); g.box(-.30,0,.0,.04,.80,.16,dark(BERRY,.2),'cloth'); g.push(T(.02,-.02,.17)@R(-90,0,0)@Sc(1,1,-1)); g.pop(); flower(g,(.0,.0,.17),.17,HONEY,6,up=(0,0,1),cup=.03); [g.box(x,y,.155,.10,.10,.012,HONEY,'metal') for x in(.26,) for y in(-.35,.35)]; g.box(.14,-.42,.05,.05,.12,.012,C('5fa8ea'),'cloth')
@it('notenblatt')
def _(g): 
    g.push(T(0,0,.45)@R(0,0,24)); g.box(0,0,-.40,.62,.02,.80,C('fff3d4'),'cloth'); [g.box(0,-.014,-.25+.15*r+.022*k,.50,.004,.006,C('8a6a4a'),'flat') for r in range(4) for k in range(4)]
    for i in range(9): x=-.2+.2*(i%3);z=-.24+.18*(i//3)+.03*(i%2); g.ball(x,-.025,z,.028,.012,.022,col=C('4a3020'),kind='flat',n=7); g.box(x+.024,-.02,z,.008,.006,.10,C('4a3020'),'flat')
    g.pop(); star3(g,(.32,-.3,.80),.09,HONEY)
@it('spieluhr')
def _(g): g.box(0,0,0,.62,.46,.28,C('c9824a')); g.box(0,.0,.28,.66,.50,.04,WOODL); g.box(0,.27,.30,.66,.04,.44,C('c9824a'),rx=-12); g.cyl(0,0,.32,.17,.03,HONEY,'metal'); g.lathe([(.10,.35),(.06,.45),(.03,.52)],BERRY,'cloth',16); g.ball(0,0,.57,.05,col=SKIN,kind='skin',n=10); g.ball(0,.01,.59,.055,col=C('8a5230'),kind='hair',n=10); [g.tube([(q*.03,0,.51),(q*.09,0,.60),(q*.03,0,.68)],.013,.011,SKIN,'skin') for q in(-1,1)]; heart3(g,(0,-.24,.14),.08,HONEY); g.tube([(.31,0,.14),(.40,0,.14),(.40,0,.22)],.016,.016,HONEY,'metal')
def register(job):
    def mk(n):
        def f(): g=G(sum(map(ord,n))); g.push(R(0,0,45)); I[n](g); g.pop(); g.build()
        return f
    for n in I: job('item_'+n,mk(n),ppu=190,spp=40,shadow=False,pad=.02)
