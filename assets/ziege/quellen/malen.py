"""kleiner Software-Renderer wie in den Vergleichsbildern (parallel, leicht von oben). liest auch fertige MD3"""
import numpy as np,struct
def md3(fn,f):
    b=open(fn,'rb').read(); nf,_,ns=struct.unpack_from('<3i',b,76); o=struct.unpack_from('<i',b,100)[0]; V=[];N=[];U=[]
    for _ in range(ns):
        _,F,_,nv,nt,ot,_,ost,ox,oe=struct.unpack_from('<10i',b,o+68); t=np.frombuffer(b,'<i4',nt*3,o+ot).reshape(-1,3)[:,[0,2,1]].ravel(); st=np.frombuffer(b,'<f4',nv*2,o+ost).reshape(-1,2); x=np.frombuffer(b,'<i2',nv*4,o+ox+f*nv*8).reshape(-1,4); n=x[:,3].astype(int)&65535; la,ln=(n>>8)*np.pi/128,(n&255)*np.pi/128
        V.append(x[t,:3]/64); U.append(st[t]); N.append(np.column_stack([np.cos(la)*np.sin(ln),np.sin(la)*np.sin(ln),np.cos(ln)])[t]); o+=oe
    return np.concatenate(V),np.concatenate(N),np.concatenate(U)
def render(V,N,uv,tex,phi,w,h,sc,mitte=(0,0,14.),pitch=8,ss=2,alpha=False,bg=(120,130,145),cull=True):
    """phi: 0 von vorn, 45 schraeg vorn, 90 Seite (schaut nach links), 180 hinten"""
    m=np.array([1,-1,1.]); V=(np.asarray(V,float)-mitte)*m; N=np.asarray(N,float)*m; p,t=np.radians(phi),np.radians(pitch); c=np.array([np.cos(p)*np.cos(t),np.sin(p)*np.cos(t),np.sin(t)]); r=np.array([-np.sin(p),np.cos(p),0]); u=np.cross(c,r); W,H_=w*ss,h*ss; k=sc*ss
    X=V@r*k+W/2; Y=H_/2-V@u*k; Zt=V@c; l=c*.62+u*.62-r*.42; l/=np.linalg.norm(l); L=.60+.44*np.clip(N@l,0,1); im=np.tile(np.array(bg,float),(H_,W,1)); zb=np.full((H_,W),-1e9)
    X,Y,Zt,L=(a.reshape(-1,3) for a in (X,Y,Zt,L)); U=(uv*256).reshape(-1,3,2); den=(X[:,1]-X[:,0])*(Y[:,2]-Y[:,0])-(X[:,2]-X[:,0])*(Y[:,1]-Y[:,0])
    for i in np.where(np.abs(den)>1e-6)[0]:
        if cull and den[i]<0: continue
        x0,x1=max(int(X[i].min()),0),min(int(X[i].max())+2,W); y0,y1=max(int(Y[i].min()),0),min(int(Y[i].max())+2,H_)
        if x0>=x1 or y0>=y1: continue
        gx,gy=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5); b1=((gx-X[i,0])*(Y[i,2]-Y[i,0])-(X[i,2]-X[i,0])*(gy-Y[i,0]))/den[i]; b2=((X[i,1]-X[i,0])*(gy-Y[i,0])-(gx-X[i,0])*(Y[i,1]-Y[i,0]))/den[i]; b0=1-b1-b2; s=(b0>=-1e-6)&(b1>=-1e-6)&(b2>=-1e-6); z=b0*Zt[i,0]+b1*Zt[i,1]+b2*Zt[i,2]; s&=z>zb[y0:y1,x0:x1]
        if not s.any(): continue
        B=np.stack([b0,b1,b2],-1)[s]; q=np.clip((B@U[i]).astype(int),0,255); im[y0:y1,x0:x1][s]=np.clip(tex[q[:,1],q[:,0]]*(B@L[i])[:,None],0,255); zb[y0:y1,x0:x1][s]=z[s]
    im=im.reshape(h,ss,w,ss,3).mean((1,3)); return (im,(zb>-1e8).reshape(h,ss,w,ss).mean((1,3))) if alpha else im
