# Stap 3: van de 2x-reductie naar 48 hoog / 44 breed door rijen en kolommen te schrappen die het meest op hun buur lijken
# (Gengas/Hanan Pacha-methode). Beschermd: rijen en kolommen door de ogen + handjes, kolommen door het valse oog.
# Uiteinden (eerste/laatste 3 rijen/kolommen) nooit. Uit: kaal_<off>.npy (64x64 labels, -1 leeg).
import numpy as np, sys
from half import PAL, toon
def kies(A,n,verboden):
    cost=[np.abs(A[i]-A[i+1]).sum() for i in range(len(A)-1)]
    gek=[]
    for i in np.argsort(cost,kind='stable'):
        if i in verboden or i+1 in verboden or i<3 or i>len(A)-5: continue
        if all(abs(i-j)>=3 for j in gek): gek.append(int(i))
        if len(gek)==n: break
    return sorted(gek)
def schrap(o,KY,KX,HT=48,WT=44):
    ys,xs=np.where(o>=0); o=o[ys.min():ys.max()+1,xs.min():xs.max()+1]; H,W=o.shape
    rgb=np.where(o[...,None]>=0,PAL[np.maximum(o,0)],400)
    rows=kies(rgb,H-HT,set(KY)); cols=kies(rgb.transpose(1,0,2),W-WT,set(KX))
    b=np.delete(np.delete(o,rows,0),cols,1)
    return b,rows,cols,(ys.min(),xs.min())
if __name__=='__main__':
    off=sys.argv[1]; o=np.load('half_%s.npy'%off)
    ys,xs=np.where(o>=0); y0,x0=ys.min(),xs.min()
    # beschermd in figuurcoordinaten (gemeten op de 2x-reductie): ogen/handjes rijen 16-27, kolommen 2-15; vals oog kolommen 29-45
    KY=range(16,28); KX=list(range(4,14))+list(range(31,44))
    b,rows,cols,_=schrap(o,KY,KX)
    out=np.full((64,64),-1); h,w=b.shape; xo=(64-w)//2; out[64-h:,xo:xo+w]=b
    print(off,'rijen',rows,'kolommen',cols,'->',b.shape)
    np.save('kaal_%s.npy'%off,out); toon(out,8).save('kaal_%s.png'%off)
