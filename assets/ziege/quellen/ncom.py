# shared Blender helpers for the sprite-measured characters (exec'd; needs OUT)
exec(open(OUT+"/nb.py",encoding="utf8").read())
exec(open(OUT+"/kn_kart.py",encoding="utf8").read())
def mk(**k):
    for n,c in k.items():
        if n in MT: continue
        m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=.8; m.diffuse_color=(*c,1); MT[n]=m
G_=(.1,.42,.05); mk(back=G_,mid=G_,furd=(.05,.2,.02),furl=G_,black=(.01,.01,.012))
SAME={'back':'face'}
AZ=np.array([0,12,25,38,52,68,84,100,122,150,180,-150,-122,-100,-84,-68,-52,-38,-25,-12],float)
class Head:
    """rings (z, front a, half width, back a) that scale one plan curve around the axis AX"""
    def __init__(s,PL,HR,AX,zf,zb): PL=np.array(PL,float); s.HR,s.AX,s.zf,s.zb=HR,AX,zf,zb; s.f0,s.b0,s.h0=PL[0,0],PL[-1,0],PL[:,1].max(); s.PT=np.degrees(np.arctan2(PL[:,1],AX-PL[:,0])); s.PR=np.hypot(PL[:,1],AX-PL[:,0])
    def at(s,t,f,h,b): r=np.interp(abs(t),s.PT,s.PR); a,y=-r*math.cos(math.radians(t)),r*math.sin(math.radians(t)); return s.AX+a*((s.AX-f)/(s.AX-s.f0) if a<0 else (b-s.AX)/(s.b0-s.AX)),y*h/s.h0
    def pt(s,t,z,off=0.): f,h,b=(np.interp(z,[q[0] for q in s.HR],[q[k] for q in s.HR]) for k in (1,2,3)); a,y=s.at(t,f-off,h+off,b+off); return v3(a,y,z)
    def mesh(s,p,c0,c1):
        n=len(AZ); R=[[v3(*s.at(t,f,h,b),z) for t in AZ] for z,f,h,b in s.HR]; fm=lambda r,i:'face' if abs(AZ[i])<=100 and abs(AZ[(i+1)%n])<=100 else 'back'
        def fu(mt,r,i,q):
            if mt=='back': t=180. if i!=int(i) or r<0 or r>=len(s.HR) else AZ[int(i)%n]%360; return ((t-100)/160,(q[2]-s.zb[0])/(s.zb[1]-s.zb[0]))
            t=AZ[int(i)%n]; t=0 if i in (0,n) else t; side=1 if i<n/2 else -1; return (side*(abs(t)/1000+.0001),(q[2]-s.zf[0])/(s.zf[1]-s.zf[0]))
        rings('Kopf_'+p,R,p,fm,fu,v3(*c0),v3(*c1))
    def save(s,fn): np.savez(OUT+'/'+fn,HR=np.array(s.HR),PT=s.PT,PR=s.PR,AX=s.AX,f0=s.f0,b0=s.b0,h0=s.h0,zf=s.zf,zb=s.zb)
def spike(name,p,mat,A,B,w,t,sd,lo,hi,mid=.7,bend=(0,0,0),n=6):
    """tuft: base, soft middle, tip; w along sd, t across"""
    A,B=v3(*A),v3(*B); d=unit(B-A); sd=v3(*sd); sd=unit(sd-d*(sd@d)); nn=np.cross(d,sd); q=lambda c,k:[c+sd*w*k*math.cos(x)+nn*t*k*math.sin(x) for x in np.arange(n)*2*np.pi/n]
    rings(name,[q(A,1),q(A+(B-A)*.5+v3(*bend),mid)],p,lambda a,b:mat,tz(lo,hi),A-d*.5,B)
def leaf(name,p,P,W_,T,tip,mat,uv,n=10,c0=None):
    """flat body along a path in the middle plane: half widths W_ (y), thickness T"""
    P=[v3(*q) for q in P]; tip=v3(*tip); q=P+[tip]; R=[]
    for i,c in enumerate(P): d=unit(q[i+1]-q[max(i-1,0)]); sd=unit(np.cross(d,np.cross((0,1.,0),d))); nu=np.cross(d,sd); nu=nu*(1 if nu[2]>=0 or abs(nu[2])<.3 and nu[0]>0 else -1); R.append([c+nu*T[i]*math.cos(x)+sd*W_[i]*math.sin(x) for x in np.arange(n)*2*np.pi/n])
    rings(name,R,p,mat,uv,P[0]-unit(P[1]-P[0])*.6 if c0 is None else v3(*c0),tip)
def band(name,p,mat,c,d,r,L,uv=None,n=10):
    """short ring around a limb: L = (offset along d, radius factor)"""
    c=v3(*c); d=unit(d); e1=unit(np.cross(d,(0,0,1.) if abs(d[2])<.9 else (0,1.,0))); e2=np.cross(d,e1); R=[[c+d*x+(e1*math.cos(t)+e2*math.sin(t))*r*k for t in np.arange(n)*2*np.pi/n] for x,k in L]; rings(name,R,p,lambda a,b:mat,uv or (lambda mt,a,b,q:(.5,min(max(a/(len(L)-1),0),1))),c+d*L[0][0],c+d*L[-1][0])
def boot(S,s,O,mid,fa,ba,z0,z1,side,rim=None,inset=(.88,.93),dep=1.0):
    O=np.array(O,float); n=len(O); mid=np.array(mid,float); I=mid+(O-mid)*inset; hw=np.abs(I[:,0]-mid[0]).max(); B=lambda z:np.interp(z,*ba)
    V=[v3(fa,s*q[0],q[1]) for q in I]+[v3(fa+dep,s*q[0],q[1]) for q in O]+[v3(B(q[1])-.6,s*(mid[0]+(q[0]-mid[0])*.93),q[1]) for q in O]+[v3(B(q[1])+.8,s*q[0],q[1]) for q in mid+(O-mid)*[.62,.82]]
    tv=lambda q:(.5,min(max((z1-q[1])/(z1-z0),0),1)); F=[tuple(range(n))]; U=[[((q[0]-mid[0])/hw,(q[1]-z0)/(z1-z0)) for q in I]]; M=['sole']
    for a in (0,1,2):
        for i in range(n): j=(i+1)%n; F.append((a*n+i,a*n+j,a*n+n+j,a*n+n+i)); U.append([tv(O[i]),tv(O[j]),tv(O[j]),tv(O[i])]); M.append(rim if rim and a==0 else side)
    F.append(tuple(range(3*n,4*n))); U.append([tv(q) for q in O]); M.append(side); obj('Stiefel'+S,V,F,'foot'+S,M,U)
def sect(name,p,rows,top,mats,uv,c0,c1,up=.88):
    """muzzle along a: rows (a, half width, z top, z split, z bottom); 12 points, the split sits at the widest point"""
    R=[]
    for a,w,zt,zs,zb in rows: h=[(0,zt),(top*w,zt-(zt-zs)*.08),(w*up,zt-(zt-zs)*.45),(w,zs),(w*.86,zb+(zs-zb)*.35),(w*.5,zb+(zs-zb)*.06)]; R.append([v3(a,y,z) for y,z in h]+[v3(a,0,zb)]+[v3(a,-y,z) for y,z in h[:0:-1]])
    rings(name,R,p,mats,uv,v3(*c0),None if c1 is None else v3(*c1))
