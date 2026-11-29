# close-up: sprite-uitsnede op 16x naast dezelfde zone van het natieve model (via kaart) op 8x, met raster
import numpy as np, sys; from PIL import Image, ImageDraw
from palet import PAL
from kaart import s2n
def zoom(S,y0,y1,x0,x1,uit,s=16):
    a=np.array(PAL,'uint8')[S[y0:y1,x0:x1]]; a[S[y0:y1,x0:x1]==0]=(236,236,228)
    A=Image.fromarray(a).resize(((x1-x0)*s,(y1-y0)*s),Image.NEAREST)
    d=ImageDraw.Draw(A)
    for i in range(x1-x0+1): d.line([(i*s,0),(i*s,A.height)],fill=(200,200,255))
    for j in range(y1-y0+1): d.line([(0,j*s),(A.width,j*s)],fill=(200,200,255))
    for j in range(y1-y0):
        if (y0+j)%5==0: d.text((1,j*s+2),str(y0+j),fill=(0,0,255))
    for i in range(x1-x0):
        if (x0+i)%5==0: d.text((i*s+2,1),str(x0+i),fill=(255,0,0))
    N=np.load('natief.npy'); NP=np.load('natief_pal.npy')
    r0,c0=s2n(y0,x0)[0]; r1,c1=s2n(y1-1,x1-1)[3]
    r0,c0=max(r0,0),max(c0,0)
    n=N[r0:r1+1,c0:c1+1]; b=np.full(n.shape+(3,),236,'uint8'); b[n>=0]=NP[n[n>=0]]
    B=Image.fromarray(b).resize((n.shape[1]*s//2,n.shape[0]*s//2),Image.NEAREST)
    Wd=Image.new('RGB',(A.width+B.width+20,max(A.height,B.height)),(255,255,255)); Wd.paste(A,(0,0)); Wd.paste(B,(A.width+20,0)); Wd.save(uit)
if __name__=='__main__':
    S=np.load(sys.argv[1]); y0,y1,x0,x1=map(int,sys.argv[2:6]); zoom(S,y0,y1,x0,x1,sys.argv[6])
