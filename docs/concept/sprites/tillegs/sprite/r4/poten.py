# Poten (zone onder de kop, y>=35, lopen <= 3 px, niet het achterlijf): vorm = modelreductie (bezette pixels blijven), tint per
# horizontale loop zoals een Gen 3-pootje: links/licht B1, midden B2, rechts/schaduw B3; loop van 1 px = B2.
# Verre poten (gemiddelde modellum van de loop < 70): B4 met zwart aan de schaduwkant.
# Knieknobbels op de modelplekken (17,40), (21,41), (35,44) (x,y): B1 links, B2 rechts.
import numpy as np
from onder import B1,B2,B3,B4,ZW
A=np.load('stapF.npy'); L=np.load('m_lum.npy'); GO=np.load('groep_onder.npy')
for y in range(35,64):
    x=0
    while x<64:
        if A[y,x]==0 or GO[y,x]=='A' or GO[y,x]=='.': x+=1; continue
        x0=x
        while x<64 and A[y,x]!=0 and GO[y,x] not in 'A.': x+=1
        run=list(range(x0,x)); ml=np.mean([L[y,i] for i in run])
        if len(run)>3: continue   # brede lopen = lijf/aanzet: tinten van stapF houden
        if ml<70:
            for i in run: A[y,i]=B4
            if len(run)>=2: A[y,run[-1]]=ZW
        elif len(run)==1: A[y,run[0]]=B2
        else:
            for i in run: A[y,i]=B2
            A[y,run[0]]=B1; A[y,run[-1]]=B3
for kx,ky in ((17,40),(21,41),(35,44)):
    for dy in (0,1):
        if A[ky+dy,kx]: A[ky+dy,kx]=B1
        if A[ky+dy,kx+1]: A[ky+dy,kx+1]=B2
A[35,15]=B3   # onderkant haak: geen losse zwarte pixel
np.save('stapG.npy',A)
