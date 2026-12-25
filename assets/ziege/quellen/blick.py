"""Uebersicht aus der fertigen MD3: python blick.py <ordner> neu|klassisch <bild.png> [groesse]"""
import sys,numpy as np; from PIL import Image; from multiprocessing import Pool; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import malen
def j(a): H,S,f,phi,s=a; return malen.render(*malen.md3(f'{H}/{S}/KZIEGE.md3',f),np.array(Image.open(f'{H}/{S}/KZIEGE_rot.png').convert('RGB'),float),phi,s,s,s/50,mitte=(0,0,17.5)).astype('uint8')
if __name__=='__main__':
    H,S,o=sys.argv[1:4]; s=int(sys.argv[4]) if len(sys.argv)>4 else 480; A=[(0,0),(0,45),(0,90),(0,180),(0,145),(2,20),(4,20),(12,20),(14,20),(16,20),(17,45),(18,0)]
    with Pool(4) as p: M=p.map(j,[(H,S,f,y,s) for f,y in A])
    W=Image.new('RGB',(4*s,3*s)); [W.paste(Image.fromarray(m),(i%4*s,i//4*s)) for i,m in enumerate(M)]; W.save(o)
