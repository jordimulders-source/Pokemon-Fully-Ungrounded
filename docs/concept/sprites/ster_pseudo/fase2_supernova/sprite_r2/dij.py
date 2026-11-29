# Stap 5g (r2): dij van de nabije poot. Keuring r1: "nu een licht rechthoekig blok. Ronde dij met tintverdeling uit de
# modelhelderheid (hooglicht op de bolling, sikkel aan de schaduwkant), gebogen grenzen."
#  - Vorm: ellips gemeten op het model (de dij is in het model een los vlak binnen zwarte lijnen; momenten van dat vlak
#    incl. lijn): midden (x 36,62; y 53,42), halve assen 3,5 x 5,0 px, lange as 14 graden uit het lood. Digitale ellips =
#    pixelmidden binnen de ellips -> ronde rand zonder rechte stukken.
#  - Toon: modelhelderheid van de dij (zonder zwarte lijn) licht vervaagd (sigma 6 modelpx, alleen tegen Gemini-ruis) en in
#    het pixelmidden gemeten -> gebogen tintgrenzen zoals de modelbolling (hooglicht links van het midden, donkere sikkel
#    rechts/onder). Rand: binnenlijn (2) tegen bol/staart, buitenlijn via afwerk.
#  - Pixels die eerst dij waren en buiten de ellips vallen: krijgen de kale-reductietoon van wat erachter ligt.
import numpy as np; from scipy import ndimage; from geo import *; from palet import toon
k=np.load('vleugel.npy').copy(); D=np.load('sdelen2.npy').copy(); k0=np.load('kleur.npy'); B=np.load('bol.npy'); log={}
def tel(n): log[n]=log.get(n,0)+1
L=np.load('mlab.npy'); PAL=np.load('natief_pal.npy'); LUMP=PAL@np.array([.299,.587,.114]); lum=np.where(L>=0,LUMP[np.maximum(L,0)],0.)
fig=G!='.'; dark=np.isin(L,[8,14,25,5]); m=ndimage.binary_opening(fig&~dark,iterations=1); lab,_=ndimage.label(m)
t=lab==lab[704,613]
num=ndimage.gaussian_filter(np.where(t,lum,0.),6); den=ndimage.gaussian_filter(t.astype(float),6); ls=num/np.maximum(den,1e-6)
CY,CX,A,Bm,HOEK=53.42,36.62,3.5,5.0,np.radians(14)
def binnen(y,x):
    dy,dx=y-CY,x-CX; u=dx*np.cos(HOEK)+dy*np.sin(HOEK); v=-dx*np.sin(HOEK)+dy*np.cos(HOEK)
    return (u/A)**2+(v/Bm)**2<=1
E=np.zeros((64,64),bool)
for y in range(46,62):
    for x in range(30,44): E[y,x]=binnen(y+.5,x+.5)
for y,x in zip(*np.where((D==7)&~E)):   # oude dijpixels buiten de ellips: wat erachter ligt (bol-stap/kale reductie)
    v=B[y,x] if B[y,x] not in (0,) else k0[y,x]
    if k[y,x]!=v: k[y,x]=v; tel('dij weg -> achtergrond')
    D[y,x]=3
for y,x in zip(*np.where(E)):
    if k[y,x]==0: tel('dij erbij')
    D[y,x]=7
    rand=[(dy,dx) for dy,dx in ((-1,0),(1,0),(0,-1),(0,1)) if not E[y+dy,x+dx]]
    buiten=[1 for dy,dx in rand if k[y+dy,x+dx]==0]
    if rand and not buiten: v=2                       # tegen bol/staart/scheen: binnenlijn
    else:
        my,mx=s2m(y+.5,x+.5); v=toon('P',ls[int(my),int(mx)])
    if k[y,x]!=v: k[y,x]=v; tel('dij')
# voeten (r2, punt 5): modeldekking per cel van de nabije voet: (42,60) 40 %, (42,61) 50 % = de teen die naar rechtsonder
# uitsteekt; de verre voet heeft alleen 10-20 % teen (28-29,61): te klein, blijft. Nabije voet: teenpunt (42,61) zwart
# (schaduwkant), de klauw ervoor (41,61) licht zoals de lichte klauwpunt in het model (lila hooglicht op de teen).
import json
TEEN=[(61,42,1),(61,41,5)]
for y,x,v in TEEN:
    if k[y,x]!=v: k[y,x]=v; tel('teen')
    D[y,x]=6
P=json.load(open('vleugelpunt.json')); P+= [[y,x] for y,x,v in TEEN]; json.dump(P,open('vleugelpunt.json','w'))
np.save('dij.npy',k); np.save('sdelen2.npy',D); open('dij.txt','w').write('\n'.join('%s: %d'%i for i in log.items())+'\n'); print(log)
for y in range(46,61): print(y,''.join(('%x'%k[y,x] if E[y,x] else ('-' if k[y,x] else '.')) for x in range(30,44)))
