class HeadTex:
    def __init__(s,fn): d=np.load(H+'/'+fn); s.__dict__.update({k:d[k] for k in d.files})
    def pos(s,t,z):
        r=np.interp(np.abs(t),s.PT,s.PR); a,y=-r*np.cos(np.radians(t)),r*np.sin(np.radians(t)); f,h,b=(np.interp(z,s.HR[:,0],s.HR[:,k]) for k in (1,2,3)); return s.AX+np.where(a<0,a*(s.AX-f)/(s.AX-s.f0),a*(b-s.AX)/(s.b0-s.AX)),y*h/s.h0
    def face(s,f): z=s.zf[0]+(f.z-18)/15*(s.zf[1]-s.zf[0]); return (f.b,*s.pos(f.az,z),z)
    def back(s): t=100+np.clip(xx/128,0,1)*160; z=s.zb[0]+np.clip((yy-196.5)/59,0,1)*(s.zb[1]-s.zb[0]); return (box(0,196,128,256),*s.pos(np.where(t>180,t-360,t),z),z)
def grey(b,v): fill(b,160); C[b,:3]=np.broadcast_to(v,b.shape)[b][:,None]
def inp(U,V,pts):
    m=np.zeros_like(U,bool); j=len(pts)-1
    for i in range(len(pts)):
        (x1,y1),(x2,y2)=pts[i],pts[j]; m^=((y1>V)!=(y2>V))&(U<(x2-x1)*(V-y1)/(y2-y1+1e-9)+x1); j=i
    return m
def seg(U,V,pts,w):
    m=np.zeros_like(U,bool)
    for (x1,y1),(x2,y2) in zip(pts,pts[1:]): t=np.clip(((U-x1)*(x2-x1)+(V-y1)*(y2-y1))/((x2-x1)**2+(y2-y1)**2),0,1); m|=np.hypot(U-x1-t*(x2-x1),V-y1-t*(y2-y1))<w/2
    return m