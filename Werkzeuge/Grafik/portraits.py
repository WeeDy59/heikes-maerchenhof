from people import *
import json,sys,re
EX=dict(froehlich=dict(mouth='lach',arms=((8,12),(60,30)),head=(0,-4)),
 neugierig=dict(mouth='klein',arms=((8,12),(92,-20)),head=(4,10),tilt=9,brow=(0,.020)),
 geruehrt=dict(mouth='smile',arms=((82,-26),(82,-26)),blink='froh',head=(8,-5),tilt=-6,traene=True,brow=(.010,.010),sorge=.012),
 stolz=dict(mouth='smile',arms=((-14,46),(-14,46)),blink=True,head=(-9,0),brow=(.006,.006)),
 ueberrascht=dict(mouth='oh',arms=((112,10),(112,10)),head=(-3,0),brow=(.022,.022),gross=1.14))
def cam(eye,tgt,fov,w,h,spp,name):
    s=bpy.context.scene; c=bpy.data.objects.new('camP',bpy.data.cameras.new('camP')); s.collection.objects.link(c); s.camera=c; c.data.type='PERSP'; c.data.sensor_fit='VERTICAL'; c.data.angle=math.radians(fov); c.data.clip_end=200; c.location=Vector(eye); c.rotation_euler=(Vector(tgt)-Vector(eye)).to_track_quat('-Z','Y').to_euler()
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100; s.cycles.samples=spp; s.render.filepath=f'{kit_out}/{name}.png'; bpy.ops.render.render(write_still=True); json.dump(dict(ppu=100,w=w,h=h,px=.5,py=0),open(f'{kit_out}/{name}.json','w'))
import kit; kit_out=kit.OUT
def light_():
    for o in bpy.data.objects:
        if o.type=='LIGHT': o.data.energy=2.35; o.data.color=(1,.94,.85); o.rotation_euler=Vector((.15,-1.5,1.35)).to_track_quat('Z','Y').to_euler()
D=np.array([1,-1,0])/S2
def portrait(who,ex):
    reset(); light_(); L=LOOK[who]; sc=L.get('sc',1); po=dict(dict(sorge=.007),**EX[ex])
    if who in('hinnerk','aurelius','fridolin','jonas') and ex=='geruehrt': po['arms']=((30,8),(84,-22))
    person(L,po,yaw=52); z=(.835 if who!='aurelius' else .90)*sc; tgt=np.array([0,0,z]); cam(tgt+D*3.4+np.array([0,0,.22]),tgt,(14.6 if who!='aurelius' else 17.5)*sc**.6,440,500,48,f'portrait_{who}_{ex}')
def vogel(ex):
    reset(); light_(); f=dict(froehlich=2,neugierig=0,geruehrt=1,stolz=1,ueberrascht=3)[ex]
    old=set(bpy.data.objects); puenktchen(f); bpy.context.view_layer.update(); M=Matrix((R(dict(stolz=-8,neugierig=6).get(ex,0),0,0)@R(0,dict(neugierig=12,geruehrt=-8).get(ex,0),24)).tolist())
    for o in [o for o in bpy.data.objects if o not in old]: o.matrix_world=M@o.matrix_world
    z=.24 if f<3 else .36; tgt=np.array([0,0,z]); cam(tgt+D*2.0+np.array([0,0,.18]),tgt,17 if f<3 else 21,440,500,48,f'portrait_puenktchen_{ex}')
WHO=[k for k in LOOK if not k.startswith('gast')]+['puenktchen']
if __name__=='__main__':
    k,n=int(sys.argv[1]),int(sys.argv[2]); pat=re.compile(sys.argv[3]) if len(sys.argv)>3 else None
    T_=[(w,e) for w in WHO for e in EX]; T_=[t for t in T_ if pat is None or pat.search('_'.join(t))]
    for w,e in T_[k::n]: vogel(e) if w=='puenktchen' else portrait(w,e)
