"""Ness measured from the sprites. All coordinates are SPRITE PIXELS: a = along the side view (minus = forward), y = sideways, z = up."""
import bpy,bmesh,sys,math,numpy as np
OUT=sys.argv[sys.argv.index('--')+1]; K=1.53
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
COL=dict(face=(.12,.5,.06),fur=(.1,.42,.05),captop=(.8,.02,.02),red=(.75,.01,.01),brim=(.005,.003,.004),lip=(.1,.42,.05),jaw=(1,.95,.1),cheek=(.75,0,0),mouth=(.2,0,0),torso=(.12,.45,.06),glove=(.7,.01,.01),white=(.85,.85,.85),yel=(1,.95,.1),sole=(.35,0,0),flip=(.7,.01,.01))
MT={}
for k,c in COL.items():
    m=bpy.data.materials.new(k); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=.8; m.diffuse_color=(*c,1); MT[k]=m
v3=lambda *a:np.array(a,float); unit=lambda v:np.asarray(v,float)/np.linalg.norm(v)
W=lambda p:(1-(p[0]+.5)/K,p[1]/K,(p[2]+1.6)/K)
def obj(name,V,F,part,mats,uvs):
    """uvs: per face a list of (u,v) per corner; what they mean depends on the material"""
    me=bpy.data.meshes.new(name); me.from_pydata([W(v) for v in V],[],F); l=me.uv_layers.new(name='p')
    for f,q in zip(me.polygons,uvs):
        for li,u in zip(f.loop_indices,q): l.data[li].uv=u
    N=sorted(set(mats)); [me.materials.append(MT[n]) for n in N]; me.polygons.foreach_set('material_index',[N.index(x) for x in mats])
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); me.shade_smooth()
    o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); o['part']=part; return o
def rings(name,R,part,mat,uv,c0=None,c1=None):
    """mat / uv: functions (row, segment) -> material, (row, point index, point) -> (u,v)"""
    n=len(R[0]); V=[p for r in R for p in r]; F=[]; M=[]; U=[]
    for r in range(len(R)-1):
        for i in range(n): j=(i+1)%n; F.append((r*n+i,r*n+j,(r+1)*n+j,(r+1)*n+i)); mt=mat(r,i); M.append(mt); U.append([uv(mt,r,i,R[r][i]),uv(mt,r,i+1,R[r][j]),uv(mt,r+1,i+1,R[r+1][j]),uv(mt,r+1,i,R[r+1][i])])
    for c,r in ((c0,0),(c1,len(R)-1)):
        if c is None: continue
        V.append(c); mt0=min(r,len(R)-2)
        for i in range(n): j=(i+1)%n; mt=mat(-1 if r==0 else len(R)-1,i); F.append((r*n+i,r*n+j,len(V)-1)); M.append(mt); U.append([uv(mt,r,i,R[r][i]),uv(mt,r,i+1,R[r][j]),uv(mt,-1 if r==0 else len(R),i+.5,c)])
    return obj(name,V,F,part,M,U)
def tz(lo,hi): return lambda mt,r,i,p:(.5,min(max((hi-p[2])/(hi-lo),0),1))
def ball(name,c,r,part,mat,seg=10,rg=5,ax=None,lo=None,hi=None):
    c=np.asarray(c,float); r=np.broadcast_to(r,3).astype(float); z=unit((0,0,1) if ax is None else ax); x=unit(np.cross((0,1.,0),z)) if abs(z[1])<.95 else v3(1,0,0); y=np.cross(z,x); q=lambda a,b:c+x*r[0]*math.sin(a)*math.cos(b)+y*r[1]*math.sin(a)*math.sin(b)+z*r[2]*math.cos(a)
    R=[[q(math.pi*(k+1)/(rg+1),2*math.pi*i/seg) for i in range(seg)] for k in range(rg)]; e=max(r); return rings(name,R,part,lambda a,b:mat,tz(c[2]-e if lo is None else lo,c[2]+e if hi is None else hi),q(0,0),q(math.pi,0))
def tube(name,P,rad,part,mat,n=8,lo=None,hi=None):
    P=[np.asarray(p,float) for p in P]; R=[]
    for i,p in enumerate(P): d=unit(P[min(i+1,len(P)-1)]-P[max(i-1,0)]); a=unit(np.cross(d,(0,0,1.) if abs(d[2])<.9 else (0,1.,0))); b=np.cross(d,a); R.append([p+a*rad[i]*math.cos(t)+b*rad[i]*math.sin(t) for t in np.arange(n)*2*np.pi/n])
    zs=[q[2] for r in R for q in r]; return rings(name,R,part,lambda a,b:mat,tz(min(zs) if lo is None else lo,max(zs) if hi is None else hi),P[0]-unit(P[1]-P[0])*rad[0]*.4,P[-1]+unit(P[-1]-P[-2])*rad[-1]*.4)

