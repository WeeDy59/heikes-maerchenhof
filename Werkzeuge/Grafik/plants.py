from arch import *
def grid(g,n,k=.40,j=.045):
    for a in range(n):
        for b in range(n): yield -k+2*k*a/(n-1)+rv(g,-j,j), -k+2*k*b/(n-1)+rv(g,-j,j)
def stem(g,x,y,h,col=LEAF,r=.012,lean=.04,z=.02):
    dx,dy=rv(g,-lean,lean),rv(g,-lean,lean); g.tube([(x,y,z),(x+dx*.4,y+dy*.4,h*.55),(x+dx,y+dy,h)],r,r*.75,col,'leaf',n=5); return np.array([x+dx,y+dy,h])
def rosette(g,p,n,L,w,col,elev=.8,bend=.5,z=0):
    o=rv(g,0,6)
    for i in range(n): a=o+i*2*math.pi/n; g.leaf((p[0],p[1],p[2]+z),(math.cos(a),math.sin(a),elev*rv(g,.7,1.3)),L*rv(g,.85,1.15),w,mix(dark(col,.12),light(col,.1),g.r.random()),bend=bend)
def tri(g,p,L,col):
    a0=rv(g,0,6.28)
    for i in(-1,0,1): g.leaf(p,(math.cos(a0+i*1.0),math.sin(a0+i*1.0),.35),L,L*.72,col,bend=.3)
def berry3(g,p,s,col,seed=rgb('ffd970'),kind='fruit'):
    x,y,z=p; V=[];F=[];n=9;m=14;prof=[(0,-1),(.34,-.86),(.62,-.55),(.84,-.12),(.92,.28),(.82,.6),(.55,.8),(.2,.86),(0,.86)]
    for r,h in prof:
        for q in range(m): a=2*math.pi*q/m; V.append((x+s*r*math.cos(a),y+s*r*math.sin(a),z+s*h))
    for i in range(len(prof)-1):
        for q in range(m): F.append((i*m+q,i*m+(q+1)%m,(i+1)*m+(q+1)%m,(i+1)*m+q))
    g.raw(V,F,g.j(col,.06),kind,True)
    for i,(r,h) in enumerate([(.55,-.63),(.80,-.2),(.93,.2),(.80,.58)]):
        k=[6,8,8,7][i]
        for q in range(k): a=2*math.pi*(q+.5*(i%2))/k; g.ball(x+s*r*math.cos(a),y+s*r*math.sin(a),z+s*h,s*.075,s*.075,s*.11,col=seed,kind='flat',n=4)
    for q in range(6): a=q*1.047; g.leaf((x,y,z+s*.84),(math.cos(a),math.sin(a),.12),s*.95,s*.5,LEAFL,bend=.45)
    g.tube([(x,y,z+s*.82),(x+s*.1,y,z+s*1.35)],s*.09,s*.07,LEAF,'leaf',n=5)
def sprouts(g,col,grassy,magic):
    for x,y in grid(g,4,.35):
        if grassy: grass(g,x,y,.03,.2,5,col,.02,.022)
        else:
            p=stem(g,x,y,.10,LEAFL,.009); rosette(g,p,2,.12,.075,light(col,.08),.7,.4); rosette(g,p,2,.07,.045,LEAFL,1.4,.2)
def seeds(g,col):
    for x,y in grid(g,4,.33): 
        g.ball(x,y,.035,.055,.055,.03,col=light(SOIL,.12),kind='soil',n=6)
        for k in range(2): g.ball(x+rv(g,-.03,.03),y+rv(g,-.04,.0),.062,.017,.012,.010,col=light(col,.45),kind='fruit',n=5)
# --- je Art: f(g,reif,a,b,gruen)
def p_berry(g,ripe,a,b,gr):
    for x,y in grid(g,3,.31):
        for k in range(7): t=rv(g,0,6.28);r=rv(g,.03,.14);h=rv(g,.12,.25); q=(x+math.cos(t)*r,y+math.sin(t)*r,h); g.tube([(x,y,.02),q],.006,.005,LEAFL,'leaf',n=4); tri(g,q,.125,mix(dark(gr,.2),light(gr,.08),g.r.random()))
        for k in range(2): 
            t=rv(g,-2.4,.6); q=(x+math.cos(t)*.12,y+math.sin(t)*.13,rv(g,.24,.30))
            if not ripe or k==0 and g.r.random()<.4: flower(g,q,.05,WHITE,5)
        if ripe:
            for k in range(3): t=-2.5+k*1.15+rv(g,-.2,.2); berry3(g,(x+math.cos(t)*.15,y+math.sin(t)*.15,rv(g,.17,.27)),.098,a,b)
def p_grain(g,ripe,a,b,gr):
    c=a if ripe else mix(gr,a,.25)
    for x,y in grid(g,9,.45,.03):
        for s in range(2):
            h=rv(g,.42,.56); dx,dy=rv(g,-.05,.09),rv(g,-.09,.05); xx=x+rv(g,-.02,.02);yy=y+rv(g,-.02,.02)
            g.leaf((xx,yy,.02),(dx,dy,h),h,.024,light(c,.05),bend=.05,shape=[1,.9,.8,.7]); q=np.array([xx+dx,yy+dy,h])
            d=np.array([dx*1.8+.02,dy*1.8-.02,.16]); d/=np.linalg.norm(d)
            for e in range(4):
                for m in(-1,1): g.leaf(q+d*e*.032,d+np.array([m*.35,m*.35,0]),.066,.044,mix(b,light(a,.25),g.r.random()) if ripe else light(c,.2),bend=0,seg=2,shape=[.4,1,.05],fold=.8)
            g.leaf(q+d*.12,d,.07,.008,light(a,.3),bend=0,shape=[1,.6,.05])
        if g.r.random()<.35: g.leaf((x,y,.1),(rv(g,-1,1),rv(g,-1,1),.8),.24,.03,c,bend=.6)
def p_lettuce(g,ripe,a,b,gr):
    s=1 if ripe else .7
    for x,y in grid(g,3,.30,.02):
        for l in range(4):
            n=9-l*1; 
            for i in range(n): t=i*2*math.pi/n+l*.5; g.leaf((x,y,.03+.02*l),(math.cos(t),math.sin(t),.25+.55*l),(.19-.022*l)*s,(.17-.02*l)*s,mix(a,b,l/3),bend=-.25+.12*l if 0 else .28,fold=-.35,shape=[.35,.85,1.1,.95,.5])
        g.ball(x,y,.10*s,.07*s,.07*s,.075*s,col=light(b,.2),kind='leaf',n=6)
def p_root(g,ripe,a,b,gr):
    for x,y in grid(g,4,.35,.02):
        if ripe: g.ball(x,y,.045,.066,.066,.075,col=a,kind='fruit',n=7)
        rosette(g,(x,y,.07),8,.27 if ripe else .20,.045,b,2.0,.35)
        for k in range(10): t=rv(g,0,6.28); g.leaf((x+math.cos(t)*.05,y+math.sin(t)*.05,rv(g,.14,.24)),(math.cos(t),math.sin(t),.6),.08,.035,light(b,.12),bend=.3)
def p_sun(g,ripe,a,b,gr):
    for x,y in grid(g,4,.35):
        h=rv(g,.52,.68) if ripe else rv(g,.38,.5); g.tube([(x,y,.02),(x+.01,y,h*.5),(x+.03,y-.03,h)],.015,.011,gr,'leaf',n=6)
        for k in range(6): t=rv(g,0,6.28); g.leaf((x,y,h*(.15+.14*k)),(math.cos(t),math.sin(t),.35),.19,.15,mix(dark(gr,.3),gr,g.r.random()),bend=.4)
        u=np.array([.35,-.62,.62]);u/=np.linalg.norm(u); c=np.array([x+.03,y-.045,h])
        if ripe:
            for l,(L,cc) in enumerate([(.15,dark(a,.12)),(.13,a)]): flower(g,c+u*.01*l,L,cc,12,b,up=u,cup=.10+.15*l)
            g.ball(*(c+u*.012),.062,.062,.05,col=b,kind='soil',n=8)
        else: g.ball(*c,.05,.05,.05,col=LEAFL,kind='leaf',n=6); rosette(g,c,7,.07,.035,gr,1.2,.1)
def p_meadow(g,ripe,a,b,gr):
    for x,y in grid(g,6,.41):
        rosette(g,(x,y,.02),5,.17,.035,gr,1.3,.5)
        if a[0]>.8 and a[1]<.6 or b[1]<.4: tri(g,(x,y,rv(g,.10,.16)),.07,light(gr,.05))
    n=6 if ripe else 5
    for x,y in grid(g,n,.40):
        p=stem(g,x,y,rv(g,.24,.36),gr,.007,.05)
        if ripe:
            if a[2]>.7 and a[0]>.9 and b[2]<.3: flower(g,p,.072,a,12,b,cup=.15)
            elif b[1]<.45 or (a[1]<.62 and a[0]>.8): 
                for l in range(3):
                    for i in range(8): t=i*.785+l*.4; g.leaf(p+np.array([0,0,.012*l]),(math.cos(t),math.sin(t),.1+.9*l),.055,.026,mix(b,a,l/2),bend=-.2)
            else: flower(g,p,.075,a,5,b,cup=.3)
        else: g.ball(*p,.02,.02,.025,col=light(a,.2) if g.r.random()<.5 else LEAFL,kind='leaf',n=5)
def gourd(g,x,y,z,s,col,rib=9,flat=.78,stripe=None):
    V=[];F=[];C=[];n=9;m=rib*5
    for i in range(n+1):
        t=math.pi*i/n
        for q in range(m):
            a=2*math.pi*q/m; k=1-.10*(abs(math.cos(a*rib/2))**6 if stripe is None else 0)*math.sin(t); V.append((x+s*k*math.sin(t)*math.cos(a),y+s*k*math.sin(t)*math.sin(a),z+s*flat*(math.cos(t)*(1-.12*math.exp(-(t/.5)**2))))); C.append(col if stripe is None else mix(col,stripe,1 if math.sin(a*rib)>.25 else 0))
    for i in range(n):
        for q in range(m): F.append((i*m+q,(i+1)*m+q,(i+1)*m+(q+1)%m,i*m+(q+1)%m))
    g.raw(V,F,np.array(C)*rv(g,.92,1.05),'fruit',True); g.tube([(x,y,z+s*flat*.8),(x+s*.05,y,z+s*flat*1.12),(x+s*.2,y-s*.05,z+s*flat*1.35)],s*.13,s*.08,LEAFD,'leaf',n=6)
def p_gourd(g,ripe,a,b,gr,stripe=None):
    for x,y in grid(g,3,.30,.05):
        for k in range(6): t=rv(g,0,6.28);r=rv(g,.06,.17);h=rv(g,.10,.22); q=(x+math.cos(t)*r,y+math.sin(t)*r,h); g.tube([(x,y,.02),q],.008,.006,LEAFL,'leaf',n=4); g.leaf(q,(math.cos(t),math.sin(t),.2),.19,.20,mix(dark(gr,.25),gr,g.r.random()),bend=.3,shape=[.45,1,1.05,.75,.2])
    if ripe:
        for x,y,s in[(-.20,.24,.19),(.24,.22,.18),(.02,-.02,.21),(.28,-.24,.19),(-.24,-.26,.19)]: gourd(g,x+rv(g,-.03,.03),y+rv(g,-.03,.03),.05+s*.78,s,a,stripe=stripe)
    else:
        for x,y in grid(g,3,.28): flower(g,(x,y-.03,.24),.07,HONEY,5,cup=.8)
def p_spike(g,ripe,a,b,gr):
    for x,y in grid(g,7,.42):
        rosette(g,(x,y,.02),6,.22,.022,mix(gr,rgb('9ab88a'),.35),2.2,.3); 
        for s in range(2):
            h=rv(g,.26,.36);p=stem(g,x+rv(g,-.03,.03),y+rv(g,-.03,.03),h,gr,.006,.07)
            for e in range(5 if ripe else 3):
                for i in range(4): t=i*1.57+e*.7; g.leaf(p+np.array([0,0,e*.028-.04]),(math.cos(t),math.sin(t),.7),.036-.003*e,.026,mix(a,b,g.r.random()) if ripe else mix(gr,a,.35),bend=0,seg=2,shape=[.5,1,.3])
def rose3(g,p,r,col,col2,up=(.2,-.35,1)):
    u=np.array(up,float);u/=np.linalg.norm(u); p=np.array(p,float)
    for l,(n,L,c) in enumerate([(6,1,.35),(5,.82,.9),(4,.62,1.8),(3,.42,4)]):
        a=np.cross(u,[.2,.9,.1]);a/=np.linalg.norm(a);b=np.cross(u,a);o=rv(g,0,6)
        for i in range(n): t=o+2*math.pi*i/n; d=a*math.cos(t)+b*math.sin(t)+u*c; g.leaf(p+u*r*.10*l,d,r*L,r*L*1.35,mix(col,col2,l*.12 if l<3 else .5),up=u,bend=-.35+.2*(l<1),fold=-.5,shape=[.5,1,1.1,.75],jit=.08)
def p_rose(g,ripe,a,b,gr):
    for x,y in grid(g,3,.29,.05):
        leaves(g,(x,y,.20),(.17,.17,.16),70,gr,.085,.06)
        for k in range(6 if ripe else 3):
            t=rv(g,-2.9,1.2);e=rv(g,.35,1.3); d=np.array([math.cos(t)*math.cos(e),math.sin(t)*math.cos(e),math.sin(e)]); p=np.array([x,y,.20])+d*.18
            if ripe: rose3(g,p,.075,a,b,up=d+np.array([.1,-.2,.4]))
            else: g.ball(*p,.022,.022,.034,col=a,kind='leaf',n=5)
def p_bush(g,ripe,a,b,gr,s=.036):
    for x,y in grid(g,3,.29,.05):
        leaves(g,(x,y,.21),(.18,.18,.18),90,gr,.085,.055)
        for k in range(15):
            t=rv(g,-2.9,1.2);e=rv(g,-.1,1.35); d=np.array([math.cos(t)*math.cos(e),math.sin(t)*math.cos(e),math.sin(e)]); p=np.array([x,y,.21])+d*.185
            if ripe: g.ball(*p,s,s,s,col=mix(a,b,rv(g,0,.35)),kind='fruit',n=6)
            elif k<6: flower(g,p,.035,WHITE,5,up=d)
def p_corn(g,ripe,a,b,gr):
    for x,y in grid(g,4,.36,.05):
        h=rv(g,.62,.76) if ripe else rv(g,.42,.52); g.tube([(x,y,.02),(x,y,h)],.017,.010,light(gr,.05),'leaf',n=6)
        for k in range(8): t=k*2.4+rv(g,-.3,.3); g.leaf((x,y,h*(.08+.105*k)),(math.cos(t),math.sin(t),1.25),.34,.055,mix(gr,LEAFL,g.r.random()),bend=.75,shape=[.5,1,.9,.6,.05])
        if ripe:
            for k in range(2):
                t=rv(g,-2.2,.4);p=np.array([x+math.cos(t)*.045,y+math.sin(t)*.045,h*(.5+.16*k)]); d=(math.cos(t)*18,math.sin(t)*18)
                g.ball(*(p+np.array([0,0,.05])),.034,.034,.095,col=a,kind='soil' if 0 else 'fruit',rot=(-d[1]*1.3,d[0]*1.3,0),n=8)
                for m in range(3): g.leaf(p-np.array([0,0,.05]),(math.cos(t+m*2),math.sin(t+m*2),2.4),.16,.055,LEAFL,bend=-.1)
        for k in range(5): t=k*1.25; g.leaf((x,y,h),(math.cos(t)*.6,math.sin(t)*.6,1),.13,.014,light(a,.25),bend=.3)
def p_star(g,ripe,a,b,gr):
    for x,y in grid(g,4,.36):
        rosette(g,(x,y,.02),6,.22,.04,gr,1.3,.5); p=stem(g,x,y,rv(g,.32,.46),gr,.009)
        if ripe:
            u=(.3,-.5,.8); 
            for i in range(5): t=i*1.2566; 
            flower(g,p,.13,a,5,b,up=u,cup=.15,layers=2)
        else: g.ball(*p,.03,.03,.05,col=a,kind='leaf',n=6)
def p_poppy(g,ripe,a,b,gr):
    for x,y in grid(g,4,.37):
        rosette(g,(x,y,.02),7,.22,.035,gr,1.2,.5); p=stem(g,x,y,rv(g,.34,.48),gr,.008,.06)
        if ripe: 
            for l in range(2):
                for i in range(4): t=i*1.571+l*.785; g.leaf(p,(math.cos(t),math.sin(t),.45+.5*l),.12-.015*l,.16,mix(a,b,.12*l),bend=-.3,fold=-.3,shape=[.3,1,1.1,.8])
            g.ball(*(p+np.array([0,0,.025])),.022,.022,.022,col=rgb('4a3040'),kind='flat',n=6)
        else: g.ball(*p,.024,.024,.036,col=LEAFL,kind='leaf',n=6)
def p_tulip(g,ripe,a,b,gr,rainbow=False):
    R_=[rgb('ee5a5a'),rgb('f7a23c'),rgb('ffd84a'),rgb('7ec95a'),rgb('5fa8ea'),rgb('a57ae0'),rgb('f58ac0')]
    for i,(x,y) in enumerate(grid(g,5,.38)):
        rosette(g,(x,y,.02),4,.26,.055,gr,2.0,.35); p=stem(g,x,y,rv(g,.28,.38),gr,.009,.03)
        c=R_[i*3%7] if rainbow else mix(a,b,g.r.random()*.5); s=1 if ripe else .6; c=c if ripe else mix(c,LEAFL,.6)
        for l in range(2):
            for k in range(3): t=k*2.094+l*1.047; g.leaf(p+np.array([math.cos(t)*.012,math.sin(t)*.012,0]),(math.cos(t)*.42,math.sin(t)*.42,1),.125*s,.085*s,light(c,.10*l),up=(math.cos(t),math.sin(t),.2),bend=-.28,fold=-.45,shape=[.5,1.05,1,.55,.05])
def p_tomato(g,ripe,a,b,gr):
    for x,y in grid(g,3,.30,.03):
        g.cyl(x,y,0,.012,.6,WOODL,n=6)
        for k in range(4): leaves(g,(x+rv(g,-.04,.04),y+rv(g,-.04,.04),.14+k*.13),(.13,.13,.09),30,gr,.10,.05)
        for k in range(8):
            t=rv(g,-2.9,1.2);p=(x+math.cos(t)*.14,y+math.sin(t)*.14,rv(g,.12,.55))
            if ripe: g.ball(*p,.045,.045,.040,col=a if g.r.random()<.8 else b,kind='fruit',n=8); rosette(g,(p[0],p[1],p[2]+.036),5,.035,.012,LEAFD,.1,.3)
            elif k<4: flower(g,p,.03,HONEY,5)
def p_potato(g,ripe,a,b,gr):
    for x,y in grid(g,3,.30,.04):
        leaves(g,(x,y,.17),(.17,.17,.14),75,gr,.10,.065)
        for k in range(3): flower(g,(x+rv(g,-.1,.1),y+rv(g,-.12,.05),.33),.04,WHITE if k else LAV,5)
        if ripe:
            for k in range(4): t=rv(g,-2.8,.6); g.ball(x+math.cos(t)*.17,y+math.sin(t)*.17,.05,.06,.045,.04,col=a,kind='stone',rot=(0,0,rv(g,0,180)),n=8)
def p_herb(g,ripe,a,b,gr):
    for x,y in grid(g,5,.38):
        for s in range(2):
            h=rv(g,.24,.34) if ripe else .2; p=stem(g,x+rv(g,-.03,.03),y+rv(g,-.03,.03),h,a,.007,.05)
            for k in range(5): rosette(g,(p[0],p[1],h*(.25+.18*k)),4,.095-.008*k,.055,mix(a,b,k/6),.35,.3)
def p_cloud(g,ripe,a,b,gr):
    for x,y in grid(g,3,.29,.05):
        leaves(g,(x,y,.18),(.16,.16,.15),60,gr,.09,.06)
        for k in range(6):
            t=rv(g,-2.9,1.2);e=rv(g,.2,1.3); d=np.array([math.cos(t)*math.cos(e),math.sin(t)*math.cos(e),math.sin(e)]); p=np.array([x,y,.19])+d*.18
            if ripe:
                for m in range(5): g.ball(*(p+np.array([rv(g,-.035,.035) for _ in range(3)])),.042,.042,.038,col=mix(a,b,g.r.random()*.6),kind='cloth',n=7)
            else: g.ball(*p,.03,.03,.035,col=LEAFL,kind='leaf',n=6)
def p_lily(g,ripe,a,b,gr):
    for x,y in grid(g,4,.36):
        rosette(g,(x,y,.02),6,.30,.045,gr,2.2,.45); p=stem(g,x,y,rv(g,.40,.52),gr,.009)
        if ripe: flower(g,p,.15,a,6,b,up=(.25,-.6,.7),cup=.55); flower(g,p,.09,light(a,.4),6,b,up=(.25,-.6,.7),cup=1.2)
        else: g.ball(*p,.024,.024,.06,col=light(a,.2),kind='leaf',n=6)
def p_orchid(g,ripe,a,b,gr):
    for x,y in grid(g,4,.35):
        rosette(g,(x,y,.02),6,.20,.07,gr,.8,.5); t=rv(g,-1.6,.2); P=[(x,y,.02),(x+.02*math.cos(t),y+.02*math.sin(t),.28),(x+.10*math.cos(t),y+.10*math.sin(t),.44),(x+.20*math.cos(t),y+.20*math.sin(t),.44)]; g.tube(P,.009,.006,gr,'leaf',n=5)
        for k in range(5 if ripe else 3):
            q=np.array(P[1])*(1-k/5)+np.array(P[3])*(k/5)+np.array([0,0,.06*math.sin(k*.8)]); 
            if ripe: flower(g,q,.062,mix(a,light(a,.4),k/5),5,b,up=(.35,-.7,.45))
            else: g.ball(*q,.018,.018,.025,col=light(a,.2),kind='leaf',n=5)
C=rgb
CROPS={
 'walderdbeere':(p_berry,BERRY,C('ffd970')),'weizen':(p_grain,C('ffd965'),C('eeb648')),'salat':(p_lettuce,C('8fce4a'),C('d2ee8c')),'karotte':(p_root,C('f5832a'),C('5fae42')),
 'klee':(p_meadow,C('f291bb'),C('d85a96')),'sonnenblume':(p_sun,C('ffc31e'),C('6b4226')),'hafer':(p_grain,C('fbeec0'),C('dcc68a')),'kamille':(p_meadow,C('fffdf4'),C('fbc02d')),
 'himbeere':(p_bush,C('e0356c'),C('f78aa8')),'mais':(p_corn,C('ffcf3e'),C('86ba4c')),'lavendel':(p_spike,C('8f5fd0'),C('b98cec')),'kuerbis':(p_gourd,C('f0801f'),C('c85f1a')),
 'blaubeere':(p_bush,C('4a63bf'),C('8199e0')),'vergissmeinnicht':(p_meadow,C('62a8f2'),C('fbe05c')),'rose':(p_rose,C('df3a58'),C('f79aa2')),'gold_erdbeere':(p_berry,C('ffb826'),C('fff3c0')),
 'honigklee':(p_meadow,C('ffbf3a'),C('ea8a1c')),'mondbeere':(p_bush,C('b9c6ff'),C('eef1ff')),'sternenblume':(p_star,C('6f7ff0'),C('ffe985')),'kristallmohn':(p_poppy,C('ef5f9c'),C('b0e4fb')),
 'gluehkuerbis':(p_gourd,C('ffb03c'),C('8ec850')),'traumweizen':(p_grain,C('cfbdff'),C('9d89ea')),'feenorchidee':(p_orchid,C('f08ade'),C('ffe27c')),'sonnenmelone':(p_gourd,C('ffd83f'),C('7ab84a')),
 'zauberlavendel':(p_spike,C('5f86f2'),C('d694f8')),'goldene_erdbeere':(p_berry,C('ffd23a'),C('fffbe0')),
 'radieschen':(p_root,C('e8366a'),C('6cba48')),'tulpe':(p_tulip,C('ee4d6a'),C('ffb03c')),'tomate':(p_tomato,C('e8352b'),C('f7a23c')),'kartoffel':(p_potato,C('cfa05e'),C('b9854a')),
 'pfefferminze':(p_herb,C('4fb079'),C('9ae0a4')),'wassermelone':(p_gourd,C('3f8f3c'),C('a6d868')),'pfingstrose':(p_rose,C('f78fb8'),C('ffd9e6')),'wolkenwolle':(p_cloud,C('ffffff'),C('d6e6ff')),
 'regenbogentulpe':(p_tulip,C('ee5a5a'),C('ffd84a')),'mondlilie':(p_lily,C('cfc6ff'),C('fff0a0')),
}
MAGIC={'gold_erdbeere','honigklee','mondbeere','sternenblume','kristallmohn','gluehkuerbis','traumweizen','feenorchidee','sonnenmelone','zauberlavendel','goldene_erdbeere','wolkenwolle','regenbogentulpe','mondlilie'}
def crop(id,stage):
    f,a,b=CROPS[id]; g=G(hash(id)%0 if 0 else sum(map(ord,id))+stage); gr=mix(LEAF,C('3fae86'),.45) if id in MAGIC else LEAF
    if stage==0: seeds(g,a)
    elif stage==1: sprouts(g,gr,f in(p_grain,p_corn,p_spike),id in MAGIC)
    else:
        kw={}
        if id=='wassermelone': kw=dict(stripe=C('a6d868'))
        if id=='regenbogentulpe': kw=dict(rainbow=True)
        if id=='mondbeere': kw=dict(s=.042)
        f(g,stage==3,a,b,gr,**kw)
    return g
