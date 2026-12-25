# executed inside the Blender script of a character: the empty kart of the sprite template, in sprite pixels (a forward = minus)
COL.update(ktread=(.03,.03,.03),kside=(.03,.03,.03),khub=(.8,.8,.8),kbody=(.1,.45,.05),kchrome=(.8,.8,.8),kseat=(.12,.12,.12),kdark=(.02,.02,.02),kpanel=(.5,.5,.5),kpost=(.06,.06,.06))
for k_ in COL:
    if k_ not in MT:
        m=bpy.data.materials.new(k_); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*COL[k_],1); b.inputs['Roughness'].default_value=.8; m.diffuse_color=(*COL[k_],1); MT[k_]=m
def kbox(name,part,mat,P,lo=None,hi=None,mats=None):
    """box from 8 corners: 4 of the front end, 4 of the back end (each y-,z- / y+,z- / y+,z+ / y-,z+)"""
    F=[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]; z=[p[2] for p in P]; t=tz(min(z) if lo is None else lo,max(z) if hi is None else hi)
    o=obj(name,[v3(*p) for p in P],F,part,mats or [mat]*6,[[t(0,0,0,P[i]) for i in f] for f in F]); o['flat']=1; return o
def bx(name,part,mat,a0,a1,y0,y1,z0,z1,**k): return kbox(name,part,mat,[(a,y,z) for a in (a0,a1) for y,z in ((y0,z0),(y1,z0),(y1,z1),(y0,z1))],**k)
def kwheel(name,part,a,z,r,y0,y1,s,hub,n=12):
    """tyre with rounded shoulders; hub on the outer side"""
    T=np.arange(n)*2*np.pi/n+np.pi/n; ring=lambda q,y:[v3(a-math.sin(t)*q,s*y,z+math.cos(t)*q) for t in T]
    R=[ring(r*.80,y0),ring(r,y0+1.1),ring(r,y1-1.1),ring(r*.84,y1),ring(hub+.7,y1-.1)]
    top=lambda mt,rr,i,q:(.5,min(max((z+r-q[2])/(2*r),0),1)) if mt=='ktread' else (.5,{0:.95,2:0,3:.35,4:.8,-1:1}.get(rr,1))
    rings(name,R,part,lambda rr,i:'ktread' if rr in(0,1,2) else 'kside',top,v3(a,s*y0,z),None)
    H=[ring(hub+.7,y1-.1),ring(hub,y1+.15),ring(hub*.62,y1+.5)]; rings(name+'_Nabe',H,part,lambda rr,i:'khub',lambda mt,rr,i,q:(.5,{0:1,1:.55,2:.1,3:0}[rr]),None,v3(a,s*(y1+.6),z))
def build_kart():
    for s in (1,-1):
        S='L' if s>0 else 'R'
        kwheel('Vorderrad'+S,'k:f'+S,-21.4,3.4,5.7,12.6,21.6,s,2.1); kwheel('Hinterrad'+S,'k:r',19,4.9,7.2,13.6,23.2,s,3.0)
        tube('Achse_v'+S,[(-20.6,s*7,2.6),(-21.4,s*13.2,3.4)],[1.2,1.2],'k:body','kpost',6)
        # white corner blocks and the bent bars in front of the feet
        bx('Block'+S,'k:body','kchrome',-24.0,-19.6,*sorted((s*7.6,s*11.6)),-1.6,2.2)
        bx('Buegel_a'+S,'k:body','kchrome',-22.4,-21.0,*sorted((s*9.9,s*11.1)),2.2,8.0,lo=-2,hi=9); bx('Buegel_b'+S,'k:body','kchrome',-22.4,-21.0,*sorted((s*2.0,s*11.1)),6.8,8.0,lo=3,hi=9)
        # exhaust: widening pipe with a thick ring and a dark opening
        Y=s*9.9; T=np.arange(10)*np.pi/5; ring=lambda a,r,z:[v3(a,Y+math.sin(t)*r,z+math.cos(t)*r) for t in T]
        rings('Auspuff'+S,[ring(15,1.7,11.4),ring(22,2.2,12.2),ring(24.6,3.1,12.5),ring(26.0,3.0,12.5),ring(26.0,1.5,12.5),ring(24.4,1.3,12.5)],'k:body',lambda r,i:'kdark' if r>=4 else 'kchrome',lambda mt,r,i,q:(.5,.5) if mt=='kdark' else (.5,min(max((15.6-q[2])/6.2,0),1)),v3(15,Y,11.4),v3(24.4,Y,12.5))
        # rear body: side legs
        kbox('Heck_Bein'+S,'k:body','kbody',[(a,s*y,z) for a in (15.5,25.2) for y,z in ((7.7,-1.4),(12.4,-1.4),(12.6,5.8),(7.7,5.8))],lo=-2.5,hi=9.4)
        bx('Hinterachse'+S,'k:r','kpost',17.8,20.2,*sorted((s*12,s*14)),3.7,6.1)
    # floor pan: narrow nose, wider along the seat, light rail at the sides
    C=[(-24.4,6.4),(-23.4,7.6),(-15,8.6),(-9,9.4),(13,9.4)]; R=[]
    for a,w in C: R.append([v3(a,y*w,z) for y,z in ((-.82,-1.7),(-1,-.6),(-1,1.5),(-.88,2.5),(.88,2.5),(1,1.5),(1,-.6),(.82,-1.7))])
    rings('Boden',R,'k:body',lambda r,i:'kbody',lambda mt,r,i,q:(.5,.72 if int(i)%8 in (3,4) and False else min(max((2.6-q[2])/4.6,0),1)),v3(-24.5,0,.4),v3(13,0,.4))
    # rear: green cross beam, grey panel, white engine block, dark cylinders
    kbox('Heck','k:body','kbody',[(15.5,-12.6,5.8),(15.5,12.6,5.8),(15.5,11.4,9.4),(15.5,-11.4,9.4),(25.4,-12.6,5.8),(25.4,12.6,5.8),(24.6,11.4,9.4),(24.6,-11.4,9.4)],lo=-2.5,hi=9.4)
    bx('Blech','k:body','kpanel',15.5,24.4,-7.7,7.7,-1.2,5.8); bx('Motor','k:body','kchrome',15.6,23.6,-6.6,6.6,9.4,12.0,lo=6,hi=12.4)
    for y in (-4,0,4): bx(f'Zylinder{y}','k:body','kseat',16.4,21.4,y-1.6,y+1.6,12.0,15.2,lo=8,hi=17)
    # bucket seat: cross sections along the back line, open to the inside
    Q=[(-6.8,4.6,6.6,1.6),(-4.2,2.0,8.6,5.0),(2,.9,9.4,6.0),(8.6,1.5,9.7,7.0),(12.6,5.5,10.5,4.8),(15.6,11.8,11.5,5.6),(17.3,16.8,10.2,5.6),(16.6,20.6,6.4,4.6)]; P=np.array([(a,z) for a,z,_,_ in Q]); R=[]
    for k,(a,z,w,h) in enumerate(Q):
        d=P[min(k+1,7)]-P[max(k-1,0)]; d=d/np.hypot(*d); n=np.array([-d[1],d[0]]); at=lambda y,t:v3(a+n[0]*t,y*w,z+n[1]*t); e=1.5 if k<5 else 2.8
        R.append([at(0,0),at(.62,.1),at(.94,h*.45),at(1,h*.85),at(.93,h),at(.8,h*.8),at(.6,e+.3),at(0,e),at(-.6,e+.3),at(-.8,h*.8),at(-.93,h),at(-1,h*.85),at(-.94,h*.45),at(-.62,.1)])
    rim=lambda i:{4:.0,3:.18,5:.35,2:.45,6:.7,7:.75,1:.65,0:.7}[min(int(i)%14,14-int(i)%14)] if int(i)%14 else .7
    rings('Sitz',R,'k:body',lambda r,i:'kseat',lambda mt,r,i,q:(.5,rim(i) if r<6 or 3<=int(i)%14<=11 else (.4 if r==6 else .12)),np.mean(R[0],0),np.mean(R[-1],0))
    # steering wheel: ring + bar on a slanted column that ends between the feet
    c=v3(-6.9,0,14.4); up=unit((-.5,0,.86)); sd=v3(0,1,0); nr=np.cross(up,sd); n=12; R=[]
    for t in np.arange(n)*2*np.pi/n: o=sd*math.cos(t)*4.9+up*math.sin(t)*3.7; u=unit(o); R.append([c+o+u*.75,c+o+nr*.75,c+o-u*.75,c+o-nr*.75])
    V=[p for r in R for p in r]; F=[(i*4+k,i*4+(k+1)%4,(i+1)%n*4+(k+1)%4,(i+1)%n*4+k) for i in range(n) for k in range(4)]; g_=tz(9,19); obj('Lenkrad',V,F,'k:w',['kseat']*len(F),[[g_(0,0,0,V[i]) for i in f] for f in F])
    bx('Lenkrad_Steg','k:w','kpost',-7.6,-6.4,-4.4,4.4,13.6,14.8); tube('Lenksaeule',[(-17.5,0,2.4),(-7.2,0,14.0)],[.95,.95],'k:body','kpost',6)
def export_npz():
    X=dict(P=[],uv=[],part=[],mat=[],grp=[]); G={}
    for g,o in enumerate(sc.objects):
        bm=bmesh.new(); bm.from_mesh(o.data); l=bm.loops.layers.uv['p']; id_=bm.faces.layers.int.new('id'); bm.faces.ensure_lookup_table()
        for k,f in enumerate(bm.faces): f[id_]=k
        bmesh.ops.triangulate(bm,faces=bm.faces,ngon_method='EAR_CLIP')
        for f in bm.faces: mt=o.data.materials[f.material_index].name; key=(g,globals().get('SAME',{}).get(mt,mt),f[id_] if 'flat' in o else -1); X['P'].append([q.vert.co[:] for q in f.loops]); X['uv'].append([q[l].uv[:] for q in f.loops]); X['part'].append(o['part']); X['mat'].append(mt); X['grp'].append(G.setdefault(key,len(G)))
        bm.free()
    np.savez(OUT+'/'+NPZ,**{k:np.array(v) for k,v in X.items()})
    for o in sc.objects: o.hide_viewport=o.hide_render=o['part']=='pain'
    bpy.ops.wm.save_as_mainfile(filepath=OUT+'/'+BLEND)
    from collections import Counter; c=Counter(X['part']); print('TRIS driver',sum(v for k,v in c.items() if k!='pain' and k[:2]!='k:'),'kart',sum(v for k,v in c.items() if k[:2]=='k:'),dict(c))
