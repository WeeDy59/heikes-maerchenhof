import bpy,time
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=32; s.cycles.use_denoising=True
print([e.identifier for e in s.cycles.bl_rna.properties['denoiser'].enum_items], s.cycles.denoiser)
bpy.ops.mesh.primitive_monkey_add(); 
c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); s.collection.objects.link(c); c.location=(5,-5,4); 
from mathutils import Vector
c.rotation_euler=(Vector((0,0,0))-c.location).to_track_quat('-Z','Y').to_euler(); s.camera=c
l=bpy.data.objects.new('l',bpy.data.lights.new('l','SUN')); l.data.energy=4; s.collection.objects.link(l)
s.render.film_transparent=True; s.render.resolution_x=s.render.resolution_y=400; s.render.filepath='/tmp/claude-0/s/238908589760/scratchpad/r3/t.png'
t=time.time(); bpy.ops.render.render(write_still=True); print('t',time.time()-t, bpy.app.version_string)
