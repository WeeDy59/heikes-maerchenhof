# Neujahr: Gluecksschweinchen, Feuerwerkskiste, Gluecksklee im Topf
from neu3 import *
from animals import schwein
from land import place
import decos
def klee4(g,x,y,z,k,c=C('4fb846')):
    for t in(.785,2.356,3.927,5.498):
        for q in(-1,1): u=t+q*.21; g.leaf((x,y,z),(math.cos(u)*.95,math.sin(u)*.55-.22,math.sin(u)*.55+.22),.32*k,.165*k,mix(c,WHITE,.10*(q+1)),up=(-.2,-1,.9),bend=0,shape=[.25,.9,1.1,.7])
    g.ball(x-.005*k,y-.05*k,z+.03*k,.035*k,col=C('eaffc0'),n=8)
def gluecksschwein():
    g=G(71); gold=C('f2bf3a')
    g.lathe([(.44,0),(.47,.03),(.47,.10),(.43,.13)],C('c23b48'),'cloth',34); g.lathe([(.40,.13),(.41,.16),(.40,.20),(.36,.21)],gold,'metal',34)
    for i in range(22): t=i*.2856; g.ball(.47*math.cos(t),.47*math.sin(t),.065,.022,col=gold,kind='metal',n=7)
    for x,y,k,h in((-.40,-.40,.62,.20),(.46,-.34,.70,.26),(.34,-.50,.50,.14)): g.tube([(x,y,0),(x,y,h)],.012,.010,LEAF,'leaf'); klee4(g,x,y,h,k)
    for x,y in((-.10,-.56),(.06,-.60),(.60,-.10)): g.lathe([(.070,0),(.074,.012),(.066,.026)],gold,'metal',18,M=T(x,y,0)); 
    g.build(); place(lambda:schwein(0),0,.02,.21,1.12,14)
    # Zylinder und Halsband (Kopf sitzt bei y=-.27 z=.36 des Schweins)
    g=G(72); g.push(T(0,.02,.21)@R(0,0,14)@Sc(1.12)); M=T(.015,-.245,.505)@R(-8,8,0); bl=C('3a3340')
    g.lathe([(.105,0),(.108,.012),(.066,.016)],bl,'cloth',24,M=M); g.lathe([(.064,.012),(.060,.07),(.068,.125),(.001,.128)],bl,'cloth',24,M=M); g.lathe([(.0665,.018),(.0655,.040)],C('d8343f'),'cloth',24,M=M)
    g.tube([(-.10,-.20,.255),(0,-.275,.225),(.10,-.20,.255)],.018,.018,C('d8343f'),'cloth'); g.ball(0,-.30,.205,.030,col=gold,kind='metal',n=10); g.pop(); g.build()
def rakete(g,x,y,z,h,c,c2,lean=0):
    M=T(x,y,z)@R(lean*.6,lean,0); g.tube([(x,y,z-.05),tuple(np.array(M@Vector((0,0,.05,1)))[:3]) if 0 else (x,y,z+.02)],.010,.010,WOODL,n=5)
    g.lathe([(.012,-.02),(.012,.12)],WOODL,'wood',6,M=M); g.lathe([(.052,.10),(.054,.12),(.054,.12+h),(.050,.13+h)],c,'cloth',16,M=M); g.lathe([(.0555,.14),(.0555,.18)],c2,'cloth',16,M=M); g.lathe([(.0555,.05+h),(.0555,.09+h)],c2,'cloth',16,M=M); g.lathe([(.078,.12+h),(.001,.27+h)],c2,'cloth',16,M=M)
def feuerwerkskiste():
    g=G(73); a,b=.36,.27
    for i in range(4):
        z=.03+i*.082
        for q in(-1,1): g.box(0,q*b,z,2*a,.035,.072,WOODL if i%2 else WOOD); g.box(q*a,0,z,.035,2*b,.072,WOODL if i%2 else WOOD)
    for x in(-a,a):
        for y in(-b,b): g.box(x,y,0,.06,.06,.37,WOODD)
    g.box(0,0,.20,2*a-.05,2*b-.05,.02,C('e8bf55')); [g.leaf((rv(g,-.3,.3),rv(g,-.2,.2),.22),(rv(g,-1,1),rv(g,-1,1),.8),.14,.02,C('f0d078')) for _ in range(70)]
    cs=[(C('e2323c'),HONEY),(C('4f7fd8'),WHITE),(C('8f62d0'),C('ffc3d8')),(C('45a85a'),HONEY),(C('f08a2a'),WHITE),(C('e85a92'),C('fff0a0'))]
    for i,(x,y) in enumerate(((-.22,.12),(.02,.14),(.24,.12),(-.20,-.09),(.03,-.10),(.23,-.08))): rakete(g,x,y,.24,.17+.05*(i%3),*cs[i],lean=(x*22))
    star3(g,(-.02,-b-.035,.20),.085,HONEY,'glow')
    for i,(x,y) in enumerate(((.52,-.18),(.46,-.36),(-.12,-.44))): g.lathe([(.035,0),(.036,.10),(.001,.105)],[C('e2323c'),C('4f7fd8'),HONEY][i],'cloth',12,M=T(x,y,0)); g.tube([(x,y,.10),(x+.02,y-.01,.15),(x+.01,y,.18)],.005,.004,WOODD,n=4); star3(g,(x+.01,y,.195),.028,C('ffe58a'),'glow')
    g.build()
def glueckskleetopf():
    g=G(74); g.lathe([(.17,0),(.24,.27),(.27,.28),(.27,.35),(.24,.355),(.22,.31),(.001,.31)],C('d9743f'),'plaster',28); g.lathe([(.205,.10),(.222,.18)],C('fff0d8'),'plaster',28)
    for i in range(16): t=i*2.4;r=.05+.018*i; x,y=r*math.cos(t)*.95,r*math.sin(t)*.95; h=rv(g,.50,.72)-r*.35; g.tube([(x*.4,y*.4,.30),(x*.8,y*.8,h*.8),(x,y,h)],.010,.008,C('6fae48'),'leaf',n=5); klee4(g,x,y,h,rv(g,.50,.68),mix(C('4fb846'),C('8fd45a'),g.r.random()*.6))
    M=T(.17,-.24,.40); g.ball(.10,-.255,.335,.050,.045,.036,col=C('e2323c'),kind='skin',n=12); g.ball(.075,-.29,.335,.026,col=EYE,n=8); [g.ball(.10+dx,-.255+dy,.362,.010,col=EYE,n=6) for dx,dy in((.02,-.015),(-.012,.015),(.025,.02))]; g.build()
def register(job):
    for n,f in(('gluecksschwein',gluecksschwein),('feuerwerkskiste',feuerwerkskiste),('glueckskleetopf',glueckskleetopf)): job('deco_'+n,f,ppu=150,spp=36)
