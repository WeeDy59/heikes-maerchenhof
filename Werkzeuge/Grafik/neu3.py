# Dritte Erweiterung: Wahrzeichen der vier neuen Gebiete und die Fundstellen in der Wildnis
from neu2 import *
from buildings import *
from decos import mush,stem
from arch import *
C=rgb;B=dict(ppu=128,spp=48)
def sonnenblume(g,x,y,h,s=.17):
    g.tube([(x,y,0),(x+.02,y,h)],.022,.017,LEAF,'leaf',n=6)
    for u in(.3,.5,.7): t=rv(g,0,6.28); g.leaf((x,y,h*u),(math.cos(t),math.sin(t),.25),.22,.13,LEAF,bend=.4)
    flower(g,(x+.02,y-.04,h),s,C('ffc31e'),14,up=(-.5,-.7,.5)); g.ball(x+.02-.014,y-.04-.020,h+.012,s*.36,s*.36,s*.36,col=C('6b4226'),n=10)
def sonnenhaus():
    'Feldscheune zwischen Sonnenblumen'
    g=G(61); gable_house(g,0,0,1.55,1.2,.85,.72,C('f8dc98'),C('e08a2e'),beam=WOODD,size=.18); door(g,-.30,-.63,.0,.50,.62,'l',C('b0522e')); window(g,.42,-.61,.32,.28,.30,'l'); window(g,.79,0,.32,.36,.36,'r')
    for i,(x,y) in enumerate(((-.98,-.35),(-1.12,.05),(-.92,.42),(1.05,-.62),(1.18,-.25),(1.12,.35),(.80,-.92))): sonnenblume(g,x,y,rv(g,.85,1.25))
    for x,y,z in((.20,-1.0,0),(.52,-1.02,0),(.36,-1.0,.24)): g.box(x,y,z,.30,.26,.24,C('e8bf55'),'thatch') if 0 else g.box(x,y,z,.30,.26,.24,C('e8bf55'))
    flowersline(g,(-.75,-.80,0),(-.62,-.72,0),4); g.build()
def riesenbaum():
    'uralter hohler Baum mit Tuer und Fensterchen'
    g=G(62); bark=C('8a6238')
    g.lathe([(.86,0),(.66,.18),(.55,.55),(.50,1.1),(.46,1.55),(.36,1.9)],bark,'wood',26)
    for k in range(9): t=k*.698+.2; g.tube([(.42*math.cos(t),.42*math.sin(t),.55),(.72*math.cos(t),.72*math.sin(t),.14),(1.05*math.cos(t),1.05*math.sin(t),-.02)],.15,.05,dark(bark,.12) if k%2 else bark,'wood')
    for t,l in((.4,.75),(1.9,.7),(3.4,.8),(4.9,.65)): g.tube([(0,0,1.5),(l*.5*math.cos(t),l*.5*math.sin(t),1.95),(l*math.cos(t),l*math.sin(t),2.25)],.17,.07,bark,'wood')
    for x,y,z,s in((0,0,2.75,.95),(.75,.2,2.35,.62),(-.7,.25,2.4,.66),(.1,-.65,2.4,.58),(.0,.7,2.4,.6)): leaves(g,(x,y,z),(s,s,s*.72),int(1300*s),mix(C('4f9a48'),LEAFL,g.r.random()*.25),.15,.08)
    door(g,-.02,-.60,.0,.36,.60,'l',C('b0522e'))
    with g.at(0,0,0,rz=68): window(g,0,-.55,.72,.24,.28,'l',box=True,lit=True)
    for x,y,s,c in((.92,-.60,.22,BERRY),(1.12,-.30,.13,C('e0a05a')),(-.95,-.42,.17,C('6ad0d8')),(-.72,-.72,.11,BERRY)): mush(g,x,y,s,c)
    for i in range(3): rock(g,-.03+.06*(i%2),-.92-.2*i,-.03,.11,STONEL,.3)
    flowersline(g,(.25,-.80,0),(.62,-.78,0),6,(WHITE,LAV,HONEY)); g.build()
def schneehuette():
    'Blockhaus mit dicker Schneehaube'
    g=G(63); sn=C('f6faff'); gable_house(g,0,0,1.45,1.15,.80,.72,C('c08a56'),sn,beam=WOODD,size=.18); door(g,-.28,-.60,.0,.36,.60,'l',C('c23b48')); window(g,.36,-.58,.32,.30,.32,'l',lit=True); window(g,.74,0,.32,.36,.36,'r',lit=True)
    for x,y,r in((-.95,-.30,.30),(-.80,.45,.34),(1.0,-.55,.26),(1.05,.25,.30),(.35,-.88,.20)): g.ball(x,y,.0,r,r*.8,r*.45,col=sn,n=14)
    for i in range(9): x=-.72+i*.18; g.lathe([(.022,.0),(.001,-.13-.05*(i%3))],C('cfe8fa'),'glass',7,M=T(x,-.80,.80))
    for x,y,s in((-1.15,-.05,.62),(1.28,-.10,.5)):
        g.cyl(x,y,0,.05,.16,WOODD)
        for l in range(4): g.lathe([(s*(.52-.11*l),.12+l*.2*s*1.3),(.02,.12+l*.2*s*1.3+.36*s)],C('dcebf2') if l%2 else C('9cc4b8'),'leaf',14,M=T(x,y,0))
    mush(g,.70,-.98,.12,BERRY); g.ball(.70,-.98,.13,.10,.10,.04,col=sn,n=9); g.build()
def apfelhaus():
    'Haus in Apfelform mit Kisten davor'
    g=G(64); g.lathe([(.34,.02),(.66,.10),(.88,.40),(.96,.82),(.92,1.20),(.72,1.50),(.42,1.60),(.16,1.50),(.001,1.42)],C('e2323c'),'skin',40)
    g.tube([(0,0,1.40),(.03,.02,1.72),(.12,.06,1.95)],.06,.045,WOODD); g.leaf((.06,.03,1.72),(.9,.1,.35),.62,.34,LEAF,bend=.4); g.leaf((.05,.03,1.70),(-.6,.5,.4),.42,.24,LEAFL,bend=.4)
    door(g,-.02,-.93,.0,.42,.68,'l',C('8a5a34'))
    with g.at(0,0,0,rz=52): window(g,0,-.95,.66,.30,.34,'l',box=True,lit=True)
    for x,y in((1.05,-.62),(.80,-1.05),(1.22,-.98)): crate(g,x,y,0,.32,F_APPLE)
    for i in range(3): rock(g,-.04+.06*(i%2),-1.22-.2*i,-.03,.11,STONEL,.3)
    flowersline(g,(-.85,-.62,0),(-.40,-.98,0),8,(WHITE,HONEY,PINK)); g.build()
def fund():
    'Fundstelle: ein Polster voller Schaetze der Wildnis'
    g=G(65)
    for i in range(46): t=rv(g,0,6.28);r=rv(g,0,.30); g.leaf((r*math.cos(t),r*math.sin(t),0),(math.cos(t)*.8,math.sin(t)*.8,1),rv(g,.16,.30),.10,mix(LEAF,LEAFL,g.r.random()),bend=.6)
    for x,y,s,c in((-.16,-.10,.13,BERRY),(.02,-.24,.09,C('e0a05a')),(-.27,.06,.08,C('e0a05a'))): mush(g,x,y,s,c)
    for i in range(9): t=i*.7; berry3(g,(.17+.10*math.cos(t),.02+.10*math.sin(t),.13+.03*(i%3)),.050,BERRY if i%2 else C('5a62c8'),HONEY)
    for i in range(7): t=i*.9+.3; p=stem(g,.24*math.cos(t),.24*math.sin(t),rv(g,.24,.36),LEAF,.008); flower(g,p,.055,[WHITE,HONEY,LAV,PINK][i%4],7)
    g.build()
def register(job):
    for n,f in(('bld_sonnenhaus',sonnenhaus),('bld_riesenbaum',riesenbaum),('bld_schneehuette',schneehuette),('bld_apfelhaus',apfelhaus)): job(n,f,**B)
    job('obst_fund',fund,ppu=150,spp=36)
