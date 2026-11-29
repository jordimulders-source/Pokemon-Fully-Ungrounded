# Eindkeuring ek1: kop-omtrek uit het model + DC-omlijningsronde. Bron: ../sprite_r4/sprite_r4b.png
import numpy as np; from PIL import Image; import json
src=Image.open('../sprite_r4/sprite_r4b.png'); a0=np.array(src); a=a0.copy(); pal=src.getpalette()
BLUE={2,3,4,5}; OR={6,7,8}; W={10,11,12}
log={}
def zet(y,x,v,zone):
    if a[y,x]!=v: log.setdefault(zone,[]).append((y,x,int(a[y,x]),int(v))); a[y,x]=v
# --- 1. kop: omtrek per pixel uit het model (fit s=10.3, zie kopfit.py); toon uit modelhelderheid
KOP_ERBIJ={(18,24):1,(19,25):1,(20,26):1,(21,27):1,(22,27):1,(22,28):1,(23,28):1,  # achterhoofd (model 88-99 %)
           (21,26):2,                                                            # binnen na uitbreiding (model lum 40)
           (26,21):1,(26,22):1,                                                  # kaaklijn/keel (model 72/87 %)
           (16,16):2,(16,21):2}                                                  # kopkoepel bovenrand (model 30/33 %)                                                  # kaaklijn/keel (model 72/87 %)
for (y,x),v in KOP_ERBIJ.items(): zet(y,x,v,'kop_alpha')
# oude buitenlijn die nu binnen ligt -> toon uit model (lum 29-31 -> 2)
for y,x in [(18,23),(19,24),(20,25),(21,25)]: zet(y,x,2,'kop_binnen')
# zwarte binnenpixels in de koepel (deuk): modelhelderheid 49 -> 2, 90 -> 4
zet(17,17,2,'kop_binnen'); zet(18,15,4,'kop_binnen')
# overige zwarte binnenpixels in de kop waar het model niet zwart is (lum >= 25) -> 2
from kopmodel import cell, lum
for y in range(16,23):   # alleen koepel/achterhoofd; kaaklijn (binnenlijn kaak over nek) blijft
    for x in range(11,29):
        if a[y,x]==1 and all(a[y+dy,x+dx] for dy,dx in((-1,0),(1,0),(0,-1),(0,1))):
            c,f=cell(y,x)
            if c is not None and lum(c)>=25: zet(y,x,2,'kop_binnen')
OGEN={(22,19),(23,18),(23,19),(24,17),(24,18),(24,19)}
# --- 2. DC-omlijning
op=a>0
def T(y,x): return not(0<=y<64 and 0<=x<64) or a[y,x]==0
def spies(y,x): return x>=52 and 35<=y<=47
fam={}
def famof(y,x):
    v=a[y,x]
    if v in BLUE: return 'B'
    if v in OR: return 'O'
    if v in W: return 'W'
    c={'B':0,'O':0,'K':0,'W':0}
    for dy in(-1,0,1):
        for dx in(-1,0,1):
            yy,xx=y+dy,x+dx
            if (dy or dx) and not T(yy,xx):
                w=a[yy,xx]; c['B' if w in BLUE else 'O' if w in OR else 'W' if w in W else 'K']+=1
    return 'B' if c['B']>=max(c['O'],c['K']) and c['B']>0 else ('O' if c['O']>c['K'] else 'K')
b=a.copy()
from scipy import ndimage
G=ndimage.gaussian_filter((a>0).astype(float),1.2); GY,GX=np.gradient(G)   # normaal = -gradient
edge=[(y,x) for y in range(64) for x in range(64) if a[y,x] and any(T(y+dy,x+dx) for dy,dx in((-1,0),(1,0),(0,-1),(0,1)))]
E=set(edge)
for y,x in edge:
    if spies(y,x) or (y,x) in OGEN: continue
    ny=nx=0
    for dy in(-1,0,1):
        for dx in(-1,0,1):
            if (dy or dx) and T(y+dy,x+dx): ny+=dy; nx+=dx
    # zoals Dundragoon/Awki: pixel met lucht rechts of onder = schaduwkant (zwart), anders lichtkant (selout)
    gn=np.hypot(GX[y,x],GY[y,x])+1e-9; nny=-GY[y,x]/gn
    lit = not (T(y+1,x) or T(y,x+1) or nny>0.35)   # + zwarte boog linksonder (Gen 3, Popplio-meting)
    f=famof(y,x); t=int(a[y,x])
    zone='omlijning_lichtkant' if lit else 'omlijning_schaduwkant'
    if f=='B':
        if not lit:
            # dun stuk (geen binnenpixel achter de rand) met licht facet: facet blijft, anders zwart
            inner=[(y+dy,x+dx) for dy,dx in((-1,0),(1,0),(0,-1),(0,1)) if not T(y+dy,x+dx)]
            thin=all(p in E for p in inner)
            if not(thin and t>=4): b[y,x]=1
            continue
        sy=-int(np.sign(ny)); sx=-int(np.sign(nx)); qy,qx=y+sy,x+sx
        qok=0<=qy<64 and 0<=qx<64 and a[qy,qx] in BLUE and (qy,qx) not in E
        if qok and t>=4 and a[qy,qx]<t: b[qy,qx]=max(b[qy,qx],t)
        qt=b[qy,qx] if qok else None
        if qt is not None: b[y,x]=3 if qt>=4 else 2
        elif t==1: b[y,x]=2          # dun stuk: zwart op de lichtkant -> selout
        # dun stuk (2 px) met licht facet: blijft (zoals de staartspies; geen ruimte voor lijn + vulling)
    # oranje strepen (O), zwarte bol (K) en blauw-wit (W) blijven
    # K (zwarte bol) en W blijven
for y in range(64):
    for x in range(64):
        if b[y,x]!=a[y,x]:
            z='omlijning' if (y,x) in E else 'hooglicht_naar_binnen'
            log.setdefault(z,[]).append((y,x,int(a[y,x]),int(b[y,x])))
a=b
out=Image.fromarray(a.astype('uint8'),'P'); out.putpalette(pal); out.save('ek1.png',transparency=0)
json.dump({k:v for k,v in log.items()},open('ek1_log.json','w'))
for k,v in log.items(): print(k,len(v))
