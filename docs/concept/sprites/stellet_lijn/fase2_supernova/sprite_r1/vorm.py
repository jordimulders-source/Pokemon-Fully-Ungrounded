# Stap 5e: vormen naar de modelcontour (les fase 3: "De vormen in het model zijn leidend") + ogen/mond per modelcel.
# Invoer binnen.npy, uit vorm.npy + vorm.txt (elke gewijzigde pixel met reden).
#  - scherven: oude scherfpixels weg, vliegers uit scherven.json erin; toon uit de modelhelderheid van de scherf (P/R,
#    zonder de zwarte modellijn) rond het pixelmidden.
#  - kop: koepel rij 24 = x19-22 (modelomtrek op rij 24,5-24,75: x 19,4-23,0), zodat de linkerboog 2-1-1 loopt i.p.v. 3-1.
#  - oog (modelcellen met >= 50% witgeel): crème (model 246-252,223-250,183-226) -> 13: (30,20),(30,21),(30,22),(31,20),
#    (31,21); perzik (model 240-243,195,153-158) -> 12: (29,21),(29,22). Oranje rand alleen waar het model hem heeft:
#    (31,19) 18% oranje = punt linksonder, (29,20) 16% = rand linksboven -> 10/11.
#  - mond: modelcellen RO/PO: (17,34),(18,34) -> (19,33),(20,33),(21,33) oranje (20 licht), (22,33) rood, (23,33) donkerrood.
import json, numpy as np; from geo import *
k=np.load('binnen.npy').copy(); k0=k.copy(); D=np.load('sdelen.npy'); log=[]
L=np.load('mlab.npy'); PAL=np.load('natief_pal.npy'); LUMP=PAL@np.array([.299,.587,.114]); lum=np.where(L>=0,LUMP[np.maximum(L,0)],255.)
from scipy import ndimage
fig=G!='.'; st,n=ndimage.label(fig,structure=np.ones((3,3)))
def zet(y,x,v,r):
    if k[y,x]!=v: log.append('%s (%d,%d) %d->%d'%(r,x,y,k[y,x],v)); k[y,x]=v
# scherven
for y,x in zip(*np.where((D==99)&(k>0))): zet(y,x,0,'scherf oud weg')
SC=json.load(open('scherven.json'))
from palet import toon
for v,s in SC.items():
    m=(st==int(v))&np.isin(G,['P','R'])
    for y,x in s['px']:
        my,mx=s2m(y+.5,x+.5); R=int(S*.8)
        sub=m[int(my)-R:int(my)+R,int(mx)-R:int(mx)+R]; l=lum[int(my)-R:int(my)+R,int(mx)-R:int(mx)+R]
        t=l[sub].mean() if sub.any() else 50
        zet(y,x,toon('P',t),'scherf %s'%v); D[y,x]=99
# kop
for x in (19,22): zet(24,x,3,'koepel')
# staart: bovenrand liep 7 px vlak op rij 49 (model ligt daar precies op de pixelgrens y 48,7-49,0) en sprong dan 2-1;
# Jordi bij fase 3: "de staart heeft ook nog 1 lange horizontale lijn die smoother mag" -> rij 48 x43-45 en rij 47 x47 erbij:
# bovenrand 4-4-2-1-0-1-0 (vloeiende boog). Toon midden; afwerk maakt er de bovenlijn van.
for (y,x) in ((48,43),(48,44),(48,45),(47,47)): zet(y,x,4,'staart boog')
# oog
for (y,x) in ((29,21),(29,22)): zet(y,x,12,'oog perzik')
for (y,x) in ((30,20),(30,21),(30,22),(31,20),(31,21)): zet(y,x,13,'oog creme')
zet(31,19,10,'oog punt'); zet(29,20,11,'oog rand')
# mond
for (y,x) in ((34,17),(34,18),(33,19),(33,21)): zet(y,x,10,'mond')
zet(33,20,11,'mond licht'); zet(33,22,8,'mond rood'); zet(33,23,7,'mond rood')
np.save('vorm.npy',k); np.save('sdelen2.npy',D); open('vorm.txt','w').write('\n'.join(log)+'\n'); print(len(log),'wijzigingen')
