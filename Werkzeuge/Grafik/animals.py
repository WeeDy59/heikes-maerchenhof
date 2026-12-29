from buildings import *
EYE=rgb('2c1c1c')
def eye(g,x,y,z,r,blink,side=1,lash=False,iris=None):
    """Auge auf dem Kopf, Blick nach -y"""
    if blink:
        g.tube([(x-r*.9,y-r*.25,z+r*.1),(x,y-r*.55,z-r*.25),(x+r*.9,y-r*.25,z+r*.1)],r*.17,r*.17,EYE,'flat',n=5); return
    if iris is None: g.ball(x,y-r*.1,z,r*.86,r*.62,r*1.08,col=EYE,kind='skin',n=12)
    else: g.ball(x,y,z,r*1.0,r*.55,r*1.05,col=iris,kind='eye',n=12); g.ball(x,y-r*.32,z,r*.66,r*.36,r*.72,col=EYE,kind='skin',n=10)
    h=np.array([.10*side,-.72,.36]); g.ball(x+r*h[0]+r*.12,y+r*h[1],z+r*.40,r*.30,r*.14,r*.32,col=(1,1,1),kind='glow',n=7); g.ball(x-r*.26,y-r*.66,z-r*.32,r*.14,r*.10,r*.14,col=(1,1,1),kind='glow',n=5)
    if lash:
        for k in(-1,0,1): g.tube([(x+side*r*(.55+.2*k),y-r*.45,z+r*(.95-.18*abs(k))),(x+side*r*(.8+.3*k),y-r*.6,z+r*(1.35-.2*abs(k)))],r*.09,r*.03,EYE,'flat',n=4)
def cheek(g,x,y,z,r): g.ball(x,y,z,r,r*.35,r*.8,col=rgb('f59a96'),kind='skin',n=8)
def smile(g,x,y,z,w,col=EYE,r=.006): g.tube([(x-w*.8,y+w*.12,z+w*.12),(x-w*.4,y+.002,z-w*.22),(x,y-.001,z),(x+w*.4,y+.002,z-w*.22),(x+w*.8,y+w*.12,z+w*.12)],r*.8,r*.8,col,'flat',n=5)
def legs(g,pts,h,r,col,hoof,phase,up=.05):
    for i,(x,y) in enumerate(pts):
        s=0 if phase==0 else math.sin(i%2*math.pi+(0 if i<2 else math.pi)+(0 if phase>0 else math.pi)); o=s*.07; l=max(0,s)*up
        g.tube([(x,y,h),(x,y-o*.4,h*.5+l),(x,y-o,.03+l)],r*1.12,r,col,'fur',n=10); g.lathe([(r*1.15,l),(r*1.2,l+r*.4),(r*1.02,l+r*1.0)],hoof,'skin',10,M=T(x,y-o,0))
def hm(x,y,z,pitch=0,yaw=0,roll=0): return T(x,y,z)@R(pitch,roll,yaw)
def P(f): return dict(blink=f==1,eat=f==2,walk={3:1,4:-1}.get(f,0))
def wool(g,c,rad,n,s,col):
    c=np.array(c,float);rad=np.array(rad,float); g.ball(*c,*(rad*.95),col=col,kind='cloth',n=12)
    for i in range(n):
        z=1-2*(i+.5)/n;t=i*2.39996;q=math.sqrt(1-z*z);d=np.array([q*math.cos(t),q*math.sin(t),z]); g.ball(*(c+d*rad*rv(g,.94,1.03)),s*rv(g,.85,1.2),col=col,kind='cloth',n=7,jit=.05)
def huhn(f):
    p=P(f);g=G(1);C=[rgb('fff3dc'),rgb('d9783a')][0];D=rgb('e2a25c')
    blob([(0,.02,.25,.15,.20,.15),(0,-.12,.30,.10,.10,.12),(0,.18,.32,.08,.10,.08)],C,'fur',.016,colfn=lambda v:mix(C,D,np.clip((v[1]-.02)*4+(.30-v[2])*.8,0,.9)))
    for k in range(9): t=(k-4)/4; g.leaf((t*.05,.20,.32),(t*.7,.8,1.1-.4*abs(t)),.20,.07,mix(D,rgb('8a4a2a'),abs(t)*.5+.2),bend=.6,kind='fur')
    for q in(-1,1):
        for k in range(5): g.leaf((q*.14,-.06+.05*k,.30-.012*k),(q*.12,.8,-.45),.15,.075,mix(D,C,k/6),up=(q,0,.3),bend=.25,kind='fur')
        s=p['walk']*q; g.tube([(q*.06,.02,.14),(q*.06,.02-s*.05,.02+max(0,s)*.03)],.014,.012,HONEY,'skin',n=6)
        for k in(-1,0,1): g.tube([(q*.06,.02-s*.05,.015+max(0,s)*.03),(q*.06+k*.035,-.05-s*.05,.01+max(0,s)*.03)],.011,.007,HONEY,'skin',n=5)
    M=(hm(0,-.16,.42,0,24) if not p['eat'] else hm(0,-.24,.20,60))@Sc(1.2)
    blob([(0,0,.02,.085,.085,.09),(0,.05,-.10,.075,.075,.11)],C,'fur',.014,M=M); g.push(M)
    for q in(-1,1): eye(g,q*.055,-.055,.035,.028,p['blink'])
    g.ball(0,-.105,.005,.026,.055,.022,col=HONEY,kind='fruit',n=8); 
    for q in(-1,1): g.ball(q*.017,-.075,-.045,.017,.014,.032,col=BERRY,n=7)
    for k in range(3): g.ball(0,-.045+.042*k,.115-abs(k-1)*.012,.017,.026,.036,col=BERRY,n=7)
    g.pop(); g.build()
def kaninchen(f):
    p=P(f);g=G(2);C=rgb('e3bd95');W=rgb('fff4e2'); hop=.04 if p['walk'] else 0
    g.push(T(0,0,hop if p['walk']==1 else 0)); B=T(0,0,hop if p['walk']==1 else 0)
    blob([(0,.06,.14,.13,.16,.13),(0,-.05,.13,.10,.11,.11),(-.09,.10,.09,.06,.10,.09),(.09,.10,.09,.06,.10,.09)],C,'fur',.015,colfn=lambda v:mix(W,C,np.clip((v[2]-hop-.06)*14,0,1)),M=B)
    wool(g,(0,.23,.13),(.045,.045,.045),20,.018,WHITE)
    for q in(-1,1): g.ball(q*.055,-.14,.03,.032,.055,.028,col=W,kind='fur',n=8); g.ball(q*.10,.02,.025,.035,.085,.025,col=W,kind='fur',n=8)
    g.pop(); M=B@(hm(0,-.12,.30,0,24) if not p['eat'] else hm(0,-.17,.18,28,10))@Sc(1.22)
    blob([(0,0,0,.105,.10,.095),(-.04,-.06,-.03,.045,.045,.04),(.04,-.06,-.03,.045,.045,.04)],C,'fur',.013,colfn=lambda v:C,M=M); g.push(M)
    for q in(-1,1):
        with g.at(q*.05,.02,.07,8,q*(12 if f!=1 else 30),0): g.ball(0,0,.11,.032,.020,.125,col=C,kind='fur',n=10); g.ball(0,-.012,.11,.020,.014,.10,col=PINK,kind='skin',n=8)
        eye(g,q*.058,-.075,.022,.030,p['blink']); cheek(g,q*.078,-.075,-.03,.02); g.ball(q*.026,-.098,-.030,.032,.022,.026,col=W,kind='fur',n=8)
    g.ball(0,-.118,-.008,.014,.010,.010,col=rgb('e0647c'),n=6); g.box(0,-.108,-.062,.022,.01,.025,WHITE,'eye'); g.pop(); g.build()
def ente(f,swan=False):
    p=P(f);g=G(3);C=rgb('ffffff') if swan else rgb('fff8e6'); H=C if swan else rgb('3f9a70'); s=1.0
    g.push(T(0,0,0)); 
    blob([(0,.04,.17,.145,.21,.12),(0,-.12,.19,.11,.10,.10),(0,.24,.24,.07,.09,.06)],C,'fur',.016,colfn=lambda v:mix(C,rgb('cfe0f4') if swan else rgb('d9c39c'),np.clip((.16-v[2])*4,0,.6)))
    for q in(-1,1):
        for k in range(6): g.leaf((q*.135,-.07+.045*k,.25-.012*k),(q*.12,.9,-.10 if not swan else .25),.17,.085,mix(C,rgb('e6d3b0') if not swan else rgb('dce8f8'),k/7),up=(q,0,.5),bend=-.1,kind='fur')
        t=p['walk']*q; g.tube([(q*.06,.04,.08),(q*.06,.02-t*.05,.02)],.015,.013,HONEY,'skin',n=6); g.ball(q*.06,-.03-t*.05,.014,.036,.055,.012,col=rgb('f59a2c') if not swan else rgb('6a5a5a'),kind='skin',n=8)
    if swan: 
        Ps=[(0,-.16,.22),(0,-.24,.34),(0,-.20,.48),(0,-.20,.58)] if not p['eat'] else [(0,-.16,.22),(0,-.28,.32),(0,-.36,.24),(0,-.38,.14)]; g.tube(Ps,.058,.042,C,'fur',n=14); M=hm(*Ps[-1],0 if not p['eat'] else 60,22)@Sc(1.25)
    else: M=(hm(0,-.16,.38,0,24) if not p['eat'] else hm(0,-.26,.18,40))@Sc(1.2); g.tube([(0,-.13,.22),(0,-.16,.30)],.075,.062,WHITE,'fur',n=14) if not p['eat'] else None
    g.pop(); blob([(0,0,0,.085,.092,.082),(0,.02,-.06,.062,.062,.05)] if not swan else [(0,0,0,.062,.078,.06)],H,'fur',.012,M=M); g.push(M); k=.75 if swan else 1
    for q in(-1,1): eye(g,q*.056*k,-.055*k,.022,.027*k,p['blink']); cheek(g,q*.066*k,-.06*k,-.02,.014) if not swan else None
    g.ball(0,-.115*k,-.016,.042*k,.062*k,.017*k,col=rgb('f5a02c'),kind='fruit',n=9); g.ball(0,-.108*k,-.034*k,.036*k,.05*k,.010*k,col=rgb('d97a1c'),kind='fruit',n=8)
    if swan: g.ball(0,-.062,.018,.018,.02,.018,col=EYE,kind='skin',n=6); [g.leaf((q*.012,-.005,.055),(q*.5,.2,1),.05,.02,HONEY,kind='metal') for q in(-2,-1,0,1,2)]
    g.pop(); g.build()
def quad(f,seed,C,body,head,leg,hoof,headpos,eatpos,snout,colfn=None,snoutcol=None,ears=None,horns=None,tail=None,extra=None,eyer=.036,eyex=.07,eyey=.10,eyez=.03,hcol=None,neck=None,voxel=.018,mouth=(0,0,0,0),eatpitch=48,lash=False,headfn=None,kind='fur',hs=1.28):
    p=P(f);g=G(seed); base=colfn or (lambda v:C); B_=list(body)
    for i,(x,y) in enumerate(leg[0]):
        s_=0 if p['walk']==0 else (1 if (i in(0,3))==(p['walk']>0) else -1); o=s_*.07; l=max(0,s_)*.05; h,r=leg[1],leg[2]
        for k in range(7): t=k/6; B_.append((x,y-o*(1-t),r*.9+l+(h-r*.9)*t,r*(1.18-.30*math.sin(t*3.14)+.5*max(0,t-.6)),r*(1.2-.25*math.sin(t*3.14)+.9*max(0,t-.6)),r*1.25))
    blob(B_,C,kind,voxel*.8,smooth=4,colfn=lambda v:hoof if v[2]<leg[2]*1.35 else base(v))
    hp=eatpos if p['eat'] else headpos; M=hm(*hp,eatpitch if p['eat'] else 0,26 if not p['eat'] else 12,5 if f==1 else 0)@Sc(hs)
    if neck: g.tube([neck[0],((neck[0][0]+hp[0])/2,(neck[0][1]+hp[1])/2-.0,(neck[0][2]+hp[2])/2+.01),(hp[0],hp[1]+.04,hp[2]-.02)],neck[1],neck[2],neck[3] if len(neck)>3 else C,kind,n=16)
    blob(head,hcol if hcol is not None else C,kind,voxel*.8,M=M,colfn=None if headfn is None else (lambda v,Mi=np.linalg.inv(M):headfn(Mi[:3,:3]@v+Mi[:3,3])))
    g.push(M)
    for q in(-1,1):
        eye(g,q*eyex,-eyey,eyez,eyer,p['blink'],q,lash)
        if ears: ears(g,q,f)
        if horns: horns(g,q)
    if snout: snout(g)
    if extra: extra(g,'head',p)
    g.pop()
    if tail: tail(g,p)
    if extra: extra(g,'body',p)
    g.build()
def nostr(x,y,z,r=.011,col=EYE): return lambda g:[g.ball(q*x,y,z,r,r*.6,r*1.2,col=col,kind='flat',n=6) for q in(-1,1)]
def ear(w,L,col,inn,x,y,z,rx,ry,rz):
    def e(g,q,f):
        with g.at(q*x,y,z,rx,q*(ry+(14 if f==1 else 0)),q*rz): g.ball(0,0,L*.5,w,w*.4,L*.55,col=col,kind='fur',n=10); g.ball(0,-w*.22,L*.5,w*.62,w*.28,L*.42,col=inn,kind='skin',n=8)
    return e
def ziege(f):
    C=rgb('fff2dc');B=rgb('b9794a')
    def horns(g,q): g.tube([(q*.04,.02,.08),(q*.055,.07,.17),(q*.075,.15,.20)],.020,.007,rgb('9a7a5a'),'wood')
    def ex(g,w,p):
        if w=='head': g.leaf((0,-.10,-.08),(0,-.1,-1),.12,.05,C,kind='fur',bend=0); g.leaf((.012,-.09,-.08),(.1,0,-1),.10,.05,light(C,.5),kind='fur',bend=0); smile(g,0,-.168,-.045,.026); cheek(g,.075,-.10,-.03,.02); cheek(g,-.075,-.10,-.03,.02)
        else: g.ball(0,-.19,.26,.02,.02,.026,col=HONEY,kind='metal',n=8)
    quad(f,4,C,[(0,.05,.29,.13,.22,.125),(0,-.12,.31,.10,.10,.12)],[(0,0,0,.088,.10,.085),(0,-.11,-.03,.058,.06,.05)],([(-.08,-.12),(.08,-.12),(-.08,.20),(.08,.20)],.24,.032,C),rgb('6a4a38'),(0,-.24,.48),(0,-.36,.17),nostr(.022,-.163,-.012,.007),
         colfn=lambda v:mix(C,B,1 if math.sin(v[0]*17+1)*math.sin(v[1]*13+.6)+.3*math.sin(v[2]*20)>.55 else 0),ears=ear(.032,.13,B,PINK,.085,.02,.03,0,95,0),horns=horns,eyex=.058,eyey=.075,eyer=.030,neck=[(0,-.12,.34),.085,.062],tail=lambda g,p:g.leaf((0,.26,.36),(0,.5,1),.11,.05,C,kind='fur'),extra=ex,mouth=0)
def schaf(f):
    F=rgb('7d5a4c');W=rgb('fff8ea')
    p=P(f);g=G(5);wool(g,(0,.04,.30),(.19,.25,.175),120,.058,W); legs(g,[(-.09,-.10),(.09,-.10),(-.09,.18),(.09,.18)],.22,.034,F,rgb('4a342c'),p['walk'])
    M=(hm(0,-.27,.42,0,26,5 if f==1 else 0) if not p['eat'] else hm(0,-.33,.17,38,12))@Sc(1.25); blob([(0,0,0,.092,.10,.095),(0,-.09,-.035,.066,.06,.055)],F,'fur',.014,M=M); g.push(M); wool(g,(0,.03,.085),(.085,.08,.045),34,.034,W)
    for q in(-1,1): eye(g,q*.062,-.075,.018,.031,p['blink']); ear(.034,.12,F,PINK,.085,.02,.02,0,105,0)(g,q,f); cheek(g,q*.074,-.092,-.030,.018)
    nostr(.02,-.143,-.018,.007)(g); smile(g,0,-.148,-.045,.024); g.pop(); g.build()
def schwein(f):
    C=rgb('fbb3b0')
    def sn(g): g.lathe([(.058,0),(.062,.03),(.052,.045)],rgb('f7938f'),'skin',16,M=T(0,-.10,-.02)@R(90,0,0)); nostr(.022,-.148,-.018,.012,rgb('b0505a'))(g); smile(g,0,-.112,-.088,.035,rgb('a04a54')); [cheek(g,q*.095,-.085,-.035,.024) for q in(-1,1)]
    def tail(g,p): g.tube([(0,.28,.30)]+[(.03*math.cos(t),.29+t*.012,.32+.03*math.sin(t)) for t in np.linspace(0,8,9)],.014,.008,rgb('f7938f'),'skin')
    quad(f,6,C,[(0,.05,.25,.18,.25,.165),(0,-.12,.25,.15,.13,.15)],[(0,0,0,.125,.11,.115)],([(-.10,-.12),(.10,-.12),(-.10,.19),(.10,.19)],.17,.042,C),rgb('c9747a'),(0,-.27,.36),(0,-.30,.20),sn,ears=ear(.05,.11,C,rgb('f7938f'),.075,.0,.075,40,25,0),eyex=.062,eyey=.088,eyez=.035,eyer=.030,tail=tail,kind='skin',eatpitch=26)
def kuh(f):
    C=rgb('fffaf0');B=rgb('8a5638');M_=rgb('f7b9a8')
    def horns(g,q): g.tube([(q*.07,.02,.10),(q*.13,.01,.13),(q*.15,.0,.19)],.022,.009,rgb('f1e2c4'),'skin')
    def ex(g,w,p):
        if w=='head': 
            smile(g,0,-.215,-.098,.04,rgb('8a4a44')); wool(g,(0,-.03,.105),(.045,.035,.025),14,.022,B); [cheek(g,q*.105,-.12,-.05,.024) for q in(-1,1)]; flower(g,(.085,-.06,.10),.05,PINK,5,up=(.4,-.8,.6))
        else:
            g.ball(0,.13,.24,.09,.09,.06,col=M_,kind='skin',n=10)
            if not p['eat']: g.tube([(-.08,-.30,.42),(0,-.37,.385),(.08,-.30,.42)],.015,.015,BERRY,'cloth'); g.lathe([(.045,0),(.036,.05),(.015,.075)],HONEY,'metal',12,M=T(0,-.375,.30))
    quad(f,7,C,[(0,.06,.42,.19,.31,.18),(0,-.18,.43,.155,.14,.17)],[(0,0,0,.125,.13,.125),(0,-.13,-.06,.095,.085,.075)],([(-.11,-.18),(.11,-.18),(-.11,.26),(.11,.26)],.32,.045,C),rgb('5a4038'),(0,-.36,.62),(0,-.46,.24),nostr(.04,-.212,-.045,.014,rgb('a05a52')),
         colfn=lambda v:mix(C,B,1 if math.sin(v[0]*11+2.2)*math.sin(v[1]*10+.3)+.35*math.sin(v[2]*14+1)>.42 else 0),headfn=lambda v:M_ if v[1]<-.135 and v[2]<.01 else (C if abs(v[0])<.045 else B),ears=ear(.045,.14,B,PINK,.11,.02,.045,0,100,0),horns=horns,eyex=.085,eyey=.10,eyez=.03,eyer=.040,neck=[(0,-.18,.46),.12,.09],tail=lambda g,p:(g.tube([(0,.35,.50),(0,.40,.38),(.01,.40,.22)],.016,.012,C,'fur'),wool(g,(.01,.40,.19),(.02,.02,.04),10,.016,B)),extra=ex,voxel=.02,lash=True)
def horse(f,C,MA,uni=False):
    def mane(g,p,hp):
        cols=[rgb('ff8fb8'),rgb('ffd36a'),rgb('9ad8f0'),rgb('c6a0f5')] if uni else [MA]
        for i in range(60):
            t=i/59; y=-.17+(hp[1]+.05+.17)*t+.045;z=.50+(hp[2]+.10-.50)*t+.05; g.leaf((rv(g,-.02,.03),y+.02,z),(.8+rv(g,-.4,.5),.35,rv(g,-.9,.1)),.17,.045,cols[int(i/3)%len(cols)],bend=.5,kind='hair')
        for i in range(12): g.leaf((hp[0]+rv(g,-.03,.03),hp[1]-.02,hp[2]+.115),(rv(g,-.5,.6),-1,.1),.12,.035,cols[i%len(cols)],bend=.8,kind='hair')
        for i in range(26): g.leaf((rv(g,-.02,.02),.33,.50),(rv(g,-.25,.3),1,rv(g,-.1,.5)),.34,.05,cols[i%len(cols)],bend=.8,kind='hair')
    def ex(g,w,p):
        if w=='head':
            smile(g,0,-.215,-.10,.03,rgb('6a4038')); [cheek(g,q*.092,-.10,-.05,.022) for q in(-1,1)]
            if uni: g.lathe([(.024,0),(.021,.05),(.013,.13),(.002,.21)],HONEY,'metal',10,M=T(0,-.06,.115)@R(25,0,0))
        else:
            mane(g,p,(0,-.46,.28) if p['eat'] else (0,-.35,.70))
            if not uni: g.box(0,.04,.575,.30,.24,.02,BERRY,'cloth')
    W=rgb('fff6ea')
    quad(f,8,C,[(0,.06,.44,.155,.28,.15),(0,-.17,.46,.13,.12,.15)],[(0,0,0,.098,.11,.115),(0,-.12,-.065,.070,.095,.068)],([(-.09,-.18),(.09,-.18),(-.09,.24),(.09,.24)],.34,.038,C),rgb('5a4038') if not uni else HONEY,(0,-.35,.70),(0,-.46,.28),nostr(.03,-.208,-.055,.010),
         headfn=lambda v:W if v[1]<-.15 or (abs(v[0])<.025 and v[1]<-.05) else C,ears=ear(.030,.11,C,PINK,.055,.03,.09,0,12,0),eyex=.072,eyey=.085,eyez=.025,eyer=.036,neck=[(0,-.16,.48),.115,.075],extra=ex,lash=uni,eatpitch=40)
def pony(f): horse(f,rgb('c98a55'),rgb('6b4028'))
def einhorn(f): horse(f,rgb('fffafc'),None,True)
def alpaka(f):
    C=rgb('f1dcc0');p=P(f);g=G(9); wool(g,(0,.06,.42),(.17,.24,.16),110,.05,C); legs(g,[(-.08,-.08),(.08,-.08),(-.08,.20),(.08,.20)],.30,.040,C,rgb('6a4a38'),p['walk'])
    hp=(0,-.26,.86) if not p['eat'] else (0,-.44,.28); a=np.array([0,-.12,.48]);b=np.array(hp)+np.array([0,.03,-.04])
    for k in range(6): c=a+(b-a)*k/5; wool(g,c,(.085-.006*k,)*3,22,.036,C)
    M=hm(*hp,0 if not p['eat'] else 35,24)@Sc(1.25); blob([(0,0,0,.082,.085,.08),(0,-.09,-.025,.052,.055,.045)],light(C,.5),'fur',.013,M=M); g.push(M); wool(g,(0,.01,.085),(.07,.065,.05),30,.034,C)
    for q in(-1,1): eye(g,q*.055,-.065,.018,.028,p['blink'],q,True); ear(.022,.11,C,PINK,.055,.03,.08,0,14,0)(g,q,f); cheek(g,q*.066,-.08,-.025,.016)
    nostr(.015,-.142,-.008,.006)(g); smile(g,0,-.14,-.038,.02); g.pop()
    if not p['eat']: g.tube([(.10*math.cos(t),-.14+.10*math.sin(t),.60+.02*math.cos(t)) for t in np.linspace(0,6.3,13)],.020,.020,BERRY,'cloth'); g.ball(.02,-.25,.57,.03,col=HONEY,kind='cloth',n=8)
    g.build()
def igel(f):
    C=rgb('f0d3aa');p=P(f);g=G(10); blob([(0,.04,.12,.13,.15,.11),(0,-.10,.10,.085,.09,.08)],C,'fur',.013)
    for i in range(420):
        z=1-1.35*(i+.5)/420;t=i*2.39996;q=math.sqrt(1-z*z);d=np.array([q*math.cos(t),q*math.sin(t),z])
        if d[1]<-.45 and d[2]<.6: continue
        g.leaf(np.array([0,.05,.13])+d*np.array([.13,.15,.115]),d+np.array([0,.55,.15]),.085,.016,rgb('7a5236') if i%3 else rgb('d9b58a'),bend=0,kind='hair',shape=[1,.6,.05])
    M=(hm(0,-.16,.12,0,26) if not p['eat'] else hm(0,-.18,.08,22,10))@Sc(1.3); blob([(0,0,0,.075,.075,.068),(0,-.08,-.012,.032,.045,.03)],C,'fur',.010,M=M); g.push(M)
    for q in(-1,1): eye(g,q*.042,-.055,.022,.022,p['blink']); g.ball(q*.062,.02,.055,.024,.012,.026,col=rgb('b98a5c'),kind='fur',n=8); cheek(g,q*.052,-.058,-.016,.013)
    g.ball(0,-.128,-.005,.018,.016,.016,col=EYE,kind='eye',n=8); smile(g,0,-.10,-.035,.018,r=.004); g.pop()
    for q in(-1,1): 
        for y in(-.10,.10): s=p['walk']*q*(1 if y<0 else -1); g.ball(q*.07,y-.02-s*.03,.016,.026,.038,.018,col=rgb('c99a6c'),kind='skin',n=7)
    g.ball(.05,.06,.262,.035,col=BERRY,n=8); g.leaf((-.05,.02,.24),(-.5,.2,.5),.12,.08,rgb('e58a2c')); g.build()
def biene(f):
    p=P(f);g=G(11);Y=rgb('ffc631');K=rgb('5a3a2a'); up=.22+(.02 if f%2 else 0); g.push(T(0,0,up)@R(8,0,20)); M=g.m[-1].copy()
    blob([(0,.06,0,.10,.13,.10),(0,-.10,.02,.088,.088,.088)],Y,'fur',.011,M=M,colfn=lambda v,Mi=np.linalg.inv(M):(K if (Mi@np.append(v,1))[1]>.0 and math.sin(((Mi@np.append(v,1))[1]-.0)*48)>.1 else Y))
    a=[25,60][f%2]
    for q in(-1,1):
        with g.at(q*.035,.0,.09,0,q*a,q*-15): g.ball(q*.0,.06,.11,.012,.065,.12,col=rgb('e8f6ff'),kind='glass',n=10)
        eye(g,q*.045,-.165,.04,.030,p['blink']); g.tube([(q*.03,-.14,.10),(q*.05,-.18,.155),(q*.055,-.21,.16)],.007,.006,K,'flat'); g.ball(q*.055,-.215,.162,.014,col=K,kind='flat',n=6); cheek(g,q*.062,-.165,-.002,.016)
    smile(g,0,-.186,-.005,.022,r=.005); g.pop(); g.build()
def eule(f):
    p=P(f);g=G(12);g.push(R(0,0,24));C=rgb('9a86c8');L=rgb('f4ecff')
    blob([(0,.02,.22,.15,.13,.19),(0,0,.40,.15,.125,.12)],C,'fur',.014,M=R(0,0,24),colfn=lambda v:(lambda u:L if u[1]<-.045 and u[2]<.33 and abs(u[0])<.10 else C)(R(0,0,-24)[:3,:3]@v))
    for r in range(4):
        for k in range(-2,3): g.leaf((k*.042+(r%2)*.02,-.105-.012*(1-abs(k)*.4),.30-.045*r),(0,-.25,-1),.055,.04,mix(L,C,.25+.15*(r%2)),up=(0,-1,0),bend=0,kind='fur')
    for q in(-1,1):
        for k in range(6): g.leaf((q*(.13+.008*(k%2)),-.03+.022*k,.32-.018*k),(q*(.15 if not p['walk'] else 1.2),.25,-1 if not p['walk'] else -.1),.20,.07,dark(C,.05*k),up=(q,0,0),bend=0,kind='fur')
        g.leaf((q*.08,.0,.47),(q*.5,0,1),.12,.07,C,kind='fur',bend=0)
        g.ball(q*.062,-.095,.41,.066,.025,.066,col=L,kind='fur',n=12); eye(g,q*.060,-.112,.41,.042,p['blink'],q,False,rgb('ffb92e')); 
        for k in(-1,0,1): g.ball(q*.055+k*.02,-.09,.022,.011,.028,.012,col=HONEY,kind='skin',n=6)
    g.ball(0,-.135,.375,.018,.022,.028,col=HONEY,n=8); 
    for k in range(5): flower(g,(rv(g,-.08,.08),-.125,rv(g,.12,.28)),.018,HONEY,5,HONEY,up=(0,-1,.1),cup=0,kind='metal')
    g.build()
def schwan(f): ente(f,True)
def _schnauze(g,w,n=EYE): g.ball(0,-w,-.012,.020,.014,.015,col=n,kind='eye',n=8)
def hund(f):
    C=rgb('d99a55');W=rgb('fff3df')
    def erf(g,q,f):
        with g.at(q*.098,.01,.055,14,q*(168 if f!=1 else 158),0): g.ball(0,0,.055,.046,.026,.088,col=rgb('a8683a'),kind='fur',n=12)
    def ex(g,w,p):
        if w=='head':
            _schnauze(g,.190); smile(g,0,-.158,-.062,.030); [cheek(g,q*.088,-.090,-.040,.020) for q in(-1,1)]; g.ball(0,-.146,-.090,.017,.010,.026,col=rgb('f07a80'),kind='skin',n=8)
        elif not p['eat']: g.tube([(.088*math.cos(t),-.17+.078*math.sin(t),.365+.012*math.sin(t)) for t in np.linspace(0,6.3,13)],.016,.016,BERRY,'cloth'); g.ball(.0,-.262,.335,.024,col=HONEY,kind='metal',n=9)
    def tail(g,p): s=.05 if p['walk']>0 else -.05 if p['walk']<0 else .02; g.tube([(0,.26,.30),(s*.5,.34,.38),(s,.36,.48),(s*1.6,.32,.54)],.034,.020,C,'fur',n=12); g.ball(s*1.6,.315,.55,.026,col=W,kind='fur',n=8)
    if f==5: return liegt(C,W,'hund')
    quad(f,21,C,[(0,.06,.265,.105,.20,.10),(0,-.12,.285,.095,.09,.105)],[(0,0,.01,.112,.104,.104),(0,-.10,-.035,.062,.075,.050)],([(-.068,-.13),(.068,-.13),(-.068,.19),(.068,.19)],.22,.033,C),W,(0,-.23,.47),(0,-.33,.17),None,
         colfn=lambda v:W if v[1]<-.10 and v[2]<.31 and abs(v[0])<.07 else C,headfn=lambda v:W if (v[1]<-.075 and v[2]<.018) or (abs(v[0])<.024 and v[1]<-.03) else C,ears=erf,extra=ex,tail=tail,eyex=.052,eyey=.088,eyez=.030,eyer=.031,neck=[(0,-.13,.33),.080,.066],voxel=.015,hs=1.34,eatpitch=40)
def spitz(col,inn):
    def e(g,q,f):
        with g.at(q*.062,.010,.056,-8,q*(20 if f!=1 else 30),0): g.lathe([(.050,0),(.043,.025),(.024,.068),(.004,.104)],col,'fur',14,M=Sc(1,.46,1)); g.lathe([(.034,.012),(.028,.030),(.014,.062),(.002,.084)],inn,'skin',12,M=T(0,-.013,0)@Sc(1,.40,1))
    return e
def katze(f):
    C=rgb('f2a354');D=rgb('c96f2c');W=rgb('fff6e8')
    st=lambda v:D if math.sin(v[1]*46+math.sin(v[0]*9))>.55 and v[2]>.19 else (W if v[2]<.165 and abs(v[0])<.05 else C)
    def ex(g,w,p):
        if w=='head':
            g.ball(0,-.128,-.012,.013,.010,.010,col=rgb('f07a80'),kind='skin',n=7); smile(g,-.016,-.122,-.036,.016,r=.0045); smile(g,.016,-.122,-.036,.016,r=.0045); [cheek(g,q*.078,-.082,-.030,.017) for q in(-1,1)]
            for q in(-1,1):
                for k in(-1,0,1): g.tube([(q*.055,-.108,-.022+k*.010),(q*.150,-.100,-.016+k*.026)],.0028,.0012,WHITE,'flat',n=4)
            for k in(-1,0,1): g.ball(k*.030,-.062,.090,.009,.030,.012,col=D,kind='fur',n=7)
        elif not p['eat']: g.tube([(.068*math.cos(t),-.145+.060*math.sin(t),.300+.008*math.sin(t)) for t in np.linspace(0,6.3,13)],.012,.012,rgb('4f9ad0'),'cloth'); g.ball(0,-.218,.280,.019,col=HONEY,kind='metal',n=9)
    def tail(g,p): s=.05 if p['walk']>0 else -.05 if p['walk']<0 else .03; g.tube([(0,.21,.24),(s*.4,.30,.30),(s,.32,.42),(s*2,.29,.53),(s*3.2,.26,.58)],.024,.018,C,'fur',n=12); g.ball(s*3.2,.258,.585,.022,col=D,kind='fur',n=8)
    if f==5: return liegt(C,D,'katze')
    quad(f,22,C,[(0,.05,.215,.080,.175,.082),(0,-.10,.225,.074,.075,.084)],[(0,0,0,.112,.094,.092),(0,-.075,-.030,.050,.045,.034)],([(-.052,-.11),(.052,-.11),(-.052,.15),(.052,.15)],.17,.025,C),W,(0,-.18,.385),(0,-.26,.14),None,
         colfn=st,headfn=lambda v:W if v[1]<-.070 and v[2]<-.004 else C,ears=spitz(C,PINK),extra=ex,tail=tail,eyex=.049,eyey=.080,eyez=.018,eyer=.029,neck=[(0,-.10,.26),.060,.052],voxel=.013,hs=1.34,eatpitch=36,lash=True)
def liegt(C,D,w):
    """zusammengerollt schlafend"""
    g=G(23); k=1.1 if w=='hund' else .92; W=rgb('fff3df'); g.push(R(0,0,20)@Sc(k))
    M=g.m[-1].copy(); I_=np.linalg.inv(M)
    blob([(0,.05,.105,.215,.175,.105),(.10,.08,.10,.12,.13,.10),(-.15,-.03,.075,.09,.10,.07)],C,'fur',.013,M=M,colfn=(lambda v:D if w=='katze' and math.sin((I_@np.append(v,1))[0]*42)>.6 and v[2]>.10 else C))
    g.tube([(.18,.10,.07),(.24,-.04,.06),(.16,-.15,.05),(.03,-.19,.045)],.032 if w=='hund' else .026,.022,C,'fur',n=12); g.ball(.02,-.192,.045,.026,col=W if w=='hund' else D,kind='fur',n=8)
    H=hm(-.085,-.115,.125,10,-6,-12)@Sc(1.12); MM=M@H
    blob([(0,0,0,.112,.100,.095),(0,-.095,-.030,.058,.068 if w=='hund' else .042,.045 if w=='hund' else .034)],C,'fur',.012,M=MM,colfn=lambda v,Mi=np.linalg.inv(MM):W if (Mi@np.append(v,1))[1]<-.075 and (Mi@np.append(v,1))[2]<.01 else C); g.push(H)
    for q in(-1,1):
        eye(g,q*.050,-.086,.024,.030,True); cheek(g,q*.080,-.084,-.030,.018)
        if w=='hund':
            with g.at(q*.098,.01,.050,14,q*166,0): g.ball(0,0,.055,.046,.026,.085,col=rgb('a8683a'),kind='fur',n=12)
        else: spitz(C,PINK)(g,q,0)
    _schnauze(g,.172 if w=='hund' else .134,EYE if w=='hund' else rgb('f07a80')); smile(g,0,-.150 if w=='hund' else -.118,-.052 if w=='hund' else -.040,.022); g.pop(); g.pop(); g.build()
ANI=dict(huhn=huhn,kaninchen=kaninchen,ente=ente,ziege=ziege,schaf=schaf,schwein=schwein,kuh=kuh,biene=biene,pony=pony,eule=eule,igel=igel,alpaka=alpaka,schwan=schwan,einhorn=einhorn)
def puenktchen(f):
    """f: 0 sitzt, 1 blinzelt, 2 Schnabel auf, 3 fliegt hoch, 4 fliegt tief"""
    g=G(13);B=rgb('a77d58');O=rgb('f27a35');W=rgb('fff3e0'); fl=f>=3; z0=.10 if not fl else .2; M=T(0,0,z0)@R(-12 if not fl else 18,0,22)
    blob([(0,.02,.0+.10,.115,.14,.115),(0,-.05,.22,.10,.10,.095)],B,'fur',.011,M=M,colfn=lambda v,Mi=np.linalg.inv(M):(lambda u: O if u[1]<-.06 and .06<u[2]<.27 else (W if u[2]<.07 and u[1]<.05 else B))(Mi@np.append(v,1)))
    g.push(M)
    for k in range(5): g.leaf(((k-2)*.012,.13,.10),((k-2)*.10,1,.25),.15,.045,dark(B,.2),kind='fur',bend=.1)
    for q in(-1,1):
        for k in range(6):
            d=(q*.18,.9,-.35) if not fl else ((q,.25+.12*k,.9-.1*k) if f==3 else (q,.25+.12*k,-.5-.05*k)); g.leaf((q*.10,-.02+.02*k,.14),d,.15 if not fl else .22,.05,mix(B,dark(B,.35),k/6),up=(q,0,.4),bend=0,kind='fur')
        eye(g,q*.050,-.125,.235,.028,f==1); cheek(g,q*.072,-.115,.195,.015)
        if not fl:
            g.tube([(q*.04,-.01,.0),(q*.045,-.035,-.08)],.008,.007,rgb('a0653c'),'skin')
            for k in(-1,0,1): g.tube([(q*.045,-.035,-.08),(q*.045+k*.02,-.085,-.095)],.007,.005,rgb('a0653c'),'skin',n=5)
    for i in range(7): t=(i-3)*.30; g.ball(math.sin(t)*.075,-.045-.03*math.cos(t),.302-.02*abs(t),.009,col=WHITE,kind='flat',n=5)
    for k in range(3): g.leaf((0,-.02,.31),((k-1)*.4,.5,1),.07,.02,B,kind='fur')
    g.lathe([(.022,0),(.016,.025),(.002,.055)],rgb('f5b03c'),'fruit',10,M=T(0,-.145,.215)@R(90+(18 if f==2 else 0),0,0)); 
    if f==2: g.lathe([(.018,0),(.002,.045)],rgb('d98a24'),'fruit',10,M=T(0,-.142,.195)@R(120,0,0))
    g.pop(); g.build()
def register(job):
    for a in ANI:
        for f in range(5): job(f'ani_{a}_{f}',lambda a=a,f=f:ANI[a](f),ppu=190,spp=32)
    for a,fn in(('hund',hund),('katze',katze)):
        for f in range(6): job(f'ani_{a}_{f}',lambda fn=fn,f=f:fn(f),ppu=200,spp=36)
    for f in range(5): job(f'puenktchen_{f}',lambda f=f:puenktchen(f),ppu=220,spp=32,shadow=f<3)
