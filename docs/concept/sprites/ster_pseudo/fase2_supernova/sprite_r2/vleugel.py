# Stap 5f (r2): rechtervleugel. Keuring r1: "de hooglichtstreep bovenaan is in losse streepjes/trapjes gebroken en de
# tintgrenzen trappen; maak de banden (hooglicht, middenpaars, rode onderrand) doorlopende schone diagonalen met een
# regelmatig trappatroon langs de modelcontour. De rode/oranje stukken aan de vleugelpunt als de twee pijlpunten van het
# model in plaats van een gekartelde tros."
#  - Silhouet blijft (modelcontour). Banden = lagen evenwijdig aan de rand: per pixel de stapafstand (4-buren) tot de
#    bovenrand en tot de onderrand. Bovenrand laag 1 = selout (afwerk), laag 2 = hooglichtstreep (model: lichte streep
#    vlak onder de bovenrand, van punt tot schouder); onderrand laag 1 = zwart, laag 2 = lichtrood, laag 3 = rood (model:
#    rode onderrand ±2 px, licht in het midden, donkerder naar het paars); de rest middenpaars (model: één vlakke kleur,
#    lum 56). Omdat elke laag een verschoven kopie van de rand is, heeft elke tintgrens hetzelfde trappatroon als de rand.
#  - Vleugelpunt: de twee rode/oranje pijlpunten gemeten op het model met het spriteraster erover (tipg.png):
#    A = smalle spits schuin omhoog, punt (51,7; 24,0), voet (49; 27); B = brede wig, bovenrand rij 25 x 52,2-55,8, punt
#    onder (53,3; 28,5); ertussen een paarse wig met donkere lijn. Pixels hieronder in PUNT (x,y,index).
import numpy as np; from collections import deque
k=np.load('vorm.npy').copy(); k0=k.copy(); D=np.load('sdelen2.npy'); GL=np.load('glum.npy'); H,W_=k.shape; log={}
def tel(n): log[n]=log.get(n,0)+1
TIP=lambda y,x: x>=49 and y<=29
Wm=(D==5)&(k>0)
for y,x in zip(*np.where(Wm)):
    if TIP(y,x): Wm[y,x]=False
def afstand(seeds):
    d=np.full((H,W_),99); q=deque()
    for y,x in seeds: d[y,x]=1; q.append((y,x))
    while q:
        y,x=q.popleft()
        for dy,dx in ((-1,0),(1,0),(0,-1),(0,1)):
            yy,xx=y+dy,x+dx
            if Wm[yy,xx] and d[yy,xx]>d[y,x]+1: d[yy,xx]=d[y,x]+1; q.append((yy,xx))
    return d
boven=[(y,x) for y,x in zip(*np.where(Wm)) if k[y-1,x]==0 or k[y,x-1]==0]
onder=[(y,x) for y,x in zip(*np.where(Wm)) if k[y+1,x]==0 and not (k[y-1,x]==0 or k[y,x-1]==0)]   # alleen de onderrand (niet de rechterrand van de punt: die is paars in het model)
dt,db=afstand(boven),afstand(onder)
for y,x in zip(*np.where(Wm)):
    if dt[y,x]==1 or db[y,x]==1: continue   # randen: afwerk.py (selout / zwart)
    if db[y,x]==2: v=9
    elif db[y,x]==3: v=8
    elif dt[y,x]==2: v=6   # één doorlopende hooglichtstreep (model: lichte streep 150-187 lum ±110-150 over de hele lengte)
    else: v=4
    if k[y,x]!=v: k[y,x]=v; tel('band')
PUNT=[(50,24,0),(51,24,8),(52,24,1),
      (50,25,9),(51,25,10),(52,25,1),(53,25,8),(54,25,9),(55,25,8),
      (49,26,9),(50,26,10),(51,26,3),(52,26,2),(53,26,10),(54,26,10),(55,26,1),
      (50,27,8),(51,27,3),(52,27,2),(53,27,9),(54,27,1),(55,27,0),
      (52,28,3),(53,28,1),(54,28,0)]
for x,y,v in PUNT:
    if D[y,x]==99: continue
    if k[y,x]!=v: k[y,x]=v; tel('vleugelpunt')
# overige losse pixels van de oude tros boven/rechts van de pijlpunten weg (niet de losse scherven)
for y in range(22,29):
    for x in range(50,57):
        if (x,y) not in [(a,b) for a,b,_ in PUNT] and D[y,x]==5 and k[y,x]>0 and y<=25 and x>=53:
            k[y,x]=0; tel('tros weg')
import json; json.dump([[y,x] for x,y,v in PUNT if v],open('vleugelpunt.json','w'))
np.save('vleugel.npy',k); open('vleugel.txt','w').write('\n'.join('%s: %d'%i for i in log.items())+'\n'); print(log)
