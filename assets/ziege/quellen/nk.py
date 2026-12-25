# body of the classic drivers: small trunk, thin limbs, big mitts (exec'd after nx.py)
def karm(S,s,mu,mf,mh,cuff=None,ha=(-11.2,5.6,21.6),big=1.,ru=2.2,rf=2.0,el=(-.6,10.6,20.0),sh=(5,6.6,24),mt=None):
    sh,el,ha=(v3(q[0],s*q[1],q[2]) for q in (sh,el,ha)); f=unit(ha-el); e1=unit(np.cross(f,(0,0,1.))); e2=np.cross(f,e1); lo,hi=ha[2]-5,ha[2]+5.4
    tube('Oberarm'+S,[sh,el],[ru,ru*.88],'uarm'+S,mu,5,lo-3,28); tube('Unterarm'+S,[el-f*.6,ha-f*3],[rf,rf*.95],'farm'+S,mf,5,lo-3,28)
    g=lambda t,a,b:[ha+f*t+(e1*a*math.cos(x)+e2*b*math.sin(x))*big for x in np.arange(6)*np.pi/3+np.pi/6]
    rings('Stulpe'+S,[g(-5.2,3.2,3.2),g(-3.4,2.7,2.7)],'hand'+S,lambda r,i:cuff or mh,tz(lo,hi),ha-f*5,ha-f*3); rings('Hand'+S,[g(-3.4,2.5,2.5),g(-.6,4.5,4.2),g(2.8,4.0,3.4)],'hand'+S,lambda r,i:mh,tz(lo,hi),ha-f*3.8,ha+f*4.4)
    spike('Daumen'+S,'hand'+S,mt or mh,ha+v3(.4,-s*2,3.0),ha+v3(-2.4,-s*4.4,4.8),1.9,1.6,(1,0,0),lo,hi,.8,n=4)
def kleg(S,s,mt,ms,rt=2.7,rs=2.3,band_=None,hip=(4,4.6,11.2),kn=(-6.6,7.0,14.0),an=(-14,7.2,8.2)):
    hip,kn,an=(v3(q[0],s*q[1],q[2]) for q in (hip,kn,an)); d=unit(an-kn); tube('Oberschenkel'+S,[hip,kn],[rt,rt*.95],'thigh'+S,mt,5,6,18); tube('Schienbein'+S,[kn-d*.5,an],[rs,rs],'shin'+S,ms,5,4,18)
    if band_: m,x,r=band_; c=kn+(an-kn)*x; band('Band'+S,'shin'+S,m,c,d,r,((-2.2,.9),(-.2,1.12),(2.0,.95)),lambda mt,a,b,q:(.5,min(max((16-q[2])/11,0),1)),6)
def lift(d,extra=None):
    for o in sc.objects:
        if o['part'] not in ('head','pain'): continue
        for i,m in enumerate(o.data.materials):
            if m.name=='back': o.data.materials[i]=MT['furh']
        for v in o.data.vertices: v.co.z+=d/K