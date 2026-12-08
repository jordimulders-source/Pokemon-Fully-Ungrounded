# Stap 5c: binnenlijnen waar vorm over vorm valt (de zwarte modellijnen tussen de delen). Een pixel van het VOORSTE deel dat
# (4-buur) aan een achterliggend deel grenst wordt lijn, in de donkerste eigen tint (paars 2, rood 7). Gloed/ogen niet.
# Volgorde achter -> voor: zones.VOLGORDE. Uit: lijn.npy (masker), binnen.npy (indexen)
import numpy as np; from zones import VOLGORDE
k=np.load('bol.npy').copy(); D=np.load('sdelen.npy'); H,W=k.shape
D=np.where(k>0,D,0)
from palet import GROEP as GR
lijn=np.zeros((H,W),bool)
for y in range(H):
    for x in range(W):
        a=D[y,x]
        if a in (0,99): continue
        for dy,dx in ((-1,0),(1,0),(0,-1),(0,1)):
            yy,xx=y+dy,x+dx
            if 0<=yy<H and 0<=xx<W and D[yy,xx] not in (0,99,a) and D[yy,xx]<a: lijn[y,x]=True
out=k.copy(); n=0
for y,x in zip(*np.where(lijn)):
    g=GR.get(k[y,x])
    if g in ('P','L',None): out[y,x]=2
    elif g=='R': out[y,x]=7
    else: lijn[y,x]=False; continue
    n+=out[y,x]!=k[y,x]
np.save('lijn.npy',lijn); np.save('binnen.npy',out); print('binnenlijn',lijn.sum(),'anders',n)
