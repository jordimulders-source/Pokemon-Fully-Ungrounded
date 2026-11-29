# Stap 2: kleurgroepen op natieve resolutie (alleen indeling, geen pixel verandert van plek).
# Z zwart (lijn + kern), A donkerbruine oranjelijn, N blauwzwart lijf/scherven, O oranje, W blauw-wit (spiraal/staartspies).
# Twijfellabels (n, r, l, o, u, g) gaan naar de groep die in hun 5x5-buurt het meest voorkomt (N of W/O).
# Witte gaten binnen de bol en in de staartspies (spiraal zo licht dat ze als achtergrond telden) worden W (lichtste spiraalkleur).
import numpy as np; from scipy import ndimage
N=np.load('natief.npy'); PAL=np.load('natief_pal.npy')
GR={2:'Z',10:'Z',15:'A'}
for k in (0,21,13,6,8,24): GR[k]='N'
for k in (19,3,25,22,20,7,12,1): GR[k]='O'
for k in (23,16,17,5,9): GR[k]='W'
TWIJFEL=(14,11,4,18)   # n r l g
bg=N<0; lab,_=ndimage.label(bg); buiten=np.isin(lab,np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))
gat=bg&~buiten
# echte achtergrondgaten (gecontroleerd op het model): lus van de oranje band naast de hals, gat links van de hals, tussen de tenen
l2,_=ndimage.label(gat)
for (y,x) in ((74,90),(80,75),(158,130)): gat[l2==l2[y,x]]=False
N=N.copy(); N[gat]=23; print('gaten gevuld',gat.sum())
G=np.full(N.shape,'.',dtype='<U1')
for k,g in GR.items(): G[N==k]=g
H,W=N.shape
for (y,x) in zip(*np.where(np.isin(N,TWIJFEL))):
    b=G[max(y-2,0):y+3,max(x-2,0):x+3]
    cnt={g:(b==g).sum() for g in 'NWO'}
    G[y,x]=max(cnt,key=cnt.get)
np.save('natief_v.npy',N); np.save('groep.npy',G)
for g in 'ZANOW': print(g,(G==g).sum())
# Staartspies (natief rij 94-123, kolom 155-180): het binnenste is in het model bijna wit en lekte naar de achtergrond.
# binnen het omhulsel = spies (W, lichtste spieskleur); de blauwgrijze schaduwrand
# rechts (als N ingedeeld) hoort bij de spies = W. Gecontroleerd tegen het model (spies.png): spies is dicht, geen gaten.
# Het lemmet is recht: vulling = convex omhulsel van de spiespixels (sommige randcellen zijn in het model ook bijna wit).
from scipy.spatial import ConvexHull
pts=np.array([(x,y) for y in range(94,124) for x in range(155,181) if G[y,x]!='.'])
V=pts[ConvexHull(pts).vertices]
def binnen(p):
    c=[(lambda a,b:a[0]*b[1]-a[1]*b[0])(V[(k+1)%len(V)]-V[k],np.array(p)-V[k]) for k in range(len(V))]
    return all(v>=0 for v in c) or all(v<=0 for v in c)
for y in range(94,124):
    for x in range(155,181):
        if binnen((x,y)) or G[y,x]!='.':
            if G[y,x]=='.': N[y,x]=23
            G[y,x]='W'
np.save('natief_v.npy',N); np.save('groep.npy',G)
