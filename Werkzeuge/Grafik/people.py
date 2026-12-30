from decos import *
SKIN=rgb('ffd3b2')
HEIKE=dict(skin=SKIN,hair=rgb('8a5230'),style='lang',iris=rgb('5f8a4a'),dress='erdbeere',boots=rgb('5d9a48'),lash=True,clip=True)
LOOK=dict(
 heike=HEIKE, heike_hut=dict(HEIKE,hat='stroh'),
 fridolin=dict(skin=rgb('f7c7a2'),hair=rgb('e9e6e0'),style='kranz',iris=rgb('4f86b0'),shirt=rgb('f3ead6'),vest=rgb('8a6a46'),pants=rgb('6d7a56'),boots=WOODD,beard=rgb('f2efe8'),hat='muetze',hatc=rgb('8a6a46'),glasses=True),
 berta=dict(skin=SKIN,hair=rgb('d98f45'),style='dutt',iris=rgb('7a5636'),dress=rgb('f7c98a'),apron=WHITE,boots=rgb('8a4a3a'),wide=1.22,hat='baecker',lash=True),
 flora=dict(skin=rgb('ffe0c8'),hair=rgb('86cf96'),style='lang',iris=rgb('7e62c4'),dress=rgb('b6dc8a'),leafskirt=True,boots=rgb('8fbf6a'),wings=True,wreath=True,lash=True,sc=.92),
 jonas=dict(skin=rgb('eeb98c'),hair=rgb('5c3a28'),style='kurz',iris=rgb('6e4a30'),shirt=rgb('5f9a62'),pants=rgb('4f6f98'),boots=WOODD,stubble=rgb('5c3a28'),straps=rgb('a56a42'),sc=1.08),
 clara=dict(skin=rgb('d69a6c'),hair=rgb('4a2e30'),style='locken',iris=rgb('5a3a28'),dress=rgb('3f9aa8'),apron=rgb('ffd77a'),boots=rgb('8a4a3a'),scarf=rgb('f57a62'),lash=True),
 lotte=dict(skin=SKIN,hair=rgb('f0c05a'),style='zoepfe',iris=rgb('4f9ad0'),dress=rgb('ffcf4a'),apron=None,boots=BERRY,lash=True,sc=.76),
 hinnerk=dict(skin=rgb('edb48c'),hair=rgb('c9cdd2'),style='kurz',iris=rgb('4f86b0'),shirt=rgb('2f4f7e'),pants=rgb('e9e2d0'),boots=rgb('e9b440'),beard=rgb('dfe2e6'),hat='kapitaen',stripes=True,sc=1.04),
 aurelius=dict(skin=rgb('f3cdb0'),hair=rgb('d9d4ea'),style='lang',iris=rgb('6a5fb0'),dress=rgb('4a4a9a'),stars=True,boots=rgb('3a3a6a'),beard=rgb('ece8f6'),hat='zauber',glasses=True,sc=1.05),
 rosalie=dict(skin=rgb('fbd2b8'),hair=rgb('f1ebe6'),style='dutt',iris=rgb('5f8a4a'),dress=rgb('c96a86'),apron=WHITE,boots=rgb('7a4a3a'),lash=True,shawl=rgb('f0dcc0'),glasses=True,sc=.95),
 knut=dict(skin=rgb('f6c5a0'),hair=rgb('c8622e'),style='kurz',iris=rgb('4f8a5a'),shirt=rgb('5a94c8'),pants=rgb('6a5238'),boots=WOODD,beard=rgb('cf6c34'),straps=rgb('8a5230'),hat='muetze',hatc=rgb('5f8f4a'),wide=1.14,sc=1.08),
 frieda=dict(skin=SKIN,hair=rgb('8a5230'),style='zoepfe',iris=rgb('5f8a4a'),dress=rgb('7fb65a'),apron=rgb('fff0cc'),boots=rgb('a0603a'),hat='stroh',lash=True,sc=.98),
 anton=dict(skin=rgb('e8b48c'),hair=rgb('7a7470'),style='kurz',iris=rgb('6e4a30'),shirt=rgb('fbf3e2'),vest=rgb('b5523c'),pants=rgb('7a6a4c'),boots=WOODD,beard=rgb('d8d2c8'),hat='stroh',sc=1.02),
 mila=dict(skin=rgb('a86c48'),hair=rgb('2e2026'),style='locken',iris=rgb('4a2e20'),dress=rgb('ffb84a'),apron=WHITE,boots=rgb('5aa0a8'),lash=True,sc=.92),
 oskar=dict(skin=rgb('fcd0b0'),hair=rgb('e8b850'),style='kurz',iris=rgb('4f86b0'),shirt=rgb('e2574a'),pants=rgb('4f6f98'),boots=rgb('8a5a3a'),glasses=True,stripes=True,straps=rgb('3f5a80'),hat='muetze',hatc=rgb('4f6f98'),sc=.90),
 greta=dict(skin=rgb('ffd9bf'),hair=rgb('b8452c'),style='dutt',iris=rgb('3f8a6a'),dress=rgb('5a86c8'),apron=rgb('ffe08a'),boots=rgb('7a4a3a'),lash=True,wide=1.05,sc=1.0),
 bruno=dict(skin=rgb('c98c62'),hair=rgb('3a2a26'),style='kranz',iris=rgb('4a3426'),shirt=rgb('3fa08e'),pants=rgb('5c5046'),boots=rgb('6a4a38'),beard=rgb('43302a'),straps=rgb('e0a040'),wide=1.2,sc=1.05),
 jette=dict(skin=rgb('fbd2b0'),hair=rgb('f2cf72'),style='lang',iris=rgb('4f9ad0'),shirt=rgb('fff6ea'),pants=rgb('5a7fb8'),straps=rgb('5a7fb8'),boots=BERRY,hat='stroh',lash=True,sc=1.0),
 mathilde=dict(skin=rgb('fccfae'),hair=rgb('f4efe6'),style='zoepfe',iris=rgb('4f9ad0'),dress=rgb('5f9e4a'),apron=rgb('fff4dc'),boots=BERRY,lash=True,shawl=rgb('e2524a'),hat='stroh',wide=1.12,sc=.92),
 pauline=dict(skin=rgb('c98f68'),hair=rgb('3a2430'),style='lang',iris=rgb('4a3020'),shirt=rgb('4f86d0'),pants=rgb('3a4f7e'),boots=rgb('8a4a3a'),vest=rgb('ffc93c'),hat='muetze',hatc=rgb('ffc93c'),lash=True,sc=1.0),
 enno=dict(skin=rgb('f6c79e'),hair=rgb('f3dc9a'),style='kurz',iris=rgb('3f9aa8'),shirt=rgb('3f8fc0'),pants=rgb('d8c49a'),boots=rgb('f2c33c'),stripes=True,sc=.80),
 fiete=dict(skin=rgb('e8ac84'),hair=rgb('b9bcc0'),style='kranz',iris=rgb('4f86b0'),shirt=rgb('f0bb3a'),pants=rgb('35507a'),boots=rgb('35507a'),beard=rgb('cfd2d4'),hat='muetze',hatc=rgb('c8473c'),wide=1.16,sc=1.02),
 linnea=dict(skin=rgb('ffe4d2'),hair=rgb('f7a8cf'),style='lang',iris=rgb('4fa08a'),dress=rgb('c9b2f4'),leafskirt=True,boots=rgb('b08fe0'),wings=True,wreath=True,lash=True,sc=.70),
 gast1=dict(skin=rgb('ffd9bc'),hair=rgb('c4562e'),style='zoepfe',iris=rgb('4a8a5a'),dress=rgb('7ab86a'),apron=WHITE,boots=WOODD,lash=True),
 gast2=dict(skin=rgb('9a6242'),hair=rgb('2e2026'),style='kurz',iris=rgb('4a2e20'),shirt=rgb('f2a03c'),pants=rgb('5a6a8a'),boots=WOODD),
 gast3=dict(skin=rgb('f3c8a4'),hair=rgb('3a2a2a'),style='dutt',iris=rgb('4a3426'),dress=rgb('b58af0'),apron=None,boots=rgb('5a4a6a'),lash=True),
)
def limb(g,a,b,c,r0,r1,col,kind='skin'): g.tube([a,b,c],r0,r1,col,kind,n=12)
def person(L,po,yaw=30):
    """po: legs(l,r) Grad, arms((pitch,spread),(pitch,spread)), z, lean, head(pitch,yaw), blink, mouth, sway, tool"""
    g=G(5); sc=L.get('sc',1); wd=L.get('wide',1); p=dict(legs=(0,0),arms=((8,12),(8,12)),z=0,lean=0,head=(0,0),blink=False,mouth='smile',sway=0,tool=None,tilt=0,brow=(0,0),sorge=0,gross=1,traene=False); p.update(po)
    BASE=T(0,0,p['z'])@R(0,0,yaw)@Sc(sc); g.push(BASE)
    skin=L['skin']; hip=.25; bc=L['boots']; pants=L.get('pants')
    for q,a in zip((-1,1),p['legs']):
        a=math.radians(a); kx=q*.052*wd; l=hip-.05; k=np.array([kx,-math.sin(a)*l*.55,hip-math.cos(a)*l*.55]); bend=max(0,-a)*.6; f=np.array([kx,-math.sin(a)*l+bend*.10,hip-math.cos(a)*l+max(0,-a)*.05])
        limb(g,(kx,0,hip+.05),k,f,.044 if pants is not None else .036,.038 if pants is not None else .031,skin if pants is None else pants,'skin' if pants is None else 'cloth')
        with g.at(*f,rx=math.degrees(-a)*.7): 
            g.lathe([(.040,-.02),(.046,.045),(.050,.05),(.050,.075),(.042,.08)],bc,'skin',14); g.ball(0,-.035,-.018,.046,.075,.034,col=bc,kind='skin',n=10); g.lathe([(.046,-.052),(.046,-.040)],dark(bc,.35),'skin',14)
    g.push(T(0,0,hip)@R(p['lean'],0,0)@T(0,0,-hip))
    dress=L.get('dress'); berry=isinstance(dress,str); dc=BERRY if berry else dress
    if dress is not None:
        n=48;prof=[(0,.095),(.12,.120),(.32,.150),(.55,.178),(.78,.200),(.95,.215),(1.0,.212)];V=[];F=[];C=[];zt,zb=.475,.215; sw=math.radians(p['sway'])
        def surf(t,a):
            r=np.interp(t,[x[0] for x in prof],[x[1] for x in prof])*wd; r*=1+.055*t*math.cos(a*9); z=zt-(zt-zb)*t+.012*t*math.cos(a*9+1); return np.array([r*math.cos(a)+math.sin(sw)*.11*t*t,r*math.sin(a)*.95+abs(math.sin(sw))*.0,z+.02*t*t*math.sin(sw)*math.cos(a)])
        for i in range(13):
            for k in range(n): V.append(surf(i/12,2*math.pi*k/n)); C.append((mix(dc,dark(dc,.18),.5-.5*math.cos(2*math.pi*k/n*9)) if i<11 else (WHITE if berry or L.get('apron') is not None else light(dc,.5))))
        for i in range(12):
            for k in range(n): F.append(((i+1)*n+k,(i+1)*n+(k+1)%n,i*n+(k+1)%n,i*n+k))
        g.raw(V,F,np.array(C),'cloth',True); g.lathe([(.001,.33),(.19*wd,.225)],dark(dc,.45),'cloth',20)
        if berry or L.get('stars'):
            for i,t in enumerate((.18,.36,.54,.72)):
                m=(10,12,14,16)[i]
                for k in range(m): s=surf(t,2*math.pi*(k+.5*(i%2))/m); s=s*np.array([1.012,1.012,1]); g.ball(*s,.0085,.0085,.0135,col=HONEY,kind='metal' if L.get('stars') else 'flat',n=6)
        if berry:
            for k in range(13): s=surf(.90,2*math.pi*k/13)*np.array([1.03,1.03,1]); a=2*math.pi*k/13; flower(g,s,.030,WHITE,5,up=(math.cos(a),math.sin(a),.25))
        if L.get('leafskirt'):
            for r in range(3):
                for k in range(12): a=2*math.pi*(k+.5*r)/12; s=surf(.12+.24*r,a)*np.array([1.03,1.03,1]); g.leaf(s,(math.cos(a)*.35,math.sin(a)*.35,-1),.13,.075,[LEAF,LEAFL,rgb('a8d86a')][(k+r)%3],up=(math.cos(a),math.sin(a),.2),bend=-.1)
        if L.get('apron') is not None:
            V=[];C=[]; 
            for i in range(9):
                for k in range(9): a=-math.pi/2+(k/8-.5)*1.45; V.append(surf(.04+.80*i/8,a)*np.array([1.045,1.045,1]))
            g.raw(V,[(i*9+k,(i+1)*9+k,(i+1)*9+k+1,i*9+k+1) for i in range(8) for k in range(8)],L['apron'],'cloth',True); heart3(g,(.0,-.185*wd,.33),.032,BERRY)
        g.lathe([(.098*wd,.462),(.100*wd,.485)],LEAF if berry else dark(dc,.25),'cloth',22,M=Sc(1,.9,1))
    top=dc if dress is not None else L['shirt']
    V_=[(0,0,.52,.088*wd,.072*wd,.078),(0,0,.57,.095*wd,.068,.05)]
    if dress is None: V_+=[(0,0,.42,.090*wd,.076*wd,.08),(0,0,.33,.088*wd,.074*wd,.075)]
    def tc(v):
        z=(np.linalg.inv(BASE)[:3,:3]@v+np.linalg.inv(BASE)[:3,3]); 
        if dress is None and z[2]<.37: return pants
        if L.get('stripes') and math.sin(z[2]*95)>.1: return WHITE
        return top
    blob(V_,top,'cloth',.011*sc,M=BASE@T(0,0,hip)@R(p['lean'],0,0)@T(0,0,-hip),colfn=tc)
    if dress is None: g.lathe([(.093*wd,.365),(.093*wd,.392)],WOODD,'skin',22,M=Sc(1,.88,1)); g.box(0,-.085*wd,.365,.035,.012,.03,HONEY,'metal')
    if L.get('vest') is not None:
        for q in(-1,1): g.ball(q*.055,-.012,.49,.052,.076,.115,col=L['vest'],kind='cloth',n=12)
    if L.get('straps') is not None:
        for q in(-1,1): g.tube([(q*.05,-.080,.38),(q*.052,-.082,.50),(q*.055,-.045,.605),(q*.05,.05,.60),(q*.045,.082,.45)],.013,.013,L['straps'],'skin',n=6)
    if berry:
        for k in range(9): a=2*math.pi*k/9; g.leaf((.035*math.cos(a),.03*math.sin(a),.622),(math.cos(a),math.sin(a),-.30),.115,.058,LEAF if k%2 else LEAFL,bend=.35)
        for x,z in((-.035,.53),(.035,.53),(0,.50),(-.05,.49),(.05,.49)): g.ball(x,-.078,z,.007,.006,.011,col=HONEY,kind='flat',n=6)
    if L.get('shawl') is not None: g.lathe([(.05,.63),(.10,.60),(.14,.52),(.135,.50)],L['shawl'],'cloth',22,cap=False)
    g.cyl(0,0,.59,.034,.07,skin,'skin')
    # Arme
    hands=[]
    for q,(pi_,sp) in zip((-1,1),p['arms']):
        sh=np.array([q*.092*wd,0,.585]); a=math.radians(pi_); s=math.radians(sp); d1=np.array([q*math.sin(s),-math.sin(a)*.9,-math.cos(a)*math.cos(s)]); d1/=np.linalg.norm(d1); el=sh+d1*.105; a2=a+math.radians(28); d2=np.array([q*math.sin(s)*.35,-math.sin(a2),-math.cos(a2)]); d2/=np.linalg.norm(d2); hd=el+d2*.105
        limb(g,sh,el,hd,.030,.023,skin if (dress is not None and not L.get('stars')) else top,'skin' if dress is not None and not L.get('stars') else 'cloth'); g.ball(*sh,.048,.046,.046,col=top if not berry else light(BERRY,.06),kind='cloth',n=10); g.ball(*(hd+d2*.012),.031,.030,.033,col=skin,kind='skin',n=10); hands.append(hd+d2*.02)
    if p['tool']=='kanne':
        h=hands[1]; g.push(T(h[0],h[1]-.05,h[2]-.05)@R(38,0,0)); c=rgb('d9824a'); g.lathe([(.055,-.05),(.052,.05),(.055,.055)],c,'metal',18); g.tube([(0,-.05,-.02),(0,-.12,.03),(0,-.16,.08)],.013,.010,c,'metal'); g.lathe([(.010,0),(.026,.02)],c,'metal',12,M=T(0,-.155,.075)@R(35,0,0)); g.tube([(0,.05,.045),(0,.10,.03),(0,.09,-.03),(0,.05,-.04)],.009,.009,c,'metal'); g.pop()
        for i in range(12+0): t=i/12; g.ball(h[0]+rv(g,-.03,.03),h[1]-.24-.10*t+rv(g,-.02,.02),h[2]-.03-.26*t,.008,.008,.014,col=rgb('a6defa'),kind='water',n=5)
    if p['tool']=='korb':
        h=(hands[0]+hands[1])/2; g.push(T(h[0],h[1]-.05,h[2]-.03)); g.lathe([(.07,-.05),(.095,.04),(.09,.045)],WOODL,'straw',18); g.tube([(-.09,0,.03),(0,0,.13),(.09,0,.03)],.009,.009,WOOD); [berry3(g,(rv(g,-.05,.05),rv(g,-.05,.05),.05+rv(g,0,.02)),.032,BERRY,HONEY) for _ in range(8)]; g.pop()
    if p['tool']=='saat':
        h=hands[1]; [g.ball(h[0]+rv(g,-.05,.05),h[1]-.03-rv(g,0,.10),h[2]-rv(g,.02,.24),.008,.006,.010,col=HONEY,kind='flat',n=5) for _ in range(12)]; h=hands[0]; sack(g,h[0],h[1]-.03,h[2]-.08,.05,mark=False)
    if p['tool']=='angel':
        h=hands[1]; a=np.array([h[0],h[1]+.05,h[2]-.05]); b=a+np.array([.02,-.80,.60]); g.tube([a,(a+b)/2+np.array([0,.02,.02]),b],.014,.005,rgb('b8803f'),'wood',n=8); g.tube([a-(b-a)*.06,a+(b-a)*.10],.019,.019,WOODD,'wood',n=8); g.lathe([(.022,-.012),(.022,.012)],HONEY,'metal',12,M=T(*(a+(b-a)*.16+np.array([.02,0,0])))@R(0,90,0))
    g.pop()
    # Kopf
    HM=T(0,0,hip)@R(p['lean'],0,0)@T(0,0,-hip)@T(0,-.005,.765)@R(p['head'][0],p['tilt'],p['head'][1]); g.push(HM); W=BASE@HM
    blob([(0,0,0,.158,.148,.150),(0,-.03,-.055,.118,.108,.095)],skin,'skin',.012*sc,M=W)
    hc=L['hair']; hk='hair'; st=L['style']
    for q in(-1,1): g.ball(q*.158,.005,-.025,.024,.018,.034,col=skin,kind='skin',n=8)
    if st!='kranz':
        cap=[(0,.030,.028,.174,.158,.160)]
        if st=='lang': cap+=[(0,.10,-.10,.150,.085,.15),(0,.10,-.22,.125,.065,.10)]+[(q*.135,.03,-.10,.042,.055,.13) for q in(-1,1)]
        if st=='locken': cap=[]; [g.ball(*(np.array([0,.03,.02])+d*np.array([.165,.155,.158])),.060,col=hc,kind=hk,n=9) for d in [np.array([math.cos(t)*math.cos(e),math.sin(t)*math.cos(e),math.sin(e)]) for e in(-.55,-.15,.3,.75,1.2) for t in np.linspace(0,6.283,max(4,int(15*math.cos(e))),endpoint=False)] if not(d[1]<-.45 and d[2]<.52)]; g.ball(0,.04,.02,.16,.14,.155,col=dark(hc,.2),kind=hk)
        # Gesicht freischneiden: Haube nur hinten/oben
        if cap:
            g2=cap[0]; blob([(0,.052,.036,.176,.142,.150),(0,.0,.085,.158,.140,.090)]+cap[1:],hc,hk,.012*sc,M=W)
        # Pony
        if st in('lang','dutt','zoepfe'):
            for i,(x,z,rz) in enumerate(((-.095,.085,38),(-.045,.108,20),(.012,.112,-4),(.062,.100,-24),(.105,.072,-42))): g.ball(x,-.108+abs(x)*.42,z,.046,.030,.062,col=light(hc,.06 if i%2 else 0),kind=hk,rot=(18,-rz,0),n=10)
        if st=='kurz':
            for i,x in enumerate((-.10,-.05,0,.05,.10)): g.ball(x,-.085+abs(x)*.4,.125 if L.get('hat')!='muetze' else .060,.046,.045,.045,col=light(hc,.08*(i%2)),kind=hk,rot=(20,x*300,0),n=10)
        if st=='dutt': g.ball(0,.05,.195 if L.get('hat')!='baecker' else .12,.068,.066,.060,col=hc,kind=hk,n=12)
        if st=='zoepfe':
            for q in(-1,1):
                for k in range(5): g.ball(q*(.165+.012*k),.02,-.05-.045*k,.036-.003*k,.034-.003*k,.032,col=light(hc,.05*(k%2)),kind=hk,n=10)
                g.ball(q*.215,.02,-.262,.022,col=BERRY,kind='cloth',n=8)
    else:
        for t in np.linspace(-.2,3.34,13): g.ball(.150*math.cos(t),.04+.115*math.sin(t),-.0+.02*math.sin(t*5),.046,.044,.052,col=hc,kind='cloth',n=9)
    # Gesicht
    for q in(-1,1):
        ex,ey,ez=q*.062,-.142,.000
        if p['blink']=='froh': g.tube([(ex-.028,ey-.0,ez-.008),(ex,ey-.010,ez+.016),(ex+.028,ey+.004*0,ez-.008)],.0062,.0062,EYE,'flat',n=6)
        elif p['blink']: g.tube([(ex-.028,ey,ez+.004),(ex,ey-.010,ez-.010),(ex+.028,ey,ez+.004)],.0062,.0062,EYE,'flat',n=6)
        else:
          with g.at(ex,ey,ez,sc=p['gross']):
            ex0,ey0,ez0=ex,ey,ez; ex=ey=ez=0
            g.ball(ex,ey+.004,ez,.033,.016,.043,col=WHITE,kind='skin',n=12); g.ball(ex,ey-.006,ez-.002,.026,.012,.036,col=L['iris'],kind='skin',n=12); g.ball(ex,ey-.012,ez-.002,.0165,.009,.024,col=EYE,kind='skin',n=10); g.ball(ex+.009,ey-.019,ez+.014,.0088,.004,.0095,col=(1,1,1),kind='glow',n=7); g.ball(ex-.008,ey-.018,ez-.015,.0045,.003,.0045,col=(1,1,1),kind='glow',n=5)
            g.tube([(ex-q*.018,ey-.010,ez+.0415),(ex-q*.004,ey-.0125,ez+.0465),(ex+q*.012,ey-.0115,ez+.0445),(ex+q*.026,ey-.006,ez+.034),(ex+q*.034,ey-.003,ez+.020)],.0032,.0050,dark(hc,.55),'flat',n=6)
            if L.get('lash'): (g.tube([(ex+q*.031,ey-.004,ez+.026),(ex+q*.043,ey+.003,ez+.030)],.0036,.0014,EYE,'flat',n=5),g.tube([(ex+q*.026,ey-.006,ez+.033),(ex+q*.037,ey+.001,ez+.041)],.0034,.0013,EYE,'flat',n=5))
            ex,ey,ez=ex0,ey0,ez0
        by=.072+p['brow'][(q+1)//2]; so=(p['sorge']+.011)*q; by+=.008; g.tube([(ex-.026,ey+.008,ez+by-.004+so),(ex,ey+.002,ez+by+.004),(ex+.026,ey+.010,ez+by-.004-so)],.0058,.0045,dark(hc,.25) if st!='kranz' else hc,'hair',n=5); g.ball(q*.098,-.112,-.052,.030,.014,.022,col=rgb('fb9c90'),kind='skin',n=9)
    g.ball(0,-.158,-.030,.013,.011,.010,col=mix(skin,rgb('f08a70'),.25),kind='skin',n=8)
    mz=-.066
    if p['mouth']=='lach': V=[(.034*math.cos(t),-.150+.0*t,mz+.012+.036*math.sin(t)) for t in np.linspace(math.pi,2*math.pi,10)]; g.raw([(x,y-.004+abs(x)*.25,z) for x,y,z in V],[tuple(range(10))],rgb('a8343c'),'flat'); g.ball(0,-.146,mz-.012,.016,.006,.009,col=rgb('f58a8a'),kind='skin',n=7); g.tube([(-.034,-.147,mz+.013),(0,-.156,mz+.010),(.034,-.147,mz+.013)],.004,.004,WHITE,'flat',n=5)
    elif p['mouth']=='klein': g.tube([(-.016,-.149,mz+.002),(0,-.152,mz-.005),(.018,-.149,mz+.006)],.0052,.0052,rgb('a4483f'),'flat',n=6)
    elif p['mouth']=='oh': g.ball(0,-.142,mz-.002,.014,.008,.018,col=rgb('a8343c'),kind='flat',n=9)
    else: g.tube([(-.034,-.142,mz+.012),(-.018,-.150,mz-.001),(0,-.152,mz-.006),(.018,-.150,mz-.001),(.034,-.142,mz+.012)],.0052,.0052,rgb('a4483f'),'flat',n=6)
    if p['traene']: [g.ball(q*.092,-.134,-.036,.0085,.006,.013,col=rgb('bfe8ff'),kind='eye',n=8) for q in(-1,1)]
    if L.get('beard') is not None: 
        b=L['beard']; [g.ball(.118*math.cos(t),-.045-.085*abs(math.sin(t)),-.085-.07*abs(math.sin(t))**2,.044,.040,.058,col=b,kind='cloth',n=9) for t in np.linspace(math.pi,2*math.pi,9)]; g.ball(0,-.105,-.165,.062,.045,.070,col=b,kind='cloth',n=10); [g.ball(q*.030,-.158,-.050,.034,.016,.016,col=b,kind='cloth',rot=(0,q*18,0),n=9) for q in(-1,1)]
    if L.get('stubble') is not None: blob([(.105*math.cos(t),-.040-.075*abs(math.sin(t)),-.088-.055*abs(math.sin(t))**2,.036,.030,.040) for t in np.linspace(math.pi+.1,2*math.pi-.1,9)],L['stubble'],'hair',.010,M=W)
    if L.get('glasses'): [g.tube([(q*.062+.042*math.cos(t),-.166+.012*abs(math.cos(t)),.042*math.sin(t)) for t in np.linspace(0,6.3,15)],.0045,.0045,HONEY,'metal',n=5) for q in(-1,1)]; g.tube([(-.02,-.168,.004),(0,-.172,.010),(.02,-.168,.004)],.0045,.0045,HONEY,'metal',n=5)
    if L.get('clip'): g.push(T(.120,-.075,.090)@R(20,20,40)); berry3(g,(0,0,-.01),.030,BERRY,HONEY); g.pop(); flower(g,(.098,-.105,.108),.030,WHITE,5,up=(.6,-1,.5))
    h=L.get('hat')
    if h=='stroh':
        hat(g,0,.01,.095,.148,M=T(0,.022,.088)@R(-9,0,0)); g.push(T(.10,-.115,.135)); berry3(g,(0,0,0),.032,BERRY,HONEY); g.pop(); [flower(g,(x,y,.135),.034,WHITE,5,up=(x*4,-1,.6)) for x,y in((.045,-.142),(-.01,-.146))]
    elif h=='muetze': g.ball(0,.02,.105,*((.172,.165,.080) if st=='kranz' else (.196,.190,.108)),col=L['hatc'],kind='cloth',n=14); g.ball(0,-.115 if st=='kranz' else -.135,.075,.115 if st=='kranz' else .130,.075,.016,col=dark(L['hatc'],.15),kind='cloth',rot=(12,0,0),n=10); g.ball(0,.02,.183 if st=='kranz' else .211,.018,col=L['hatc'],kind='cloth',n=6)
    elif h=='baecker': g.lathe([(.145,.075),(.148,.125)],WHITE,'cloth',24,M=T(0,.015,0)); [g.ball(.105*math.cos(t),.015+.10*math.sin(t),.170,.078,.075,.062,col=WHITE,kind='cloth',n=10) for t in np.linspace(0,6.28,8,endpoint=False)]; g.ball(0,.015,.195,.12,.115,.06,col=WHITE,kind='cloth',n=12)
    elif h=='kapitaen': g.lathe([(.158,.070),(.162,.115)],rgb('22385e'),'cloth',24,M=T(0,.015,0)); g.ball(0,.0,.135,.185,.175,.045,col=WHITE,kind='cloth',n=14); g.ball(0,-.135,.075,.105,.065,.012,col=rgb('22283a'),kind='fruit',rot=(14,0,0),n=10); flower(g,(0,-.158,.100),.026,HONEY,6,HONEY,up=(0,-1,.1),kind='metal')
    elif h=='zauber':
        c=rgb('4a4a9a'); g.lathe([(.27,.075),(.26,.088),(.150,.10),(.125,.20),(.075,.33),(.03,.45),(.001,.50)],c,'cloth',26,M=T(0,.02,0)@R(-8,0,0)); g.lathe([(.153,.095),(.146,.125)],HONEY,'cloth',26,M=T(0,.02,0)@R(-8,0,0)); [star3(g,(x,y,z),.026,HONEY) for x,y,z in((.06,-.115,.20),(-.05,-.10,.27),(.01,-.075,.36))]
    if L.get('scarf') is not None: c=L['scarf']; g.ball(0,.035,.082,.178,.168,.098,col=c,kind='cloth',n=16); [g.ball(q*.045,.18,.02,.05,.018,.03,col=c,kind='cloth',rot=(0,q*30,0),n=8) for q in(-1,1)]; [flower(g,np.array([0,.035,.082])+np.array([math.cos(t)*math.cos(e)*.178,math.sin(t)*math.cos(e)*.168,math.sin(e)*.098]),.022,WHITE,5,up=(math.cos(t),math.sin(t),1)) for t in np.linspace(3.4,6.0,6) for e in(.3,.85)]
    if L.get('wreath'):
        for i,t in enumerate(np.linspace(0,6.28,18,endpoint=False)): x,y=.158*math.cos(t),.02+.150*math.sin(t); g.leaf((x,y,.105),(math.cos(t),math.sin(t),.8),.06,.032,LEAF); flower(g,(x*1.04,y*1.04,.110),.034,[PINK,WHITE,LAV,HONEY][i%4],5,up=(math.cos(t),math.sin(t),.9))
    g.pop()
    if L.get('wings'):
        for q in(-1,1): g.leaf((q*.03,.075,.52),(q*1,.35,.75),.42,.24,rgb('d9f0ff'),up=(0,-1,.2),bend=0,kind='glass',shape=[.15,.7,1,.95,.35]); g.leaf((q*.03,.075,.48),(q*1,.35,-.25),.28,.17,rgb('e6dcff'),up=(0,-1,.2),bend=0,kind='glass',shape=[.15,.7,1,.95,.35])
    g.pop(); g.build()
W6=[math.sin(i*math.pi/3) for i in range(6)]
POSE={'idle_0':{},'idle_1':dict(blink=True),'idle_2':dict(sway=9,head=(0,5),arms=((8,16),(8,18)))}
for i,s in enumerate(W6): POSE[f'walk_{i}']=dict(legs=(32*s,-32*s),arms=((-30*s+6,12),(30*s+6,12)),z=.020*abs(math.cos(i*math.pi/3)),sway=6*s,lean=4)
POSE.update({'saeen_0':dict(arms=((35,10),(55,14)),tool='saat',lean=8,head=(12,0)),'saeen_1':dict(arms=((35,10),(75,30)),tool='saat',lean=10,head=(12,6)),
 'giessen_0':dict(arms=((20,14),(62,10)),tool='kanne',lean=7,head=(12,0)),'giessen_1':dict(arms=((20,16),(68,16)),tool='kanne',lean=9,head=(12,6),sway=5),
 'ernten_0':dict(arms=((66,8),(66,8)),tool='korb',mouth='lach',lean=2),'ernten_1':dict(arms=((74,8),(74,8)),tool='korb',mouth='lach',lean=-2,blink='froh',z=.02),
 'streicheln_0':dict(arms=((20,14),(78,10)),lean=14,head=(6,0),blink='froh'),'streicheln_1':dict(arms=((20,14),(62,16)),lean=16,head=(8,5),blink='froh'),
 'jubel_0':dict(arms=((168,22),(168,22)),mouth='lach',blink='froh',z=.0,legs=(-8,8)),'jubel_1':dict(arms=((172,34),(172,34)),mouth='lach',blink='froh',z=.16,legs=(-26,22),sway=8)})
POSE_A={'angeln_0':dict(arms=((40,-8),(58,-6)),tool='angel',head=(6,0)),'angeln_1':dict(arms=((40,-8),(58,-6)),tool='angel',head=(6,0),blink=True),'angeln_2':dict(arms=((66,-8),(96,-6)),tool='angel',lean=-9,mouth='lach',head=(-4,0),brow=(.016,.016)),'angeln_3':dict(arms=((168,22),(96,10)),tool='angel',mouth='lach',blink='froh',head=(-3,0))}
HILFE=dict(knut=['giessen'],frieda=['saeen'],anton=['ernten'],mila=['ernten','streicheln'],oskar=['ernten'],greta=['saeen','giessen'],bruno=['giessen','ernten'],jette=['saeen','giessen','ernten'])
def register(job):
    rect=(-.42,-.16,.42,1.22)
    for h in('heike','heike_hut'):
        for n,po in POSE.items(): job(f'{h}_{n}',lambda h=h,po=po:person(LOOK[h],po),ppu=210,spp=36,shadow=False,rect=rect)
        for n in ['idle_0']+[f'walk_{i}' for i in range(6)]: job(f'{h}_r_{n}',lambda h=h,po=POSE[n]:person(LOOK[h],po,yaw=205),ppu=210,spp=36,shadow=False,rect=rect)
    for c in LOOK:
        if c.startswith('heike'): continue
        job(f'npc_{c}_0',lambda c=c:person(LOOK[c],{}),ppu=200,spp=36,shadow=False,rect=(-.46,-.16,.46,1.38)); job(f'npc_{c}_1',lambda c=c:person(LOOK[c],dict(blink=True)),ppu=200,spp=36,shadow=False,rect=(-.46,-.16,.46,1.38)); job(f'npc_{c}_2',lambda c=c:person(LOOK[c],dict(arms=((8,12),(160,30)),mouth='lach',blink='froh')),ppu=200,spp=36,shadow=False,rect=(-.46,-.16,.46,1.38))

    for c,ps in HILFE.items():
        for i,w in enumerate((0,1,3,4)): job(f'npc_{c}_w{i}',lambda c=c,w=w:person(LOOK[c],POSE[f'walk_{w}']),ppu=200,spp=36,shadow=False,rect=(-.46,-.16,.46,1.38))
        for q in ps:
            for i in(0,1): job(f'npc_{c}_{q}_{i}',lambda c=c,q=q,i=i:person(LOOK[c],POSE[f'{q}_{i}']),ppu=200,spp=36,shadow=False,rect=(-.46,-.16,.46,1.38))
    for h in('heike','heike_hut'):
        for n,po in POSE_A.items(): job(f'{h}_{n}',lambda h=h,po=po:person(LOOK[h],po,yaw=104),ppu=300,spp=40,shadow=False,rect=(-.5,-.16,1.12,1.42))
