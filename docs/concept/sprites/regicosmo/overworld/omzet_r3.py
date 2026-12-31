"""Regicosmo ronde 3 (Gemini) pixel voor pixel: 32 vakjes van ±16,6 px per grijs vak."""
import os,sys,numpy as np
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/';sys.path.insert(0,H)
from variant_b import PAL
def lees():
    a=np.asarray(Image.open(H+'gemini_r3.png').convert('RGB')).astype(int);P=np.array(PAL);g=np.where((a.min(2)<235).mean(0)>.6)[0];q=np.split(g,np.where(np.diff(g)>4)[0]+1);q=[(s[0],s[-1]+1) for s in q if len(s)>300];r=np.where((a.min(2)<235).mean(1)>.6)[0];y0,y1=r[0],r[-1]+1;V=[];R=[]
    for x0,x1 in q:
        G=np.zeros((32,32),int);C=np.zeros((32,32,4),int);cy=(y1-y0)/32;cx=(x1-x0)/32
        for j in range(32):
            for i in range(32):
                c=np.median(a[int(y0+j*cy+4):int(y0+(j+1)*cy-4),int(x0+i*cx+4):int(x0+(i+1)*cx-4)].reshape(-1,3),0)
                if abs(c-221).max()>14: G[j,i]=1+((P[1:]-c)**2).sum(1).argmin();C[j,i]=(*c,255)
        V.append(G);R.append(C)
    return V,R
def versie_a():
    """Gemini's eigen kleuren, samengevoegd tot 15."""
    V,R=lees();px=np.concatenate([r[r[...,3]>0][:,:3] for r in R]);im=Image.fromarray(px[None].astype('uint8')).quantize(15,method=Image.Quantize.MAXCOVERAGE,kmeans=4);Q=np.array(im.getpalette()[:45]).reshape(-1,3)
    W=np.zeros((32,96,4),'uint8')
    for k,r in enumerate(R):
        m=r[...,3]>0;W[:,k*32:k*32+32,:3]=Q[((r[...,None,:3]-Q)**2).sum(-1).argmin(-1)];W[:,k*32:k*32+32,3]=m*255
    W[W[...,3]==0]=0;return Image.fromarray(W)
if __name__=='__main__':
    os.makedirs(H+'r3',exist_ok=True);versie_a().save(H+'r3/overworld_gemini.png')
