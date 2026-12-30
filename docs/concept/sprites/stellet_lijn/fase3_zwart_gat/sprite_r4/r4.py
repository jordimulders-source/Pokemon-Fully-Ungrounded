# r4: vanaf sprite_r3. ALLEEN de bolbinnenkant (spiraal, zwarte openingen, oranje binnen de bol) opnieuw uit het model gemeten.
# Waarom: r3 mat met een venster van 1 spritepixel (2,40 x 2,48 natieve px); de zwarte openingen tussen de spiraalarmen zijn
# in het model 1-3 natieve px, dus vielen ze weg en werd de spiraal een gesloten ring. Nu: meetvenster k x de pixelmaat
# (k=0.4 = bijna puntmeting op het pixelmidden), zelfde drempels/toongrenzen als r3. Niets getekend: groep per pixel = meting.
# Brug: een gebroken boog wordt alleen gedicht als de natieve lijn tussen de twee overstaande sterke buren zelf blauw-wit
# (of oranje) is (standaard: ALLE natieve cellen op die lijn, LB=1.0; een enkele zwarte cel = opening tussen twee armen): dan is het een boog die door de meting brak, geen zwarte opening tussen twee armen.
# Gebruik: python3 r4.py k dy dx uitnaam [LB] [TW1 TP] [T10]
import numpy as np, sys, fase, resample as RS; from PIL import Image
k=float(sys.argv[1]); DY=float(sys.argv[2]); DX=float(sys.argv[3]); OUT=sys.argv[4]; LB=float(sys.argv[5]) if len(sys.argv)>5 else 1.0
TW1=float(sys.argv[6]) if len(sys.argv)>6 else 9; TP=float(sys.argv[7]) if len(sys.argv)>7 else 9
T10=float(sys.argv[8]) if len(sys.argv)>8 else 9
r3=np.array(Image.open('../sprite_r3/sprite_r3.png')); s=r3.copy(); H,W=s.shape
def inzone(y,x):
    if not(31<=y<=44 and 19<=x<=39): return False
    if r3[y,x] not in (1,6,7,8,10,11,12): return False
    for dy in (-1,0,1):
        for dx in (-1,0,1):
            if r3[y+dy,x+dx] in (0,2,3,4,5): return False   # buitenrand bol, dijen, nek, scherven blijven exact
    return True
ZONE=[(y,x) for y in range(H) for x in range(W) if inzone(y,x)]
def toon(g,l):
    T={'O':((70,6),(140,7),(195,8),(999,8)),'W':((150,10),(205,11),(999,12))}[g]
    for t,i in T:
        if l<t: return i
V={p:fase.venster(*p,DY,DX,k) for p in ZONE}; V1={p:fase.venster(*p,DY,DX,1.0) for p in ZONE}
def a(v,g): return v.get(g,(0,0))[0]
def lumw(p,g):
    for v in (V[p],V1[p]):
        if g in v: return v[g][1]
    return 180 if g=='W' else 120
for p in ZONE:
    v=V[p]
    v1=V1[p]
    # blauw-wit: de bijna-puntmeting zegt W, of het hele pixelvenster is W (>= TW1) en ook de puntmeting heeft W (>= TP):
    # zo houdt een brede arm zijn breedte, maar een pixel waarvan het midden in een zwarte opening valt wordt geen W.
    if a(v,'W')>=0.5 or (a(v1,'W')>=TW1 and a(v,'W')>=TP): s[p]=toon('W',lumw(p,'W'))
    elif a(v,'O')+a(v,'A')>=0.45: s[p]=toon('O',lumw(p,'O'))
    else: s[p]=1
def natief(y,x): return np.polyval(RS.CY,y+0.5+DY)-1, np.polyval(RS.CX,x+0.5+DX)-1
def lijn(p,q,grp):
    # aandeel natieve cellen op de lijn dat zelf tot de groep hoort (elke cel 1x geteld)
    (y0,x0),(y1,x1)=natief(*p),natief(*q); cel=[]
    for t in np.linspace(0,1,60):
        c=(int(round(y0+(y1-y0)*t)),int(round(x0+(x1-x0)*t)))
        if c not in cel: cel.append(c)
    return sum(RS.G[c]==grp or (grp=='O' and RS.G[c]=='A') for c in cel)/len(cel)
ZS=set(ZONE); log=[]
for grp,ids in (('W',(10,11,12)),('O',(6,7,8))):
    sterk=lambda q: 0<=q[0]<H and 0<=q[1]<W and s[q] in ids
    nieuw=[]
    for p in ZONE:
        if s[p] in ids: continue
        if a(V1[p],grp)+(a(V1[p],'A') if grp=='O' else 0)<0.2: continue
        y,x=p
        for dy,dx in ((0,1),(1,0),(1,1),(1,-1)):
            q1=(y+dy,x+dx); q2=(y-dy,x-dx)
            if sterk(q1) and sterk(q2) and lijn(q1,q2,grp)>=LB: nieuw.append(p); break
    for p in nieuw: s[p]=toon('W',lumw(p,'W')) if grp=='W' else toon('O',lumw(p,'O'))
    log.append('brug %s %d %s'%(grp,len(nieuw),nieuw))
# Randpixels van een arm (vlakgemiddelde-regel): een zwarte pixel met >= T10 blauw-wit in het hele pixelvenster wordt de
# donkerste blauw-wittint (10), behalve als het een OPENING is: blauw-wit aan twee overstaande kanten (4 richtingen, ook 2 px ver)
# met zwart ertussen in het model. Zo krijgen de armen hun breedte en taps verloop uit de meting, en blijven de openingen zwart.
base=s.copy(); rand=[]
def isw(q): return 0<=q[0]<H and 0<=q[1]<W and base[q] in (10,11,12)
for p in ZONE:
    if base[p]!=1 or a(V1[p],'W')<T10: continue
    y,x=p; opening=False
    for dy,dx in ((0,1),(1,0),(1,1),(1,-1)):
        for r1 in (1,2):
            for r2 in (1,2):
                q1=(y+dy*r1,x+dx*r1); q2=(y-dy*r2,x-dx*r2)
                if isw(q1) and isw(q2) and lijn(q1,q2,'W')<1.0: opening=True
    if not opening: s[p]=10; rand.append(p)
log.append('rand W %d %s'%(len(rand),rand))
print('\n'.join(log))
pal=Image.open('../sprite_r3/sprite_r3.png').getpalette()[:48]
im=Image.fromarray(s.astype('uint8'),'P'); im.putpalette(pal); im.save(OUT+'.png',transparency=0)
print(OUT,'zone',len(ZONE),'gewijzigd t.o.v. r3',int((s!=r3).sum()))
for y in range(30,46): print('%2d '%y+''.join({0:'.',1:' ',2:'n',3:'n',4:'n',5:'n',6:'o',7:'o',8:'o',10:'W',11:'W',12:'W'}[int(s[y,x])] for x in range(18,41)))
