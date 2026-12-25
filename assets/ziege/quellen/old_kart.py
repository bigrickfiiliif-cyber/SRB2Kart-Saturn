# das alte, kantige Kart (nachgebaut nach Massen und Bildern); m() nimmt Modellkoordinaten: x vorn, z oben
m=lambda x,y,z:v3((1-x)*K-.5,y*K,z*K-1.6)
TY=[(0,1.),(.98,.0),(.62,-.80),(0,-1.),(-.62,-.80),(-.98,.0)]
def owheel(name,part,x,z,r,y0,y1,s):
    ring=lambda k,y:[m(x+a*r,s*y,z+b*r*k) for a,b in TY]
    top=lambda mt,rr,i,q:(.5,min(max((m(0,0,z+r)[2]-q[2])/(2*r*K),0),1))
    rings(name,[ring(1,y0),ring(.84,y1)],part,lambda rr,i:'ktread',top,m(x,s*y0,z),None)
    V=ring(.84,y1); o=obj(name+'_Nabe',V,[tuple(range(6))],part,['hub'],[[(.5+a/2.06,.5+b*.84/2.06) for a,b in TY]]); o['flat']=1; o['aus']=s
def build_old_kart():
    q=lambda name,mat,P,part='k:body',mats=None,**k:kbox(name,part,mat,[m(*p) for p in P],mats=mats,**k)
    def bx2(name,mat,x0,x1,y0,y1,z0,z1,part='k:body',**k): return q(name,mat,[(x,y,z) for x in (x1,x0) for y,z in ((y0,z0),(y1,z0),(y1,z1),(y0,z1))],part,**k)
    for s in (1,-1):
        S='L' if s>0 else 'R'; Y=lambda a,b:sorted((s*a,s*b))
        owheel('Vorderrad'+S,'k:f'+S,13.9,3.4,4.5,8.0,12.1,s); owheel('Hinterrad'+S,'k:r',-10.0,4.65,5.35,8.4,14.1,s)
        bx2('Achse_v'+S,'kpost',13.2,14.6,*Y(5,8.2),2.9,4.1); bx2('Achse_h'+S,'kpost',-10.8,-9.2,*Y(6,8.6),4,5.4)
        bx2('Block'+S,'kchrome',14.0,18.2,*Y(3.8,7.0),2.9,5.7)
        q('Buegel_a'+S,'kchrome',[(x+d,s*y,z) for x,d,z_ in ((0,0,0),) for d in (1.0,0) for x,y,z in ((15.2,5.3,5.6),(15.2,6.4,5.6),(16.6,6.4,10.2),(16.6,5.3,10.2))]); q('Buegel_b'+S,'kchrome',[(x+d,s*y,z) for d in (1.0,0) for x,y,z in ((16.2,1.4,9.2),(16.2,6.4,9.2),(16.6,6.4,10.2),(16.6,1.4,10.2))])
        # Auspuff: nach hinten auffaechernder Trichter
        R=[[m(-7.6,s*(5.6+dy),10.0+dz) for dy,dz in ((-.8,.7),(.8,.7),(0,-.9))],[m(-12.0,s*(6.0+dy),11.4+dz) for dy,dz in ((-1.6,1.4),(1.8,1.4),(.2,-1.5))],[m(-16.6,s*(6.4+dy),13.2+dz) for dy,dz in ((-2.1,2.6),(2.4,2.6),(.1,-2.4))]]
        o=rings('Auspuff'+S,R,'k:body',lambda r,i:'auspuff',lambda mt,r,i,p:((r+.0)/2,min(max((p[2]-m(0,0,9)[2])/(7*K),0),1)),m(-7.4,s*5.6,10),m(-14.4,s*6.4,12.8)); o['flat']=1
        q('Heck_Bein'+S,'kbody',[(x,s*y,z) for x in (-9.5,-16.4) for y,z in ((7.0 if x>-12 else 7.1,2.2),(7.5,2.0),(7.8,6.8),(5.0,6.8))])
        bx2('Holm'+S,'kbody',-10.5,12.6,*Y(5.4,7.4),2.4,4.0); bx2('Motorseite'+S,'kchrome',-13.6,-7.0,*Y(3.4,5.6),5.0,9.6)
    bx2('Boden','kbody',-10,13,-5.4,5.4,2.4,3.2)
    # runder Bug
    T=np.arange(6)*np.pi/3; R=[[m(14.9+math.cos(t)*1.4,y,3.8+math.sin(t)*1.5) for t in T] for y in (-7.4,0,7.4)]; rings('Bug',R,'k:body',lambda r,i:'kbody',tz(m(0,0,2.2)[2],m(0,0,5.4)[2]),R[0][0]*0+m(14.9,-7.6,3.8),m(14.9,7.6,3.8))
    q('Heck','kbody',[(-10.5,-7.8,6.8),(-10.5,7.8,6.8),(-10.5,7.8,8.9),(-10.5,-7.8,8.9),(-16.4,-7.8,6.8),(-16.4,7.8,6.8),(-15.4,7.8,8.9),(-15.4,-7.8,8.9)])
    bx2('Kern','kpanel',-15.2,-9.5,-5.0,5.0,3.0,6.8)
    P=[m(-16.2,-5.3,2.9),m(-16.2,5.3,2.9),m(-16.2,4.7,7.0),m(-16.2,-4.7,7.0)]; o=obj('Blech',P,[(0,1,2,3)],'k:body',['plate'],[[(0,0),(1,0),(.94,1),(.06,1)]]); o['flat']=1; o['hinten']=1
    bx2('Motor','kchrome',-14.4,-7.4,-4.1,4.1,8.9,11.6)
    for y in (-2.2,0,2.2): bx2(f'Zylinder{y}','kpost',-12.4,-7.6,y-.9,y+.9,11.4,13.8)
    # Schalensitz: wenige Querschnitte, innen offen
    Q=[(5.6,3.6,5.6,3.4),(4.2,3.2,6.0,4.2),(-3.4,3.2,6.4,4.6),(-6.4,6.6,6.7,3.8),(-7.4,11.4,6.8,3.4),(-8.6,15.4,5.4,2.6)]; P=np.array([(x,z) for x,z,_,_ in Q]); R=[]
    for k,(x,z,w,h) in enumerate(Q):
        d=P[min(k+1,5)]-P[max(k-1,0)]; d=d/np.hypot(*d); n=np.array([d[1],-d[0]]); at=lambda y,t:m(x+n[0]*t,y*w,z+n[1]*t)
        R.append([at(-.7,0),at(.7,0),at(1,h*.55),at(.94,h),at(.72,h*.8),at(.5,1.2),at(-.5,1.2),at(-.72,h*.8),at(-.94,h),at(-1,h*.55)])
    rings('Sitz',R,'k:body',lambda r,i:'kseat2',tz(m(0,0,2.8)[2],m(0,0,17)[2]),np.mean(R[0],0),np.mean(R[-1],0))
    # Lenkrad und die duenne Saeule
    c=m(7.5,0,15.05); up=unit(v3(.5,0,.86)*[-1,1,1]*[-1,1,1]); up=unit(v3(.55,0,.84)); sd=v3(0,1,0); nr=np.cross(up,sd); n=8; R=[]
    for t in np.arange(n)*2*np.pi/n+np.pi/n: o=sd*math.cos(t)*4.7+up*math.sin(t)*4.1; u=unit(o); R.append([c+o+u*.75,c+o+nr*.7,c+o-u*.75,c+o-nr*.7])
    V=[p for r in R for p in r]; F=[(i*4+k,i*4+(k+1)%4,(i+1)%n*4+(k+1)%4,(i+1)%n*4+k) for i in range(n) for k in range(4)]; g_=tz(c[2]-5,c[2]+5); obj('Lenkrad',V,F,'k:w',['kpost']*len(F),[[g_(0,0,0,V[i]) for i in f] for f in F])
    bx('Lenkrad_Steg','k:w','kpost',c[0]-.5,c[0]+.5,-4.3,4.3,c[2]-.6,c[2]+.6); A=c; B=m(15.6,0,4.6); V=[A+[0,1.2,0],A-[0,1.2,0],A+[1.4,0,-.8],B]; F=[(0,1,3),(1,2,3),(2,0,3),(0,2,1)]; obj('Lenksaeule',V,F,'k:body',['kpost']*4,[[(.5,.5)]*3]*4)
build_kart_neu=build_kart
