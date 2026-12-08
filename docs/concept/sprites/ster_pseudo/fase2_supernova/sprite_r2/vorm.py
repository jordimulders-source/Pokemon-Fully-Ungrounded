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
# kop (r2): koepel rond naar de modelomtrek (breedte op rij 24,5: 2,8 px; 25,5: 7,2 px): rij 24 = x20-22, rij 25 = x18-24
#   -> links 2-2-1, rechts 2-1; (19,24) en (17,25) weg.
zet(24,19,0,'koepel'); zet(25,17,0,'koepel')
for x in (20,21,22): zet(24,x,3,'koepel') if k[24,x]==0 else None
# staart: bovenrand liep 7 px vlak op rij 49 (model ligt daar precies op de pixelgrens y 48,7-49,0) en sprong dan 2-1;
# Jordi bij fase 3: "de staart heeft ook nog 1 lange horizontale lijn die smoother mag" -> rij 48 x43-45 en rij 47 x47 erbij.
for (y,x) in ((48,43),(48,44),(48,45),(47,47)): zet(y,x,4,'staart boog')
# oog (r2, amandel uit de modelcellen; vlakgemiddelde + modeluitsnede): wit rij 29 x21-22 (perzik), rij 30 x20-22 (creme,
# rechts perzik), oranje onderrand rij 31 x19-21 (model: oranje rand linksonder/onder, punt links), geen pupil.
# (20,29): model lichtpaars ooglid (150,95,150) -> hooglicht.
for (y,x) in ((29,21),(29,22),(30,22)): zet(y,x,12,'oog perzik')
for (y,x) in ((30,20),(30,21)): zet(y,x,13,'oog creme')
zet(31,19,10,'oog punt'); zet(31,20,11,'oog rand'); zet(31,21,12,'oog perzik');   # vlakgemiddelde rij 31: (174,144,139)/(169,137,132) = perzik-oranje
zet(29,20,6,"ooglid")
# mond (r2): modellijn loopt van de snuit (16,2;34,7) naar (22,9;33,1) -> rij 34 x16-19, rij 33 x20-22 oranje, (23,33) rood;
# eronder kaak (donkerpaars) zodat de lijn los staat van de rode vleugelrand; erboven paars.
for (y,x,v) in ((34,16,10),(34,17,11),(34,18,11),(34,19,10),(33,20,10),(33,21,10),(33,22,10),(33,23,8)): zet(y,x,v,'mond')
zet(33,19,14,'boven mond')
for x in (20,21,22,23): zet(34,x,3,'kaak')
np.save('vorm.npy',k); np.save('sdelen2.npy',D); open('vorm.txt','w').write('\n'.join(log)+'\n'); print(len(log),'wijzigingen')
