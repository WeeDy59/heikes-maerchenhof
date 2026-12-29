# Zweite grosse Erweiterung: Pflanzen, Baeume, Dekorationen, Leckereien, Rehkitz und Pfau
from items import *
from animals import *
import plants, decos, items
from plants import grid, rosette, stem, p_lettuce, p_root, p_bush, p_tomato, p_meadow, p_rose, p_lily, rose3
from decos import dd, F, reed
C=rgb
def p_rhabarber(g,ripe,a,b,gr):
    for x,y in grid(g,3,.29,.02):
        for k in range(8):
            t=k*.785+rv(g,-.2,.2); r=rv(g,.10,.15); h=rv(g,.22,.34)*(1 if ripe else .7); q=(x+math.cos(t)*r,y+math.sin(t)*r,h)
            g.tube([(x+math.cos(t)*.025,y+math.sin(t)*.025,.01),((x+q[0])/2,(y+q[1])/2,h*.6),q],.020 if ripe else .013,.013,mix(a,b,.0 if ripe else .35),'fruit',n=6); g.leaf(q,(math.cos(t),math.sin(t),.35),.24 if ripe else .17,.21 if ripe else .14,mix(dark(gr,.25),gr,g.r.random()),bend=.45,shape=[.55,1,1.05,.75,.2])
def p_gurke(g,ripe,a,b,gr):
    for x,y in grid(g,3,.30,.03):
        for q in(-1,1): g.tube([(x+q*.10,y,0),(x,y,.58)],.010,.010,WOODL,n=5)
        for k in range(4): leaves(g,(x+rv(g,-.03,.03),y+rv(g,-.03,.03),.12+k*.13),(.13-.012*k,.13-.012*k,.09),26,gr,.12,.09)
        for k in range(6):
            t=rv(g,-2.9,1.2);p=(x+math.cos(t)*.19,y+math.sin(t)*.19,rv(g,.12,.50))
            if ripe: g.ball(*p,.044,.044,.105,col=a,col2=b,kind='fruit',rot=(rv(g,-14,14),rv(g,-14,14),0),n=9); g.ball(p[0],p[1],p[2]-.085,.012,col=HONEY,kind='leaf',n=5)
            elif k<4: flower(g,p,.04,HONEY,5)
def p_paprika(g,ripe,a,b,gr):
    cols=[a,b,C('f58a2a')]
    for x,y in grid(g,3,.30,.03):
        leaves(g,(x,y,.24),(.17,.17,.17),70,gr,.11,.06)
        for k in range(8):
            t=rv(g,-2.9,1.2);e=rv(g,-.1,1.1); d=np.array([math.cos(t)*math.cos(e),math.sin(t)*math.cos(e),math.sin(e)]); p=np.array([x,y,.24])+d*.18; c=cols[(k+int(x*9))%3]
            if ripe: g.ball(*p,.050,.050,.055,col=c,kind='fruit',n=9); g.tube([p+np.array([0,0,.05]),p+np.array([.01,0,.085])],.011,.009,LEAFD,'leaf',n=5)
            elif k<4: flower(g,p,.035,WHITE,5,up=d)
def p_zwiebel(g,ripe,a,b,gr):
    for x,y in grid(g,4,.35,.02):
        g.ball(x,y,.05,.070,.070,.062 if ripe else .04,col=a if ripe else light(gr,.4),col2=b if ripe else None,kind='fruit',n=9)
        for k in range(6): t=k*1.05; g.leaf((x,y,.09),(math.cos(t)*.35,math.sin(t)*.35,1),.34 if ripe else .24,.024,mix(gr,LEAFL,g.r.random()),bend=.35 if not ripe else .6,shape=[1,.95,.7,.1])
def p_johannis(g,ripe,a,b,gr):
    for x,y in grid(g,3,.29,.05):
        leaves(g,(x,y,.24),(.18,.18,.19),80,gr,.095,.075)
        for k in range(9):
            t=rv(g,-2.9,1.2);e=rv(g,-.1,.9); d=np.array([math.cos(t)*math.cos(e),math.sin(t)*math.cos(e),math.sin(e)]); p=np.array([x,y,.26])+d*.19
            for m in range(6 if ripe else 3): g.ball(p[0]+rv(g,-.012,.012),p[1]+rv(g,-.012,.012),p[2]-.028*m,.021-.001*m if ripe else .010,col=mix(a,b,rv(g,0,.3)) if ripe else LEAFL,kind='fruit',n=6)
def p_hortensie(g,ripe,a,b,gr):
    for i,(x,y) in enumerate(grid(g,3,.29,.05)):
        leaves(g,(x,y,.19),(.17,.17,.15),60,gr,.12,.09); c=mix(a,b,(i*5%9)/8)
        for k in range(5):
            t=rv(g,-2.9,1.2);e=rv(g,.35,1.4); d=np.array([math.cos(t)*math.cos(e),math.sin(t)*math.cos(e),math.sin(e)]); p=np.array([x,y,.20])+d*.18
            if ripe:
                for m in range(16): z=1-1.5*(m+.5)/16; u=m*2.4; s=math.sqrt(max(0,1-z*z)); q=np.array([s*math.cos(u),s*math.sin(u),z]); flower(g,p+q*.068,.034,mix(c,WHITE,rv(g,0,.35)),4,up=q,cup=.1)
            else: g.ball(*p,.035,.035,.03,col=LEAFL,kind='leaf',n=7)
def p_glocke(g,ripe,a,b,gr):
    for x,y in grid(g,4,.35):
        rosette(g,(x,y,.02),6,.22,.05,gr,1.5,.5); t=rv(g,-1.4,.0); h=rv(g,.42,.52); P=[np.array(q) for q in((x,y,.02),(x,y,h*.7),(x+.05*math.cos(t),y+.05*math.sin(t),h),(x+.14*math.cos(t),y+.14*math.sin(t),h-.02))]; g.tube(P,.010,.006,gr,'leaf',n=5)
        for k in range(4):
            q=P[1]*(1-k/3.)+P[3]*(k/3.); q=q+np.array([.05*(-1)**k,-.05,-.02])
            if ripe: g.lathe([(.006,.0),(.026,-.012),(.034,-.045),(.052,-.080),(.046,-.078),(.02,-.03)],mix(a,b,k/5),'fruit',10,M=T(*q),cap=False); g.ball(q[0],q[1],q[2]-.082,.012,col=HONEY,kind='glow',n=6)
            else: g.ball(*q,.018,.018,.026,col=light(a,.3),kind='leaf',n=6)
NEU={'rhabarber':(p_rhabarber,C('d8385a'),C('8fc45a')),'gurke':(p_gurke,C('6cc044'),C('b4e86a')),'zwiebel':(p_zwiebel,C('e0a04a'),C('b96a2c')),'johannisbeere':(p_johannis,C('d8182c'),C('ff6a5a')),'paprika':(p_paprika,C('e2342c'),C('ffc22e')),
 'margerite':(p_meadow,C('fffefa'),C('ffc21e')),'rotkohl':(p_lettuce,C('7a4a96'),C('c79ad8')),'brombeere':(p_bush,C('3a2350'),C('7a4a9a')),'hortensie':(p_hortensie,C('6f94ee'),C('ee9ad0')),
 'klangglocke':(p_glocke,C('5ac8d8'),C('b8a0f8')),'aurorarose':(p_rose,C('b890ff'),C('ffb8a0')),'laternenblume':(p_lily,C('ffb04a'),C('fff2a8'))}
plants.CROPS.update(NEU); plants.MAGIC|={'klangglocke','aurorarose','laternenblume'}
# ---------------------------------------------------------------- Waren
def ds(n):
    def d(f): items.I[n]=f; NI.append(n); return f
    return d
NI=[]
@ds('gluecksklee')
def _(g):
    for x,z,k,c in((0,.62,1.0,C('5cc24a')),(-.27,.36,.62,C('7fd45a')),(.28,.32,.58,C('48ac46'))):
        g.tube([(x*.35,.02,0),(x*.8,0,z*.55),(x,-.02,z)],.020,.016,C('6fae48'),'leaf')
        for t in(.785,2.356,3.927,5.498):
            d=(math.cos(t),-.12,math.sin(t))
            for q in(-1,1):
                u=t+q*.30; g.leaf((x,-.03,z),(math.cos(u),-.12,math.sin(u)),.33*k,.24*k,mix(c,WHITE,.10*(q+1)),up=(0,-1,0),bend=0,shape=[.25,.9,1.1,.7])
        g.ball(x,-.06,z,.035*k,col=C('eaffc0'))
@ds('pfauenfeder')
def _(g):
    pts=[(-.30,0,.0),(-.16,-.02,.26),(.02,-.03,.50),(.20,-.02,.72)]; g.tube(pts,.018,.010,C('d9c98a'),'skin')
    for i in range(46):
        t=i/45; p=np.array([np.interp(t,[0,.33,.66,1],[q[j] for q in pts]) for j in range(3)]); d=np.array([.62,0,.78]); n=np.array([.78,0,-.62]); w=.05+.17*t
        [g.leaf(p,d*.8+n*q,w*1.3,.040,mix(C('2fae7a'),C('8fdc5a'),(i%5)/5),up=(0,-1,0),bend=0,kind='fur') for q in(-1,1)]
    for r,c,y in((.235,C('59c06a'),0),(.185,C('ffd23c'),-.03),(.135,C('2a9fd8'),-.06),(.080,C('2a3a9a'),-.09)): g.ball(.24,-.04+y,.76,r,.03,r*1.12,col=c,kind='fur',n=20)
@ds('rhabarber')
def _(g):
    for i,(x,rz) in enumerate(((-.16,-14),(.16,14),(0,0),(.05,6))):
        with g.at(x,.10-.09*i,0,-10,rz,0): g.tube([(0,0,0),(0,0,.30),(0,0,.56)],.052,.040,C('d8385a'),'fruit',n=10); g.tube([(0,0,-.01),(0,0,.07)],.056,.052,C('f7c0c0'),'fruit',n=10); [g.leaf((0,0,.52),(q,-.15,1),.36,.32,mix(LEAF,LEAFL,.3*i),up=(0,-1,.35),bend=.12,shape=[.55,1,1.05,.75,.2]) for q in(-.55,.55)]
    g.lathe([(.17,.20),(.18,.24),(.17,.28)],HONEY,'cloth',16,M=T(0,-.02,0))
@ds('gurke')
def _(g):
    for x,y,z,r in((-.05,.16,.14,8),(.03,-.12,.14,-14),(0,.02,.36,24)):
        with g.at(x,y,z,0,82,r):
            g.lathe([(.01,-.42),(.08,-.40),(.125,-.30),(.135,0),(.125,.28),(.075,.39),(.01,.41)],C('3f8f3c'),'fruit',18); [g.ball(.13*math.cos(t),.13*math.sin(t),q,.012,col=C('8fce5a'),kind='fruit',n=5) for q in np.linspace(-.28,.28,7) for t in np.linspace(q*3,q*3+6.28,7)]
    flower(g,(.36,-.24,.20),.10,HONEY,5,cup=.4)
@ds('zwiebel')
def _(g):
    for x,y,c in((-.22,.10,C('dd9a42')),(.23,.08,C('a83a62')),(0,-.18,C('f6ecd2'))):
        g.lathe([(.01,0),(.13,.03),(.205,.13),(.20,.23),(.11,.34),(.04,.42),(.03,.52)],c,'fruit',22,M=T(x,y,0)); [g.tube([(x+.206*math.cos(t),y+.206*math.sin(t),.14),(x+.15*math.cos(t),y+.15*math.sin(t),.31),(x+.04*math.cos(t),y+.04*math.sin(t),.44)],.004,.003,dark(c,.22),'fruit',n=4) for t in np.linspace(-2.9,.3,9)]; [g.leaf((x,y,.46),(q,-.2,1),.20,.04,LEAFL) for q in(-.4,0,.4)]
@ds('johannisbeere')
def _(g):
    for x,l in((-.24,.0),(.02,.03),(.26,-.02)):
        g.tube([(x*.6,.05,.80),(x,0,.62),(x*1.05,-.02,.10)],.012,.008,LEAF,'leaf')
        for m in range(13): t=m*2.4; r=.075*(1-m/17); g.ball(x*(1+.004*m)+r*math.cos(t),-.02+r*math.sin(t),.58-.040*m+l,.062-.0018*m,col=mix(C('d8182c'),C('ff6a5a'),g.r.random()*.3),kind='fruit',n=10)
    [g.leaf((0,.05,.80),(q,-.4,.1),.34,.28,LEAF) for q in(-1,.9)]
@ds('paprika')
def _(g):
    for x,y,c in((-.22,.10,C('e2342c')),(.23,.08,C('ffc22e')),(0,-.18,C('6cb03c'))):
        for k in range(4): t=k*1.57+.4; g.ball(x+.075*math.cos(t),y+.075*math.sin(t),.20,.135,.135,.19,col=c,kind='fruit',n=14)
        g.tube([(x,y,.35),(x+.01,y,.44),(x+.05,y-.02,.50)],.035,.026,LEAFD,'leaf',n=8); g.lathe([(.075,.355),(.03,.385)],LEAFD,'leaf',10,M=T(x,y,0))
@ds('rotkohl')
def _(g):
    g.ball(0,0,.30,.26,.26,.27,col=C('8a4aa2'),kind='leaf',n=16)
    for l in range(3):
        for i in range(8): t=i*.785+l*.4; g.leaf((.05*math.cos(t),.05*math.sin(t),.05+.03*l),(math.cos(t),math.sin(t),.55+.55*l),.44-.05*l,.36-.05*l,mix(C('6a3a86'),C('c79ad8'),l/3+.12*g.r.random()),bend=-.55,fold=-.35,shape=[.4,.9,1.1,1,.5])
items.I.update(margerite=meadow(C('fffefa'),C('ffc21e'),14,.17,2),brombeere=items.cluster_b(C('3a2350'),C('7a4a9a')),aurorarose=rosen(C('b890ff'),C('ffb8a0')),laternenblume=lily(C('ffb04a'),C('fff2a8')),
 hortensie=lambda g:bunch(g,lambda p:[flower(g,np.array(p)+np.array([math.sqrt(max(0,1-(1-1.6*(m+.5)/22)**2))*math.cos(m*2.4),math.sqrt(max(0,1-(1-1.6*(m+.5)/22)**2))*math.sin(m*2.4),1-1.6*(m+.5)/22])*.15,.075,mix(C('6f94ee'),C('ee9ad0'),.5+p[0]*2.2),4,up=(math.cos(m*2.4),math.sin(m*2.4)-.4,.6),cup=.1) for m in range(22)],5,.56,C('fff0f6')))
@ds('klangglocke')
def _(g):
    for x,y,h in((-.20,.06,.72),(.22,.06,.66),(0,-.10,.56)):
        g.tube([(x*.2,.02,0),(x*.7,y,h*.7),(x,y,h),(x+(.10 if x>=0 else -.10),y-.05,h-.03)],.018,.012,LEAF,'leaf',n=6); q=(x+(.10 if x>=0 else -.10),y-.06,h-.03); g.lathe([(.02,0),(.09,-.03),(.115,-.13),(.175,-.25),(.155,-.245),(.07,-.10)],mix(C('5ac8d8'),C('b8a0f8'),.5+x*2),'fruit',20,M=T(*q),cap=False); g.ball(q[0],q[1],q[2]-.255,.036,col=HONEY,kind='glow',n=9)
    [g.leaf((0,.03,.02),(math.cos(t),math.sin(t),.9),.36,.12,LEAF) for t in(-2.6,-.5,-1.5)]
@ds('zitrone')
def _(g):
    for x,y,z in((-.22,.12,.17),(.22,.10,.17),(0,-.16,.17)): 
        with g.at(x,y,z,0,70,x*200): g.lathe([(.01,-.27),(.045,-.24),(.13,-.15),(.165,0),(.13,.15),(.05,.23),(.01,.25)],C('ffd92e'),'fruit',20)
    g.leaf((.02,.02,.32),(.6,-.4,.7),.30,.15,LEAF); g.leaf((.0,.04,.32),(-.7,-.3,.5),.28,.14,LEAFL)
@ds('feige')
def _(g):
    for x,y in((-.23,.10),(.23,.10)): g.lathe([(.01,0),(.12,.03),(.19,.14),(.16,.27),(.07,.38),(.035,.46)],C('5d3a72'),'fruit',20,M=T(x,y,0)); g.ball(x,y,.46,.035,col=LEAFL,n=7)
    with g.at(0,-.20,.17,72,0,0): g.lathe([(.18,-.04),(.19,0),(.175,.02)],C('5d3a72'),'fruit',22); g.cyl(0,0,.02,.165,.012,C('f7d9c0'),'fruit',n=22); g.cyl(0,0,.03,.125,.010,C('e2546a'),'fruit',n=22); [g.ball(.09*math.cos(t)*k,.09*math.sin(t)*k,.045,.010,col=HONEY,kind='fruit',n=5) for t in np.linspace(0,6.28,11) for k in(.5,1)]
@ds('leuchtfrucht')
def _(g):
    for x,y,z,s in((-.20,.10,.22,.20),(.22,.08,.20,.18),(0,-.14,.24,.22)):
        g.ball(x,y,z,s*.72,s*.72,s*.95,col=C('ffe58a'),kind='glow',n=14)
        for k in range(6): t=k*1.047; g.leaf((x,y,z+s*1.05),(math.cos(t),math.sin(t),-.15),s*1.9,s*.62,mix(C('ff9a3a'),C('ffc25a'),k%2),bend=.95,up=(math.cos(t),math.sin(t),1))
        g.tube([(x,y,z+s),(x+.02,y,z+s*1.5)],.014,.010,LEAF,'leaf')
def ringe(g,x,y,c): g.tube([(x+.055*math.cos(t),y+.055*math.sin(t),.172) for t in np.linspace(0,5.4,8)],.011,.010,c,'fruit',n=5)
items.I.update(gemuesesuppe=lambda g:schuessel(g,C('d8504a'),C('f0b04a'),lambda g:([g.ball(rv(g,-.26,.26),rv(g,-.26,.2),.31,.045,col=c,kind='fruit',n=8) for c in(C('f5832a'),C('8fd04f'),C('e2342c'),C('fff0d0'))*5],dill(g,0,-.05,.33,5))),
 gurkensalat=lambda g:schuessel(g,C('fff6dc'),C('f4f8e8'),lambda g:([g.lathe([(.095,0),(.10,.02),(.085,.03)],C('4f9a3c'),'fruit',16,M=T(.22*math.cos(t)*k,.22*math.sin(t)*k,.30+.03*(1-k))@R(rv(g,-16,16),rv(g,-16,16),0)) for t in np.linspace(0,6.28,8) for k in(1,.45)],[g.lathe([(.082,.031),(.08,.034)],C('dff0b8'),'fruit',16,M=T(.22*math.cos(t)*k,.22*math.sin(t)*k,.305+.03*(1-k))) for t in np.linspace(0,6.28,8) for k in(1,.45)],dill(g,0,-.1,.35,6))),
 ofengemuese=lambda g:(g.box(0,0,0,.98,.66,.10,C('4a4a54'),'metal'),[g.ball(rv(g,-.38,.38),rv(g,-.24,.24),.14,.085,.06,.05,col=c,kind='fruit',rot=(0,0,rv(g,0,180)),n=9) for c in(C('e2342c'),C('ffc22e'),C('d8ac6a'),C('f5832a'),C('6cb03c'))*5],[g.leaf((rv(g,-.3,.3),rv(g,-.2,.2),.2),(1,rv(g,-1,1),.6),.13,.03,LEAF) for _ in range(7)]),
 omas_rotkohl=lambda g:schuessel(g,C('f7dcb0'),C('7a3a7a'),lambda g:([g.tube([(rv(g,-.2,.1),y:=rv(g,-.25,.25),.31),(rv(g,.0,.1),y+.05,.36+rv(g,0,.05)),(rv(g,.1,.28),y,.31)],.018,.014,mix(C('7a3a86'),C('b45a9a'),g.r.random()),'fruit',n=5) for _ in range(34)],g.ball(.05,-.08,.38,.07,col=C('e23a34'),kind='fruit',n=10),g.leaf((-.05,-.06,.40),(-.6,-.4,.6),.20,.09,LEAF))),
 zwiebelkuchen=lambda g:(g.lathe([(.46,0),(.48,.025),(.44,.04)],C('f2f6fa'),'fruit',28),g.lathe([(.36,.04),(.42,.14),(.41,.18),(.37,.15)],C('d99a50'),'skin',30),g.cyl(0,0,.135,.375,.03,C('ffe9a0'),'skin',n=28),[ringe(g,rv(g,-.24,.24),rv(g,-.24,.24),C('d9a04a') if i%2 else C('fff6dc')) for i in range(20)],[g.ball(rv(g,-.24,.24),rv(g,-.24,.24),.172,.012,col=LEAF,kind='leaf',n=5) for _ in range(16)]),
 hochzeitssuppe=lambda g:schuessel(g,C('ffffff'),C('ffe08a'),lambda g:([g.ball(x,y,.31,.065,col=C('fff2d8'),kind='cloth',n=10) for x,y in((-.12,.05),(.1,.12),(.05,-.14),(-.16,-.16))],[g.ball(rv(g,-.26,.26),rv(g,-.26,.26),.295,.024,col=C('f5832a'),kind='fruit',n=6) for _ in range(8)],dill(g,.18,-.02,.32,4),heart3(g,(0,-.405,.17),.10,BERRY))),
 rhabarberkuchen=cake(C('f2cf96'),C('ffd4de'),lambda g:[g.box(.24*math.cos(t),.24*math.sin(t),.43,.15,.07,.06,C('d8385a'),'fruit',rz=math.degrees(t)) for t in np.linspace(0,6.28,8,endpoint=False)]+[g.ball(0,0,.47,.10,col=WHITE,kind='cloth',n=12)]),
 johannisgelee=glas(C('c8102c'),tag(lambda g:[g.ball(x,y,0,.055,col=C('ee2a3a'),n=9) for x,y in((-.07,.0),(.06,.03),(0,-.09),(-.01,.09))])),
 brombeermarmelade=glas(C('4a2060'),tag(lambda g:[g.ball(.06*math.cos(t),.06*math.sin(t)-.02*k,.03*k,.05,col=C('5a3070'),n=8) for k in(-1,0,1) for t in(0,2.1,4.2)])),
 zitronenlimonade=lambda g:(g.lathe([(.17,0),(.19,.02),(.24,.60),(.23,.60)],C('fff0a0'),'glass',24),g.cyl(0,0,.52,.225,.03,C('ffe45a'),'water',n=24),zitrone(g,.20,-.05,.66,.13),g.tube([(-.08,0,.45),(-.16,.02,.88)],.018,.018,BERRY,'cloth'),[g.leaf((0,0,.56),(math.cos(t),math.sin(t),.5),.16,.09,C('4fb079')) for t in(-.6,-1.6,-2.6)]),
 feigensenf=glas(C('d9a02c'),tag(lambda g:(g.ball(0,0,0,.11,.11,.13,col=C('5d3a72'),n=12),g.leaf((0,0,.12),(1,-.2,.4),.14,.08,LEAF)))))
@ds('hochzeitstorte')
def _(g):
    g.lathe([(.50,0),(.52,.025),(.48,.04)],C('f2f6fa'),'fruit',30)
    for r,z,h in((.42,.04,.20),(.30,.24,.18),(.18,.42,.16)):
        g.lathe([(r,z),(r,z+h-.03),(r-.03,z+h),(.01,z+h)],C('fffaf4'),'skin',32); m=int(r*36); [g.ball(r*math.cos(t),r*math.sin(t),z+.02,.030,col=C('ffd0dc'),kind='skin',n=8) for t in np.linspace(0,6.28,m,endpoint=False)]
    [rose3(g,(x,y,z),.075,C('f58ca4'),C('ffd9e2'),up=(x,y-.3,.6)) for x,y,z in((-.30,-.22,.27),(.10,-.36,.27),(.16,-.18,.45),(-.14,-.10,.62),(-.20,-.16,.45),(.32,-.12,.27))]; heart3(g,(0,0,.70),.13,BERRY,'fruit',.05)
items.I.update(helfer=lambda g:(g.lathe([(.34,.20),(.36,.24),(.30,.26)],C('e8c26a'),'straw',26,M=T(-.02,.12,.24)@R(-12,8,0)),g.lathe([(.20,.24),(.20,.36),(.14,.42),(.01,.43)],C('e8c26a'),'straw',24,M=T(-.02,.12,.24)@R(-12,8,0)),g.lathe([(.205,.25),(.206,.30)],BERRY,'cloth',24,M=T(-.02,.12,.24)@R(-12,8,0)),g.lathe([(.18,0),(.21,.05),(.21,.28),(.20,.30)],C('6db1e6'),'metal',22,M=T(-.02,-.08,0)),g.tube([(.18,-.10,.08),(.34,-.16,.20),(.44,-.20,.34)],.030,.024,C('6db1e6'),'metal'),g.lathe([(.03,0),(.065,.05),(.06,.055)],HONEY,'metal',14,M=T(.44,-.20,.33)@R(20,50,0)),heart3(g,(-.02,-.295,.16),.08,WHITE)))
NI+=['margerite','brombeere','aurorarose','laternenblume','hortensie','gemuesesuppe','gurkensalat','ofengemuese','omas_rotkohl','zwiebelkuchen','hochzeitssuppe','rhabarberkuchen','johannisgelee','brombeermarmelade','zitronenlimonade','feigensenf','helfer']
# ---------------------------------------------------------------- Baeume
def laternenfrucht(g,p,i):
    g.ball(*p,.055,.055,.070,col=C('ffe58a'),kind='glow',n=9); [g.leaf(np.array(p)+np.array([0,0,.075]),(math.cos(t),math.sin(t),-.2),.14,.05,C('ff9a3a'),bend=.9,up=(math.cos(t),math.sin(t),1)) for t in np.linspace(0,5.2,6)]
decos.TREES.update({'zitronenbaum':(C('5a9e3e'),C('fffdf6'),lambda g,p,i:(g.ball(*p,.048,.048,.066,col=C('ffd92e'),n=9),g.ball(p[0],p[1],p[2]-.066,.014,col=C('ffd92e'),n=5))),'feigenbaum':(C('4f8f4a'),C('e8f0c0'),(lambda g,p,i:(g.ball(*(p-np.array([0,0,.02])),.050,.050,.050,col=C('6a3f86'),n=8),g.ball(*(p+np.array([0,0,.035])),.028,.028,.04,col=C('7d5a92'),n=8)))),'laternenbaum':(C('4a8a86'),C('ffd9a0'),laternenfrucht)})
# ---------------------------------------------------------------- Dekorationen
ND=[]
def de(n):
    def d(f): decos.D[n]=decos.B_(f); ND.append(n); return f
    return d
@de('waescheleine')
def _(g):
    for q in(-1,1): g.cyl(q*.46,0,0,.028,.95,WOODL); g.beam((q*.46,-.14,.90),(q*.46,.14,.90),.035,WOOD)
    f=lambda x:.88-.10*(1-(x/.46)**2); g.tube([(x,0,f(x)) for x in np.linspace(-.46,.46,11)],.008,.008,CREAM,'cloth')
    for x,w,h,c in((-.30,.20,.30,WHITE),(-.06,.18,.24,C('ff9ab0')),(.14,.13,.34,C('7ab8ea')),(.33,.16,.22,C('ffd978'))):
        n=7;V=[];Fc=[]
        for i in range(n+1):
            for j in range(5): xx=x-w/2+w*i/n; V.append((xx,.025*math.sin(i*1.3+j*.6)*(j/4),f(xx)-.01-h*j/4))
        for i in range(n):
            for j in range(4): Fc.append((i*5+j,i*5+j+1,(i+1)*5+j+1,(i+1)*5+j))
        g.raw(V,Fc+[tuple(reversed(q)) for q in Fc][:0],c,'cloth',True); [g.box(x+k*w*.38,0,f(x+k*w*.38)-.03,.022,.03,.06,WOODD) for k in(-1,1)]
    g.lathe([(.12,0),(.16,.14),(.15,.15)],WOODL,'straw',16,M=T(.16,-.30,0)); [g.ball(.16+rv(g,-.06,.06),-.30+rv(g,-.06,.06),.14,.07,.06,.04,col=c,kind='cloth',n=8) for c in(WHITE,PINK,WHITE)]; [grass(g,q*.44,-.06,0,.13,6) for q in(-1,1)]
@de('briefkasten')
def _(g):
    g.cyl(0,0,0,.035,.62,WOOD); g.box(0,0,.60,.30,.40,.14,BERRY); g.cyl(0,-.20,.74,.15,.40,BERRY,'wood',M=T(0,0,0)@T(0,.0,0)@T(0,-.20,.74)@R(-90,0,0)@T(0,-0,0)@T(0,.20,-.74),n=20) if 0 else g.tube([(0,-.20,.74),(0,.20,.74)],.15,.15,BERRY,'wood',n=20)
    g.box(0,-.205,.66,.20,.01,.10,CREAM); g.box(0,-.215,.70,.12,.01,.018,rgb('452a1c'),'flat'); g.box(.17,-.02,.74,.02,.03,.20,HONEY); g.box(.17,-.08,.88,.02,.13,.08,HONEY); g.box(.02,-.24,.755,.18,.10,.012,WHITE,'cloth',rx=-14); heart3(g,(0,-.355,.795),.0001,BERRY); flowersline(g,(-.20,-.14,0),(.20,-.14,0),7); [grass(g,rv(g,-.15,.15),rv(g,-.1,.1),0,.16,6) for _ in range(4)]
@de('vogelbad')
def _(g):
    g.lathe([(.20,0),(.17,.05),(.075,.10),(.06,.40),(.09,.47),(.30,.55),(.36,.64),(.33,.64),(.27,.585)],STONEL,'stone',28); g.cyl(0,0,.60,.31,.01,rgb('7ccbee'),'water',n=28)
    for x,y,c,q in((-.30,-.08,C('5a9ad8'),1),(.10,-.30,C('d9864a'),-1)): g.ball(x,y,.72,.075,.055,.065,col=c,kind='fur',n=12); g.ball(x+.05*q,y-.02,.79,.05,.048,.048,col=c,kind='fur',n=11); g.lathe([(.012,0),(.001,.045)],HONEY,'skin',8,M=T(x+.095*q,y-.03,.79)@R(0,90*q,0)); g.ball(x+.07*q,y-.06,.80,.010,col=EYE,kind='eye',n=6); g.leaf((x-.05*q,y,.72),(-q,.1,.25),.13,.05,dark(c,.2),kind='fur')
    [F_FLOW(g,(.30*math.cos(t),.26*math.sin(t),0),.6) for t in np.linspace(0,6.28,11)]
@de('kraeuterspirale')
def _(g):
    for i in range(46): t=i*.36; r=.44-.0085*i; rock(g,r*math.cos(t),r*math.sin(t),.006*i-.01,.075,mix(STONE,STONEL,g.r.random()),.8)
    g.lathe([(.42,0),(.34,.10),(.20,.22),(.02,.30)],SOIL,'soil',24)
    for i in range(60): t=rv(g,0,6.28);r=rv(g,.03,.36); z=.29-.62*r; c=[LEAF,C('4fb079'),C('9ab88a'),LEAFL][i%4]; grass(g,r*math.cos(t),r*math.sin(t),z,.15,5,c)
    [g.ball(.30*math.cos(t),.30*math.sin(t),.24,.03,col=C('9a6cd8'),kind='cloth',n=7) for t in np.linspace(3.4,5.6,7)]; [flower(g,(x,y,z),.045,WHITE,8) for x,y,z in((-.1,-.18,.34),(.14,-.12,.36),(.0,.05,.44))]; g.box(.20,-.36,.02,.03,.02,.22,WOODL); g.box(.20,-.375,.18,.17,.02,.10,CREAM)
@de('buchsbaum_herz')
def _(g):
    g.push(R(0,0,40)); g.lathe([(.18,0),(.22,.20),(.235,.24),(.20,.24)],C('d8784a'),'fruit',22); g.cyl(0,0,.2,.03,.25,WOOD)
    for i in range(1500):
        t=rv(g,0,6.283); k=math.sqrt(g.r.random()); x=16*math.sin(t)**3/17; z=(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/17; y=rv(g,-1,1); w=.13*math.sqrt(max(0,1-k**4)); s=max(0,-y*.6+z*.2+.3); g.leaf((x*k*.34,(1 if y>0 else -1)*w,.72+z*k*.34),(x+rv(g,-.6,.6),y*1.2,rv(g,-.7,.7)),.055,.040,mix(dark(LEAF,.30),light(LEAF,.12),min(1,s)),up=(x*.4,y,.3),bend=.3)
    g.ball(0,0,.74,.26,.09,.24,col=dark(LEAF,.5),kind='flat',n=10); [flower(g,(-.15+.06*q,-.16+.02*(q%2),.27),.05,[PINK,WHITE][q%2],5) for q in range(6)]; g.pop()
@de('buchsbaum_hase')
def _(g):
    g.push(R(0,0,30))
    for c,r in(((0,.03,.24),(.25,.23,.23)),((0,-.06,.60),(.20,.18,.17)),((-.15,-.03,.92),(.050,.045,.20)),((.15,-.03,.92),(.050,.045,.20)),((.14,-.20,.10),(.09,.12,.09)),((-.14,-.20,.10),(.09,.12,.09)),((0,.27,.18),(.09,.08,.09))): leaves(g,c,r,int(2600*max(r)*max(r)*4)+90,LEAF,.044,.034)
    for q in(-1,1): g.ball(q*.085,-.235,.64,.030,col=EYE,kind='eye',n=8)
    g.ball(0,-.26,.575,.032,.024,.024,col=PINK,kind='skin',n=8); g.tube([(.13*math.cos(t),-.05+.13*math.sin(t),.445) for t in np.linspace(0,6.28,15)],.028,.028,BERRY,'cloth'); [g.leaf((0,-.19,.44),(q,-.4,-.1),.17,.10,BERRY,kind='cloth') for q in(-1,1)]; g.pop(); flowersline(g,(-.32,-.36,0),(.32,-.36,0),7)
@de('lagerfeuer')
def _(g):
    [rock(g,.24*math.cos(t),.24*math.sin(t),-.02,.085,mix(STONE,STONEL,g.r.random())) for t in np.linspace(0,6.28,11,endpoint=False)]; [g.tube([(.17*math.cos(t),.17*math.sin(t),.04),(-.05*math.cos(t),-.05*math.sin(t),.22)],.035,.028,WOOD) for t in np.linspace(0,6.28,5,endpoint=False)]
    for i in range(30): t=rv(g,0,6.28);r=rv(g,0,.09); g.leaf((r*math.cos(t),r*math.sin(t),.10),(rv(g,-.25,.25),rv(g,-.25,.25),1),rv(g,.20,.42)*(1-r*4),.09,[C('ff8a2c'),C('ffc23a'),C('fff08a'),C('ff6a2c')][i%4],kind='glow',bend=0,shape=[.6,1,.7,.05])
    for x,y,rz in((-.34,-.26,-38),(.36,-.22,40)): g.push(T(x,y,.10)@R(0,0,rz)); g.tube([(-.20,0,0),(.20,0,0)],.085,.085,WOOD,n=12); [g.tube([(q*.201,0,0),(q*.206,0,0)],.07,.07,CREAM,n=12) for q in(-1,1)]; g.pop()
    g.tube([(.20,.30,.0),(.05,.05,.52)],.012,.010,WOODL); [g.ball(.05+.012*k,.05+.02*k,.52-.045*k,.030,col=[C('fff6ee'),C('e8b070'),C('fff6ee')][k],kind='cloth',n=8) for k in range(3)]
@de('kaffeetafel')
def _(g):
    g.lathe([(.30,.36),(.32,.38),(.33,.20),(.36,.10)],WHITE,'cloth',26); g.cyl(0,0,.375,.31,.012,WHITE,'cloth',n=26); [g.ball(.335*math.cos(t),.335*math.sin(t),.12,.026,col=PINK,kind='cloth',n=6) for t in np.linspace(0,6.28,20,endpoint=False)]
    g.push(T(0,.04,.385)@Sc(.34)); items.I['erdbeerkuchen'](g); g.pop(); g.lathe([(.04,0),(.085,.03),(.09,.10),(.05,.15),(.02,.16)],C('8ac4e8'),'fruit',16,M=T(-.19,-.08,.385)); g.tube([(-.26,-.09,.44),(-.31,-.10,.52)],.016,.011,C('8ac4e8'),'fruit'); [g.lathe([(.05,0),(.055,.008),(.028,.01),(.042,.055)],WHITE,'fruit',12,M=T(x,y,.385)) for x,y in((.17,-.14),(.02,-.24))]
    for t in(-.5,1.1,2.7,4.3): 
        with g.at(.46*math.cos(t),.46*math.sin(t),0,0,0,math.degrees(t)-90): g.cyl(0,0,.20,.11,.025,WOODL,n=18); g.cyl(0,0,.225,.10,.025,BERRY,'cloth',n=18); [g.tube([(.07*math.cos(a),.07*math.sin(a),.2),(.10*math.cos(a),.10*math.sin(a),0)],.012,.012,WOOD) for a in(.8,2.4,3.9,5.5)]
@de('strandkorb')
def _(g):
    c=[WHITE,C('5a9ad8')]
    planks(g,(-.42,.24,0),(.42,.24,0),.95,C('e2b87a'),.09); [planks(g,(q*.42,-.12,0),(q*.42,.24,0),.80,C('e2b87a'),.09) for q in(-1,1)]; g.box(0,.02,.0,.80,.42,.28,C('d9a860'),'straw')
    for i in range(8): g.box(-.35+.10*i,.0,.28,.10,.40,.06,c[i%2],'cloth',jit=.02); g.box(-.35+.10*i,.19,.32,.10,.06,.52,c[i%2],'cloth',rx=-8,jit=.02)
    for i in range(8): t=i/7; [g.beam((-.44+.11*i+.055,.26-.62*k/5,.95+.12*math.sin(k/5*2.6)),(-.44+.11*i+.055,.26-.62*(k+1)/5,.95+.12*math.sin((k+1)/5*2.6)),.10,c[i%2],h=.03) for k in range(5)]
    g.ball(-.28,-.10,.40,.12,.06,.10,col=C('ffd978'),kind='cloth',n=12); g.box(.0,-.30,.0,.50,.18,.12,C('d9a860'),'straw'); [g.ball(rv(g,-.5,.5),rv(g,-.55,-.40),.01,.035,.028,.02,col=C('ffe6cc'),kind='skin',n=7) for _ in range(5)]
@de('haengematte')
def _(g):
    for q in(-1,1): tree(g,1.0,.34,LEAF,2+q,n=520) if 0 else None
    for q in(-1,1):
        g.push(T(q*.78,.05,0)); tree(g,1.25,.42,[C('6aa83a'),None,C('7ab84a')][q+1],2+q,n=900); g.pop()
    n=16;m=8;V=[];Fc=[];Cc=[]
    for i in range(n+1):
        x=-.60+1.2*i/n; s=1-(x/.60)**2
        for j in range(m+1): u=j/m*2-1; V.append((x,-.05+u*.22*(.25+.75*s),.60-.30*s+.10*u*u*s)); Cc.append([BERRY,WHITE,C('ffd36a'),WHITE][j//2%4])
    for i in range(n):
        for j in range(m): a=i*(m+1)+j; Fc+=[(a,a+m+1,a+m+2,a+1)]
    g.raw(V,Fc,np.array(Cc),'cloth',True); [g.tube([(q*.60,-.05,.60),(q*.74,.03,.66)],.016,.016,C('e2c98a'),'cloth') for q in(-1,1)]; g.ball(-.30,-.05,.42,.13,.13,.055,col=C('8ac4e8'),kind='cloth',rot=(0,18,0),n=12); [grass(g,rv(g,-.8,.8),rv(g,-.3,.2),0,.12,6) for _ in range(10)]
@de('gewaechshaus')
def _(g):
    gl=C('bfe6ea'); L=.86;W=.64
    planks(g,(-L,-W,0),(L,-W,0),.22,WHITE,.14); planks(g,(L,-W,0),(L,W,0),.22,WHITE,.14); g.box(0,0,.0,1.6,1.15,.10,SOIL,'soil')
    for x in np.linspace(-.7,.7,6):
        for y in(-.38,.0,.38): [rosette(g,(x+rv(g,-.05,.05),y,.10),6,.22,.07,mix(LEAF,LEAFL,g.r.random()),1.3,.5)]; g.ball(x,y-.05,.26,.05,col=[BERRY,HONEY,PINK][g.r.randrange(3)],kind='fruit',n=8)
    for x in np.linspace(-L,L,7): g.beam((x,-W,.20),(x,-W,.86),.035,WHITE); g.beam((x,-W,.86),(x,0,1.24),.035,WHITE); g.beam((x,W,.86),(x,0,1.24),.035,WHITE)
    for y in np.linspace(-W,W,5): g.beam((L,y,.20),(L,y,.86+.38*(1-abs(y)/W)),.035,WHITE)
    for a,b in(((-L,-W,.86),(L,-W,.86)),((-L,0,1.24),(L,0,1.24)),((L,-W,.86),(L,0,1.24)),((L,0,1.24),(L,W,.86)),((L,-W,.86),(L,W,.86)),((-L,W,.86),(L,W,.86)),((-L,-W,.86),(-L,0,1.24)),((-L,0,1.24),(-L,W,.86)),((-L,-W,.54),(L,-W,.54)),((-L,-W/2,1.05),(L,-W/2,1.05))): g.beam(a,b,.040,WHITE)
    door(g,.86,-.0,.0,.36,.72,'r',C('7cc4a0'),frame=WHITE); [g.lathe([(.07,0),(.09,.12),(.08,.12)],C('d8784a'),'fruit',14,M=T(x,-W-.16,0)) for x in(-.6,-.36,.5)]; [F_FLOW(g,(x+rv(g,-.04,.04),-W-.16+rv(g,-.04,.04),.1),.6) for x in(-.6,-.36,.5) for _ in range(5)]; g.ball(0,0,1.29,.045,col=HONEY,kind='metal',n=9)
@de('baumhaus')
def _(g):
    tree(g,2.65,.80,C('6aa83a'),1,n=2600); g.cyl(0,0,.78,.62,.05,WOODL,n=12,smooth=False); [g.beam((.0,0,.50),(.52*math.cos(t),.52*math.sin(t),.79),.05,WOOD) for t in(-2.6,-1.6,-.5,.5)]
    gable_house(g,-.02,-.28,.62,.46,.42,.28,C('e2b87a'),BERRY,size=.10,timber=False,found=False,kind='wood',zo=.83); door(g,-.12,-.515,.83,.18,.30,'l',C('5a94c8')); window(g,.15,-.515,.98,.14,.14,'l',box=False)
    for i in range(7): g.box(.38,-.60-.0*i,.08+.11*i,.22,.03,.03,WOOD)
    for q in(-1,1): g.tube([(.38+q*.11,-.60,.0),(.38+q*.11,-.56,.80)],.014,.014,C('e2c98a'),'cloth')
    for t in np.linspace(3.4,5.0,6): g.cyl(.58*math.cos(t),.58*math.sin(t),.82,.018,.20,WOODL,n=7)
    [grass(g,rv(g,-.3,.3),rv(g,-.3,.2),0,.14,6) for _ in range(8)]; lantern(g,-.42,-.45,.95)
@de('teleskop')
def _(g):
    [g.beam((.0,0,.62),(.30*math.cos(t),.30*math.sin(t),0),.035,WOOD) for t in(-2.6,-.5,1.57)]; g.ball(0,0,.64,.06,col=HONEY,kind='metal',n=12); g.push(T(0,0,.72)@R(38,0,-32)); g.lathe([(.075,-.34),(.075,.10),(.10,.12),(.10,.42),(.115,.42),(.115,.48),(.09,.48)],C('4f5aa8'),'metal',22); [g.lathe([(r+.006,z),(r+.006,z+.03)],HONEY,'metal',22) for r,z in((.075,-.30),(.10,.14),(.10,.36))]; g.lathe([(.04,-.42),(.05,-.34)],HONEY,'metal',14); g.pop()
    [star3(g,(x,-.32,z),s,C('ffe98a'),'glow') for x,z,s in((-.34,.92,.05),(.36,.55,.04),(-.40,.45,.035))]; g.box(.28,-.32,0,.26,.20,.05,C('8a5ac0'),'cloth',rz=14); g.box(.29,-.32,.05,.23,.17,.04,C('5a94c8'),'cloth',rz=-8)
@de('leuchtturm')
def _(g):
    [rock(g,.62*math.cos(t),.58*math.sin(t),-.04,rv(g,.12,.19),mix(STONE,STONEL,g.r.random())) for t in np.linspace(0,6.28,17,endpoint=False)]; g.lathe([(.60,0),(.56,.10),(.01,.12)],STONEL,'stone',26)
    r=lambda z:.40-.11*z; Z=np.linspace(.10,2.0,6)
    for i in range(5): g.lathe([(r(Z[i]),Z[i]),(r(Z[i+1]),Z[i+1])],WHITE if i%2 else BERRY,'plaster',34,cap=False)
    g.lathe([(.20,2.0),(.30,2.03),(.30,2.08),(.20,2.09)],CREAM,'wood',30); [g.cyl(.28*math.cos(t),.28*math.sin(t),2.08,.010,.14,IRON,'metal',n=6) for t in np.linspace(0,6.28,14,endpoint=False)]; g.tube([(.28*math.cos(t),.28*math.sin(t),2.22) for t in np.linspace(0,6.28,25)],.012,.012,IRON,'metal')
    g.lathe([(.15,2.09),(.15,2.36)],C('ffe98a'),'glow',20); [g.cyl(.158*math.cos(t),.158*math.sin(t),2.09,.013,.27,IRON,'metal',n=6) for t in np.linspace(0,6.28,8,endpoint=False)]; g.lathe([(.22,2.35),(.20,2.40),(.08,2.55),(.02,2.60)],BERRY,'shingle',24); g.ball(0,0,2.63,.035,col=HONEY,kind='metal',n=9)
    door(g,-.10,-.385,.10,.24,.42,'l',C('5a94c8')); [g.ball(-.05,-r(z)-.0,z,.065,.02,.085,col=C('7fb7d8'),kind='glass',n=12) for z in(.98,1.55)]; ring(g,.24,-.40,.45,.10); [F_FLOW(g,(.75*math.cos(t),.70*math.sin(t),0),.7) for t in np.linspace(3.3,6.1,9)]
@de('karussell')
def _(g):
    g.cyl(0,0,0,.92,.12,C('ffd9e2'),'wood',n=30); g.lathe([(.93,.03),(.93,.09)],HONEY,'metal',30); g.cyl(0,0,.12,.10,1.25,HONEY,'metal'); [g.ball(.11*math.cos(t+z*4),.11*math.sin(t+z*4),z,.03,col=PINK,kind='fruit',n=7) for z in np.linspace(.2,1.3,9) for t in(0,3.14)]
    cs=[C('fffafc'),C('c98a55'),C('f7b8cc'),C('9ad0f0'),C('ffe08a'),C('fffafc')]
    for i in range(6):
        t=i*math.pi/3+.35; x,y=.62*math.cos(t),.62*math.sin(t); z=.42+.08*(i%2); g.cyl(x,y,.12,.018,1.15,HONEY,'metal',n=8); c=cs[i]
        with g.at(x,y,z,0,0,math.degrees(t)):
            blob([(0,0,0,.075,.15,.07),(0,-.15,.10,.045,.06,.09),(0,-.21,.17,.045,.085,.045)]+[(a,b,-.10,.022,.028,.09) for a in(-.04,.04) for b in(-.10,.10)],c,'skin',.014,M=g.m[-1].copy()); g.box(0,.02,.065,.13,.11,.025,BERRY,'cloth'); [g.leaf((0,-.10+.02*k,.20-.02*k),(.3*(-1)**k,.8,.1),.11,.035,C('f58fb0') if i%2 else HONEY,kind='hair') for k in range(6)]; [g.leaf((0,.14,.03),(.2*k,1,-.4),.15,.035,C('f58fb0') if i%2 else HONEY,kind='hair') for k in(-1,0,1)]; [g.ball(q*.036,-.225,.185,.010,col=EYE,kind='eye',n=6) for q in(-1,1)]
    for i in range(12):
        t=i*math.pi/6;t2=t+math.pi/6; c=BERRY if i%2 else WHITE; P0=(1.0*math.cos(t),1.0*math.sin(t),1.30);P1=(1.0*math.cos(t2),1.0*math.sin(t2),1.30); g.raw([P0,P1,(.03*math.cos(t2),.03*math.sin(t2),1.82),(.03*math.cos(t),.03*math.sin(t),1.82)],[(0,1,2,3)],c,'cloth'); g.raw([P0,P1,(1.01*math.cos(t2),1.01*math.sin(t2),1.20),(1.01*math.cos((t+t2)/2),1.01*math.sin((t+t2)/2),1.14),(1.01*math.cos(t),1.01*math.sin(t),1.20)],[(0,4,3,2,1)],HONEY if i%2 else c,'cloth'); g.ball(1.02*math.cos(t),1.02*math.sin(t),1.31,.032,col=C('fff0a0'),kind='glow',n=7)
    g.ball(0,0,1.86,.06,col=HONEY,kind='metal',n=10); g.raw([(0,0,1.88),(0,0,2.12),(.24,-.04,2.02)],[(0,1,2),(2,1,0)],BERRY,'cloth')
@de('glockenbaum')
def _(g):
    c=C('8ac8c8'); tree(g,1.35,.60,c,3,n=1900,trunk=C('b9a8c8'))
    for i in range(17): t=i*2.4; r=.52+.12*g.r.random(); t=-2.9+i*.17; x,y=r*math.cos(t),r*math.sin(t); z=[.52,.70,.92,1.12][i%4]+.05*g.r.random(); g.tube([(x*.92,y*.92,z+.24),(x,y,z)],.004,.004,CREAM,'cloth',n=4); g.lathe([(.012,.0),(.048,-.020),(.058,-.08),(.086,-.13),(.07,-.125)],[HONEY,C('dfe6f4'),C('f5b8d0')][i%3],'metal',12,M=T(x,y,z),cap=False); g.ball(x,y,z-.135,.020,col=HONEY,kind='glow',n=6)
    [F_FLOW(g,(rv(g,-.35,.35),rv(g,-.35,.2),0),.6) for _ in range(9)]
# ---------------------------------------------------------------- Rehkitz und Pfau
def reh(f):
    c=C('c98a52');W=C('fff4e2')
    def ex(g,w,p):
        if w=='head': smile(g,0,-.150,-.050,.022,C('6a4038')); [cheek(g,q*.072,-.085,-.030,.020) for q in(-1,1)]; g.ball(0,-.158,-.012,.020,.014,.014,col=EYE,kind='eye',n=8)
        else:
            for i in range(24): t=rv(g,-1,1); a=rv(g,.35,1.25)*(1 if i%2 else -1); y=.05+.15*t; k=math.sqrt(max(0,1-((y-.05)/.215)**2)); g.ball(.122*k*math.sin(a),y,.383+.116*k*math.cos(a),.015,.017,.011,col=W,kind='fur',n=6)
    quad(f,11,c,[(0,.05,.38,.125,.21,.12),(0,-.12,.40,.095,.10,.115)],[(0,0,0,.085,.092,.085),(0,-.095,-.030,.052,.062,.046)],([(-.07,-.12),(.07,-.12),(-.07,.19),(.07,.19)],.32,.025,c),C('4a342c'),(0,-.24,.63),(0,-.38,.22),None,
      colfn=lambda v:mix(c,W,np.clip((.32-v[2])*6,0,.75)) if v[2]>.24 else c,headfn=lambda v:W if v[1]<-.10 and v[2]<-.02 or v[2]<-.06 else c,ears=ear(.042,.15,c,C('ffd9cc'),.075,.02,.045,0,62,0),eyex=.060,eyey=.066,eyer=.036,neck=[(0,-.13,.44),.075,.050],tail=lambda g,p:(g.ball(0,.27,.43,.035,.035,.05,col=c,kind='fur',n=9),g.ball(0,.285,.415,.026,.026,.04,col=W,kind='fur',n=8)),extra=ex,lash=True)
def pfau(f):
    p=P(f);g=G(21);B=C('2f6fc8');K=C('1f9a8a')
    blob([(0,.02,.24,.105,.17,.105),(0,-.10,.29,.075,.075,.09)],B,'fur',.014,colfn=lambda v:mix(B,K,np.clip((v[1])*5,0,1)))
    rad=f==1 or f==0 or f==2
    for r_,(m,L) in enumerate(((13,.62),(12,.50),(9,.37))):
        for i in range(m):
            a=math.radians(-78+156*i/(m-1)); d=np.array([math.sin(a),.32,math.cos(a)]) if rad else np.array([math.sin(a)*.22,1,.10+.06*r_]); d/=np.linalg.norm(d); o=np.array([0,.13+.02*(2-r_),.27]); L_=L if rad else L*1.05
            g.tube([o,o+d*L_*.9],.006,.004,C('5aa85a'),'leaf',n=4); q=o+d*L_; u=(0,-1,.25) if rad else (0,0,1); g.leaf(q-d*.13,d,.22,.13,mix(C('3fae7a'),C('8fd05a'),(i%2)*.4),up=u,bend=0,kind='fur',shape=[.3,.8,1.1,.8]); n_=np.array([0,-1,.25]) if rad else np.array([0,0,1.]); n_=n_/np.linalg.norm(n_)
            for s,cc,k in((.042,C('ffc83a'),1),(.030,C('2fb8c8'),2),(.018,C('24408a'),3)): e=q-d*.005+n_*.007*k; g.ball(*e,s,s*.4 if rad else s,s if rad else s*.35,col=cc,kind='skin',n=9)
    legs_=p['walk']
    for q in(-1,1): t=legs_*q; g.tube([(q*.045,.02,.17),(q*.045,.02-t*.06,.02)],.012,.011,C('d9a05a'),'skin',n=6); g.ball(q*.045,-.02-t*.06,.012,.026,.045,.010,col=C('d9a05a'),kind='skin',n=7)
    Q=[(0,-.12,.30),(0,-.17,.40),(0,-.16,.50)] if not p['eat'] else [(0,-.12,.30),(0,-.24,.32),(0,-.31,.18)]; g.tube(Q,.060,.040,B,'fur',n=13); M=hm(*Q[-1],0 if not p['eat'] else 55,22)@Sc(1.3); blob([(0,0,.01,.052,.058,.050)],B,'fur',.011,M=M); g.push(M)
    for q in(-1,1): g.ball(q*.040,-.030,.012,.022,.018,.026,col=WHITE,kind='skin',n=8); eye(g,q*.043,-.042,.012,.020,p['blink'],q)
    g.lathe([(.018,0),(.001,.055)],C('8a7a6a'),'skin',9,M=T(0,-.050,-.004)@R(100,0,0)); [(g.tube([(0,0,.05),(q*.028,.012,.115)],.003,.003,B,'leaf',n=4),g.ball(q*.028,.012,.12,.011,col=C('2fb8c8'),kind='skin',n=6)) for q in(-1.4,-.7,0,.7,1.4)]; g.pop(); g.build()
ANI.update(reh=reh,pfau=pfau)
def pen2(k):
    g=G(40+len(k)); s=1.42; post=WOODL if k=='reh' else WHITE
    decos.ground(g,-s-.03,-s-.03,s+.03,s+.03,col=C('86ba50'),tufts=80)
    for a,b in(((-s,s,0),(s,s,0)),((-s,-s,0),(-s,s,0))): railfence(g,a,b,.42,post)
    for a,b in(((-s,-s,0),(-.35,-s,0)),((.35,-s,0),(s,-s,0)),((s,-s,0),(s,s,0))): railfence(g,a,b,.34,post)
    if k=='reh':
        with g.at(-.70,.72,0): tree(g,1.75,.74,C('6fae4a'),2,n=2400,bloom=C('fff0c0'))
        for q in(-1,1): g.beam((.55+q*.36,.75,0),(.55+q*.36,.75,.50),.05,WOOD)
        shingles(g,(.05,1.08,.46),(.05,.42,.46),(.55,.42,.80),(.55,1.08,.80),MOSS,.14,.03); shingles(g,(1.05,.42,.46),(1.05,1.08,.46),(.55,1.08,.80),(.55,.42,.80),MOSS,.14,.03); g.box(.55,.75,.0,.60,.30,.20,WOODL); [g.leaf((.55+rv(g,-.28,.28),.75+rv(g,-.12,.12),.18),(rv(g,-1,1),rv(g,-1,.4),.7),.22,.02,HONEY,kind='straw') for _ in range(90)]
        for i in range(8): reed_=grass(g,rv(g,-1.2,1.2),rv(g,-1.2,.2),0,.22,9,LEAFL)
        [mush(g,x,y,.09,BERRY) for x,y in((-1.05,.1),(-.95,-.05),(1.1,-.2))]; g.box(-.2,-1.0,0,.30,.22,.10,STONEL,'stone')
    else:
        g.push(T(0,0,0)); g.cyl(-.55,.65,0,.52,.10,WHITE,n=8,smooth=False)
        for i in range(8): t=i*math.pi/4+.39; g.cyl(-.55+.44*math.cos(t),.65+.44*math.sin(t),.1,.025,.62,WHITE,n=9)
        for i in range(8):
            t=i*math.pi/4+.39;t2=t+math.pi/4; a=(-.55+.62*math.cos(t),.65+.62*math.sin(t),.72);b=(-.55+.62*math.cos(t2),.65+.62*math.sin(t2),.72); shingles(g,a,b,(-.55+.02*math.cos(t2),.65+.02*math.sin(t2),1.20),(-.55+.02*math.cos(t),.65+.02*math.sin(t),1.20),C('2f8f9a') if i%2 else C('4a78c8'),.12,.02)
        g.ball(-.55,.65,1.26,.06,col=HONEY,kind='metal',n=9); g.pop(); [bush(g,x,y,.22,bloom=c) for x,y,c in((.65,.95,PINK),(1.0,.6,WHITE),(1.05,.1,LAV))]; g.lathe([(.16,0),(.12,.06),(.05,.10),(.05,.26),(.20,.32),(.19,.34)],STONEL,'stone',20,M=T(.45,.40,0)); g.cyl(.45,.40,.32,.17,.01,rgb('7ccbee'),'water',n=20)
    for i in range(14): flower(g,(rv(g,-1.3,1.3),rv(g,-1.3,1.3),.06),.035,[WHITE,PINK,HONEY][i%3],5)
    g.build()

def register(job):
    for c in NEU:
        for s in range(4): job(f'crop_{c}_{s}',lambda c=c,s=s:plants.crop(c,s).build(),ppu=150,shadow=False,rect=(-.86,-.44,.86,1.02 if s>1 else .56),spp=28)
    def mk(n):
        def f(): g=G(sum(map(ord,n))); g.push(R(0,0,45)); items.I[n](g); g.pop(); g.build()
        return f
    for n in NI: job('item_'+n,mk(n),ppu=190,spp=40,shadow=False,pad=.02)
    for t in('zitronenbaum','feigenbaum','laternenbaum'):
        for r in(0,1): job(f'tree_{t}_{r}',lambda t=t,r=r:decos.treejob(t,r),ppu=150,spp=36)
    for d in ND: job('deco_'+d,decos.D[d],ppu=150,spp=36)
    for a in('reh','pfau'):
        for f in range(5): job(f'ani_{a}_{f}',lambda a=a,f=f:ANI[a](f),ppu=190,spp=32)
        job('st_'+a,lambda a=a:pen2(a),ppu=128,spp=40)
