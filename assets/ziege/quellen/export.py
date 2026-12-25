"""fertiges Modell als .blend und .glb (Figur + Kart, Spielfarbe Rot, seitenrichtig gespiegelt).   python export.py <ordner> neu|klassisch"""
import sys,os,bpy,numpy as np
H,S=sys.argv[-2:]; H=os.path.abspath(H); D=np.load(f'{H}/{S}_szene.npz'); bpy.ops.wm.read_factory_settings(use_empty=True)
img=bpy.data.images.load(f'{H}/{S}/KZIEGE_rot.png'); m=bpy.data.materials.new('KZIEGE'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.9; t=nt.nodes.new('ShaderNodeTexImage'); t.image=img; t.interpolation='Closest'; nt.links.new(t.outputs[0],b.inputs['Base Color']); img.pack()
pr=D['pr'].astype(str); F=D['F'][0]*[1,-1,1]; NAMEN={'k:body':'Kart','k:fL':'Vorderrad_L','k:fR':'Vorderrad_R','k:r':'Hinterraeder','k:w':'Lenkrad','head':'Kopf','torso':'Koerper'}
for p in np.unique(pr):
    if p in('pain','k:sign'): continue
    w=np.where(pr==p)[0]; V=F[w]; key=np.column_stack([D['gr'][w],np.round(V*256).astype(int)]); _,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); f=np.ravel(inv).reshape(-1,3)[:,[0,2,1]]; uv=D['uv'][w].reshape(-1,3,2)[:,[0,2,1]].reshape(-1,2)
    n=NAMEN.get(p,p); me=bpy.data.meshes.new(n); me.from_pydata((V[ix]/10).tolist(),[],f.tolist()); assert len(me.polygons)==len(f); u=me.uv_layers.new(name='UV'); u.data.foreach_set('uv',np.column_stack([uv[:,0],1-uv[:,1]]).ravel()); me.materials.append(m); me.shade_smooth(); bpy.context.scene.collection.objects.link(bpy.data.objects.new(n,me))
bpy.ops.wm.save_as_mainfile(filepath=f'{H}/{S}/ZIEGE_{S}.blend'); bpy.ops.export_scene.gltf(filepath=f'{H}/{S}/ZIEGE_{S}.glb',export_format='GLB'); print('EXPORT',S,len(bpy.data.objects))
