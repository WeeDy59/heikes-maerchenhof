# Fuenfte Erweiterung: Meer und Feental - Pflanzen, Baeume, Fische, Leckereien, Robbe und Pinguin, Dekorationen, Wahrzeichen
from neu4 import *
import neu2
C=rgb; NI5=[]; ND5=[]
ds5=lambda n:(lambda f:(items.I.__setitem__(n,f),NI5.append(n),f)[2])
def de5(n):
    def d(f): decos.D[n]=decos.B_(f); ND5.append(n); return f
    return d
RB=[C('ff6f91'),C('ffb04a'),C('ffe45a'),C('7fd66a'),C('5ab8f5'),C('a07af0')]
# ---------------------------------------------------------------- Pflanzen
def artischocke3(g,p,s,a,b,up=(0,0,1)):
    p=np.array(p,float); g.ball(p[0],p[1],p[2]+s*.9,s*.72,s*.72,s*.85,col=dark(a,.15),kind='leaf',n=12)
    for l in range(6):
        m=9-l
        for i in range(m):
            t=i*2*math.pi/m+l*.37; e=-.1+l*.27; d=np.array([math.cos(t)*math.cos(e),math.sin(t)*math.cos(e),math.sin(e)])
            g.leaf(p+np.array([0,0,s*.85])+d*s*.62,(d[0]*.7,d[1]*.7,.9+.2*l),s*.80,s*.62,mix(a,b,.12*l+.25*g.r.random()),up=d,bend=-.35,shape=[.7,1.05,.95,.55,.06],kind='fruit')
def p_artischocke(g,ripe,a,b,gr):
    for x,y in grid(g,3,.29,.02):
        rosette(g,(x,y,.02),9,.30 if ripe else .24,.09,mix(gr,C('9ab8a0'),.5),.95,.6)
        g.tube([(x,y,0),(x,y,.24 if ripe else .16)],.022,.018,mix(gr,LEAFL,.4),'leaf',n=7); artischocke3(g,(x,y,.22 if ripe else .14),.125 if ripe else .06,a,b)
def p_erbse(g,ripe,a,b,gr):
    for x,y in grid(g,3,.30,.03):
        for q in(-1,1): g.tube([(x+q*.09,y,0),(x,y,.60)],.009,.009,WOODL,n=5)
        for k in range(5): leaves(g,(x+rv(g,-.03,.03),y+rv(g,-.03,.03),.10+k*.115),(.12-.010*k,.12-.010*k,.08),24,mix(gr,LEAFL,.35),.085,.075)
        for k in range(8):
            t=rv(g,-2.9,1.2);p=np.array([x+math.cos(t)*.17,y+math.sin(t)*.17,rv(g,.14,.52)])
            if ripe:
                g.ball(*p,.030,.026,.088,col=a,kind='fruit',rot=(rv(g,-18,18),rv(g,-18,18),0),n=9)
                for m in range(3): g.ball(p[0]+.018*math.cos(t),p[1]+.018*math.sin(t)-.010,p[2]-.045+.043*m,.022,col=b,kind='fruit',n=7)
            elif k<5: flower(g,p,.042,[WHITE,PINK][k%2],4)
def p_regenbogenrose(g,ripe,a,b,gr):
    for i,(x,y) in enumerate(grid(g,3,.29,.04)):
        leaves(g,(x,y,.18),(.15,.15,.13),44,gr,.11,.07)
        for k in range(4 if ripe else 3):
            t=k*1.6+i; h=rv(g,.34,.46); q=(x+.10*math.cos(t),y+.10*math.sin(t),h); g.tube([(x,y,.1),q],.011,.009,gr,'leaf',n=5); c=RB[(i*2+k)%6]
            if ripe: rose3(g,q,.088,c,mix(RB[(i*2+k+1)%6],WHITE,.35),up=(.2,-.5,1))
            else: g.ball(*q,.030,.030,.042,col=light(c,.2),kind='leaf',n=8)
NEU5={'artischocke':(p_artischocke,C('9ed070'),C('c89ad8')),'strandrose':(p_rose,C('ff8fa8'),C('fff0e0')),'perlenblume':(p_lily,C('dff4ff'),C('ffffff')),'zuckererbse':(p_erbse,C('6cc83a'),C('b0ee6a')),
 'traumbeere':(p_bush,C('b06af0'),C('ffb0e8')),'regenbogenrose':(p_regenbogenrose,C('ff6f91'),C('ffffff')),'morgenstern':(plants.p_star,C('ffc23a'),C('fff6c0'))}
plants.CROPS.update(NEU5); plants.MAGIC|={'perlenblume','traumbeere','regenbogenrose','morgenstern'}
@ds5('artischocke')
def _(g): artischocke3(g,(-.17,.10,.02),.30,C('9ed070'),C('c89ad8')); artischocke3(g,(.24,-.12,.0),.24,C('a8d87a'),C('d0a4e0')); g.tube([(.24,-.12,.05),(.36,-.30,.02)],.045,.045,LEAFL,'leaf',n=9)
@ds5('zuckererbse')
def _(g):
    for x,y,z,r in((-.06,.16,.16,14),(.04,.0,.30,-10),(0,-.18,.14,6)):
        with g.at(x,y,z,0,r,0):
            g.lathe([(.01,-.44),(.06,-.38),(.095,-.2),(.10,0),(.095,.2),(.06,.38),(.01,.44)],C('6cc83a'),'fruit',16,M=R(0,90,0)@Sc(1.15,.62,1)); [g.ball(-.27+.135*k,-.055,.02,.062,.050,.062,col=C('b0ee6a'),kind='fruit',n=11) for k in range(5)]; g.tube([(-.44,0,0),(-.52,0,.06)],.016,.010,LEAFD,'leaf',n=5)
    flower(g,(.36,-.24,.12),.09,WHITE,5,cup=.4)
items.I.update(strandrose=rosen(C('ff8fa8'),C('fff0e0')),perlenblume=lambda g:(lily(C('dff4ff'),C('ffffff'))(g),[g.ball(x,-.30,z,.050,col=C('fffaf4'),kind='metal',n=12) for x,z in((-.30,.62),(.05,.72),(.33,.58))]),
 traumbeere=items.cluster_b(C('b06af0'),C('ffb0e8')),morgenstern=star_f(C('ffc23a'),C('fff6c0')),
 regenbogenrose=lambda g:(lambda n=[0]:bunch(g,lambda p:(rose3(g,p,.17,RB[n[0]%6],mix(RB[(n[0]+1)%6],WHITE,.35),up=(p[0],p[1]-.5,1)),n.__setitem__(0,n[0]+1)),5,.56,C('ff8fb8'),.21))())
NI5+=['strandrose','perlenblume','traumbeere','morgenstern','regenbogenrose']
# ---------------------------------------------------------------- Baeume und Fruechte
def herzapfel3(g,p,s):
    p=np.array(p,float)
    for q in(-1,1): g.ball(p[0]+q*s*.34,p[1],p[2]+s*.18,s*.62,s*.58,s*.62,col=C('ff5a7a'),col2=C('ff9ab0'),kind='fruit',n=14)
    g.ball(p[0],p[1],p[2]-s*.25,s*.60,s*.54,s*.66,col=C('ff5a7a'),kind='fruit',n=14); g.ball(p[0],p[1],p[2]-s*.72,s*.26,s*.24,s*.28,col=C('f0486a'),kind='fruit',n=10); g.tube([(p[0],p[1],p[2]+s*.5),(p[0]+s*.12,p[1],p[2]+s*1.05)],s*.07,s*.05,WOODD,n=6)
@ds5('herzapfel')
def _(g):
    for x,y,z,s in((-.20,.12,.30,.27),(.25,.08,.27,.24),(.02,-.18,.28,.28)): herzapfel3(g,(x,y,z),s); g.leaf((x+.02,y,z+s*.95),(.8,-.2,.35),s*.9,s*.5,LEAF)
@ds5('olive')
def _(g):
    g.tube([(-.42,.05,.70),(0,.02,.62),(.42,-.02,.40)],.022,.014,WOOD); [g.leaf((x,.02,.66-.10*(x+.4)**2),(rv(g,-.6,1),q*.5-.2,.55*q+.1),.30,.085,mix(C('7f9a62'),C('b8c8a0'),g.r.random())) for x in np.linspace(-.38,.38,7) for q in(-1,1)]
    for x,y,z,c in((-.24,.0,.36,'7f9a3a'),(-.05,-.10,.24,'4a3a52'),(.17,-.02,.30,'8fae44'),(.02,.08,.40,'8fae44'),(.33,-.10,.16,'4a3a52'),(-.33,-.12,.16,'7f9a3a')): g.ball(x,y,z,.095,.095,.125,col=C(c),kind='fruit',n=14); g.ball(x,y-.01,z+.12,.02,col=WOOD,n=6)
@ds5('zuckerwatte')
def _(g):
    for x,y,c,r in((-.19,.08,'ffb4da',-9),(.21,.05,'b4dcff',9),(0,-.14,'e0c4ff',0)):
        with g.at(x,y,0,0,r,0): g.lathe([(.012,0),(.045,.36)],C('fff0d8'),'cloth',14); wool(g,(0,0,.56),(.17,.17,.20),44,.055,C(c))
    [star3(g,(x,-.32,z),s,HONEY,'glow') for x,z,s in((-.38,.86,.05),(.36,.82,.045),(.02,.86,.04))]
decos.TREES.update({'herzapfelbaum':(C('6cb850'),C('ffd0dc'),lambda g,p,i:herzapfel3(g,p,.085)),'olivenbaum':(C('8aa870'),C('f8f4e0'),lambda g,p,i:g.ball(*p,.058,.058,.078,col=C('5a3f78') if i%2 else C('b8d83a'),kind='fruit',n=9)),
 'zuckerwattebaum':(C('f4a8d4'),C('fff0fa'),lambda g,p,i:wool(g,p,(.07,.07,.06),10,.030,[C('ffd4ee'),C('b8e0ff'),C('e4ccff')][i%3]))})
# ---------------------------------------------------------------- Meer: Fische und Schaetze
def krabbe(g):
    c=C('f0603a'); g.ball(0,0,.26,.27,.20,.15,col=c,col2=C('ff9a6a'),kind='fruit',n=18)
    for q in(-1,1):
        g.tube([(q*.10,-.10,.36),(q*.11,-.14,.50)],.018,.016,c,'fruit',n=7); g.ball(q*.11,-.15,.53,.058,col=WHITE,kind='eye',n=12); g.ball(q*.105,-.195,.53,.030,col=EYE,kind='eye',n=9)
        for k in range(3): g.tube([(q*.20,-.02+.08*k,.22),(q*(.36+.03*k),-.06+.10*k,.26),(q*(.42+.02*k),-.10+.12*k,.03)],.024,.012,c,'fruit',n=7)
        g.tube([(q*.20,-.10,.26),(q*.36,-.20,.36),(q*.38,-.22,.46)],.034,.030,c,'fruit',n=8); [g.ball(q*(.38+d),-.22,.56+abs(d)*.2,.045 if d else .06,.045,.10 if d else .07,col=c,kind='fruit',rot=(0,d*220,0),n=11) for d in(-.05,.05)]
        g.ball(q*.17,-.165,.27,.035,.015,.025,col=C('ffb4a0'),kind='skin',n=8)
    smile(g,0,-.205,.245,.055)
def seepferd(g):
    c=C('ffb83a');d=C('f0862a'); P=[(.02,0,.80),(-.04,0,.66),(.06,0,.52),(.08,0,.38),(-.02,0,.24),(-.02,0,.13),(.08,0,.08),(.12,0,.16),(.06,0,.19)]
    R0=[.075,.085,.12,.115,.075,.05,.035,.025,.018]
    for a,b,r1,r2 in zip(P,P[1:],R0,R0[1:]): [g.ball(*(np.array(a)*(1-t)+np.array(b)*t),r1*(1-t)+r2*t,col=c,kind='fruit',n=11) for t in(0,.33,.66)]
    g.ball(-.02,0,.80,.11,.095,.10,col=c,kind='fruit',n=14); g.lathe([(.045,0),(.032,.13),(.045,.17)],c,'fruit',12,M=T(-.09,0,.78)@R(0,-105,0)); g.ball(-.05,-.085,.83,.032,col=WHITE,kind='eye',n=10); g.ball(-.055,-.110,.83,.020,col=EYE,kind='eye',n=8)
    for k in range(5): g.ball(.03+.035*k,0,.92-.012*k*k,.022,col=d,n=7)
    for k in range(7): g.tube([(-.055-.035*math.sin(k*.6),-.09,.60-.045*k),(.12-.02*k,-.085,.60-.045*k)],.007,.007,d,'flat',n=4)
    for k in range(6): g.leaf((.15,0,.52),(1,0,.6-.25*k),.17,.05,mix(C('ffe08a'),d,k/8),up=(0,-1,0),bend=0)
items.I.update(hering=lambda g:fisch(g,C('5f86b8'),C('f4f8fc'),C('86a4cc'),H=.115,L=.42),makrele=lambda g:fisch(g,C('3f9a9a'),C('f6faf4'),C('5fb0a8'),H=.13,L=.44,fn=streif(C('1f5a68'),44,.15,.85,.02)),
 scholle=lambda g:(g.ball(0,0,.40,.36,.07,.25,col=C('b8925a'),col2=C('dcc08a'),kind='skin',n=20),g.leaf((.30,0,.40),(1,0,0),.24,.26,C('a07c48'),up=(0,-1,0),bend=0),[g.leaf((-.26+.075*k,.01,.40+q*(.10+.14*math.sqrt(max(0,1-((-.26+.075*k)/.36)**2)))),(.25,0,q),.10,.09,C('a07c48'),up=(0,-1,0),bend=0,kind='fur') for k in range(8) for q in(-1,1)],[g.ball(x,-.068,z,.025,.012,.025,col=C('f08a3a'),kind='skin',n=8) for x,z in((.0,.50),(.12,.36),(-.02,.30),(.18,.48),(.09,.45),(.05,.24))],[(g.ball(-.20+dx,-.075,.45+dz,.040,col=WHITE,kind='eye',n=10),g.ball(-.205+dx,-.108,.45+dz,.024,col=EYE,kind='eye',n=8)) for dx,dz in((0,.04),(.09,.07))],smile(g,-.27,-.055,.36,.035)),
 mondfisch=lambda g:(g.ball(0,0,.45,.30,.12,.30,col=C('b8c4e0'),col2=C('e8eefa'),kind='skin',n=20),[g.leaf((.10,0,.45+q*.24),(.35,0,q),.30,.15,C('8f9ec8'),up=(0,-1,0),bend=0) for q in(-1,1)],[g.leaf((.26,0,.45+.055*k),(1,0,.10*k),.14,.10,C('8f9ec8'),up=(0,-1,0),bend=0) for k in range(-3,4)],g.ball(-.15,-.105,.52,.050,col=WHITE,kind='eye',n=12),g.ball(-.155,-.145,.52,.031,col=EYE,kind='eye',n=9),g.tube([(-.295+.03*math.cos(t),-.02,.42+.035*math.sin(t)) for t in np.linspace(0,6.28,9)],.012,.012,C('f09aa8'),'skin',n=6),g.ball(-.19,-.112,.41,.040,.012,.028,col=C('f7a8b0'),kind='skin',n=8),[g.ball(x,-.115,z,.022,.01,.022,col=C('dfe8ff'),n=7) for x,z in((.05,.60),(.12,.46),(.02,.34),(.10,.30))],star3(g,(.36,-.2,.80),.06,HONEY,'glow')),
 krabbe=krabbe,seepferdchen=seepferd)
NI5+=['hering','makrele','scholle','mondfisch','krabbe','seepferdchen']
def muschel3(g,x,y,z,s,c,c2,rz=0,tilt=-58):
    with g.at(x,y,z,tilt,0,rz):
        for k in range(11):
            t=math.radians(-70+14*k); g.tube([(0,0,0),(.55*s*math.sin(t),.10*s,.55*s*math.cos(t)),(s*math.sin(t),.02*s,s*math.cos(t))],.045*s,.135*s,c if k%2 else c2,'fruit',n=9)
        g.ball(0,0,0,.20*s,.12*s,.10*s,col=c,kind='fruit',n=10)
@ds5('muschel')
def _(g): muschel3(g,-.14,.12,.05,.50,C('ffc0cc'),C('fff0ea'),-8,-20); muschel3(g,.24,-.20,.05,.32,C('ffd9a0'),C('fff6e0'),14,-28); g.ball(-.25,-.26,.075,.075,col=C('fffaf4'),kind='metal',n=14); star3(g,(.05,-.34,.06),.085,C('ffb04a'),'fruit')
@ds5('schneekristall')
def _(g):
    c=C('bfe6ff')
    for k in range(6):
        t=k*math.pi/3+.26; d=lambda r,a=0:(r*math.sin(t+a),-.05,.44+r*math.cos(t+a)); g.tube([d(0),d(.40)],.030,.022,c,'glass',n=6)
        for r in(.18,.29): [g.tube([d(r),(d(r)[0]+.13*(1.2-r)*math.sin(t+q*1.0),-.05,d(r)[2]+.13*(1.2-r)*math.cos(t+q*1.0))],.020,.013,WHITE,'glass',n=6) for q in(-1,1)]
        g.ball(*d(.42),.032,col=WHITE,kind='glow',n=8)
    g.ball(0,-.07,.44,.07,col=WHITE,kind='glow',n=12); g.ball(0,0,.0,.30,.20,.05,col=C('f6faff'),kind='cloth',n=14)
# ---------------------------------------------------------------- Leckereien
items.I.update(
 olivenbrot=lambda g:(bread(g,0,0,.02,.62),[g.ball(x,y,z,.050,.050,.040,col=C(c),kind='fruit',n=9) for x,y,z,c in((-.30,-.14,.50,'5a3f68'),(-.14,-.26,.44,'a8c83a'),(.03,-.14,.56,'5a3f68'),(.17,-.26,.44,'a8c83a'),(.31,-.14,.49,'5a3f68'),(-.12,.0,.60,'a8c83a'),(.18,.0,.59,'5a3f68'))],g.leaf((.30,-.20,.05),(1,-.3,.3),.22,.07,C('8aa870')),g.leaf((.28,-.22,.05),(.5,-1,.3),.20,.07,C('9ab880'))),
 gefuellte_artischocke=lambda g:(teller(g),artischocke3(g,(0,0,.05),.30,C('9ed070'),C('c89ad8')),wool(g,(0,0,.50),(.12,.12,.06),18,.035,C('fff4d0')),dill(g,0,-.02,.56,4),zitrone(g,.33,-.18,.05,.09)),
 erbsensuppe=lambda g:schuessel(g,C('ffd98a'),C('9fd050'),lambda g:([g.ball(rv(g,-.26,.26),rv(g,-.26,.24),.305,.034,col=C('6cc83a'),kind='fruit',n=8) for _ in range(20)],[g.box(rv(g,-.2,.2),rv(g,-.2,.2),.29,.06,.06,.05,C('f5832a'),'fruit',rz=rv(g,0,90)) for _ in range(6)],dill(g,.05,-.05,.33,5))),
 herzapfelkuchen=cake(C('f2cf96'),C('ffc4d0'),lambda g:([herzapfel3(g,(.25*math.cos(t),.25*math.sin(t),.50),.075) for t in np.linspace(0,6.28,7,endpoint=False)],herzapfel3(g,(0,0,.56),.13))),
 strandrosentee=cup(C('f4a0a8'),C('fff4ea'),lambda g:(rose3(g,(.30,-.34,.09),.11,C('ff8fa8'),C('fff0e0'),up=(0,-.6,1)),g.leaf((.36,-.30,.05),(1,-.2,.3),.16,.09,LEAF))),
 traumbeergelee=glas(C('9a4ae0'),tag(lambda g:[g.ball(.06*math.cos(t),.06*math.sin(t)-.02*k,.03*k,.05,col=C('c08af4'),n=8) for k in(-1,0,1) for t in(0,2.1,4.2)])),
 fischpfanne=lambda g:(g.lathe([(.34,0),(.42,.08),(.44,.10),(.40,.09),(.33,.03)],C('4a4a54'),'metal',30),g.beam((.40,-.10,.09),(.86,-.24,.12),.06,WOODD),g.cyl(0,0,.03,.34,.02,C('e8b84a'),'fruit',n=26),g.push(T(-.02,-.03,-.09)),fisch(g,C('5aa8a0'),C('fff2d8'),C('4f9a94'),H=.09,L=.28,z=.26,blasen=False),g.pop(),[g.ball(x,y,.08,.045,col=C(c),kind='fruit',n=9) for x,y,c in((-.24,-.14,'e2342c'),(.20,-.20,'7f9a3a'),(-.12,-.26,'7f9a3a'),(.26,.06,'e2342c'),(.02,-.30,'e2342c'),(-.28,.04,'4a3a52'))],dill(g,.10,.16,.08,5)),
 muschelkette=lambda g:([g.ball(.36*math.cos(t),.10-.0*t,.52+.34*math.sin(t),.036,col=C('fffaf4'),kind='metal',n=9) for t in np.linspace(-2.9,-.25,17)],[g.tube([(.36*math.cos(t),.10,.52+.34*math.sin(t)) for t in np.linspace(-3.3,.16,16)],.008,.008,HONEY,'metal')],muschel3(g,0,-.02,.10,.22,C('ffc0cc'),C('fff0ea'),0,-8),[muschel3(g,q*.24,0,.20,.13,C('ffd9a0'),C('fff6e0'),0,-8) for q in(-1,1)],flower(g,(-.36,.05,.62),.08,C('dff4ff'),6),flower(g,(.36,.05,.62),.08,C('dff4ff'),6)),
 schneelicht=lambda g:(g.lathe([(.22,0),(.27,.03),(.30,.30),(.26,.46),(.24,.46)],C('cfeaff'),'glass',26),g.lathe([(.11,.04),(.11,.24),(.03,.26)],C('fff6e0'),'cloth',16),g.leaf((0,0,.25),(0,0,1),.17,.09,C('ffc23a'),kind='glow',bend=0,shape=[.6,1,.7,.05]),[g.ball(.30*math.cos(t),.30*math.sin(t)*.9,.0,.07,.06,.045,col=C('f6faff'),kind='cloth',n=9) for t in np.linspace(0,6.28,13)],[star3(g,(x,-.33,z),s,WHITE,'glow') for x,z,s in((-.16,.22,.055),(.14,.32,.045),(.05,.12,.04))]),
 zuckerwatteeis=lambda g:(g.lathe([(.02,0),(.15,.42),(.17,.43)],C('e0a860'),'skin',20),[g.tube([(.02+.13*k/6*math.cos(t+k*.5),(.02+.13*k/6)*math.sin(t+k*.5),.06*k+.02) for k in range(7)],.006,.006,C('b87a38'),'flat',n=4) for t in np.linspace(0,6.28,7)],wool(g,(0,0,.50),(.17,.17,.12),34,.052,C('ffc4e2')),wool(g,(0,0,.67),(.12,.12,.10),24,.046,C('c4e4ff')),g.ball(0,-.02,.80,.055,col=BERRY,kind='fruit',n=12),star3(g,(.14,-.17,.60),.045,HONEY,'glow')),
 maerchenmantel=lambda g:(g.lathe([(.36,0),(.30,.20),(.20,.52),(.14,.62)],C('5a4ab0'),'cloth',30,cap=False),g.lathe([(.37,0),(.375,.05),(.35,.06)],C('fff6ff'),'cloth',30),g.lathe([(.15,.60),(.20,.64),(.16,.74),(.10,.70)],C('fff6ff'),'cloth',24),g.beam((0,-.365,.03),(0,-.16,.60),.035,C('ffd45a')),[star3(g,(.34*math.sin(t)*(1-.62*z),-.345*math.cos(t)*(1-.62*z)-.012,z),.040,C('ffe68a'),'glow') for t,z in((-.7,.14),(.6,.20),(-.35,.36),(.9,.10),(.45,.42),(-1.0,.30))],g.ball(0,-.18,.62,.035,col=HONEY,kind='metal',n=9)),
 morgensternkuchen=cake(C('ffe0a0'),C('fff4c8'),lambda g:([star3(g,(.27*math.cos(t),.27*math.sin(t)-.02,.47),.075,C('ffc23a'),'fruit') for t in np.linspace(0,6.28,8,endpoint=False)],star3(g,(0,-.02,.58),.15,C('ffd84a'),'glow'))))
NI5+=['olivenbrot','gefuellte_artischocke','erbsensuppe','herzapfelkuchen','strandrosentee','traumbeergelee','fischpfanne','muschelkette','schneelicht','zuckerwatteeis','maerchenmantel','morgensternkuchen']
# ---------------------------------------------------------------- Robbe und Pinguin
def robbe(f):
    p=P(f);g=G(31);c=C('8fa4b8');w=C('e8eef2'); hop=.03 if p['walk']==1 else 0; B=T(0,0,hop)
    up=0 if p['eat'] else 1
    blob([(0,.10,.13,.17,.24,.12),(0,-.08,.17 if up else .13,.14,.13,.13),(0,-.15,.28 if up else .15,.10,.095,.12),(0,.34,.09,.08,.12,.06)],c,'skin',.016,colfn=lambda v:mix(c,w,np.clip((.13-v[2])*7+(-v[1]-.16)*4,0,.85)),M=B); g.push(B)
    for q in(-1,1): g.leaf((q*.05,.42,.07),(q*.8,.9,.15),.20,.13,dark(c,.12),bend=.1,kind='skin'); s=p['walk']*q; g.leaf((q*.13,-.07,.12),(q*1.0,-.15-.4*s,-.42),.24,.12,dark(c,.08),bend=.2,kind='skin')
    for x,y,z in((.10,.10,.235),(-.09,.20,.225),(.02,.24,.24),(-.12,.05,.23),(.09,.27,.20)): g.ball(x,y,z,.026,.026,.012,col=dark(c,.22),kind='skin',n=7)
    g.pop(); M=B@(hm(0,-.20,.42,-4,24) if up else hm(0,-.30,.16,18,8))@Sc(1.25)
    blob([(0,0,0,.098,.092,.086),(-.028,-.075,-.030,.040,.040,.034),(.028,-.075,-.030,.040,.040,.034)],c,'skin',.012,colfn=lambda v:c,M=M); g.push(M)
    for q in(-1,1): eye(g,q*.052,-.070,.022,.034,p['blink']); cheek(g,q*.075,-.062,-.030,.018); [g.tube([(q*.035,-.100,-.030-.010*k),(q*.115,-.110,-.018-.026*k)],.0028,.0016,WHITE,'flat',n=4) for k in range(3)]; g.ball(q*.026,-.092,-.032,.032,.026,.026,col=w,kind='skin',n=9)
    g.ball(0,-.118,-.008,.020,.014,.014,col=EYE,kind='eye',n=9); smile(g,0,-.112,-.050,.022)
    if not p['eat'] : g.ball(0,-.03,.150,.062,col=BERRY,kind='cloth',n=14) if f==0 else None
    g.pop(); g.build()
def pinguin(f):
    p=P(f);g=G(32);c=C('3a4664');w=C('fdfbf4');o=C('ffa52a'); tilt=0 if not p['eat'] else 24; ry=p['walk']*7
    M0=R(0,ry,0); g.push(M0)
    blob([(0,.02,.20,.135,.125,.18),(0,0,.33,.10,.095,.10)],c,'fur',.015,colfn=lambda v:mix(c,w,np.clip((-v[1]-.035)*22,0,1)) if abs(v[0])<.105 else c,M=M0)
    for q in(-1,1): s=p['walk']*q; g.ball(q*.065,-.07-s*.05,.018,.052,.075,.020,col=o,kind='skin',n=10); a=.35 if p['walk']==0 else .75; g.leaf((q*.115,.0,.31),(q*a,-.05,-1),.23,.10,dark(c,.05),up=(q,-.3,.3),bend=.12,kind='fur')
    g.leaf((0,.12,.08),(0,1,.05),.10,.09,c,kind='fur'); g.lathe([(.105,.355),(.118,.385),(.100,.415)],BERRY,'cloth',22); g.box(.07,-.115,.27,.05,.03,.12,BERRY,'cloth',rz=8); g.pop()
    M=M0@(hm(0,-.01,.49,0,24) if not p['eat'] else hm(0,-.10,.44,34,16))@Sc(1.22); blob([(0,0,0,.108,.100,.098)],c,'fur',.012,colfn=lambda v:c,M=M); g.push(M)
    for q in(-1,1): g.ball(q*.040,-.058,-.006,.050,.050,.058,col=w,kind='fur',n=12); eye(g,q*.044,-.100,.010,.027,p['blink']); cheek(g,q*.074,-.080,-.034,.018)
    g.ball(0,-.070,-.040,.055,.045,.034,col=w,kind='fur',n=10); g.ball(0,-.118,-.022,.026,.040,.016,col=o,kind='fruit',n=10)
    g.lathe([(.108,.035),(.112,.060),(.085,.108),(.020,.140)],C('5a9ad8'),'cloth',20); g.lathe([(.115,.028),(.120,.045),(.114,.062)],WHITE,'cloth',22); g.ball(0,0,.155,.034,col=WHITE,kind='cloth',n=10); g.pop(); g.build()
ANI.update(robbe=robbe,pinguin=pinguin)
def pen5(k):
    g=G(60+len(k)); s=1.42
    if k=='robbe':
        decos.ground(g,-s-.03,-s-.03,s+.03,s+.03,col=C('ecd6a0'),tufts=16); g.lathe([(.86,.0),(.84,.045),(.78,.05)],C('dcc084'),'plaster',34,M=T(.30,.42,0)@Sc(1.05,.92,1)); g.cyl(.30,.42,.045,.80,.018,C('5fc0e0'),'water',n=36)
        [rock(g,.30+.92*math.cos(t),.42+.80*math.sin(t),-.03,rv(g,.09,.17),mix(STONE,STONEL,g.r.random())) for t in np.linspace(-.2,3.6,13)]; rock(g,.75,.72,-.02,.34,STONEL,.55); rock(g,-.10,.80,-.02,.20,STONE,.6)
        for i in range(4): g.beam((-1.15+.0*i,-.95+.24*i,.03),(-.65,-.95+.24*i,.03),.09,WOODL)
        ring(g,1.12,-.62,.20,.17); g.ball(-.30,-.92,.13,.13,col=BERRY,kind='cloth',n=16); g.ball(-.30,-.92,.13,.132,.05,.132,col=WHITE,kind='cloth',n=16)
        for x,y,c in((.35,-1.10,'ffc0cc'),(.75,-1.20,'ffd9a0'),(-1.15,.35,'ffc0cc')): muschel3(g,x,y,.02,.11,C(c),WHITE,rv(g,-30,30),-40)
        for a,b in(((-s,s,0),(s,s,0)),((-s,-s,0),(-s,s,0))): 
            n=6; [g.cyl(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n,0,.045,.42,WOODL,n=9) for i in range(n+1)]; g.tube([(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,.34-.06*abs(math.sin(t*n*math.pi))) for t in np.linspace(0,1,37)],.020,.020,C('e2c98a'),'straw')
    else:
        decos.ground(g,-s-.03,-s-.03,s+.03,s+.03,col=C('e8f2fc'),tufts=0); g.lathe([(.62,0),(.60,.03),(.56,.035)],C('d0e4f4'),'plaster',32,M=T(.55,-.45,0)); g.cyl(.55,-.45,.02,.57,.016,C('7cc8ec'),'water',n=32); g.box(.72,-.35,.03,.30,.24,.05,WHITE,'cloth',rz=20)
        for i in range(5):
            for j in range(9-i): t=(j+.5)/(9-i)*2*math.pi; r=.52*math.cos(i*.30); 
        ig=T(-.50,.55,0); g.lathe([(.62*math.cos(a),.62*math.sin(a)*1.05) for a in np.linspace(0,1.50,9)],C('eaf4ff'),'cloth',30,M=ig)
        for i in range(1,5): a=i*.30; g.tube([(-.50+.625*math.cos(a)*math.cos(t),.55+.625*math.cos(a)*math.sin(t),.66*math.sin(a)) for t in np.linspace(0,6.28,33)],.010,.010,C('b4d0ea'),'flat',n=4)
        for i in range(4):
            for j in range(9): t=j*.698+i*.35; a0=i*.30;a1=a0+.30; g.tube([(-.50+.625*math.cos(a)*math.cos(t),.55+.625*math.cos(a)*math.sin(t),.66*math.sin(a)) for a in(a0,(a0+a1)/2,a1)],.010,.010,C('b4d0ea'),'flat',n=4)
        with g.at(-.42,-.02,0): g.lathe([(.30*math.cos(a),.30*math.sin(a)) for a in np.linspace(0,1.5,7)],C('f6faff'),'cloth',22,M=Sc(1,.85,1.25)); g.ball(0,-.20,.13,.17,.10,.19,col=C('4a6a94'),kind='flat',n=14)
        for x,y,r in((1.1,1.0,.24),(1.2,.55,.16),(-1.2,-.4,.18),(-.6,-1.15,.16),(1.15,-1.2,.14)): g.ball(x,y,0,r,r*.9,r*.55,col=C('f8fbff'),kind='cloth',n=13)
        g.cyl(-1.12,-1.05,0,.03,.62,WOOD); g.box(-1.12,-1.08,.42,.40,.04,.18,WOODL); g.tube([(-1.24,-1.11,.51),(-1.02,-1.11,.51)],.018,.018,C('5a9ad8'),'flat'); 
        for a,b in(((-s,s,0),(s,s,0)),((-s,-s,0),(-s,s,0))): railfence(g,a,b,.36,C('b8d0e4'))
    for i in range(12): flower(g,(rv(g,-1.3,1.3),rv(g,-1.35,-1.15),.04),.03,WHITE,5) if k!='robbe' else grass(g,rv(g,-1.3,1.3),[1.25,-1.3][i%2],0,.24,7,C('b8c070'))
    g.build()
# ---------------------------------------------------------------- Dekorationen
from land import place,Proto
from decos import mush,ground
import people
@de5('postfahrrad')
def _(g):
    y0=C('ffc21e'); 
    for x in(-.34,.34):
        g.tube([(x+.21*math.cos(t),0,.22+.21*math.sin(t)) for t in np.linspace(0,6.283,29)],.022,.022,C('3a3440'),'skin',n=8); [g.tube([(x,0,.22),(x+.20*math.cos(t),0,.22+.20*math.sin(t))],.005,.005,C('d8dce4'),'metal',n=4) for t in np.linspace(0,6.283,10)]; g.ball(x,0,.22,.032,col=C('d8dce4'),kind='metal',n=9)
    for a,b in(((-.34,.22),(-.12,.50)),((-.12,.50),(.24,.52)),((-.34,.22),(-.04,.20)),((-.04,.20),(-.12,.56)),((-.04,.20),(.24,.50)),((.34,.22),(.22,.64))): g.tube([(a[0],0,a[1]),(b[0],0,b[1])],.022,.022,y0,'wood',n=8)
    g.ball(-.13,0,.60,.10,.065,.035,col=WOODD,kind='skin',n=12); g.tube([(.22,0,.64),(.20,-.02,.70)],.016,.016,C('d8dce4'),'metal'); g.tube([(.10,-.17,.70),(.20,-.06,.72),(.20,.06,.72),(.10,.17,.70)],.014,.014,C('d8dce4'),'metal'); [g.ball(.09,q*.18,.70,.024,.045,.024,col=WOODD,n=8) for q in(-1,1)]
    g.box(.40,0,.52,.22,.30,.18,C('d8a860'),'straw'); [g.box(.40+rv(g,-.05,.05),rv(g,-.08,.08),.64,.14,.10,.10+.02*k,[WHITE,C('ffe0e8'),C('e0f0ff'),CREAM][k],'cloth',ry=rv(g,-16,16)) for k in range(4)]; heart3(g,(.40,-.155,.62),.045,BERRY)
    g.box(-.40,0,.44,.30,.22,.03,y0,'wood'); 
    for q in(-1,1): g.box(-.40,q*.13,.20,.26,.08,.24,C('4f86d0'),'cloth'); g.box(-.40,q*.175,.30,.10,.01,.07,WHITE,'cloth')
    g.beam((-.04,.02,.20),(.06,.20,.0),.02,IRON); flowersline(g,(-.45,-.26,0),(.45,-.26,0),7)
@de5('anker')
def _(g):
    c=C('5a7a9c'); g.push(T(0,.04,0)@R(0,14,0)); g.tube([(0,0,.10),(0,0,.86)],.055,.045,c,'metal',n=12); g.tube([(.0+.10*math.cos(t),0,.95+.10*math.sin(t)) for t in np.linspace(0,6.283,17)],.026,.026,c,'metal'); g.tube([(-.24,0,.74),(.24,0,.74)],.038,.038,WOOD); [g.ball(q*.25,0,.74,.05,col=HONEY,kind='metal',n=10) for q in(-1,1)]
    g.tube([(.36*math.sin(t),0,.42-.34*math.cos(t)) for t in np.linspace(-1.45,1.45,15)],.050,.050,c,'metal',n=10); [g.leaf((q*.36,0,.34),(q*.15,0,1),.24,.20,c,up=(0,-1,0),bend=0,shape=[1,.8,.5,.05],kind='metal') for q in(-1,1)]; g.pop()
    g.tube([(.05*math.cos(t*2.2)+.02*math.sin(t),-.06-.02*math.cos(t*2.2),.20+.085*t) for t in np.linspace(0,7,40)],.022,.022,C('e2c98a'),'straw',n=7); g.tube([(.3*math.cos(t)*(1-.05*t),-.24+.13*math.sin(t),.03+.004*t) for t in np.linspace(0,11,46)],.024,.024,C('e2c98a'),'straw',n=7)
    [rock(g,x,y,-.02,s,STONEL) for x,y,s in((-.30,.12,.13),(.36,.10,.11),(.02,.22,.12))]; muschel3(g,-.32,-.22,.02,.10,C('ffc0cc'),WHITE,-20,-40); star3(g,(.36,-.26,.04),.07,C('ffb04a'),'fruit')
@de5('sandburg')
def _(g):
    s=C('efd08a'); g.lathe([(.52,0),(.46,.06),(.40,.10),(.01,.11)],s,'soil',30); g.lathe([(.26,.08),(.24,.40),(.27,.42),(.27,.48),(.001,.48)],s,'plaster',24)
    for t in np.linspace(0,6.28,9,endpoint=False): g.box(.25*math.cos(t),.25*math.sin(t),.46,.07,.07,.07,s,'plaster',rz=math.degrees(t))
    for x,y,h in((-.33,-.12,.30),(.33,-.14,.34),(.02,-.36,.22),(.30,.24,.38),(-.28,.26,.36)): g.lathe([(.12,.04),(.105,h),(.125,h+.02),(.125,h+.05),(.001,h+.05)],s,'plaster',18,M=T(x,y,0)); g.lathe([(.115,h+.05),(.002,h+.24)],dark(s,.08),'plaster',18,M=T(x,y,0))
    g.lathe([(.20,.48),(.002,.80)],dark(s,.08),'plaster',22); g.cyl(0,0,.78,.010,.24,WOODL,n=6); g.leaf((.0,0,.96),(1,-.4,0),.20,.13,BERRY,up=(0,-1,.2),bend=.1,kind='cloth',shape=[1,.8,.4,.05]); g.ball(-.02,-.245,.20,.07,.03,.11,col=C('6a4a30'),kind='flat',n=12)
    for x,y,z,c in((-.33,-.245,.18,'ffc0cc'),(.33,-.265,.20,'ffd9a0'),(.10,-.24,.33,'ffc0cc')): muschel3(g,x,y,z,.055,C(c),WHITE,0,-6)
    g.lathe([(.075,0),(.10,.14),(.095,.14)],C('4f9ad8'),'fruit',18,M=T(-.44,-.34,0)@R(0,0,0)); g.tube([(-.44+.10*math.cos(t),-.34,.14+.11*math.sin(t)) for t in np.linspace(0,3.14,9)],.008,.008,WHITE,'metal'); g.tube([(.44,-.30,.02),(.30,-.42,.03)],.016,.016,BERRY); g.ball(.47,-.27,.02,.055,.075,.015,col=BERRY,kind='fruit',rot=(0,0,-45),n=10)
@de5('wetterhahn')
def _(g):
    [rock(g,.17*math.cos(t),.17*math.sin(t),-.02,.09,STONEL) for t in np.linspace(0,6.28,8,endpoint=False)]; g.cyl(0,0,0,.035,.92,WOOD); g.cyl(0,0,.90,.012,.34,IRON,'metal',n=8); g.ball(0,0,.93,.045,col=HONEY,kind='metal',n=10)
    g.tube([(-.26,0,1.04),(.26,0,1.04)],.012,.012,IRON,'metal'); g.tube([(0,-.26,1.04),(0,.26,1.04)],.012,.012,IRON,'metal'); [g.ball(x,y,1.04,.030,col=c,kind='metal',n=8) for x,y,c in((-.27,0,BERRY),(.27,0,HONEY),(0,-.27,C('5a9ad8')),(0,.27,LEAFL))]
    g.push(T(0,0,1.32)@R(0,0,20)); c=C('f0a93a'); g.ball(0,0,0,.15,.05,.11,col=c,kind='metal',n=14); g.ball(.13,0,.12,.065,.045,.07,col=c,kind='metal',n=12); g.tube([(.08,0,.02),(.13,0,.12)],.07,.05,c,'metal',n=10); g.lathe([(.022,0),(.001,.07)],C('e8702a'),'metal',8,M=T(.19,0,.12)@R(0,90,0)); [g.ball(.10+.035*k,0,.195-.010*k,.022,.02,.034,col=BERRY,kind='metal',n=7) for k in range(3)]; g.ball(.17,0,.06,.018,.018,.03,col=BERRY,kind='metal',n=7); g.ball(.155,-.042,.135,.012,col=EYE,kind='eye',n=7)
    for k in range(5): g.leaf((-.10,0,.02),(-.9+.12*k,0,.15+.24*k),.27,.08,[C('f0a93a'),BERRY,C('5a9ad8'),LEAFL,C('f0a93a')][k],up=(0,-1,0),bend=.4,kind='metal')
    g.pop(); flowersline(g,(-.30,-.24,0),(.30,-.24,0),7)
@de5('muschelbrunnen')
def _(g):
    g.lathe([(.82,0),(.84,.10),(.80,.22),(.72,.22),(.70,.14)],STONEL,'stone',40); g.cyl(0,0,.14,.71,.02,C('6fcbe8'),'water',n=40); [rock(g,.84*math.cos(t),.84*math.sin(t),-.03,.09,STONE) for t in np.linspace(0,6.28,16,endpoint=False)]
    g.lathe([(.18,.14),(.10,.24),(.09,.44),(.16,.50)],STONEL,'stone',20); muschel3(g,0,.12,.46,.52,C('ffc4d0'),C('fff2ec'),0,-6); muschel3(g,0,-.02,.50,.42,C('ffd8dc'),C('fffaf6'),0,-78); g.ball(0,-.16,.66,.115,col=C('fffaf4'),kind='metal',n=20)
    for t in(-2.4,-1.9,-1.4,-.8): 
        P=[(.18*math.cos(t)*k,-.16+.22*math.sin(t)*k,.58+.10*math.sin(k*1.4)-.15*max(0,k-1)**2*2) for k in(1,1.4,1.8,2.2,2.5)]; g.tube(P,.020,.014,C('bfeafa'),'water',n=7)
    for x,y in((-.42,-.30),(.40,-.36),(.52,.16)): lilypad=decos.lilypad(g,x,y,.165,.11,True)
    for x,y,c,s in((-.62,-.66,'ffd9a0',.14),(.70,-.56,'ffc0cc',.12)): muschel3(g,x,y,.02,s,C(c),WHITE,rv(g,-30,30),-35)
@de5('riesenbuch')
def _(g):
    g.push(T(0,.06,.06)@R(24,0,0)); g.box(-.27,0,0,.54,.70,.05,C('b0486a'),'cloth',ry=8); g.box(.27,0,0,.54,.70,.05,C('b0486a'),'cloth',ry=-8)
    for q in(-1,1):
        for k in range(4): g.box(q*(.245-.006*k),0,.05+.028*k,.47-.014*k,.62,.028,C('fff6de') if k%2 else C('f4e6c4'),'cloth',ry=-q*8)
        for k in range(5): g.box(q*.25,.20-.075*k,.170,.32-.05*(k%2),.014,.004,C('b09a80'),'flat',ry=-q*8) if q==1 else None
    g.push(T(-.25,.02,.175)@R(0,8,0)); g.box(0,.0,0,.34,.42,.004,C('bfe4f4'),'flat'); g.ball(.0,-.10,.006,.16,.10,.008,col=LEAFL,kind='flat',n=12); g.lathe([(.06,0),(.06,.008)],BERRY,'flat',12,M=T(-.02,.02,.004)); g.ball(.10,.14,.006,.035,.035,.006,col=HONEY,kind='flat',n=10); g.pop(); g.leaf((.02,-.33,.06),(.1,-1,-.2),.24,.06,HONEY,kind='cloth',bend=.2); g.pop()
    for x,z,s in((-.30,.62,.05),(.06,.78,.065),(.34,.60,.045)): star3(g,(x,-.12,z),s,C('ffe98a'),'glow')
    mush(g,-.42,-.32,.15,BERRY); mush(g,.44,-.30,.11,C('6ad0d8')); [grass(g,rv(g,-.45,.45),[-.36,.38][i%2],0,.13,6) for i in range(8)]
@de5('feenhaus')
def _(g):
    g.lathe([(.27,0),(.24,.10),(.22,.34),(.25,.46)],C('fff2dc'),'plaster',28); c=C('e86aa8')
    g.lathe([(.50,.44),(.52,.50),(.44,.66),(.26,.80),(.08,.86),(.001,.87)],c,'fruit',34); g.lathe([(.50,.44),(.24,.42)],C('ffe4d0'),'skin',30)
    for t,e in((-2.7,.35),(-2.0,.75),(-1.45,.28),(-.8,.62),(-.25,.30),(.5,.7),(-1.5,1.15)): r=.47*math.cos(e); g.ball(r*math.cos(t),r*math.sin(t),.52+.33*math.sin(e),.060,.060,.030,col=WHITE,kind='skin',n=10)
    door(g,-.02,-.235,.0,.20,.32,'l',C('8f62d0')); window(g,.16,-.185,.18,.10,.10,'l',box=False,lit=ok); chimney(g,.22,.10,.72,.22,.09,C('c9a0e0')); [g.ball(.24+.03*k,.10,1.0+.07*k,.035+.01*k,col=WHITE,kind='cloth',n=8) for k in range(3)]
    for q in(-1,1): g.leaf((0,.22,.55),(q,.3,.7),.46,.28,C('e4f4ff'),up=(0,-1,.2),bend=-.1,kind='glass',shape=[.3,.9,1.1,.8]); g.leaf((0,.22,.45),(q,.3,-.15),.30,.20,C('f0e4ff'),up=(0,-1,.2),bend=-.1,kind='glass',shape=[.3,.9,1.1,.8])
    [rock(g,-.02+.05*(i%2),-.36-.09*i,-.03,.06,STONEL,.3) for i in range(2)]; mush(g,.40,-.28,.12,C('6ad0d8')); mush(g,-.42,-.20,.10,C('ffc23a')); flowersline(g,(-.36,-.34,0),(-.12,-.40,0),4); flowersline(g,(.14,-.40,0),(.34,-.38,0),4)
@de5('spieluhr')
def _(g):
    g.lathe([(.38,0),(.40,.03),(.40,.24),(.36,.28),(.001,.28)],C('8f62d0'),'wood',34); [g.lathe([(r,z),(r+.012,z+.015),(r,z+.03)],HONEY,'metal',34,cap=False) for r,z in((.402,.03),(.402,.21))]; [heart3(g,(.41*math.sin(t),-.41*math.cos(t),.13),.045,C('ffb8cc')) for t in(-.7,0,.7)]
    g.tube([(.40,.0,.13),(.50,-.02,.13),(.52,-.02,.22)],.016,.016,HONEY,'metal'); g.ball(.52,-.02,.25,.03,col=BERRY,n=9); g.cyl(0,0,.28,.30,.02,C('ffe4f0'),'fruit',n=30)
    g.push(T(0,0,.30)); g.lathe([(.012,0),(.012,.16)],C('ffe0cc'),'skin',8); g.lathe([(.19,.17),(.17,.19),(.05,.24)],C('ff9ac0'),'cloth',26); [g.leaf((0,0,.22),(math.cos(t),math.sin(t),-.12),.21,.10,C('ffd0e2'),kind='cloth',bend=.1) for t in np.linspace(0,6.28,13)]; g.lathe([(.045,.22),(.040,.32),(.018,.35)],C('ff9ac0'),'cloth',14); g.ball(0,-.005,.42,.070,col=C('ffe0cc'),kind='skin',n=14); g.ball(0,.018,.445,.076,.070,.060,col=C('b8702c'),kind='hair',n=12); g.ball(0,.02,.525,.032,col=C('b8702c'),kind='hair',n=9)
    [g.tube([(q*.04,0,.31),(q*.11,-.02,.42),(q*.03,-.01,.55)],.012,.009,C('ffe0cc'),'skin',n=6) for q in(-1,1)]; [g.ball(q*.026,-.066,.425,.009,col=EYE,kind='eye',n=6) for q in(-1,1)]; [cheek(g,q*.042,-.054,.400,.011) for q in(-1,1)]; g.pop()
    for t,h in((-2.5,.86),(-.5,.80),(.9,.92)): x,y=.42*math.cos(t),.30*math.sin(t); g.ball(x,y,h,.035,.02,.026,col=C('5a4ab0'),kind='fruit',n=8); g.tube([(x+.03,y,h),(x+.03,y,h+.13),(x+.075,y,h+.10)],.009,.009,C('5a4ab0'),'fruit',n=5)
@de5('regenbogen')
def _(g):
    for i,c in enumerate(RB):
        r=.86-.068*i; g.tube([(r*math.cos(t),0,.10+r*1.05*math.sin(t)) for t in np.linspace(0,math.pi,33)],.037,.037,c,'fruit',n=9)
    for q in(-1,1): wool(g,(q*.70,-.02,.12),(.27,.20,.13),46,.080,WHITE)
    for x,z,s in((-.30,.42,.06),(.26,.50,.05),(.02,.30,.045)): star3(g,(x,-.05,z),s,C('ffe98a'),'glow')
    [F_FLOW(g,(rv(g,-.95,.95),rv(g,-.42,-.26),0),.8) for _ in range(14)]; g.lathe([(.10,0),(.14,.05),(.13,.14),(.10,.16)],C('3a3440'),'metal',18,M=T(.70,-.36,0)); [g.ball(.70+rv(g,-.07,.07),-.36+rv(g,-.07,.07),.17,.03,col=HONEY,kind='metal',n=7) for _ in range(12)]
@de5('riesenrad')
def _(g):
    y0=.0; Z0=.98;R_=.74
    for q in(-1,1):
        for s in(-1,1): g.beam((s*.52,q*.16,0),(0,q*.14,Z0),.050,WHITE)
        g.tube([(R_*math.cos(t),q*.10,Z0+R_*math.sin(t)) for t in np.linspace(0,6.283,41)],.022,.022,BERRY,'metal',n=8); g.tube([(R_*.55*math.cos(t),q*.10,Z0+R_*.55*math.sin(t)) for t in np.linspace(0,6.283,33)],.012,.012,HONEY,'metal',n=6)
        for k in range(8): t=k*math.pi/4+.2; g.tube([(0,q*.10,Z0),(R_*math.cos(t),q*.10,Z0+R_*math.sin(t))],.013,.013,WHITE,'metal',n=6)
        for k in range(24): t=k*math.pi/12; g.ball(R_*math.cos(t),q*.13,Z0+R_*math.sin(t),.022,col=C('ffe58a'),kind='glow',n=6)
    star3(g,(0,-.17,Z0),.13,HONEY,'glow')
    for k in range(8):
        t=k*math.pi/4+.2; x,z=R_*math.cos(t),Z0+R_*math.sin(t); c=(RB+[C('ff9ad0'),C('6ad0c8')])[k]; g.lathe([(.05,-.20),(.095,-.17),(.105,-.09),(.10,-.09)],c,'fruit',16,M=T(x,0,z)); g.lathe([(.115,-.005),(.02,.05)],c,'cloth',16,M=T(x,0,z)); [g.cyl(x+.085*math.cos(a),.085*math.sin(a),z-.10,.007,.10,WHITE,'metal',n=5) for a in(.8,2.4,3.9,5.5)]
    g.box(0,0,0,1.30,.60,.06,WOODL); g.box(.0,-.36,.0,.34,.14,.05,WOOD); stripes=[g.box(-.62+.0*k,-.24+.12*k,.06,.05,.05,.34,[BERRY,WHITE][k%2]) for k in range(1)]; flowersline(g,(-.60,-.38,0),(-.26,-.38,0),5); flowersline(g,(.26,-.38,0),(.60,-.38,0),5)
def heikestatue():
    g=G(88); g.lathe([(.42,0),(.44,.05),(.40,.08),(.34,.10),(.32,.30),(.38,.33),(.38,.38),(.001,.38)],STONEL,'stone',8,smooth=False); g.box(0,-.325,.13,.26,.02,.12,HONEY,'metal'); heart3(g,(0,-.345,.19),.040,BERRY); flowersline(g,(-.40,-.38,0),(.40,-.38,0),9); [F_FLOW(g,(.46*math.cos(t),.40*math.sin(t),0),.7) for t in np.linspace(-.3,3.4,8)]; g.build()
    place(lambda:people.person(people.LOOK['heike_hut'],dict(arms=((8,12),(160,30)),mouth='lach'),yaw=30),0,0,.38,.72)
    for m in bpy.data.objects:
        if m.type=='MESH' and m.matrix_world.translation.z>.3:
            a=m.data.attributes.get('Col')
            if a: n=len(a.data); q=np.zeros(n*4,np.float32); a.data.foreach_get('color',q); q=q.reshape(-1,4); l=(q[:,:3]@np.array([.3,.55,.15]))[:,None]; q[:,:3]=np.array(C('f0c050'))[None]*(.62+.62*np.clip(l,0,1)**.55); a.data.foreach_set('color',q.astype(np.float32).ravel())
decos.D['heikestatue']=heikestatue; ND5.append('heikestatue')
@de5('maibaum')
def _(g):
    g.cyl(0,0,0,.042,1.75,WHITE,n=14); g.tube([(.046*math.cos(t*2.4),.046*math.sin(t*2.4),.05+t*.17) for t in np.linspace(0,9.6,90)],.013,.013,C('5a9ad8'),'cloth',n=5)
    for z,r in((1.36,.27),(1.12,.17)):
        for k in range(46): t=k*.1366*1; g.leaf((r*math.cos(t),r*math.sin(t),z+rv(g,-.02,.02)),(rv(g,-1,1),rv(g,-1,1),rv(g,-.5,1)),.09,.05,LEAF)
        [flower(g,(r*1.06*math.cos(t),r*1.06*math.sin(t),z+.02),.042,c,5,up=(math.cos(t),math.sin(t),.5)) for t,c in zip(np.linspace(0,6.28,11),[PINK,WHITE,HONEY]*4)]; [g.tube([(r*math.cos(t),r*math.sin(t),z),(0,0,z+.18)],.008,.008,BERRY,'cloth',n=4) for t in(.4,2.0,3.5,5.1)]
    for k in range(8): t=k*.785; c=RB[k%6]; P=[((.27+.05*math.sin(u*3+k)+.05*u)*math.cos(t+.10*u),(.27+.05*u)*math.sin(t+.10*u),1.34-.78*u) for u in np.linspace(0,1,7)]; g.tube(P,.017,.012,c,'cloth',n=5)
    tree(g,.0001,.0001,LEAF,1,n=1) if 0 else None; leaves(g,(0,0,1.86),(.13,.13,.17),120,C('6cb850'),.10,.06); g.ball(0,0,1.74,.05,col=HONEY,kind='metal',n=9); [rock(g,.16*math.cos(t),.16*math.sin(t),-.02,.08,STONEL) for t in np.linspace(0,6.28,8)]; [F_FLOW(g,(.32*math.cos(t),.30*math.sin(t),0),.8) for t in np.linspace(0,6.28,12)]
@de5('muttertagsherz')
def _(g):
    g.push(R(0,0,40)); g.lathe([(.24,0),(.28,.16),(.30,.20),(.26,.20)],WHITE,'fruit',26); heart3(g,(0,-.285,.11),.055,BERRY)
    n=30
    for i in range(n):
        t=i/n*2*math.pi; x=16*math.sin(t)**3/17; z=(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/17; p=(x*.42,-.02,.70+z*.42); rose3(g,p,.070,[C('ee3a58'),C('ff8fa8'),C('fff0f2')][i%3],C('ffd9e2'),up=(x*.35,-1,.35)); [g.leaf(p,(x+rv(g,-.8,.8),rv(g,-.2,.5),z+rv(g,-.8,.8)),.13,.075,LEAF) for _ in range(3)]
    g.tube([(0,0,.18),(0,0,.36)],.022,.022,LEAF,'leaf'); [g.leaf((0,-.02,.22),(q,-.3,.5),.24,.12,LEAF) for q in(-1,1)]; g.pop(); [heart3(g,(x,-.30,z),s,C('ff7a94'),'glow') for x,z,s in((-.46,1.0,.045),(.50,.92,.04),(.44,.30,.035))]
@de5('adventskranz')
def _(g):
    g.lathe([(.44,0),(.46,.04),(.42,.24),(.30,.26)],WOODL,'wood',26); g.lathe([(.47,.24),(.50,.26),(.47,.29),(.001,.29)],WHITE,'cloth',30)
    for i in range(520): t=rv(g,0,6.283);u=rv(g,0,6.283); p=((.32+.085*math.cos(u))*math.cos(t),(.32+.085*math.cos(u))*math.sin(t),.36+.075*math.sin(u)); g.leaf(p,(math.cos(t+1.4)+rv(g,-.7,.7),math.sin(t+1.4)+rv(g,-.7,.7),.5*math.sin(u)+rv(g,-.2,.6)),.12,.022,mix(C('2f7a44'),C('5aa85a'),g.r.random()),bend=.1)
    for k in range(4):
        t=k*1.571+.6; x,y=.32*math.cos(t),.32*math.sin(t); g.cyl(x,y,.40,.068,.26-.02*k,BERRY,'cloth',n=18); g.tube([(x,y,.66-.02*k),(x,y,.70-.02*k)],.006,.006,WOODD,n=4); g.leaf((x,y,.68-.02*k),(0,0,1),.13,.07,C('ffc84a'),kind='glow',bend=0,shape=[.6,1,.7,.05]); g.lathe([(.075,.40),(.10,.42)],HONEY,'metal',16,M=T(x,y,0))
        for d in(.45,.8,1.1): a=t+d; g.ball(.37*math.cos(a),.37*math.sin(a),.42,.036,col=[C('e2323c'),HONEY,C('e2323c')][int(d*3)%3],kind='metal',n=9)
    for x,y in((-.10,-.40),(.18,-.37)): g.lathe([(.001,0),(.04,.02),(.045,.06),(.001,.12)],C('8a5a34'),'straw',10,M=T(x,y,.38))
@de5('geburtstagstorte')
def _(g):
    g.lathe([(.46,.30),(.48,.32),(.50,.14),(.52,.02)],C('ffd0de'),'cloth',30); g.cyl(0,0,.31,.47,.012,C('ffd0de'),'cloth',n=30); [g.ball(.505*math.cos(t),.505*math.sin(t),.05,.035,col=WHITE,kind='cloth',n=7) for t in np.linspace(0,6.28,22,endpoint=False)]
    for r,z,h,c in((.34,.325,.20,'fff6ec'),(.23,.525,.17,'ff9ab4'),(.13,.695,.13,'fff6ec')):
        g.lathe([(r,z),(r,z+h-.025),(r-.025,z+h),(.01,z+h)],C(c),'skin',32); m=int(r*40); [g.ball(r*math.cos(t),r*math.sin(t),z+.02,.028,col=C('fff0a8') if c!='fff6ec' else C('ff7a9a'),kind='skin',n=8) for t in np.linspace(0,6.28,m,endpoint=False)]
    [berry3(g,(.285*math.cos(t),.285*math.sin(t),.565),.045,BERRY,HONEY) for t in np.linspace(0,6.28,11,endpoint=False)]
    for k,(x,y,z) in enumerate(((0,0,.825),(-.07,.03,.82),(.07,.03,.82),(-.17,-.05,.695),(.17,-.05,.695),(-.09,-.16,.695),(.09,-.16,.695))): g.cyl(x,y,z,.014,.13,RB[k%6],'cloth',n=8); g.leaf((x,y,z+.13),(0,0,1),.075,.045,C('ffc84a'),kind='glow',bend=0,shape=[.6,1,.7,.05])
    for x,y,z,c in((-.52,.22,1.10,BERRY),(.54,.18,1.18,C('5ab8f5')),(.40,.34,1.36,HONEY)): g.ball(x,y,z,.12,.12,.15,col=c,kind='fruit',n=16); g.tube([(x,y,z-.15),(x*.95,y,z-.5),(x*.8,y,.1)],.005,.005,WHITE,'cloth',n=4)
    for x,y,s,c,b in((-.44,-.40,.20,C('8f62d0'),HONEY),(.46,-.36,.17,C('4fb079'),BERRY)): g.box(x,y,0,s,s,s*.9,c,'cloth'); g.box(x,y,-.001,s*1.02,s*.2,s*.915,b,'cloth'); g.box(x,y,-.001,s*.2,s*1.02,s*.915,b,'cloth'); [g.leaf((x,y,s*.9),(q,-.2,.7),s*.6,s*.35,b,kind='cloth',bend=.5) for q in(-1,1)]
@de5('nikolausstiefel')
def _(g):
    c=C('d8343f'); g.push(T(0,.05,0)@R(0,0,24)); g.lathe([(.15,.10),(.155,.30),(.17,.62),(.16,.62)],c,'cloth',24); g.ball(0,-.13,.12,.155,.26,.125,col=c,kind='cloth',n=18); g.lathe([(.16,0),(.165,.05),(.15,.06)],WOODD,'skin',20); g.ball(0,-.15,.025,.165,.265,.035,col=WOODD,kind='skin',n=16); wool(g,(0,0,.66),(.19,.19,.075),44,.055,WHITE); heart3(g,(0,-.165,.42),.05,HONEY)
    g.lathe([(.05,0),(.055,.30),(.05,.32)],C('fff0e0'),'fruit',12,M=T(-.06,-.02,.66)@R(0,-12,0)); [g.tube([(-.06-.02*k-.055*math.cos(t),-.02+.055*math.sin(t),.70+.075*k+.012*t) for t in np.linspace(0,6.28,10)],.012,.012,BERRY,'cloth',n=5) for k in range(4)]; herz=heart3(g,(.09,-.04,.84),.085,C('b8702c'),'skin',.03); g.ball(-.0,.08,.76,.075,col=C('e23a34'),kind='fruit',n=12); g.ball(.10,.06,.74,.07,col=C('f0912c'),kind='fruit',n=12); g.pop()
    for x,y,s,k in((-.36,-.24,.065,0),(.36,-.20,.065,0),(-.22,-.36,.05,1),(.18,-.40,.05,1),(.30,-.38,.045,1)): g.ball(x,y,s*.9,s,col=C('c98a4a') if k else C('e23a34'),kind='wood' if k else 'fruit',n=12)
    for x,y,r in((-.36,.14,.17),(.36,.12,.15),(0,.30,.18)): g.ball(x,y,0,r,r*.8,r*.45,col=C('f6faff'),kind='cloth',n=13)
# ---------------------------------------------------------------- Wahrzeichen
def fischerhaus(ok=True):
    'Fietes Haus auf Pfaehlen'
    g=G(91); 
    for x in(-.72,0,.72):
        for y in(-.60,.55): g.cyl(x,y,-.12,.065,.55,WOODD,n=10)
    for i in range(13): g.box(-.96+.16*i,-.12,.36,.15,1.62,.05,WOODL,jit=.12)
    g.push(T(0,.10,.41)); gable_house(g,0,0,1.45,1.05,.80,.70,C('9fd0e0') if ok else C('a8b4b4'),C('c8473c') if ok else C('8a6a5c'),beam=WHITE if ok else C('b8ab98'),size=.18,found=False); door(g,-.28,-.55,.0,.36,.60,'l',C('2f5a8a') if ok else C('6a5a4c')); window(g,.36,-.53,.32,.30,.32,'l',lit=ok); window(g,.74,0,.32,.36,.36,'r',lit=ok); g.pop()
    if not ok: [g.beam(a,b,.10,WOODL,h=.04) for a,b in(((.20,-.50,.86),(.56,-.50,1.12)),((.20,-.50,1.12),(.56,-.50,.86)),((-.55,-.62,1.36),(.05,-.60,1.42)),((.25,-.50,1.55),(.70,-.52,1.44)),((-.45,-.34,1.70),(-.10,-.32,1.72)))]; [grass(g,rv(g,-1.1,1.1),rv(g,-1.0,-.8),0,.5,9,C('9ab060')) for _ in range(9)]
    ring(g,.0,-.50,1.02,.14) if ok else None; [g.beam((-1.02+.12*0,-.92,.41),(-1.02,-.92,.72),.05,WHITE)]; [g.beam((x,-.90,.41),(x,-.90,.72),.045,WHITE) for x in((-1.0,-.62,.30,.68,1.0) if ok else (-1.0,.30))]; [g.tube([(a,-.90,.70),((a+b)/2,-.90,.62),(b,-.90,.70)],.018,.018,C('e2c98a'),'straw') for a,b in(((-1.0,-.62),(.30,.68),(.68,1.0)) if ok else ())]
    for i in range(3): g.box(-.16,-1.02-.15*i,.26-.12*i,.52,.17,.05,WOOD)
    for k in range(5 if ok else 0): x=.42+.12*k; g.push(T(x,-.88,.60)@R(0,90,0)@Sc(.30)); g.ball(0,0,0,.36,.10,.12,col=C('86a4cc'),kind='skin',n=10); g.pop()
    crate(g,.86,-1.12,0,.30,F_APPLE) if 0 else g.box(.90,-1.12,0,.32,.30,.24,WOODL); [muschel3(g,.90+rv(g,-.10,.10),-1.12+rv(g,-.08,.08),.25,.09,C(c),WHITE,rv(g,-60,60),-60) for c in('ffc0cc','ffd9a0','fff0ea','ffc0cc')]
    [rock(g,x,y,-.05,s,STONEL) for x,y,s in((-1.15,-.55,.20),(1.2,.0,.24),(-1.2,.35,.26),(1.05,.62,.2))]; [grass(g,rv(g,-1.2,1.2),rv(g,.7,.95),0,.34,9,C('b8c070')) for _ in range(9)]; g.build()
def feenbaum(ok=True):
    'der Geschichtenbaum: bluehender Baum mit Tuermchen und Lichtern'
    g=G(92); bark=C('b08ab0') if ok else C('9a8a92')
    g.lathe([(.70,0),(.52,.16),(.42,.55),(.38,1.1),(.34,1.55)],bark,'wood',26)
    for k in range(8): t=k*.785+.2; g.tube([(.34*math.cos(t),.34*math.sin(t),.50),(.60*math.cos(t),.60*math.sin(t),.12),(.95*math.cos(t),.95*math.sin(t),-.02)],.13,.04,dark(bark,.12) if k%2 else bark,'wood')
    for x,y,z,s in((0,0,2.45,.90),(.72,.15,2.05,.60),(-.70,.2,2.10,.62),(.05,-.60,2.05,.56),(0,.65,2.1,.58)): leaves(g,(x,y,z),(s,s,s*.74),int((1200 if ok else 300)*s),mix(C('f4a0cc'),C('d8b4f8'),g.r.random()) if ok else mix(C('b8a0b0'),C('a89ab8'),g.r.random()),.14,.085); [flower(g,(x+s*math.cos(t)*math.cos(e),y+s*math.sin(t)*math.cos(e),z+s*.74*math.sin(e)),.055,WHITE,5,up=(math.cos(t),math.sin(t),math.sin(e)+.2)) for t,e in((rv(g,-2.9,1.4),rv(g,-.2,1.3)) for _ in range(int((26 if ok else 2)*s)))]
    if not ok: [g.tube([(0,0,1.3),(.45*math.cos(t),.45*math.sin(t),2.0),(1.05*math.cos(t),1.05*math.sin(t),2.35+.3*math.sin(t*3))],.10,.02,bark,'wood') for t in(.3,1.2,2.2,3.1,4.0,5.0,5.8)]
    door(g,-.02,-.47,.0,.32,.54,'l',C('8f62d0'))
    for t,z in((-1.05,.80),(-2.2,1.05)):
        with g.at(0,0,0,rz=math.degrees(t)+90): window(g,0,-.42,z,.18,.22,'l',box=False,lit=True)
    for x,y,z in((-.70,-.55,1.55),(.55,-.70,1.45),(.95,-.05,1.50),(-1.05,.0,1.62)) if ok else (): g.tube([(x,y,z+.35),(x,y,z+.08)],.006,.006,HONEY,'metal',n=4); g.ball(x,y,z,.075,.075,.09,col=C('ffe58a'),kind='glow',n=11); g.lathe([(.055,.07),(.02,.11)],HONEY,'metal',10,M=T(x,y,z))
    for x,y,s,c in((.85,-.62,.24,C('f08ade')),(1.08,-.32,.15,C('6ad0d8')),(-.92,-.50,.20,C('b8a0f8')),(-.70,-.80,.12,C('ffc23a'))): mush(g,x,y,s,c)
    [rock(g,-.03+.06*(i%2),-.80-.2*i,-.03,.11,STONEL,.3) for i in range(3)]; flowersline(g,(.22,-.74,0),(.62,-.76,0),6,(WHITE,LAV,PINK)) if ok else [grass(g,rv(g,-1.,1.),rv(g,-.9,-.6),0,.45,9,C('8fb08a')) for _ in range(9)]; g.build()
def register(job):
    for c in NEU5:
        for s in range(4): job(f'crop_{c}_{s}',lambda c=c,s=s:plants.crop(c,s).build(),ppu=150,shadow=False,rect=(-.86,-.44,.86,1.02 if s>1 else .56),spp=28)
    def mk(n):
        def f(): g=G(sum(map(ord,n))); g.push(R(0,0,45)); items.I[n](g); g.pop(); g.build()
        return f
    for n in NI5: job('item_'+n,mk(n),ppu=190,spp=40,shadow=False,pad=.02)
    for t in('herzapfelbaum','olivenbaum','zuckerwattebaum'):
        for r in(0,1): job(f'tree_{t}_{r}',lambda t=t,r=r:decos.treejob(t,r),ppu=150,spp=36)
    for d in ND5: job('deco_'+d,decos.D[d],ppu=150,spp=36)
    for a in('robbe','pinguin'):
        for f in range(5): job(f'ani_{a}_{f}',lambda a=a,f=f:ANI[a](f),ppu=190,spp=32)
        job('st_'+a,lambda a=a:pen5(a),ppu=128,spp=40)
    job('bld_fischerhaus',fischerhaus,**B); job('bld_feenbaum',feenbaum,**B); job('bld_fischerhaus_alt',lambda:fischerhaus(False),**B); job('bld_feenbaum_alt',lambda:feenbaum(False),**B)
