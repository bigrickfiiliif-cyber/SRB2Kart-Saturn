
def lock(name,p,P,w,t,sd,mats,lo,hi,n=8):
    """hair strand along a path: half width w along sd, thickness t; last point = tip; one material per row"""
    P=[v3(*q) for q in P]; R=[]; sd=v3(*sd)
    for i,c in enumerate(P[:-1]): d=unit(P[i+1]-P[max(i-1,0)]); a=unit(sd-d*(sd@d)); b=np.cross(d,a); R.append([c+a*w[i]*math.cos(x)+b*t[i]*math.sin(x) for x in np.arange(n)*2*np.pi/n])
    rings(name,R,p,lambda r,i:mats[min(max(r,0),len(mats)-1)],tz(lo,hi),P[0]-unit(P[1]-P[0])*w[0]*.4,P[-1])
