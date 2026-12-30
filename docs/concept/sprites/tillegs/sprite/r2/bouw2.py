# r2: start = r1 (../r1/langpootmug.png). Alleen de drie benoemde reparaties, in volgorde; elke pixel gelogd per zone.
import numpy as np; from PIL import Image
from palet import PAL, png, rgb
K,Z,Wt,Y,R,B1,B2,B3,B4,T1,T2,T3,T4,T5,E=range(1,16)
r1=np.array(Image.open('../r1/langpootmug.png')); S=r1.copy()
ZONES={}
def zet(z,y,x,v,zone):
    if S[y,x]!=v: S[y,x]=v; LOG.setdefault(z,set()).add((y,x))
LOG={}
def blok(z,y0,x0,rijen):
    ZONES[z]=ZONES.get(z,[])+[(y0,y0+len(rijen),x0,x0+len(rijen[0]))]
    for j,r in enumerate(rijen):
        for i,c in enumerate(r):
            if c!=' ': zet(z,y0+j,x0+i,'.KZWYRbcdeT2345E'.index(c),None)

# 1. OGEN. Omtrek = rond Gen 3-oog van Spinarak (anim_front_gba, r34-38 c36-40: rijen 3-5-5-5-3, donkere ring), voor het
#    nabije oog 1 middenrij herhaald tot de modelhoogte 6 (model 9x11 natief = 4,5x5,5 px). Binnen de ring de modeltonen:
#    grijze iris (palet 2, nu lichter grijs), pupil 2x2 (gemeten donkerste kern van het model: midden, iets omhoog; naar de
#    kijkrichting links gelegd), witte pixel in de onderhoek van de pupil (regel). Hoeken = kopkleur (T4).
blok('oog nabij',22,20,['4KKK4',
                        'KZZZK',
                        'KKKZK',
                        'KKWZK',
                        'KZZZK',
                        '4KKK4'])
#    Ver oog: aan de rand van de kop, half zichtbaar (model 4x8 natief): zelfde ring (3 breed, ronde boven/onderkant),
#    linkerrand = iris (model: kol. 10 is oogkleur 35,33,30, geen zwarte lijn), pupil 1x2 met witte pixel onderaan.
blok('oog ver',23,14,['.KK',
                      'ZZK',
                      'ZKK',
                      'ZWK',
                      '.KK'])

# 2. HANDJES (rij 28-35, x 13-21). Per spritepixel het 2x2-blok van het model opnieuw beslist (handjes2.py): >=2 lege cellen
#    -> gat; >=2 lijncellen -> lijn; anders meest voorkomende bruintint (gelijk: lichtste). Vleugeltinten van modellabel
#    6/22 -> bruine ramp. Daarna zwart alleen als buitenlijn aan de schaduwkant (lege buur rechts/onder); zwart binnenin
#    -> donkerste pootbruin B1, zwart aan de lichtkant (lege buur boven/links) -> selout B2.
from handjes2 import beslis
HZ=(28,36,13,22); ZONES['handjes']=[HZ]
for y in range(HZ[0],HZ[1]):
    for x in range(HZ[2],HZ[3]):
        v=beslis(y,x)
        if v in (T1,T2): v=B2 if v==T1 else B3
        if v==E: v=B1
        if v in (T3,T4,T5) and y>=28 and not(y<=29 and 17<=x<=20): v=B4
        zet('handjes',y,x,v,None)
pad=np.pad(S,1)
for y in range(HZ[0],HZ[1]):
    for x in range(HZ[2],HZ[3]):
        if S[y,x]!=K: continue
        rechtsonder=pad[y+1,x+2]==0 or pad[y+2,x+1]==0
        linksboven=pad[y+1,x]==0 or pad[y,x+1]==0
        if rechtsonder: continue
        zet('handjes',y,x,B2 if linksboven else B1,None)

# 3. KNIEKNOBBELS op de gemeten modelplek: natieve rijen waar de modelpoot >= 5 breed is (midden van die rijen), via kaart
#    naar de sprite. Knobbel = 2x2 lichtere pootkleur (nabij B4/B4/B4/B3, ver T1/T1/T1/E) met omlijning: lichtkant
#    (boven/links) selout B2 (nabij) of zwart (ver), schaduwkant (rechts/onder) B1 (nabij) of zwart (ver). Omlijning
#    alleen op lege pixels, de knobbel zelf altijd. Verre poten eerst, nabije eroverheen.
import json
from kaart import n2s
P=json.load(open('poten.json')); ZONES['knieen']=[]
knie=[]
for k,pts in P.items():
    kn=[(r,c) for r,c,w in pts if w>=5 and r>=66]; g=[]
    for r,c in kn:
        if g and r-g[-1][-1][0]<=1: g[-1].append((r,c))
        else: g.append([(r,c)])
    for gg in g:
        r,c=gg[len(gg)//2]; y,x=n2s(r,int(round(c))); knie.append((k,int(y)-9,int(x)))
for k,y,x in sorted(knie,key=lambda t:t[0] not in 'CE'):
    ver=k in 'CE'
    licht=[(y-1,x-1,T1 if ver else B4),(y-1,x,T1 if ver else B4),(y,x-1,T1 if ver else B4),(y,x,E if ver else B3)]
    lijn=[(y-2,x-1,K if ver else B2),(y-2,x,K if ver else B2),(y-1,x-2,K if ver else B2),(y,x-2,K if ver else B2),
          (y-1,x+1,K if ver else B1),(y,x+1,K if ver else B1),(y+1,x-1,K if ver else B1),(y+1,x,K if ver else B1)]
    ZONES['knieen'].append((y-2,y+2,x-2,x+2))
    for a,b,v in licht: zet('knieen',a,b,v,None)
    for a,b,v in lijn:
        if S[a,b]==0: zet('knieen',a,b,v,None)

# controle: diff buiten de zones = 0
def in_zones(y,x):
    for z in ZONES.values():
        for y0,y1,x0,x1 in z:
            if y0<=y<y1 and x0<=x<x1: return True
    return False
buiten=[(y,x) for y,x in zip(*np.where(S!=r1)) if not in_zones(y,x)]
np.save('sprite.npy',S); png(S,'langpootmug.png')
open('normal.pal','w').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in PAL))
if __name__=='__main__':
    for z,v in LOG.items(): print(z,len(v),'px veranderd t.o.v. r1')
    print('diff buiten de zones:',len(buiten),buiten[:5])
    print('kleuren',len(np.unique(S)),'figuurpixels',int((S>0).sum()))
