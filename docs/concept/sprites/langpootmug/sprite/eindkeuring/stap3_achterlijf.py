# Stap 3: buitenlijn achterlijf (rij 29-36, x33-43). Gids: lichtkant = outline base (eigen donkerste tint H3),
# schaduwkant = zwart. Was: H1/H2 op de bovenrand (lichte tint op de buitenrand) en B3 op de onderrand.
import numpy as np; from PIL import Image
A=np.load('stap2.npy'); P=A.copy(); log={}
ZW,H1,H2,H3,B3=1,7,8,9,14
def zet(n,y,x,v):
    if A[y,x]!=v: A[y,x]=v; log[n]=log.get(n,0)+1
f=A>0
for y in range(29,37):
    for x in range(33,44):
        if not f[y,x]: continue
        up=not f[y-1,x]; lf=not f[y,x-1]; dn=not f[y+1,x]; rt=not f[y,x+1]
        if A[y,x] in (H1,H2) and (up or rt) and not dn: zet('bovenrand -> H3',y,x,H3)
# onderrand/punt (grenst onder of rechts aan transparant, model zwart 19-75 %): B3 -> zwart
for y,x in ((36,40),(36,41),(36,42),(35,42)): zet('onderrand -> zwart',y,x,ZW)
np.save('stap3.npy',A)
print(log,' silhouet-diff:',int(((A>0)!=(P>0)).sum()))
for y in range(28,38): print('%2d '%y+''.join('.' if v==0 else '%x'%v for v in A[y,26:46]))
