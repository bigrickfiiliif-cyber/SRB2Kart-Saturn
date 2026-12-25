"""Textur malen, 19 Spiel-Frames bewegen, MD3 + PNG + _blend.png + GLB schreiben.   python bemalen.py <ordner> neu|klassisch"""
import sys,os,struct,json,numpy as np
from PIL import Image,ImageDraw
HIER=os.path.dirname(os.path.abspath(__file__)); H,STIL=sys.argv[1:3]; NEU=STIL=='neu'; NAME='KZIEGE'
exec(open(HIER+'/kit_part.py',encoding='utf8').read()); exec(open(HIER+'/zcom_part.py',encoding='utf8').read()); exec(open(HIER+'/kartpaint.py',encoding='utf8').read())
W0,W1,W2=(255,252,242),(246,241,228),(190,180,164); GELB,GELB2=(255,244,20),(255,206,0); SW=(10,10,12)
base(150,60); paint()
strip('haut',(0,W0),(.5,W1),(1,W2)); strip('schnauze',(0,W0),(.6,(250,246,235)),(1,(200,190,172))); strip('ohr',(0,W0),(.5,W1),(1,(222,212,190))); strip('ohrsp',(0,(236,226,200)),(1,(206,188,148)))
strip('horn',(0,(146,104,80)),(.4,(112,78,60)),(1,(60,38,28))); strip('hornd',(58,32,24),(48,26,20)); strip('bart',(0,(226,208,164)),(.5,(212,192,146)),(1,(170,146,102)))
strip('rot',(0,152),(.4,134),(1,62)); strip('rotd',(0,140),(.5,112),(1,70)); strip('hose',(0,(98,98,104)),(.45,(68,68,74)),(1,(30,30,34))); strip('schuh',(0,W0),(.5,W1),(1,(176,168,154))); strip('kralle',(0,(255,255,250)),(.6,W1),(1,(196,186,168)))
strip('rahmen',(0,(60,60,66)),(.5,(14,14,16)),(1,(4,4,6))); strip('strich',(16,14,14),(8,8,8)); strip('kseat2',(0,(110,110,112)),(.25,(56,56,58)),(1,(24,24,26)))
if not NEU:   # altes Kart: schwarze Reifen, helleres Chrom
    for n,st in dict(ktread=((0,(74,74,76)),(.3,(40,40,41)),(1,(0,0,0))),kpost=((0,(92,92,94)),(1,(26,26,28))),kbody=((0,150),(.35,120),(1,40)),kchrome=((0,(250,250,250)),(.5,(222,222,224)),(1,(130,130,132)))).items():
        x=STR[n][0]; t=(yy-80)/64
        for (t0,a),(t1,b) in zip(st,st[1:]): fill(box(x,80,x+8,144)&(t>=t0)&(t<=t1),a,b,(t-t0)/(t1-t0))
# ---- Gesicht
T_=HeadTex(f'{STIL}_plan.npz')
def face(f):
    b,A,Y,z=T_.face(f); fill(b,W2,W1,(z-19)/9); fill(b&(z>30),W1,W0,(z-30)/12)
    q=(((Y-7.1)/6.9)**2+((z-31.8)/5.2)**2<1)&(A<6); fill(b&q,(208,200,190))                                   # Schatten unter der Brille
    y=Y*f.s; zz=lambda c:np.interp(z,[36,39.6,43.2,45.6],[c-.2,c+.3,c+.1,c-.3]); g=(206,200,190)                       # graues Kreuz auf der Stirn
    fill(b&(np.abs(y-zz(-.6))<.5)&(z>37.2)&(z<45.4),g); fill(b&(np.abs(z-(40.0+.06*y))<.45)&(np.abs(y+.6)<1.9),g)
faces(face); b,A,Y,z=T_.back(); fill(b,W2,W1,(z-19)/9); fill(b&(z>30),W1,W0,(z-30)/14)
def sole(b,u,v): fill(b,(236,230,216),(196,188,172),v); fill(b&(np.abs(v-.62)<.016),(150,142,128)); fill(b&((np.abs(u)>.93)|(v<.03)),(158,150,136)); [fill(b&(np.abs(v-k)<.012)&(np.abs(u)<.62),(176,168,152)) for k in (.16,.28,.4,.76,.86)]
sole_paint(sole)
# ---- Kacheln
def kachel(x0,y0,x1,y1): return box(x0,y0,x1,y1),(xx-x0-.5)/(x1-x0-1),1-(yy-y0-.5)/(y1-y0-1)
TILES=dict(glas=(192,144,256,170),glasx=(192,170,256,196),jacke=(128,196,256,240),zick=(128,240,192,256),hub=(96,144,128,176),plate=(96,176,128,196),auspuff=(192,240,224,256))
AS=6.3/4.6
for nme,pts in (('glas',([(-.72,-.12),(-.52,-.02),(-.24,.26),(-.12,.22),(-.04,-.3),(.06,-.34),(.44,.02)],)),('glasx',([(-.42,.52),(.3,0),(-.42,-.52)],))):
    b,u,v=kachel(*TILES[nme]); fill(b,GELB,GELB2,(.55-v)*1.1); X,Y=(u-.5)*2*AS,(v-.5)*2
    fill(b&(np.abs(X-.9-(Y*.3))<.09)&(Y>.1)&(Y<.62),(255,255,190))
    if nme=='glas': pts=([(-.95,-.16),(-.7,-.02),(-.36,.3),(-.2,.22),(-.02,-.26),(.12,-.3),(.72,.08)],)
    for q in pts: fill(b&seg(X,Y,q,.24),SW)
b,u,v=kachel(*TILES['jacke']); th=(u-np.round(u))*2*np.pi; grey(b,np.interp(v,[0,.5,1],[84,126,146])); s_=np.sin(th); vorn=np.cos(th)>0
zig=lambda x,p:np.abs(((x/p)%1)-.5)*2
for c in (.34,.56,.78): grey(b&(np.abs(v-c+.13*zig(np.abs(th)+.35,1.3)-.06)<.022),88.)
grey(b&(np.abs(np.abs(th)-1.62)<.025),70.)
gold=.15+.05*zig(th,.42); fill(b&(v<gold),(255,206,40),(214,140,10),(gold-v)/.2)
off=np.interp(v,[0,1],[.40,.16]); fill(b&(np.abs(th)<off+.055),SW); fill(b&(np.abs(th)<off),(255,186,212),(236,140,176),1-v)
fill(b&(np.abs(th+.86)<.21)&(v>.5)&(v<.74),(26,26,30)); fill(b&(np.abs(v-(.6+.32*np.abs(th+.86)))<.022)&(np.abs(th+.86)<.17),(84,84,98))
b,u,v=kachel(*TILES['zick']); fill(b,(34,34,40),(14,14,18),1-v); fill(b&(np.abs(v-.5-.62*(zig(u,.25)-.5))<.10),(104,104,122))
b,u,v=kachel(*TILES['hub']); fill(b,(26,26,27),(2,2,2),1-v); r=np.hypot(u-.5,v-.5)*2
for r0,c in ((.62,(150,150,150)),(.57,(240,240,240)),(.44,(176,176,176)),(.36,(150,150,150)),(.27,(226,226,226)),(.13,(255,255,255))): fill(b&(r<r0),c)
b,u,v=kachel(*TILES['plate']); fill(b,(220,220,222),(140,140,143),1-v); tr=lambda k:np.maximum(np.abs(u-.5)-np.interp(v,[.3,.85],[.42*k,.24*k]),(v-.82*k)*1.0); fill(b&(np.abs(tr(1))<.018)&(v>.1),(118,118,122))
for c in (.3,.45,.6): fill(b&(np.abs(v-c)<.03)&(np.abs(u-.5)<.2),(130,130,134))
b,u,v=kachel(*TILES['auspuff']); fill(b,(230,230,232),(132,132,135),1-v); fill(b&(np.abs(((u*3+v)%1)-.5)<.09),(160,160,164))
# ---------------------------------------------------------------- Dreiecke aus Blender
D=np.load(f'{H}/{STIL}.npz'); X0=-3.6; T=[]
for P,q,pt,mt,g in zip(D['P'],D['uv'],D['part'],D['mat'],D['grp']):
    pt,mt=str(pt),str(mt); P=np.array(P,float); pain=pt=='pain'
    if np.linalg.norm(np.cross(P[1]-P[0],P[2]-P[0]))<1e-6: continue
    if mt=='face': sg=1 if q[:,0].sum()>0 else -1; uv=[((0 if sg>0 else 64)+(128 if pain else 0)+.6+min(abs(a)*1000-.1,99.5)/100*61,np.clip(.6+(1-z)*78.8,.6,79.3)) for a,z in q]
    elif mt=='back': uv=[(np.clip(a*128,.4,127.6),196.5+np.clip(z,0,1)*59) for a,z in q]
    elif mt=='sole': uv=[(76+np.clip(a,-1,1)*19,195.4-np.clip(z,0,1)*50.8) for a,z in q]
    elif mt in TILES: x0,y0,x1,y1=TILES[mt]; uv=[(x0+.5+np.clip(a,0,1)*(x1-x0-1),y0+.5+np.clip(1-z,0,1)*(y1-y0-1)) for a,z in q]
    else: X,Yy,h=STR[mt]; uv=[(X+4,Yy+1+np.clip(v,0,1)*(h-2)) for _,v in q]
    T.append((P,np.array(uv,float)/256,pt,int(g)))
P=np.array([t[0] for t in T]).reshape(-1,3); uv=np.array([t[1] for t in T]).reshape(-1,2); pr=np.repeat([t[2] for t in T],3); gr=np.repeat([t[3] for t in T],3)
# ---------------------------------------------------------------- Bewegung: starre 4x4-Matrizen je Koerperteil
J=np.load(f'{H}/{STIL}_gelenke.npz'); I4=np.eye(4)
def tr(v): M=I4.copy(); M[:3,3]=v; return M
def rot(ax,grad,o=(0,0,0)):
    a=np.asarray(ax,float); a=a/np.linalg.norm(a); t=np.radians(grad); k=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]]); M=I4.copy(); M[:3,:3]=np.eye(3)+np.sin(t)*k+(1-np.cos(t))*k@k; return tr(o)@M@tr(-np.asarray(o,float))
ap=lambda M,p:M[:3,:3]@p+M[:3,3]
def strecke(a,b,c,d):
    """bildet die Strecke a-b auf c-d ab"""
    u,v=b-a,d-c; L=np.linalg.norm(v)/np.linalg.norm(u); u/=np.linalg.norm(u); v/=np.linalg.norm(v); x=np.cross(u,v); s=np.linalg.norm(x); R=rot(x,np.degrees(np.arctan2(s,u@v))) if s>1e-6 else I4.copy(); S=I4.copy(); S[:3,:3]+=(L-1)*np.outer(u,u); return tr(c)@R@S@tr(-a)
SAEULE=np.array([-.55,0,.84]); LINKS=-1.   # Fahrer-links ist y<0, das Spiel spiegelt y
def pose(lenk=0,neig=0,kopf=0,hupf=0,schmerz=False):
    """lenk: Lenkrad in Grad (+ = links), neig: Koerper legt sich, kopf: Kopf dreht"""
    M={}; h=tr((0,0,hupf)); hu=np.array([-3.,0,6.]); O=h@rot((1,0,0),neig*-LINKS,hu); rad=J['rad']
    if schmerz: O=h@rot((0,1,0),-9,hu)
    M['torso']=O; M['head']=M['pain']=O@rot((0,0,1),kopf*LINKS,J['kopf'])@(rot((0,1,0),-10,J['kopf']) if schmerz else rot((1,0,0),neig*.5*LINKS*-1,J['kopf']))
    Rw=rot(SAEULE,lenk*LINKS,rad); M['k:w']=h@Rw
    for S,s in (('L',1),('R',-1)):
        f=np.array([1,s,1.]); sh,el,ha=J['sh']*f,J['el']*f,J['ha']*f; sh2=ap(O,sh)
        if schmerz: ha2=sh2+np.array([4.5,s*6.5,9.0]); el2=sh2+np.array([2.0,s*5.0,2.0]); hm=tr(ha2)@rot((0,1,0),-70)@tr(-ha)
        else:
            ha2=ap(h@Rw,ha); el2=ap(O,el)+(ha2-ha)*.45; hm=tr(ha2)@rot(SAEULE,lenk*.6*LINKS)@tr(-ha)
        M['uarm'+S]=strecke(sh,el,sh2,el2); M['farm'+S]=strecke(el,ha,el2,ha2); M['hand'+S]=hm
        for k in ('thigh','shin','foot'): M[k+S]=h
        fr=P[pr=='k:f'+S]; c=(fr.min(0)+fr.max(0))/2; M['k:f'+S]=rot((0,0,1),lenk*.6*LINKS,c)
    M['k:r']=I4; M['k:body']=h if not schmerz else I4; return M
g_=dict(); FR=[]
G,L_,R_=dict(),dict(lenk=26,neig=5,kopf=16),dict(lenk=-26,neig=-5,kopf=-16); DL,DR=dict(lenk=42,neig=11,kopf=30),dict(lenk=-42,neig=-11,kopf=-30)
for f,(k,hp) in enumerate(((G,0),(G,.18),(L_,0),(L_,.18),(R_,0),(R_,.18),(G,.18),(L_,.18),(R_,.18),(G,0),(L_,0),(R_,0),(DL,0),(DL,.18),(DR,0),(DR,.18))): FR.append(pose(hupf=hp,**k))
FR.append(pose(schmerz=True)); q=I4.copy(); q[0,0]=q[1,1]=1.3; q[2,2]=.22; zb=P[:,2].min(); q[2,3]=zb*(1-.22); FR.append({k:q@v for k,v in pose().items()})
NF=19; F=np.zeros((NF,len(P),3))
for f in range(18):
    for k in np.unique(pr):
        w=pr==k; weg=(k=='pain')!=(f==16) if k in('head','pain') else False
        F[f,w]=J['kopf'] if weg else P[w]@FR[f][k][:3,:3].T+FR[f][k][:3,3]
# Frame 18: nur das Schild (Groesse und Hoehe geschaetzt, siehe LIESMICH)
zi=np.array([[[0,y,z] for y,z in q] for q in (((-10.5,4),(10.5,4),(10.5,19.5)),((-10.5,4),(10.5,19.5),(-10.5,19.5)))]).reshape(-1,3).astype(float)
suv=np.array([[(128.5+(10.5-p[1])/21*63,189.5-(p[2]-4)/15.5*45) for p in zi]]).reshape(-1,2)/256
zi=np.concatenate([zi,zi[[0,2,1,3,5,4]]]); suv=np.concatenate([suv,suv[[0,2,1,3,5,4]]]); n0=len(P); F[18]=(0,0,8)
F=np.concatenate([F,np.tile(np.array([0,0,3.]),(NF,12,1))],1); F[18,n0:]=zi; uv=np.concatenate([uv,suv]); pr=np.concatenate([pr,['k:sign']*12]); gr=np.concatenate([gr,[gr.max()+1]*6+[gr.max()+2]*6]); PP=np.concatenate([P,zi])
vid=np.ravel(np.unique(np.column_stack([gr,np.round(PP*256)]).astype(int),axis=0,return_inverse=True)[1]); N=np.zeros_like(F)
for f in range(NF):
    n=np.cross(F[f,1::3]-F[f,0::3],F[f,2::3]-F[f,0::3]); acc=np.zeros((vid.max()+1,3)); np.add.at(acc,vid,np.repeat(n,3,0)); l=np.linalg.norm(acc,axis=1,keepdims=True); N[f]=np.where(l>1e-6,acc/np.maximum(l,1e-9),[0,0,1.])[vid]
# ---------------------------------------------------------------- Texturen
def tuete():
    a=C[...,3].reshape(256,Z,256,Z).mean((1,3)); m=Mk.reshape(256,Z,256,Z).mean((1,3)); col=(C[...,:3]*(C[...,3:]/255)).reshape(256,Z,256,Z,3).mean((1,3))/np.maximum(a/255,1e-6)[...,None]; return a,m,col
a,mk_,col=tuete(); col=np.where((a>127)[...,None],col,120)
def spielerfarbe(col,m,c=(222,16,34)):
    t=col.mean(2)/148; c=np.array(c,float); r=np.where(t[...,None]<1,c*t[...,None],c+(255-c)*np.clip(t[...,None]-1,0,1)*.9); return np.where(m[...,None]>.5,r,col)
def rand(img,**k): sys.path.insert(0,HIER); import malen; return malen.render(*img,**k)
fertig=spielerfarbe(col,mk_)
drv=np.array([not str(k).startswith('k:') for k in pr])
# Schildbild: Portraet von vorn, aus dem Modell gerendert
import importlib.util; sys.path.insert(0,HIER); import malen
def szene(f): w=np.ones(len(pr),bool) if f==18 else pr!='k:sign'; w&=(pr!=('pain' if f!=16 else 'head')); return F[f][w],N[f][w],uv[w]
def schild(basis):
    w=(pr=='head'); V=F[0][w]; im,al=malen.render(V,N[0][w],uv[w],basis,0,64,46,62/(np.ptp(V[:,1])+1),mitte=(V.min(0)+V.max(0))/2,ss=4,alpha=True,pitch=0); return im,al
im,al=schild(col); 
for z_ in (col,fertig): z_[144:190,128:192]=np.where(al[...,None]>.5,im,(214,206,190) if z_ is col else (214,206,190))
mk_[144:190,128:192]=0
png=lambda c:Image.fromarray(np.dstack([c,np.full((256,256),255)]).clip(0,255).astype('uint8'))
tex=png(col); fur=mk_>.5; bln=Image.fromarray(np.dstack([np.where(fur,col.mean(2),255)]*3+[np.where(fur,255,0)]).clip(0,255).astype('uint8'))
d=f'{H}/{STIL}'; os.makedirs(d,exist_ok=True); tex.save(f'{d}/{NAME}.png'); bln.save(f'{d}/{NAME}_blend.png'); png(fertig).save(f'{d}/{NAME}_rot.png')
# ---------------------------------------------------------------- MD3
def enc(n):
    lat=np.round(np.arctan2(n[...,1],n[...,0])*128/np.pi).astype(int)&255; lng=np.round(np.arccos(np.clip(n[...,2],-1,1))*128/np.pi).astype(int)&255; v=(lat<<8)|lng; return np.where(v>32767,v-65536,v)
s64=lambda s,n=64:s.encode().ljust(n,b'\0'); surf=[]; info=[]
for nm,w in ((NAME,drv),('Kart',~drv)):
    ix_=np.where(w)[0]; key=np.column_stack([vid[ix_],np.round(uv[ix_]*4096).astype(int),np.unique(pr,return_inverse=True)[1][ix_]]); _,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); ix=ix_[ix]; tri=np.ravel(inv).reshape(-1,3)[:,[0,2,1]]
    assert len(ix)<4096 and len(tri)<8192,'MD3-Grenze'; info.append((nm,len(tri),len(ix)))
    xyz=np.concatenate([np.round(F[:,ix]*64),enc(N[:,ix])[...,None]],2).astype('<i2').tobytes(); o1=108; o2=o1+len(tri)*12; o3=o2+68; o4=o3+len(ix)*8; end=o4+len(xyz)
    surf.append(b'IDP3'+s64(nm)+struct.pack('<10i',0,NF,1,len(ix),len(tri),o1,o2,o3,o4,end)+tri.astype('<i4').tobytes()+s64(NAME+'.png')+struct.pack('<i',0)+uv[ix].astype('<f4').tobytes()+xyz)
fr=b''.join(struct.pack('<10f',*F[f].min(0),*F[f].max(0),0,0,0,float(np.linalg.norm(F[f],axis=1).max()))+s64(f'f{f}',16) for f in range(NF)); o=108
open(f'{d}/{NAME}.md3','wb').write(b'IDP3'+struct.pack('<i',15)+s64(NAME)+struct.pack('<9i',0,NF,0,len(surf),0,o,o+len(fr),o+len(fr),o+len(fr)+sum(map(len,surf)))+fr+b''.join(surf))
np.savez(f'{H}/{STIL}_szene.npz',F=F.astype('f4'),N=N.astype('f4'),uv=uv,pr=pr,gr=gr,tex=fertig)
print(STIL,'Streifen',len(STR),*[f'{n}: {t} Dreiecke / {v} Punkte' for n,t,v in info],'Fahrer sichtbar',int((drv&(pr!='pain')).sum()//3))
