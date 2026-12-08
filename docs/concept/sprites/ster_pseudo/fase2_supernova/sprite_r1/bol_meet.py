# Stap 5a (meting bol): barsten en gloed van het model op spritemaat. Niets getekend:
#  - gloedkern: modelgebied O/Y dat dik is (afstand tot de rand >= DIK modelpx, weer uitgebreid) + al het Y; vervaagd en in het
#    celmidden gemeten (>=0.5) -> spritepixels 'gloed'.
#  - barsten: het skelet (middellijn) van de dunne R/O/Y-lijnen in de bol, korte zijtakjes (< SPOOR modelpx) gesnoeid;
#    elke spritecel waar het skelet doorheen loopt = barstpixel. Zo wordt elke modelbarst één vloeiende pixellijn.
#  - per spritepixel de modelhelderheid van gloed/barst (voor de toon) en van de korst (P) in de cel.
# Uit: bolmeet.npz
import numpy as np; from scipy import ndimage; from skimage.morphology import skeletonize
from geo import *; from zones import bolzone, sprite_bolzone
L=np.load('mlab.npy'); PAL=np.load('natief_pal.npy'); LUMP=PAL@np.array([.299,.587,.114]); lum=np.where(L>=0,LUMP[np.maximum(L,0)],255.)
DIK,SPOOR=9,25
cy,cx,r=BOL; y0,y1,x0,x1=int(cy-r-8),int(cy+r+8),int(cx-r-8),int(cx+r+8)
Zm=np.zeros(G.shape,bool)
for y in range(y0,y1):
    for x in range(x0,x1): Zm[y,x]=bolzone(y,x,extra=-6)
gl=np.isin(G,['R','O','Y'])&Zm
oy_=np.isin(G,['O','Y'])&Zm
dik=ndimage.distance_transform_edt(oy_)>=DIK
kern=ndimage.binary_dilation(dik,iterations=DIK)&oy_ | ((G=='Y')&Zm)
kernb=ndimage.gaussian_filter(kern.astype(float),4)
helder=np.isin(L,[16,3,7,19,22,0,15,9,2])&Zm   # gloeiende barsten: oranje + helder rood (donker rood/bordeaux = rand)
dun=ndimage.binary_closing(helder,iterations=2)&Zm&~ndimage.binary_dilation(kern,iterations=3)   # hoofdbarsten = de oranje gloeiende lijnen (rood alleen = rand/fijn netwerk)
sk=skeletonize(dun)
# zijtakjes snoeien: herhaald eindpunten weghalen tot SPOOR, daarna de hoofdlijnen weer laten teruggroeien is te duur;
# eenvoudiger: componenten van het skelet korter dan SPOOR weg
lab,n=ndimage.label(sk,structure=np.ones((3,3))); sz=ndimage.sum(sk,lab,range(n+1)); sk&=sz[lab]>=SPOOR
Zs=sprite_bolzone()
gloed=np.zeros((64,64),bool); barst=np.zeros((64,64),int); glum=np.zeros((64,64)); plum=np.zeros((64,64))
for j in range(64):
    for i in range(64):
        if not Zs[j,i]: continue
        a0,b0=s2m(j,i); a1,b1=s2m(j+1,i+1); a0,a1,b0,b1=int(round(a0)),int(round(a1)),int(round(b0)),int(round(b1))
        my,mx=s2m(j+.5,i+.5)
        gloed[j,i]=kernb[int(my),int(mx)]>=0.5
        barst[j,i]=sk[a0:a1,b0:b1].sum()
        g=G[a0:a1,b0:b1]; l=lum[a0:a1,b0:b1]; m=np.isin(g,['R','O','Y'])
        if m.any(): glum[j,i]=l[m].mean() if gloed[j,i] else np.percentile(l[m],75)   # gloed: gemiddelde; barst: kern (helderste kwart), niet de donkere rand
        if (g=='P').any(): plum[j,i]=l[g=='P'].mean()
from skimage.morphology import thin
b2=thin(barst>0)&~gloed; barst=np.where(b2,barst,0)   # spritelijn 1 px dik, blijft 8-samenhangend (geen gaten in een barst)
np.savez('bolmeet.npz',gloed=gloed,barst=barst,glum=glum,plum=plum,zone=Zs)
print('gloed',gloed.sum(),'barstcellen',(barst>0).sum())
for y in range(31,57): print('%2d '%y+''.join('Y' if gloed[y,x] else ('+' if barst[y,x] else ('.' if Zs[y,x] else ' ')) for x in range(14,46)))
