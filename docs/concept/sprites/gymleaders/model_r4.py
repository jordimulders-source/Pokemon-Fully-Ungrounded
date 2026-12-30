"""Modellen van ronde 4 (Ray, Salvador, Siouxsie) naar 64x64: met de hand gekozen paletten, per cel de kleur die het grootste deel van de cel vult."""
import sys; sys.argv=['x','hiker']; sys.path.insert(0,'docs/concept/sprites/trainers_sielo')
import numpy as np, omzet as z
from PIL import Image
G='docs/concept/sprites/gymleaders/'; H=lambda s:[int(s[i:i+2],16) for i in(0,2,4)]
PAL=dict(
 ray='141414 2a2a2a 40404a fcecc6 d2c49e 8a7e64 e09a70 a86a46 6a3e2a 628cb4 466088 283650 6aa03e 3a6a2c d8302c'.split(),
 salvador='1c1c1c 3c3c42 f8f8f4 e2e2de a8b2c4 66708a c88c62 9a5a44 5c342a ee7a3a b8522a 48a4a8 286a70 8a94a8 d0606a'.split(),
 siouxsie='0e0e18 1e1e2a 3a3a48 461c54 7e389a a850c0 f0e2d4 e0a88c a06a5c 1c5a22 3cb44a d83838 fcfcfc 5a5a6c 2c1034'.split())
EXTRA=dict(ray={'fcfcfc':'fcecc6','fcc41c':'e8b030','9ac454':'6aa03e','545454':'40404a'},salvador={'000000':'1c1c1c'},siouxsie={})
GAT=dict(ray=[],salvador=[(48,19)],siouxsie=[])
def maak(n):
    P=PAL[n]; K=np.array([H(p) for p in P],float); a=np.array(Image.open(G+n+'/r4/gemini_front.jpg').convert('RGB')).astype(float); m=z.figuur(z.raster(a,0,0,16,64,64)); f=np.zeros((64,64),int)
    for y in range(64):
        for x in range(64):
            if m[y,x]:
                c=a[y*16+2:y*16+14,x*16+2:x*16+14].reshape(-1,3); f[y,x]=np.bincount(((c[:,None]-K)**2).sum(2).argmin(1)).argmax()+1
    for x,y in GAT[n]: f[y,x]=0
    return f,P
def schrijf(f,P,p): z.bewaar(f,np.array([H(c) for c in P]),G+p)
if __name__=='__main__':
    for n in PAL: f,P=maak(n); schrijf(f,P,n+'/r4/front.png'); print(n,len(set(f[f>0])),int((f>0).sum()))
