# extra helpers for the second batch (exec'd after ncom and nlock)
def ear2(name,p,B,tip,mat,lo,hi,inn,h=.5,bul=.8,panel=(.14,.86,.1,.62,.8),off=.35,cone=True):
    """four-sided ear: B = front-inner, front-outer, back-outer, back-inner; the inner panel sits on the front-outer side"""
    B=[v3(*q) for q in B]; tip=v3(*tip); c=sum(B)/4; m=[]
    for q in B: k=q+(tip-q)*h; e=c+(tip-c)*h; m.append(k+unit(k-e)*bul)
    rings(name,[B,m],p,lambda r,i:mat,tz(lo,hi),c,tip); u0,u1,h0,h1,h2=panel; nr=unit(np.cross(B[1]-B[0],m[0]-B[0])); nr=nr*(1 if nr@((B[0]+B[1])/2-c)>0 else -1)
    e=lambda k,t:B[k]+(m[k]-B[k])*t/h if t<=h else m[k]+(tip-m[k])*(t-h)/(1-h)
    f=lambda u,t:e(0,t)+(e(1,t)-e(0,t))*u+nr*off
    V=[f(u0,h0),f(u1,h0),f(u1,min(h1,h)),f((u0+u1)/2,h2),f(u0,min(h1,h))]; V=V+[q-nr*(off+.9) for q in V]; g_=tz(lo,hi); FF=[(0,1,2,3,4),(5,6,7,8,9)]+[(i,(i+1)%5,(i+1)%5+5,i+5) for i in range(5)]; obj(name+'_innen',V,FF,p,[inn]*7,[[g_(0,0,0,V[i]) for i in q] for q in FF])
def muzz(name,p,c,ra,ry,L,mat,lo,hi,ex=1.0,n=18):
    """round jaw: L=(z,scale[,shift a])"""
    R=[]
    for q in L:
        z,k=q[:2]; sh=q[2] if len(q)>2 else 0; w=[]
        for x in np.arange(n)*2*np.pi/n: ca,sa=math.cos(x),math.sin(x); w.append(v3(c+sh-ra*k*np.sign(ca)*abs(ca)**ex,ry*k*np.sign(sa)*abs(sa)**ex,z))
        R.append(w)
    rings(name,R,p,mat if callable(mat) else (lambda r,i:mat),tz(lo,hi),v3(c,0,L[0][0]-.2),v3(c,0,L[-1][0]+.2))
def arm(S,s,sh,el,ha,mu,mf,ru,rf,mh,hr,cuff=None,shr=None,lo=8,hi=22,thumb=True,ms=None):
    sh,el,ha=v3(sh[0],s*sh[1],sh[2]),v3(el[0],s*el[1],el[2]),v3(ha[0],s*ha[1],ha[2]); f=unit(ha-el)
    ball('Schulter'+S,sh,shr or (ru*1.25,ru*1.2,ru*1.35),'uarm'+S,ms or mu,10,5,None,lo,hi); tube('Oberarm'+S,[sh,el],[ru,ru*.96],'uarm'+S,mu,8,lo,hi)
    ball('Ellbogen'+S,el,(rf*1.04,)*3,'farm'+S,mf,8,4,None,lo,hi); tube('Unterarm'+S,[el,ha-f*hr[0]*.8],[rf,rf*.94],'farm'+S,mf,8,lo,hi)
    if cuff: m,o,r,L=cuff; band('Stulpe'+S,'farm'+S,m,ha-f*o,f,r,L,lambda mt,a,b,q:(.5,min(max((ha[2]+5-q[2])/10,0),1)))
    ball('Hand'+S,ha,hr,'hand'+S,mh,12,6,None,ha[2]-hr[2],ha[2]+hr[2])
    if thumb: ball('Daumen'+S,ha+v3(.2,-s*hr[1]*.42,hr[2]*.66),(hr[0]*.44,hr[1]*.4,hr[2]*.42),'hand'+S,mh,8,4,None,ha[2]-hr[2],ha[2]+hr[2]*1.1)
    return f
def leg(S,s,hip,kn,an,mt,ms,rt,rs,lo=2,hi=13):
    hip,kn,an=(v3(q[0],s*q[1],q[2]) for q in (hip,kn,an)); tube('Oberschenkel'+S,[hip,kn],[rt,rt*.98],'thigh'+S,mt,9,lo,hi); ball('Knie'+S,kn,(rt*.99,)*3,'thigh'+S,mt,9,4,None,lo,hi); tube('Schienbein'+S,[kn,an],[rs,rs*.94],'shin'+S,ms,9,lo,hi); return kn,an
def wheel(da,dz):
    """move the steering wheel to the hands of the sprite and lengthen the column"""
    for o in list(sc.objects):
        if o.name in ('Lenkrad','Lenkrad_Steg'):
            for v in o.data.vertices: v.co.x-=da/K; v.co.z+=dz/K
        if o.name=='Lenksaeule': bpy.data.objects.remove(o)
    tube('Lenksaeule',[(min(-17.5,-7.2+da+2),0,2.4),(-7.2+da,0,14.0+dz)],[.95,.95],'k:body','kpost',6)
def body(R,mat,lo,hi,n=14,c0=None,c1=None):
    """rings (z,a0,length,width)"""
    rings('Rumpf',[[v3(a0-math.cos(t)*l,math.sin(t)*w,z) for t in np.arange(n)*2*np.pi/n] for z,a0,l,w in R],'torso',mat,tz(lo,hi),v3(R[0][1],0,R[0][0]+.5) if c0 is None else c0,v3(R[-1][1],0,R[-1][0]-.4) if c1 is None else c1)