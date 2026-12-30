# Stap 5b: bol samenstellen uit de meting (bol_meet.py) op de kale kleuring (kleur.npy). Niets getekend:
#  - omtrek: waar de bol in het model vrij ligt (buiten de bol op r+15 modelpx is achtergrond), is het silhouet de cirkel
#    uit de cirkelfit (pixelmidden binnen R_UIT) -> een vloeiende digitale cirkel i.p.v. de Gemini-trapjes.
#  - gloedkern -> witgeel/oranje op modelhelderheid; barsten -> oranje/lichtrood lijn op modelhelderheid;
#    korstplaten -> paars op de modelhelderheid van de korst in de cel.
# Uit: bol.npy, bol.txt (telling)
import numpy as np; from geo import *
k=np.load('kleur.npy').copy(); k0=k.copy(); B=np.load('bolmeet.npz'); Z=B['zone']; gl=B['gloed']; ba=B['barst']>0; GLM=B['glum']; PLM=B['plum']
cy,cx,r=BOL; scy,scx=m2s(cy,cx); RU=(r+5)/S
log={}
def tel(n): log[n]=log.get(n,0)+1
# omtrek
for j in range(64):
    for i in range(64):
        d=np.hypot(j+.5-scy,i+.5-scx)
        if abs(d-RU)>2.2: continue
        my,mx=s2m(j+.5,i+.5); ang=np.arctan2(my-cy,mx-cx)
        py,px=int(cy+(r+15)*np.sin(ang)),int(cx+(r+15)*np.cos(ang))
        vrij=G[py-3:py+4,px-3:px+4].tolist().count('.')>=40 if False else (G[py-3:py+4,px-3:px+4]=='.').mean()>=0.8
        if not vrij: continue
        if d<=RU and k[j,i]==0: k[j,i]=4; Z[j,i]=True; tel('omtrek erbij')
        if d>RU and k[j,i]>0: k[j,i]=0; Z[j,i]=False; tel('omtrek weg')
from palet import toon
def ptoon(l): return toon('P',l)
for j,i in zip(*np.where(Z&(k>0))):
    if gl[j,i]:
        l=GLM[j,i]; v=13 if l>=215 else 12 if l>=170 else 11 if l>=135 else 10
    elif ba[j,i]:
        l=GLM[j,i]; v=11 if l>=160 else 10 if l>=110 else 9
    else:
        l=PLM[j,i]
        if l==0:   # cel zonder korst: gemiddelde korsthelderheid van de buren
            nb=[PLM[j+dy,i+dx] for dy in (-1,0,1) for dx in (-1,0,1) if PLM[j+dy,i+dx]>0]; l=np.mean(nb) if nb else 50
        v=ptoon(l)
    if v!=k[j,i]: k[j,i]=v; tel('bol binnen anders')
np.save('bol.npy',k); np.save('bolzone.npy',Z)
open('bol.txt','w').write('\n'.join('%s: %d'%i for i in log.items())+'\n'); print(log)
