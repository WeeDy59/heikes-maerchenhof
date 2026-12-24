from mock import *
m=Mock(1,72)
for n,x,y in(('bld_barn',-10.4,4.5),('bld_farmhouse',-5.3,4.25),('bld_well',-1.9,4.0),('bld_windmill',.7,4.45),('bld_bridge',3.25,5.87),('bld_stand',6.6,4.05),('bld_market',10.2,4.2)): m.put(n,x,y,layer=1)
m.put('bld_blades_0',.7+(0+-.88)*.70711,4.45+(-.88-0)*.35355+1.86*.866,layer=2)
def plot(gx,gy,w,h,c,wet=0,s=3):
    cx,cy=gx+(w-1)/2,gy+(h-1)/2; m.cell(f'plot_{w}x{h}'+('_wet' if wet else ''),cx,cy,layer=0)
    for a in range(w):
        for b in range(h): m.cell(f'crop_{c}_{s}',gx+a,gy+b)
cs=['walderdbeere','weizen','karotte','sonnenblume','lavendel','kuerbis','salat','rose','mais','tulpe','himbeere','tomate']
i=0
for a in range(4):
    for b in range(3): plot(-5+a*2,-2+b*2,2,2,cs[i],i%3==0,3 if i%4 else 2); i+=1
for a in range(4): plot(-6,-3+a,1,1,cs[a+3],0,1+a%3)
m.cell('st_huhn',5.5,1.5); m.cell('st_schaf',2,6.5); m.cell('st_kuh',6,5.5)
for a in range(3): m.cell('ani_huhn_%d'%(a%3),5.4+a*.45,1.1-a*.3)
m.cell('ani_schaf_0',2.0,6.1); m.cell('ani_schaf_2',2.7,5.7); m.cell('ani_kuh_0',6.5,5.1)
for a,t in enumerate(('apfelbaum_1','kirschbaum_1','orangenbaum_1','pflaumenbaum_1','apfelbaum_0')): m.cell('tree_'+t,-7.5+a*1.0,1.5+a*1.0)
m.cell('deco_rosenbogen',-.0,5.3); m.cell('deco_laterne',3.7,-.8); m.cell('deco_gartenzwerg',4.6,-1.6); m.cell('deco_erdbeer_pavillon',8.3,2.0); m.cell('ws_marmelade',-3.0,6.2)
m.cell('heike_hut_idle_0',3.6,.8); m.put('npc_fridolin_0',2.2,3.6,layer=1); m.put('npc_berta_0',-3.4,3.5,layer=1); m.put('npc_clara_0',8.2,3.5,layer=1)
m.done(R+'mock1.png',(-13,-7.5,13,9.8))
