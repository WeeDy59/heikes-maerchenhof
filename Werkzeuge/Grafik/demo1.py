from arch import *
reset(); g=G(4)
# Wohnhaus
gable_house(g,0,0,2.3,1.5,.95,.8,CREAM,BERRY)
gable_house(g,.55,-.85,.95,.9,.9,.62,CREAM,BERRY,ridge='y')
door(g,.55,-1.33,.1,.36,.62,'l',rgb('6f9e4a')); 
window(g,-.55,-.78,.36,.4,.36,'l',shut=rgb('6f9e4a')); window(g,1.18,.1,.36,.42,.36,'r',shut=rgb('6f9e4a')); window(g,1.18,0,1.12,.24,.24,'r',box=False)
chimney(g,-.6,.25,1.45,.55)
for i in range(7): rock(g,.55+rv(g,-.08,.08),-1.6-i*.17,-.04,.1,STONEL)
g.build(); render('demo_haus',150)
reset(); g=G(2); 
def apple(g,p,i): 
    g.ball(*p,.062,.062,.057,col=BERRY,col2=rgb('f2b24a'),kind='fruit',n=8); g.tube([p+np.array([0,0,.05]),p+np.array([.01,0,.10])],.008,.006,WOODD,n=5)
tree(g,fruit=apple); 
for i in range(9): grass(g,rv(g,-.25,.25),rv(g,-.25,.25),0,.12,6)
g.build(); render('demo_baum',150)
reset(); g=G(3); soil(g,-.5,-.5,.5,.5)
for i in range(4):
    for j in range(4):
        x=-.36+.24*i+rv(g,-.05,.05);y=-.36+.24*j+rv(g,-.05,.05);h=rv(g,.5,.66); g.tube([(x,y,.02),(x+.01,y,h*.5),(x+.03,y-.03,h)],.014,.011,LEAF,'leaf',n=6)
        for k in range(5): a=rv(g,0,6.28); g.leaf((x,y,h*(.2+.14*k)),(math.cos(a),math.sin(a),.35),.17,.13,mix(LEAFD,LEAF,rv(g,.2,1)),bend=.4)
        u=(.35,-.62,.62); c=np.array([x+.03,y-.045,h]); flower(g,c,.125,HONEY,13,rgb('6b4226'),up=u,layers=2,cup=.12); u=np.array(u)/np.linalg.norm(u); 
        g.ball(*(c+u*.018),.055,.055,.055,col=rgb('6b4226'),kind='soil',n=8)
g.build(); render('demo_sonne',160,shadow=False)
