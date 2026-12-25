"""Ziege nach der Zeichnung, in zwei Stilen.   python ziege.py <ausgabeordner> neu|klassisch
Koordinaten wie bei den anderen Figuren: a = vorn minus, y>0 = links von vorn gesehen, z oben (Sprite-Pixel)"""
import sys,os
HIER=os.path.dirname(os.path.abspath(__file__)); ZIEL,STIL=sys.argv[-2:]; NEU=STIL=='neu'
sys.argv=[sys.argv[0],'--',HIER]; OUT=HIER
for f in ('ncom','nlock','nx','nk','old_kart'): exec(open(f'{OUT}/{f}.py',encoding='utf8').read())
OUT=ZIEL; CR=(.92,.88,.78)
mk(haut=CR,schnauze=CR,ohr=CR,ohrsp=(.8,.72,.55),horn=(.15,.07,.04),hornd=(.03,.01,.01),bart=(.68,.53,.3),rot=G_,rotd=G_,jacke=G_,zick=(.02,.02,.025),hose=(.05,.05,.055),schuh=CR,kralle=CR,rahmen=(.004,.004,.005),glas=(1,.85,0),glasx=(1,.85,0),strich=(.004,.004,.005),hub=(.8,.8,.8),plate=(.7,.7,.7),auspuff=(.7,.7,.7),kseat2=(.03,.03,.03))
if not NEU: AZ=np.array([0,26,58,100,140,180,-140,-100,-58,-26],float)
PL=[(-8,0),(-7.5,4),(-5.8,8),(-1.4,12),(4,14.4),(9,15),(14.6,11.4),(18,0)] if NEU else [(-8.2,0),(-7.0,6),(-2.4,11.8),(5,14.6),(9,15),(14.6,11),(18,0)]
HR=((19,-1.6,7.6,11.6),(20.8,-4.8,11,14.8),(24.6,-7.2,13.8,17.4),(30,-8.3,15,18.6),(36,-8.6,15.3,18.6),(41,-8.4,15.2,18.2),(44.6,-7.4,14.4,16.8),(46.6,-4.4,11.6,13.4)) if NEU else ((19.2,-2,8.4,12),(23.4,-6.8,13.4,16.8),(31,-8.5,15.2,18.6),(41.6,-8.4,15.2,18.2),(46.4,-5.4,12.6,14.4))
HD=Head(PL,HR,5.,(19,46.4),(19,46.4)); SEG=20 if NEU else 10
def auf(y,z,o=0.):
    """Punkt auf der Gesichtsflaeche bei seitlich y, Hoehe z, Abstand o"""
    t=np.linspace(-110,110,441); Y=np.array([HD.pt(x,z)[1] for x in t]); return HD.pt(float(np.interp(y,Y,t)),z,o)
def linie(name,P,r,p,o=.35,mat='strich'): return tube(name,[auf(y,z,o) for y,z in P],[r*.8]+[r]*(len(P)-2)+[r*.8],p,mat,6 if NEU else 4,0,60)
YC,ZC,RY,RZ=7.1,33.4,6.3,4.6                                          # Brille
def brille(p):
    for s in (1,-1):
        S=('L' if s>0 else 'R')+'_'+p; n=18 if NEU else 10
        # aussen etwas tiefer, wie in der Zeichnung
        def e(k,o): return [auf(s*YC+RY*k*math.cos(x),ZC+RZ*k*math.sin(x)-.05*s*RY*k*math.cos(x),o) for x in np.arange(n)*2*np.pi/n+np.pi/n]
        uv=lambda mt,r,i,q:(.5-(q[1]-s*YC)/(2*RY*.86),.5+(q[2]-ZC)/(2*RZ*.86)) if mt!='rahmen' else (.5,.7)
        rings('Brille_Rand'+S,[e(1.06,-.5),e(1.06,.7),e(1.0,1.15),e(.86,1.15),e(.84,.7)],p,lambda r,i:'rahmen',uv)
        g=rings('Brille_Glas'+S,[e(.86,.95),e(.5,1.35)] if NEU else [e(.86,1.0)],p,lambda r,i:'glasx' if p=='pain' else 'glas',uv,None,auf(s*YC,ZC,1.45 if NEU else 1.2)); g['aussen']=1
def horn(p,s):
    S=('L' if s>0 else 'R')+'_'+p
    P=[(3.4,9.0,43.6),(3.2,10.2,46.6),(3.0,11.9,49.4),(2.9,14.2,51.7),(3.0,17.0,53.2),(3.3,20.2,54.1),(3.7,23.2,55.0)] if NEU else [(3.4,8.8,44.0),(3.0,11.2,49.0),(3.0,16.0,53.0),(3.4,21.4,54.4)]
    W_=[4.9,4.5,4.0,3.4,2.7,1.9,1.1] if NEU else [4.4,4.4,3.3,1.9]; tip=v3(4.2,s*26.4,57.4); P=[v3(a,s*y,z) for a,y,z in P]; n=12 if NEU else 6; q=P+[tip]; R=[]; W2=[]; M=[]
    def quer(c,d,w): sd=unit(np.cross(d,(1.,0,0))); sd=sd*(1 if sd[2]>=0 else -1); f=np.cross(d,sd); return [c+sd*w*math.cos(x)+f*w*.86*math.sin(x) for x in np.arange(n)*2*np.pi/n]
    for i,c in enumerate(P):
        d=unit(q[i+1]-q[max(i-1,0)]); R.append(quer(c,d,W_[i])); M.append('horn')
    rings('Horn'+S,R,p,lambda r,i:'horn',lambda mt,r,i,q_:(.5,.5-.5*math.cos(2*np.pi*(i%n)/n)),P[0]-[0,0,1],tip)
    # dunkle Kerben auf der Oberseite
    for k,t in enumerate((1.5,2.9,4.3) if NEU else (.8,1.65,2.45)):
        i=int(t); f=t-i; c=q[i]+(q[i+1]-q[i])*f; d=unit(q[i+1]-q[i]); w=W_[i]+(W_[min(i+1,len(W_)-1)]-W_[i])*f; sd=unit(np.cross(d,(1.,0,0))); sd=sd*(1 if sd[2]>=0 else -1); fr=np.cross(d,sd); A=[]
        for x in np.linspace(-1.25,1.25,7 if NEU else 5): A.append([c+(sd*math.cos(x)*1.05+fr*math.sin(x)*.92)*w+d*o for o in (-.42*math.cos(x*1.1),.42*math.cos(x*1.1))]+[c+(sd*math.cos(x)*.8+fr*math.sin(x)*.7)*w])
        rings(f'Kerbe{k}{S}',A,p,lambda r,i:'hornd',lambda mt,r,i,q_:(.5,.5),np.mean(A[0],0),np.mean(A[-1],0))
def head(p):
    pain=p=='pain'; HD.mesh(p,(3,0,18.6),(4,0,47.2 if NEU else 47.6))
    # flache Schnauze, Nase, schiefer Mund
    muzz('Schnauze_'+p,p,-3.8,5.4,7.4,((20.0,.62),(21.4,.9),(23.6,1.0),(26,.94),(27.6,.62)) if NEU else ((20.0,.7),(23.4,1.0),(27.4,.7)),'schnauze',19,29,1.,18 if NEU else 10)
    mz=lambda y,z,o=.15:v3(-3.8-(5.4*np.interp(z,[20,21.4,23.6,26,27.6],[.62,.9,1.,.94,.62]) if NEU else 5.4*np.interp(z,[20,23.4,27.4],[.7,1.,.7]))*math.sqrt(max(1-(y/7.5)**2,0))*(1 if NEU else .97)-o,y,z); sm=6 if NEU else 4
    tube('Nase_'+p,[mz(*q) for q in (((2.5,27.1),(1.5,26.6),(.5,26.5),(-.1,25.7),(-.8,26.4),(-1.9,26.3),(-2.7,26.8)) if NEU else ((2.5,27.1),(.6,26.5),(-.1,25.7),(-.8,26.4),(-2.7,26.8)))],[.3,.5,.55,.6,.55,.5,.3] if NEU else [.3,.55,.6,.55,.3],p,'strich',sm,0,60)
    if pain: ball('Mund_pain',(-8.6,-.4,22.6),(1.5,2.6,1.7),p,'strich',10 if NEU else 6,4 if NEU else 2)
    else: tube('Mund_'+p,[mz(*q) for q in ((4.9,24.8),(4.6,23.6),(2.6,23.0),(.2,23.2),(-1.0,22.7),(-3.2,22.4),(-5.0,22.6))],[.3,.45,.45,.45,.45,.45,.3],p,'strich',sm,0,60)
    brille(p)
    # muede Brauen: links faellt zur Mitte ab, rechts fast gerade
    linie('Braue_L'+p,((11.6,39.6),(7.4,39.5),(3.2,38.3)),.62,p,.9); linie('Braue_R'+p,((-2.6,38.3),(-6.6,38.4),(-11.0,37.9)),.62,p,.9)
    for s in (1,-1):
        S=('L' if s>0 else 'R')+'_'+p; horn(p,s)
        # Schlappohr: breit oben an der Kopfkante, haengt spitz bis auf Brillenhoehe
        if NEU: lock('Ohr'+S,p,[(3.6,s*11.2,44.2),(3.2,s*14.8,43.6),(2.8,s*17.0,40.2),(2.4,s*18.0,36.4),(2.0,s*18.4,33.0),(1.4,s*18.8,28.2)],[4.4,5.0,4.9,3.9,2.4],[2.0,2.9,3.0,2.5,1.6],(1,0,0),['ohr','ohr','ohr','ohrsp','ohrsp'],28,46,10)
        else: lock('Ohr'+S,p,[(3.6,s*10.6,44.6),(3.2,s*15.6,43.4),(2.6,s*18.0,37.0),(2.0,s*18.6,33.6),(1.2,s*19.2,27.0)],[4.4,5.4,4.6,3.2],[1.8,3.1,2.9,2.0],(1,0,0),['ohr','ohr','ohrsp','ohrsp'],32,51,6)
        # Bartstoppeln an der Backe
        for k,(z,t) in enumerate(((24.2,74),(26.4,88))): A=HD.pt(s*t,z,-.3); d=unit(v3(A[0]-5,A[1],0)); tube(f'Stoppel{k}{S}',[A,A+d*2.6-v3(0,0,1.2)],[.42,.3],p,'strich',5 if NEU else 3,0,60)
    # zackiger Kinnbart
    f=1.15 if NEU else 1.2; ball('Kinn_'+p,(-6.0,0,20.7),(2.9,6.6,1.9),p,'bart',14 if NEU else 8,5 if NEU else 2,None,14 if NEU else 19,23 if NEU else 28)
    for k,(y,l,w) in enumerate(((0,7.0,2.5),(2.7,5.2,2.2),(-2.7,5.6,2.2),(5.0,3.4,1.9),(-5.0,3.2,1.9))): spike(f'Bart{k}_'+p,p,'bart',(-7.0+abs(y)*.34,y,21.2),(-10.0+abs(y)*.5,y*1.12,21.0-l),w*f,2.0,(0,1,0),14 if NEU else 19,23 if NEU else 28,.72,(-.5,0,0),6 if NEU else 4)
head('head'); head('pain')
# ---- Koerper: offene rote Jacke, rosa Streifen, Brusttasche, goldener Zackensaum
n=16 if NEU else 8
RU=((20.4,3.6,4.4,5.6),(18.2,4.2,5.6,7.6),(14,4.8,6.2,8.4),(9,5,6.6,9.0),(5.6,5,6.8,9.2)) if NEU else ((27.4,4.8,4.0,5.2),(22.6,5.4,5.9,7.8),(15,6.0,6.9,8.9),(10.4,6,6.9,8.9)); zu,zo=RU[-1][0],RU[0][0]
rings('Jacke',[[v3(a0-math.cos(t)*l,math.sin(t)*w,z) for t in np.arange(n)*2*np.pi/n] for z,a0,l,w in RU],'torso',lambda r,i:'jacke',lambda mt,r,i,q:((i%n if i<n else 1.0*n)/n if 0<=r<len(RU) else i/n,min(max((q[2]-zu)/(zo-zu),0),1)),v3(RU[0][1],0,zo+.6),None)
z=RU[-1]; rings('Hosenbund',[[v3(z[1]-math.cos(t)*z[2]*k,math.sin(t)*z[3]*k,h) for t in np.arange(n)*2*np.pi/n] for h,k in ((zu+.8,.9),(zu-(2.4 if NEU else 1.8),.86))],'torso',lambda r,i:'hose',tz(2,12),v3(z[1],0,zu+.9),v3(z[1],0,zu-2.6))
rings('Kragen',[[v3(RU[0][1]+.4-math.cos(t)*ra,math.sin(t)*ry,zo+dz) for t in (np.arange(n+1)/n*2*np.pi*.8+.2*np.pi)] for ra,ry,dz in ((5.0,6.4,.6),(6.0,7.6,-.4),(6.0,7.8,-2.2))],'torso',lambda r,i:'rotd' if i<n else 'rotd',lambda mt,r,i,q:(.5,(.1,.35,.8)[max(min(r,2),0)]))
for o in sc.objects:
    if o['part'] in ('head','pain') and not NEU:
        for v in o.data.vertices: v.co.z+=5/K
def krallen(S,s,ha,lo,hi,g=1.):
    for k,(y,z) in enumerate(((3.0,3.4),(.4,4.6),(-2.4,3.8))): spike(f'Kralle{k}{S}','hand'+S,'kralle',ha+v3(-2.0,s*y*.62,1.4)*g,ha+v3(-5.6,s*y*1.25,z+1.0)*g,1.5*g,1.4*g,(0,1,0),lo,hi,.74,n=6 if NEU else 4)
for s in (1,-1):
    S='L' if s>0 else 'R'
    if NEU:
        sh,el,ha=v3(3.6,s*8.8,15.8),v3(1.4,s*11.2,11.4),v3(-7.0,s*5.2,14.6); f=unit(ha-el)
        ball('Schulter'+S,sh,(4.0,3.5,4.2),'uarm'+S,'rot',12,6,None,8,20); tube('Oberarm'+S,[sh,el],[3.1,3.0],'uarm'+S,'rot',10,8,20); ball('Ellbogen'+S,el,(3.2,)*3,'farm'+S,'rot',10,5,None,8,20)
        L=np.linalg.norm(ha-el); tube('Aermel'+S,[el,ha-f*2.6],[2.9,3.5],'farm'+S,'rot',12,8,20)
        band('Zickzack'+S,'farm'+S,'zick',el+f*L*.36,f,3.45,((-2.5,.98),(-2.3,1.04),(2.3,1.1),(2.5,1.02)),lambda mt,a,b,q:(b/16,min(max((a-.4)/2.2,0),1)),16)
        ball('Hand'+S,ha,(3.7,3.5,3.7),'hand'+S,'haut',12,6,None,10,19); krallen(S,s,ha,11,21); spike('Daumen'+S,'hand'+S,'kralle',ha+v3(.4,-s*2.0,1.8),ha+v3(-1.4,-s*5.2,4.0),1.4,1.4,(1,0,0),11,20,.74)
        leg(S,s,(4.6,5.6,6),(-3.4,7.8,8.8),(-11.6,7.4,5.0),'hose','hose',3.5,3.4,2,13)
        boot(S,s,[(3.4,-.2),(2.5,3),(2.3,7),(2.8,10.6),(4.2,13.4),(6.2,14.8),(8.6,14.8),(10.6,13.4),(12.0,10.6),(12.4,7),(12.0,3),(11.0,-.2)],(7.3,7.2),-19.2,([0,5,10,14.8],[-11.4,-11.0,-12.2,-15.4]),-.2,14.8,'schuh','schuh',(.9,.92),.9)
    else:
        karm(S,s,'rot','rot','haut','rot',ru=3.0,rf=2.7,big=.98,mt='kralle',sh=(5,7.2,24),el=(-.4,11.4,19.4)); sh,el,ha=v3(5,s*7.2,24),v3(-.4,s*11.4,19.4),v3(-11.2,s*5.6,21.6); f=unit(ha-el); L=np.linalg.norm(ha-el)
        band('Zickzack'+S,'farm'+S,'zick',el+f*L*.33,f,3.2,((-2.4,1.0),(2.4,1.08)),lambda mt,a,b,q:(b/6,min(max(a,0),1)),6); krallen(S,s,ha+v3(-1.4,0,.6),17,29,1.05)
        kleg(S,s,'hose','hose',rt=3.4,rs=3.0,kn=(-6.4,7.4,14.0),an=(-13.4,7.2,9.0))
        boot(S,s,[(3.0,2.6),(2.2,8),(3.0,14.4),(5.6,18.4),(8.8,18.4),(11.4,14.4),(12.2,8),(11.0,2.6)],(7.2,10.2),-18.8,([2.6,8,13,18.4],[-11.4,-11.4,-12.6,-15.6]),2.6,18.4,'schuh','schuh',(.88,.92),.9)
(build_kart if NEU else build_old_kart)()
for q_ in COL: pass
# Flaechen, die allein stehen, richtig herum drehen (Mittelpunkt der Figur ist innen)
for o in sc.objects:
    if 'aus' in o or 'hinten' in o or 'aussen' in o:
        want=v3(0,o['aus'],0) if 'aus' in o else v3(-1,0,0) if 'hinten' in o else v3(1,0,0); no=sum((np.array(pp.normal)*pp.area for pp in o.data.polygons),v3(0,0,0))
        if no@want<0: o.data.flip_normals()
NPZ=f'{STIL}.npz'; BLEND=f'{STIL}_bau.blend'; export_npz(); HD.save(f'{STIL}_plan.npz')
np.savez(f'{OUT}/{STIL}_gelenke.npz',**{k:np.array(W(v),float) for k,v in dict(sh=v3(sh[0],abs(sh[1]),sh[2]),el=v3(el[0],abs(el[1]),el[2]),ha=v3(ha[0],abs(ha[1]),ha[2]),kopf=v3(4,0,19 if NEU else 25),rad=v3(-6.9,0,14.4) if NEU else m(7.5,0,15.05)).items()})
