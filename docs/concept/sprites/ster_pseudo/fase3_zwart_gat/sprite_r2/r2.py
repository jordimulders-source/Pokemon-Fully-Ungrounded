# r2 vanaf sprite_r1.png (niet opnieuw gereduceerd). Elke nieuwe kleur komt uit de meting van het eigen 2x2-modelblok
# van de pixel (px.py: exacte bron van elke spritepixel via de r1-keten). Niets getekend, niets gladgestreken.
import numpy as np, px; from PIL import Image
r1=np.load('../sprite_r1/sprite_r1.npy'); s=r1.copy(); H,W=s.shape
st=np.load('../sprite_r1/kaal_00_stuk.npy'); LIJF=np.bincount(st[r1>0]).argmax()
def cnt(y,x,k):
    m=px.meet(y,x,0); v=sum(m.get(c,(0,0))[0] for c in k); return round(v*4)
def lum(y,x,k,r=0):
    m=px.meet(y,x,r); return m[k][1] if k in m else None
def toon(g,l):
    T={'N':((35,2),(52,3),(95,4),(999,5)),'O':((70,6),(140,7),(195,8),(999,8)),'W':((150,10),(205,11),(999,12))}[g]
    for t,i in T:
        if l<t: return i
def nb4(y,x): return [(y+dy,x+dx) for dy,dx in ((-1,0),(1,0),(0,-1),(0,1)) if 0<=y+dy<H and 0<=x+dx<W]
rand=lambda y,x: any(r1[p]==0 for p in nb4(y,x))
log={}; zone={}
def zet(y,x,v,z,why):
    if s[y,x]!=v: s[y,x]=v; zone[(y,x)]=z; log.setdefault(z,[]).append('(%d,%d) %d->%d %s'%(y,x,r1[y,x],v,why))

# 1+2. BOL (rij 29-46, kol 17-41; alleen lijfpixels die in r1 zwart/oranje/blauw-wit zijn): per pixel opnieuw uit de meting.
#   blauw-wit: W>=2 van 4, of W=1 naast een pixel met W>=3 (arm op modelbreedte); oranje alleen bij O>=3 van 4
#   (losse strepen i.p.v. ring; oranje-aandeel komt zo op 100 px, model 8,5% = +-105 px); anders zwart (bol/kern). Randpixels die in r1 zwart waren blijven zwart (buitenlijn).
Z1=[(y,x) for y in range(29,47) for x in range(17,42) if r1[y,x] in (1,6,7,8,10,11,12) and st[y,x]==LIJF]
Wc={p:cnt(*p,'W') for p in Z1}; Oc={p:cnt(*p,'OA') for p in Z1}
for p in Z1:
    y,x=p; w,o=Wc[p],Oc[p]
    if rand(y,x) and r1[p]==1: continue
    if w>=2 or (w==1 and any(Wc.get(q,0)>=3 for q in nb4(y,x))): zet(y,x,toon('W',lum(y,x,'W')),'bol','W%d/4'%w)
    elif o>=3: zet(y,x,toon('O',lum(y,x,'O') or lum(y,x,'A')),'bol','O%d/4'%o)
    else: zet(y,x,1,'bol','geen W/O-meerderheid (W%d O%d) -> zwart'%(w,o))
# losse oranje pixel in de bol (geen oranje 8-buur): restje van een modelstreep die op 64 px < 1 px is -> zwart (bol)
for (y,x) in Z1:
    if s[y,x] in (6,7,8) and not any(s[y+dy,x+dx] in (6,7,8) for dy in (-1,0,1) for dx in (-1,0,1) if dy or dx):
        zet(y,x,1,'bol','losse oranje pixel (streep < 1 px op 64-maat) -> zwart')

# 3a. ORANJE ONDER DE BOL / TUSSEN BOL EN DIJ (rij 44-52, kol 22-38): oranje terug waar het model O>=3 meet (r1 had het
#   als buitenlijn zwart gemaakt of als lijf), of O=2 naast O>=3.
Z2=[(y,x) for y in range(44,53) for x in range(22,39) if r1[y,x]>0 and st[y,x]==LIJF]
Oc2={p:cnt(*p,'OA') for p in Z2}
for p in Z2:
    o=Oc2[p]
    if o>=3 or (o==2 and any(Oc2.get(q,0)>=3 for q in nb4(*p))):
        zet(*p,toon('O',lum(*p,'O') or 100),'oranje onder bol','O%d/4'%o)

# 3b. NABIJE DIJ: rechterrand voller/ronder met de modelpixels die r1 wegliet (blok met 1 lijfpixel van 4, direct
#   buiten de rand); de nieuwe pixel wordt de buitenlijn, de oude lijnpixel ernaast krijgt de gemeten lijftoon.
for (y,x) in ((44,39),(46,40),(47,41)):
    m=px.meet(y,x,0); assert r1[y,x]==0 and 'N' in m or 'Z' in m
    zet(y,x,1,'dij','model heeft hier dij (1/4), buitenlijn 1 px naar buiten')
    for q in ((y,x-1),):
        if r1[q]==1:
            l=lum(*q,'N',1); zet(*q,toon('N',l) if l else 2,'dij','oude lijnpixel -> gemeten lijftoon')
# 3c. TENEN: alleen pixels waar het model teen (lijf) meet maar r1 zwart had -> teen leesbaar, lijn ertussen blijft.
for (y,x) in ((60,47),(57,29),(58,31)):
    zet(y,x,toon('N',lum(y,x,'N')),'tenen','model: lijf %d/4 (teen), r1 zwart'%cnt(y,x,'N'))

# 4. KOP (rij 16-28, kol 11-27, lijftinten): toon uit de modelhelderheid van het 4x4-blok rond de pixel (gebogen
#   overgangen zoals het model): >=60 -> 4, >=40 -> 3, anders 2; 5 alleen waar het eigen blok >=80 meet (de glansstreep
#   van het model); lichtkant-randpixel een tint donkerder.
#   Ogen (oranje), zwart en het ooglid (23,17) blijven.
for y in range(16,29):
    for x in range(11,28):
        if r1[y,x] not in (2,3,4,5) or st[y,x]!=LIJF or (y,x)==(23,17): continue
        l=lum(y,x,'N',1)
        if l is None: continue
        t=5 if l>=80 else 4 if l>=60 else 3 if l>=40 else 2
        e=lum(y,x,'N',0)   # hooglicht (5) alleen op de eigen modelpixels van de glansstreep (eigen blok >=80)
        if e is not None and e>=80: t=5
        elif t==5: t=4
        if rand(y,x): t=max(2,t-1)
        zet(y,x,t,'kop','4x4-helderheid %d'%l)

np.save('sprite_r2.npy',s)
pal=Image.open('../sprite_r1/sprite_r1.png').getpalette()[:48]
im=Image.fromarray(s.astype('uint8'),'P'); im.putpalette(pal); im.save('sprite_r2.png',transparency=0)
with open('wijzigingen.txt','w') as f:
    for z,l in log.items(): f.write('## %s (%d px)\n'%(z,len(l))+'\n'.join(l)+'\n')
print({z:len(l) for z,l in log.items()}, 'totaal',(s!=r1).sum(),'kleuren',sorted(set(s.ravel())))
