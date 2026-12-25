Z=4
C=np.zeros((256*Z,256*Z,4)); Mk=np.zeros((256*Z,256*Z)); yy,xx=np.mgrid[0:256*Z,0:256*Z]; yy=(yy+.5)/Z; xx=(xx+.5)/Z
arr=lambda a:np.array([a]*3 if np.isscalar(a) else a,float)
def fill(sel,a,b=None,t=None,fur=None):
    """scalar colour = player colour (grey + blend mask), tuple = fixed colour"""
    if fur is None: fur=np.isscalar(a)
    a=arr(a); b=a if b is None else arr(b); t=np.zeros_like(xx) if t is None else np.clip(t,0,1)
    C[sel,:3]=(a+(b-a)*t[...,None])[sel]; C[sel,3]=255; Mk[sel]=fur
def box(x0,y0,x1,y1): return (xx>=x0)&(xx<x1)&(yy>=y0)&(yy<y1)
def inpoly(pts):
    im=Image.new('L',(256*Z,256*Z)); ImageDraw.Draw(im).polygon([(x*Z,y*Z) for x,y in pts],fill=1); return np.array(im)>0
# ---- strips: 8 px columns in the row y 80..144
STR={}
def strip(n,*st):
    """strip(name,top,bottom) or strip(name,(t,colour),(t,colour),...) ; repeat a t for a hard edge"""
    x=8*len(STR); assert x<256,'strips full'; STR[n]=(x,80,64); t=(yy-80)/64
    if len(st)==2 and not (isinstance(st[0],tuple) and len(st[0])==2): st=((0,st[0]),(1,st[1]))
    for (t0,a),(t1,b) in zip(st,st[1:]):
        if t1>t0: fill(box(x,80,x+8,144)&(t>=t0)&(t<=t1+1e-9),a,b,(t-t0)/(t1-t0))
def grad(n,lo,hi):
    X,Y,h=STR[n]; return lambda p,r=0,i=0:(X+4,Y+1+np.clip((hi-p[2])/(hi-lo),0,1)*(h-2))
def base(a=202,b=106):
    """strips everybody uses"""
    strip('fur',a,b); strip('furd',152,66); strip('furl',a+18,b+44); strip('white',(255,255,255),(150,154,168)); strip('black',(78,78,86),(10,10,12))
# ---- faces: 4 tiles 62x80 (normal L,R, pain L,R); az 0..100 deg from the front, z ZT..ZB
ZT,ZB=33.,18.
class Face:
    def __init__(f,s,pain): f.ox=(0 if s>0 else 64)+(128 if pain else 0); f.s=s; f.pain=pain; f.b=box(f.ox,0,f.ox+64,80); f.az=(xx-f.ox-.6)/61*100; f.z=ZT-(yy-.6)/78.8*(ZT-ZB)
    def egg(f,ca,cz,ra,rb,rot=0.):
        a=(f.az-ca)*.14; z=f.z-cz; c,q=np.cos(np.radians(rot)),np.sin(np.radians(rot)); return f.b&(((a*c+z*q)/(ra*.14))**2+((-a*q+z*c)/rb)**2<1)
    def poly(f,pts): return f.b&inpoly([(f.ox+.6+a/100*61,.6+(ZT-z)/(ZT-ZB)*78.8) for a,z in pts])
    def fill(f,sel,a,b=None,z=(ZT,ZB)): fill(sel&f.b,a,b,(z[0]-f.z)/(z[0]-z[1]))
    def line(f,pts,w,c=(14,14,18)):
        m=np.zeros_like(f.b)
        for p,q in zip(pts,pts[1:]):
            a=np.stack([f.az*.14,f.z],-1); p=np.array([p[0]*.14,p[1]]); d=np.array([q[0]*.14,q[1]])-p; t=np.clip(((a-p)@d)/(d@d),0,1); m|=np.hypot(*(np.moveaxis(a-p-t[...,None]*d,-1,0)))<w/2
        fill(m&f.b,c)
    def eye(f,c,r,lid=None,pupil=None,iris=None,white=((255,255,255),(198,204,220)),lash=0,rot=0.,shine=True,low=None):
        """lid=(z at az 0, rise per degree) cuts the top, low likewise the bottom; pupil=(az,z,ra,rb)"""
        e=f.egg(*c,*r,rot); L=(lid[0]+f.az*lid[1]) if lid else 99;
        if low: e&=f.z>low[0]+f.az*low[1]
        o=e&(f.z<L); f.fill(o,*white,z=(c[1]+r[1]*.4,c[1]-r[1]))
        if pupil:
            p=o&f.egg(*pupil)
            if iris: f.fill(p,iris); p=o&f.egg(pupil[0],pupil[1],pupil[2]*.62,pupil[3]*.68)
            f.fill(p,(8,8,10))
            if shine: f.fill(o&f.egg(pupil[0]-pupil[2]*.3,pupil[1]+pupil[3]*.42,pupil[2]*.32,pupil[3]*.27),(255,255,255))
        if lash:
            if lid: f.fill(f.egg(c[0],c[1],r[0]*1.1,r[1]*1.1,rot)&(f.z>=L-.05)&(f.z<L+lash),(14,14,18))
            else: f.fill(f.egg(c[0],c[1]+lash*.6,r[0]*1.06,r[1]*1.02,rot)&~f.egg(*c,*r,rot)&(f.z>c[1]),(14,14,18))
    def squeeze(f,c,w=2.6,h=1.7,th=.75,col=(14,14,18)):
        d=w/.14; f.line([(c[0]+d,c[1]+h),(c[0]-d*.9,c[1]),(c[0]+d,c[1]-h)],th,col)
def faces(fn,**k):
    for pain in (False,True):
        for s in (1,-1): fn(Face(s,pain))
X0=-3.6
azd=lambda p:np.degrees(np.arctan2(abs(p[1]),p[0]-X0))
def fuv(pain):
    def u(p,r=0,i=0):
        ox=(0 if p[1]>=0 else 64)+(128 if pain else 0); flat=np.hypot(p[1],p[0]-X0)<.1
        return (ox+.6+(50 if flat else min(azd(p),99))/100*61,np.clip(.6+(ZT-p[2])/(ZT-ZB)*78.8,.6,79.3))
    return u
# ---- other painted tiles
MUZ=lambda pain:(192,144+(24 if pain else 0),256,168+(24 if pain else 0))
def muzzle_uv(pain,u0,u1,z0,z1,ax=0):
    """ax=0: side projection (x), ax=1: front projection (y)"""
    x,y=MUZ(pain)[:2]; return lambda p,r=0,i=0:(x+.6+np.clip((p[ax]-u0)/(u1-u0),0,1)*62.8,y+.6+np.clip((z1-p[2])/(z1-z0),0,1)*22.8)
def muzzle_co(pain,u0,u1,z0,z1):
    x,y,x1,y1=MUZ(pain); return box(x,y,x1,y1),u0+(xx-x-.6)/62.8*(u1-u0),z1-(yy-y-.6)/22.8*(z1-z0)
def torso_paint(fn):
    """fn(sel,front,|y|,z)"""
    for ox,fr in ((0,True),(28,False)): fn(box(ox,144,ox+28,196),fr,(xx-ox-.6)/26.8*6,19-(yy-144.7)/50.5*13)
def tuv(p,r=0,i=0): return ((0 if p[0]>X0+.4 else 28)+.6+np.clip(abs(p[1])/6*26.8,0,26.8),144.7+np.clip((19-p[2])/13*50.5,0,50.5))
def sole_paint(fn): fn(box(56,144,96,196),(xx-76)/19,(yy-144)/52)     # sel, across -1..1, 0 toe..1 heel
X_=lambda:box(96,144,128,196)                                           # free 32x52 tile