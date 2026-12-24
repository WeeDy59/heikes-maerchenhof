"""Eigener Modellbaukasten fuer Heikes Maerchenhof: prozedurale 3D-Modelle -> isometrische Sprites."""
import bpy, math, random, json, os
import numpy as np
from mathutils import Vector, Matrix, Euler
OUT=os.environ.get('OUT','/tmp/claude-0/s/238908589760/scratchpad/r3/raw')
os.makedirs(OUT,exist_ok=True)
S2=math.sqrt(2)
CAMR=np.array([1,1,0])/S2
EL=math.radians(30)
CAMU=np.array([-1*math.sin(EL)/S2,1*math.sin(EL)/S2,math.cos(EL)])
CAMF=np.cross(CAMU,CAMR)   # blickt ins Bild
def rgb(r,g=None,b=None):
    if g is None: r,g,b=(int(r[i:i+2],16) for i in (0,2,4))
    f=lambda v:(v/255/12.92 if v/255<=.04045 else ((v/255+.055)/1.055)**2.4)
    return np.array([f(r),f(g),f(b)])
def mix(a,b,t): return np.asarray(a)*(1-t)+np.asarray(b)*t
def dark(c,t=.3): return np.asarray(c)*(1-t)
def light(c,t=.3): return mix(c,[1,.95,.82],t)
# ------------------------------------------------------------------ Material
MATS={}
def mat(kind):
    if kind in MATS: return MATS[kind]
    m=bpy.data.materials.new(kind); 
    try: m.use_nodes=True
    except Exception: pass
    nt=m.node_tree; N=nt.nodes; L=nt.links; N.clear()
    out=N.new('ShaderNodeOutputMaterial'); p=N.new('ShaderNodeBsdfPrincipled'); L.new(p.outputs[0],out.inputs[0])
    col=N.new('ShaderNodeAttribute'); col.attribute_name='Col'
    tx=N.new('ShaderNodeAttribute'); tx.attribute_name='Tex'
    P=dict(rough=.75,spec=.25,sub=0,scale=(3,3,3),var=.22,bump=.25,detail=5,bevel=0,metal=0,trans=0,coat=0,sheen=0)
    P.update({
     'wood':dict(scale=(1.6,15,15),var=.5,bump=.5,bevel=.018,rough=.7),
     'plaster':dict(scale=(4,4,4),var=.16,bump=.35,bevel=.02,rough=.9),
     'shingle':dict(scale=(5,5,5),var=.35,bump=.35,bevel=.014,rough=.6),
     'stone':dict(scale=(6,6,6),var=.45,bump=.7,bevel=.03,rough=.85),
     'leaf':dict(scale=(9,9,9),var=.22,bump=.0,rough=.55,trans=.22,spec=.3),
     'fruit':dict(scale=(6,6,6),var=.12,bump=.03,rough=.26,spec=.5,sub=.12,coat=.35),
     'skin':dict(scale=(3,3,3),var=.05,bump=.0,rough=.55,sub=.18),
     'fur':dict(scale=(24,24,24),var=.16,bump=.28,rough=.85,sub=.06,sheen=.4),
     'cloth':dict(scale=(14,14,14),var=.10,bump=.10,rough=.8,sheen=.3),
     'hair':dict(scale=(2,26,26),var=.42,bump=.35,rough=.45,spec=.4),
     'straw':dict(scale=(2,30,30),var=.55,bump=.6,rough=.8),
     'metal':dict(scale=(5,5,5),var=.14,bump=.05,rough=.34,metal=.75,bevel=.012),
     'soil':dict(scale=(9,9,9),var=.6,bump=1.0,rough=.95),
     'eye':dict(var=0,bump=0,rough=.08,spec=.8,coat=1),
     'flat':dict(var=.05,bump=0,rough=.8),
     'water':dict(scale=(3,3,3),var=.18,bump=.12,rough=.08,spec=.7,coat=.6),
     'glow':dict(var=0,bump=0),
     'glass':dict(var=.05,bump=0,rough=.05,spec=.8,coat=1),
    }[kind])
    mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=P['scale']; L.new(tx.outputs['Vector'],mp.inputs[0])
    if P['var']>0 or P['bump']>0:
        nz=N.new('ShaderNodeTexNoise'); nz.inputs['Detail'].default_value=P['detail']; nz.inputs['Scale'].default_value=1; L.new(mp.outputs[0],nz.inputs['Vector'])
        mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.28; mr.inputs[2].default_value=.72; mr.inputs[3].default_value=1-P['var']; mr.inputs[4].default_value=1+P['var']*.6; L.new(nz.outputs[0],mr.inputs[0])
        mu=N.new('ShaderNodeVectorMath'); mu.operation='SCALE'; L.new(col.outputs['Color'],mu.inputs[0]); L.new(mr.outputs[0],mu.inputs['Scale']); L.new(mu.outputs[0],p.inputs['Base Color']); base=mu.outputs[0]
    else: L.new(col.outputs['Color'],p.inputs['Base Color']); base=col.outputs['Color']
    nrm=None
    if P['bevel']:
        bv=N.new('ShaderNodeBevel'); bv.samples=4; bv.inputs[0].default_value=P['bevel']; nrm=bv.outputs[0]
    if P['bump']>0:
        bu=N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=min(1,P['bump']); bu.inputs['Distance'].default_value=.02*max(1,P['bump']); L.new(nz.outputs[0],bu.inputs['Height'])
        if nrm: L.new(nrm,bu.inputs['Normal'])
        nrm=bu.outputs[0]
    if nrm: L.new(nrm,p.inputs['Normal'])
    I=p.inputs; I['Roughness'].default_value=P['rough']; I['Specular IOR Level'].default_value=P['spec']; I['Metallic'].default_value=P['metal']
    I['Coat Weight'].default_value=P['coat']; I['Coat Roughness'].default_value=.08; I['Sheen Weight'].default_value=P['sheen']
    if P['sub']: I['Subsurface Weight'].default_value=P['sub']; I['Subsurface Radius'].default_value=(.08,.035,.02); 
    if P['trans']:
        t=N.new('ShaderNodeBsdfTranslucent'); L.new(base,t.inputs[0]); ms=N.new('ShaderNodeMixShader'); ms.inputs[0].default_value=P['trans']; L.new(p.outputs[0],ms.inputs[1]); L.new(t.outputs[0],ms.inputs[2]); L.new(ms.outputs[0],out.inputs[0])
    if kind=='glow': L.new(col.outputs['Color'],I['Emission Color']); I['Emission Strength'].default_value=1.6
    MATS[kind]=m; return m
# ------------------------------------------------------------------ Geometrie
def T(x=0,y=0,z=0): return np.array([[1,0,0,x],[0,1,0,y],[0,0,1,z],[0,0,0,1.]])
def R(rx=0,ry=0,rz=0): return np.array(Euler((math.radians(rx),math.radians(ry),math.radians(rz)),'XYZ').to_matrix().to_4x4())
def Sc(x,y=None,z=None):
    if y is None: y=z=x
    return np.diag([x,y,z,1.])
class G:
    def __init__(s,seed=1): s.d={}; s.m=[np.eye(4)]; s.r=random.Random(seed)
    def push(s,M): s.m.append(s.m[-1]@M); return s
    def pop(s): s.m.pop(); return s
    def at(s,x=0,y=0,z=0,rx=0,ry=0,rz=0,sc=1):
        g=s
        class C:
            def __enter__(c): g.push(T(x,y,z)@R(rx,ry,rz)@Sc(sc))
            def __exit__(c,*a): g.pop()
        return C()
    def raw(s,V,F,col,kind,smooth=False,tex=None,M=None):
        V=np.asarray(V,float); A=s.m[-1] if M is None else s.m[-1]@M
        tex=V.copy() if tex is None else np.asarray(tex,float)
        tex=tex+np.array([s.r.random()*9,s.r.random()*9,s.r.random()*9])
        W=V@A[:3,:3].T+A[:3,3]
        if np.linalg.det(A[:3,:3])<0: F=[f[::-1] for f in F]
        c=np.asarray(col,float); 
        if c.ndim==1: c=np.tile(c,(len(V),1))
        b=s.d.setdefault((kind,smooth),dict(v=[],f=[],c=[],t=[],n=0))
        b['f'].extend([tuple(i+b['n'] for i in f) for f in F]); b['v'].append(W); b['c'].append(c); b['t'].append(tex); b['n']+=len(V)
    def j(s,col,a=.12):
        k=1+(s.r.random()*2-1)*a; h=(s.r.random()*2-1)*a*.35
        return np.clip(np.asarray(col)*k*np.array([1+h,1,1-h]),0,1)
    def box(s,x,y,z,sx,sy,sz,col,kind='wood',rx=0,ry=0,rz=0,jit=.08,taper=1):
        """Mittelpunkt x,y; z=Unterkante"""
        a,b=sx/2,sy/2; t=taper
        V=[(-a,-b,0),(a,-b,0),(a,b,0),(-a,b,0),(-a*t,-b*t,sz),(a*t,-b*t,sz),(a*t,b*t,sz),(-a*t,b*t,sz)]
        F=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
        VV=[];FF=[];TT=[]
        ax=[sx,sy,sz]; o=np.argsort([-q for q in ax],kind='stable')
        for f in F:
            n=len(VV); VV+= [V[i] for i in f]; FF.append((n,n+1,n+2,n+3))
        VV=np.array(VV); TT=VV[:,o]
        s.raw(VV,FF,s.j(col,jit),kind,False,TT,T(x,y,z)@R(rx,ry,rz))
    def beam(s,p,q,w,col,kind='wood',h=None,jit=.08):
        p=np.array(p,float);q=np.array(q,float); d=q-p; L=np.linalg.norm(d); h=h or w
        X=d/L; up=np.array([0,0,1.]) if abs(X[2])<.95 else np.array([0,1.,0]); Y=np.cross(up,X); Y/=np.linalg.norm(Y); Z=np.cross(X,Y)
        M=np.eye(4); M[:3,0]=X;M[:3,1]=Y;M[:3,2]=Z;M[:3,3]=p
        s.push(M); s.box(L/2,0,-h/2,L,w,h,col,kind,jit=jit); s.pop()
    def lathe(s,prof,col,kind='wood',n=20,smooth=True,M=None,cap=True,jit=.05):
        V=[];F=[];tt=[]; k=len(prof)
        for r,z in prof:
            for i in range(n):
                a=2*math.pi*i/n; V.append((r*math.cos(a),r*math.sin(a),z)); tt.append((z,r*math.cos(a),r*math.sin(a)))
        for i in range(k-1):
            for q in range(n): F.append((i*n+q,i*n+(q+1)%n,(i+1)*n+(q+1)%n,(i+1)*n+q))
        if cap: F.append(tuple(range((k-1)*n,k*n))); F.append(tuple(range(n-1,-1,-1)))
        s.raw(V,F,s.j(col,jit),kind,smooth,tt,M)
    def cyl(s,x,y,z,r,h,col,kind='wood',r2=None,n=20,smooth=True,M=None):
        r2=r if r2 is None else r2
        s.lathe([(r,0),(r2,h)],col,kind,n,smooth,T(x,y,z)@(M if M is not None else np.eye(4)))
    def ball(s,x,y,z,rx,ry=None,rz=None,col=(1,1,1),kind='fruit',rot=(0,0,0),n=14,jit=.04,col2=None,M=None):
        ry=rx if ry is None else ry; rz=rx if rz is None else rz
        V=[];F=[];C=[]; m=n*2; c0=s.j(col,jit); c1=c0 if col2 is None else s.j(col2,jit)
        for i in range(n+1):
            t=math.pi*i/n
            for q in range(m):
                a=2*math.pi*q/m; V.append((math.sin(t)*math.cos(a),math.sin(t)*math.sin(a),math.cos(t))); C.append(mix(c1,c0,.5+.5*math.cos(t)))
        for i in range(n):
            for q in range(m): F.append((i*m+q,(i+1)*m+q,(i+1)*m+(q+1)%m,i*m+(q+1)%m))
        F=[f for f in F]
        V=np.array(V); s.raw(V,F,np.array(C),kind,True,V*np.array([rx,ry,rz]),T(x,y,z)@R(*rot)@Sc(rx,ry,rz)@(M if M is not None else np.eye(4)))
    def tube(s,pts,r0,r1,col,kind='wood',n=8,smooth=True):
        P=[np.array(p,float) for p in pts]
        if len(P)>2:  # Catmull-Rom
            Q=[P[0]]+P+[P[-1]]; O=[]
            for i in range(1,len(Q)-2):
                for t in np.linspace(0,1,6,endpoint=False):
                    a,b,c,d=Q[i-1],Q[i],Q[i+1],Q[i+2]; O.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
            P=O+[P[-1]]
        V=[];F=[];tt=[]; k=len(P); up=np.array([.13,.21,.97]); L=0
        for i,p in enumerate(P):
            d=P[min(i+1,k-1)]-P[max(i-1,0)]; d/=np.linalg.norm(d)+1e-9; X=np.cross(up,d); X/=np.linalg.norm(X)+1e-9; Y=np.cross(d,X); r=r0+(r1-r0)*i/(k-1)
            if i: L+=np.linalg.norm(p-P[i-1])
            for q in range(n):
                a=2*math.pi*q/n; V.append(p+(X*math.cos(a)+Y*math.sin(a))*r); tt.append((L,r*math.cos(a),r*math.sin(a)))
        for i in range(k-1):
            for q in range(n): F.append((i*n+q,i*n+(q+1)%n,(i+1)*n+(q+1)%n,(i+1)*n+q))
        F+= [tuple(range((k-1)*n,k*n)),tuple(range(n-1,-1,-1))]
        s.raw(V,F,s.j(col,.05),kind,smooth,tt)
    def leaf(s,p,d,L,w,col,up=(0,0,1),bend=.25,kind='leaf',fold=.25,jit=.14,seg=3,shape=None):
        """Blatt ab p in Richtung d; gewoelbt."""
        p=np.array(p,float); d=np.array(d,float); d/=np.linalg.norm(d)+1e-9; u=np.array(up,float); X=np.cross(d,u); l=np.linalg.norm(X)
        if l<1e-3: X=np.array([1.,0,0])
        else: X/=l
        Z=np.cross(X,d); V=[];F=[]
        shape=shape or [0.12,.85,1,.62,0.04] 
        k=len(shape)
        for i in range(k):
            t=i/(k-1); c=p+d*L*t+Z*(-bend*L*t*t); ww=w*shape[i]/2
            V+=[c-X*ww+Z*fold*ww,c,c+X*ww+Z*fold*ww]
        for i in range(k-1):
            a=i*3; F+=[(a,a+1,a+4,a+3),(a+1,a+2,a+5,a+4)]
        c=s.j(col,jit); C=[c*(.86 if q%3==1 else 1) for q in range(len(V))]
        s.raw(V,F,np.clip(C,0,1),kind,True)
    def build(s,name='o'):
        obs=[]
        for (kind,sm),b in s.d.items():
            me=bpy.data.meshes.new(name); V=np.concatenate(b['v']); me.from_pydata(V.tolist(),[],b['f']); 
            a=me.attributes.new('Col','FLOAT_COLOR','POINT'); C=np.concatenate(b['c']); a.data.foreach_set('color',np.hstack([C,np.ones((len(C),1))]).ravel())
            t=me.attributes.new('Tex','FLOAT_VECTOR','POINT'); t.data.foreach_set('vector',np.concatenate(b['t']).ravel())
            me.materials.append(mat(kind)); me.polygons.foreach_set('use_smooth',[sm]*len(me.polygons)); me.update()
            o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); obs.append(o)
        return obs
    def pts(s): return np.concatenate([np.concatenate(b['v']) for b in s.d.values()])
def blob(parts,col,kind='fur',voxel=.03,smooth=6,name='blob',colfn=None,M=None):
    """Weich verschmolzene Ellipsoide: (x,y,z,rx,ry,rz[,rotx,roty,rotz])"""
    g=G(3)
    if M is not None: g.push(M)
    for q in parts:
        rot=q[6:9] if len(q)>6 else (0,0,0); g.ball(*q[:6],col=(1,1,1),kind='flat',rot=rot,n=12)
    o=g.build(name)[0]
    m=o.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=voxel; m.use_smooth_shade=True
    if smooth: k=o.modifiers.new('s','SMOOTH'); k.factor=.5; k.iterations=smooth
    dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o)
    n=len(me.vertices); co=np.zeros(n*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
    C=np.tile(np.asarray(col,float),(n,1)) if colfn is None else np.array([colfn(v) for v in co])
    for a in list(me.attributes):
        if a.name in('Col','Tex'): me.attributes.remove(a)
    a=me.attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.hstack([np.clip(C,0,1),np.ones((n,1))]).ravel())
    t=me.attributes.new('Tex','FLOAT_VECTOR','POINT'); t.data.foreach_set('vector',co.ravel())
    me.materials.clear(); me.materials.append(mat(kind)); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob); return ob
# ------------------------------------------------------------------ Szene
def reset():
    MATS.clear(); bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
    s.render.engine='CYCLES'; s.cycles.samples=int(os.environ.get('SPP','40')); s.cycles.use_denoising=True; s.cycles.max_bounces=5; s.cycles.transparent_max_bounces=6
    s.render.film_transparent=True; s.view_settings.view_transform='Standard'; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; s.cycles.filter_width=1.2
    s.render.use_persistent_data=False; s.cycles.seed=3
    w=bpy.data.worlds.new('w'); s.world=w
    try: w.use_nodes=True
    except Exception: pass
    bg=[n for n in w.node_tree.nodes if n.type=='BACKGROUND']
    bg=bg[0] if bg else w.node_tree.nodes.new('ShaderNodeBackground')
    bg.inputs[0].default_value=(.70,.80,1,1); bg.inputs[1].default_value=.78
    ou=[n for n in w.node_tree.nodes if n.type=='OUTPUT_WORLD'] or [w.node_tree.nodes.new('ShaderNodeOutputWorld')]
    w.node_tree.links.new(bg.outputs[0],ou[0].inputs[0])
    l=bpy.data.lights.new('sun','SUN'); l.energy=3.0; l.color=(1,.91,.74); l.angle=math.radians(9); o=bpy.data.objects.new('sun',l); s.collection.objects.link(o)
    o.rotation_euler=(-Vector((-.45,-.85,1.75))).to_track_quat('-Z','Y').to_euler()
    f=bpy.data.lights.new('fill','SUN'); f.energy=.8; f.color=(1,.82,.66); f.angle=1.5; f.use_shadow=False; o=bpy.data.objects.new('fill',f); s.collection.objects.link(o)
    o.rotation_euler=(-Vector((1,-.35,.5))).to_track_quat('-Z','Y').to_euler()
    return s
def scene_points(extra=None):
    P=[]
    for o in bpy.context.scene.objects:
        if o.type=='MESH' and not o.is_shadow_catcher and not o.hide_render:
            n=len(o.data.vertices); c=np.zeros(n*3); o.data.vertices.foreach_get('co',c); M=np.array(o.matrix_world); P.append(c.reshape(-1,3)@M[:3,:3].T+M[:3,3])
    return np.concatenate(P)
def render(name,ppu=128,shadow=True,rect=None,pad=.05,spp=None,extra=None):
    """rect=(x0,y0,x1,y1) in Bildschirmeinheiten relativ zum Ursprung"""
    s=bpy.context.scene
    P=scene_points(); X=P@CAMR; Y=P@CAMU
    if rect is None:
        g=.0; hz=max(0,P[:,2].max()) 
        x0,x1,y0,y1=X.min()-pad,X.max()+pad+(min(2.2,hz*.62+.12) if shadow else 0),Y.min()-pad-(.10 if shadow else 0),Y.max()+pad
    else: x0,y0,x1,y1=rect
    W=int(math.ceil((x1-x0)*ppu/4)*4); H=int(math.ceil((y1-y0)*ppu/4)*4); x1=x0+W/ppu; y1=y0+H/ppu
    if shadow:
        me=bpy.data.meshes.new('sh'); me.from_pydata([(-40,-40,0),(40,-40,0),(40,40,0),(-40,40,0)],[],[(0,1,2,3)]); o=bpy.data.objects.new('sh',me); s.collection.objects.link(o); o.is_shadow_catcher=True
    c=bpy.data.objects.get('cam')
    if not c: c=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); s.collection.objects.link(c); s.camera=c
    c.data.type='ORTHO'; c.data.ortho_scale=max(x1-x0,y1-y0); c.data.sensor_fit='AUTO'; c.data.clip_end=400
    ctr=CAMR*(x0+x1)/2+CAMU*(y0+y1)/2-CAMF*120*1.0
    M=np.eye(4); M[:3,0]=CAMR; M[:3,1]=CAMU; M[:3,2]=-CAMF; M[:3,3]=ctr; c.matrix_world=Matrix(M.tolist())
    s.render.resolution_x=W; s.render.resolution_y=H; s.render.resolution_percentage=100
    if spp: s.cycles.samples=spp
    s.render.filepath=f'{OUT}/{name}.png'; bpy.ops.render.render(write_still=True)
    json.dump(dict(ppu=ppu,w=W,h=H,px=-x0*ppu/W,py=-y0*ppu/H),open(f'{OUT}/{name}.json','w'))
