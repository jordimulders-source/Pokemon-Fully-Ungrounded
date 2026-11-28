"""Pincurchin regional icoon, route 2 (Jordi: "pincurchin route 2 denk ik"). Niets getekend:
1. exacte 2x-reductie met regels (omlijning 1/15 wint bij >=2 van 4, anders meerderheid): stekels zijn diagonaal;
2. daarna rijen/kolommen schrappen naar doelhoogte (zelfde factor beide richtingen);
3. kleur = dichtstbijzijnde index van het gekozen icoonpalet (bij bijna gelijk: zelfde kleurtoon);
4. ogen: uitzondering, het midden van elk front-oog 1-op-1 op de berekende plek (pupil blijft);
5. alleen los weg / omlijning dicht / logged pixelfixes. python3 bouw.py naam factor pal"""
import sys,numpy as np; from PIL import Image
R='/home/user/Pokemon-Fully-Ungrounded/'
fr=Image.open(R+'docs/concept/sprites/pincurchin_regional/af/pincurchin_regional.png'); A=np.array(fr); FP=np.array(fr.getpalette()[:48]).reshape(16,3)
naam=sys.argv[1]; f=float(sys.argv[2]); PAL=int(sys.argv[3])
IP=np.array([[int(v) for v in l.split()[:3]] for l in open(R+f'graphics/pokemon/icon_palettes/pal{PAL}.pal').read().split('\n')[3:19]])
NEAR={0:0}|{k:int(((IP[1:]-FP[k])**2).sum(1).argmin()+1) for k in range(1,16)}
if PAL==0: NEAR.update({3:14,4:1,5:1,8:6})   # lijftinten 1 stap lichter in de grijze ladder (anders valt de schaduw op de omlijning); lichtrood -> rood
LOG=[]
VAR=sys.argv[6] if len(sys.argv)>6 else ''
KEEPRED='C' in VAR or 'D' in VAR or 'H' in VAR   # C: rode stekelpunten niet zwart maken; D: ook donkerrood 6 -> rood
if 'D' in VAR: NEAR[6]=6
# 1. 2x
a=A; H2=[]
ys,xs=np.nonzero(a); y0,x0=ys.min(),xs.min()
for y in range(y0,ys.max()+1,2):
    row=[]
    for x in range(x0,xs.max()+1,2):
        b=a[y:y+2,x:x+2].ravel(); nz=b[b>0]
        if len(nz)<2: row.append(0)
        elif sum(1 for v in nz if v in (7,8))>=2: row.append(7)   # stekelrood gaat voor: stekel blijft een doorlopende lijn
        elif sum(1 for v in nz if v in (1,15))>=2: row.append(1)
        else: v,c=np.unique(nz,return_counts=True); row.append(int(v[c.argmax()]))
    H2.append(row)
h2=np.array(H2)
# 2. schrappen
def kies(n,ph): return [int((i+ph)/f) for i in range(int(round(n*f)))]
RIJ=kies(h2.shape[0],0.5); KOL=kies(h2.shape[1],0.5)
sub=h2[np.ix_(RIJ,KOL)].copy()
# (r5 haalde hier de frontmond weg; Jordi: "hier is de mond goed he, niet bij wat er daarna kwam" -> r4 blijft)
r=np.vectorize(NEAR.get)(sub).astype(np.uint8)
def naar(fy,fx):   # frontcoördinaat -> rastercoördinaat
    return int(np.searchsorted(RIJ,(fy-y0)//2)), int(np.searchsorted(KOL,(fx-x0)//2))
def opschonen(c):
    c=c.copy(); h,w=c.shape
    for _ in range(2):
        for y in range(h):
            for x in range(w):
                if not c[y,x]: continue
                nb=[c[yy,xx] if 0<=yy<h and 0<=xx<w else 0 for yy,xx in ((y-1,x),(y+1,x),(y,x-1),(y,x+1))]
                if sum(1 for t in nb if t)<=1: c[y,x]=0; LOG.append((x,y,'los weg'))
    return c
def sluit(c):
    c=c.copy(); m=c>0; p=np.pad(m,1); edge=m&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]); lum=IP.mean(1)
    for y,x in zip(*np.nonzero(edge)):
        if lum[c[y,x]]>=110 and not (KEEPRED and c[y,x]==6): c[y,x]=15; LOG.append((x,y,'omlijning dicht'))
    return c
c=opschonen(r)
# 4. gezicht 1-op-1 uit het originele Pincurchin-icoon (Jordi: "pincurchins ogen en mond zijn precies hetzelfde gebleven,
#    dus neem die gewoon 1 op 1 over"): geel/oker (8,9) en de donkere pixels ertussen, rijen 23-25 kol 9-20,
#    kleur naar het eigen palet; geplaatst met het linkeroog op de plek van het linker front-oog.
OI=Image.open(R+'graphics/pokemon/pincurchin/icon.png'); O=np.array(OI); OP=np.array(OI.getpalette()[:48]).reshape(16,3)
ONEAR={k:int(((IP[1:]-OP[k])**2).sum(1).argmin()+1) for k in range(1,16)}; ONEAR.update({9:5})
# Jordi: "alleen de mond is oranje geworden" -> mond = het gele blok linksonder (kol 10-14), alleen omgekleurd
MOND={9:7,8:6}
GEZ=O[23:27,9:20].copy()    # gezicht origineel: rijen 23-26, kol 9-19 (mond links, oog met pupil rechts, onderrand)
# alleen de gezichtspixels: geel/oker en de donkere pixels die eraan grenzen
gm=np.isin(GEZ,[8,9]); p=np.pad(gm,1); buur=p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:]
gm=gm|(np.isin(GEZ,[14,15])&buur)
TOP=int(sys.argv[4]) if len(sys.argv)>4 else 0; LINKS=int(sys.argv[5]) if len(sys.argv)>5 else 0
CY,CX=naar(42,22); TOP+=CY-1; LINKS+=CX-5
GEZICHT=[(TOP+dy,LINKS+dx,(MOND[int(GEZ[dy,dx])] if (GEZ[dy,dx] in MOND and dx<=4) else ONEAR[int(GEZ[dy,dx])])) for dy,dx in zip(*np.nonzero(gm))]
def plaats(c):
    ys,xs=np.nonzero(c); c=c[ys.min():ys.max()+1,xs.min():xs.max()+1]
    h,w=c.shape; out=np.zeros((32,32),np.uint8); oy=29-h+1; ox=16-w//2; out[oy:oy+h,ox:ox+w]=c; return out
def frame2(f1):
    ys,_=np.nonzero(f1); top,bot=ys.min(),ys.max(); f2=np.zeros_like(f1); f2[top+1:bot]=f1[top:bot-1]; f2[bot]=f1[bot]; return f2
c=sluit(c)
if len(sys.argv)>6 and sys.argv[6]=='B':
    # binnen het lijf: zwarte pixels (van donkerrood 6 / donkerbruin 2 in de front) -> donkergrijs 14; buitenrand blijft 15
    m=c>0; p=np.pad(m,1); binnen=m&p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]
    for y,x in zip(*np.nonzero(binnen&(c==15))): c[y,x]=14; LOG.append((x,y,'binnenlijn zwart->donkergrijs'))
for Y,X,v in GEZICHT:
    if 0<=Y<c.shape[0] and 0<=X<c.shape[1]: c[Y,X]=v
f1=plaats(c)
if 'H' in VAR:
    # zoals echte stekel-iconen (Pincurchin, Overqwil, Jolteon): punt in eigen kleur, zwart alleen 1 px langs de kleur.
    # Zwart dat meer dan 1 px van een gekleurde pixel ligt valt weg (Jordi: "kijk naar hoe andere puntige pokemon dat doen oa pincurchin zelf").
    for fr0 in (0,):
        kl=(f1>0)&(f1!=15); p=np.pad(kl,1)
        buur=np.zeros_like(kl)
        for dy in (-1,0,1):
            for dx in (-1,0,1): buur|=p[1+dy:33+dy,1+dx:33+dx]
        for y,x in zip(*np.nonzero((f1==15)&~buur)): f1[y,x]=0; LOG.append((x,y,'zwart zonder kleur weg'))
    for x,y,v in [(x,24,1) for x in range(10,15)]+[(13,23,14)]: f1[y,x]=v; LOG.append((x,y,'krabbel Jordi oranje'))
if 'O' in VAR:
    # Jordi over r10: "kijk deze is uitstekend, als je nog de stekels kan omlijnen dan zijn we er":
    # lege pixel naast een rode stekelpixel (4-buur) -> omlijning
    rood=f1==6; p=np.pad(rood,1); n=p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:]
    for y,x in zip(*np.nonzero(n&(f1==0))): f1[y,x]=15; LOG.append((x,y,'stekel omlijnd'))
if 'G' in VAR:
    # krabbel Jordi op r4_raster (28 nov): "dit is een stuk oranje wat niet oranje hoort te zijn en een aantal zwarte punten wat niet mooi is"
    FIX=[(x,24,1) for x in range(10,15)]+[(13,23,14)]
    FIX+=[(x,y,0) for x in (14,15) for y in (7,8,9,10)]          # hoge stekel bovenop
    FIX+=[(25,16,0),(26,16,0),(26,17,0)]                          # stompje rechtsboven
    FIX+=[(26,20,0),(27,20,0)]                                    # rechts
    FIX+=[(5,19,0),(5,20,0)]                                      # links
    FIX+=[(15,28,0),(16,28,0),(15,29,0),(16,29,0)]                # onderaan
    for x,y,v in FIX: f1[y,x]=v; LOG.append((x,y,'krabbel Jordi'))
if 'F' in VAR:
    # pixelfix (Jordi wees de hoge zwarte stekel bovenop aan: "alleen dit kan niet"): binnenkant rood zoals de andere stekels, punt blijft zwart
    for y in (8,9,10): f1[y,15]=6; LOG.append((15,y,'pixelfix stekel rood'))
out=np.zeros((64,32),np.uint8); out[:32]=f1; out[32:]=frame2(f1)
im=Image.fromarray(out,'P'); im.putpalette(IP.flatten().tolist()+[0]*(768-48)); im.save(naam+'.png',transparency=0)
print('pal',PAL,NEAR,'2x',h2.shape,'ingrepen',len(LOG))
for y in range(32):
    s=''.join('.' if v==0 else '%x'%v for v in f1[y])
    if s.strip('.'): print('%2d '%y+s)
