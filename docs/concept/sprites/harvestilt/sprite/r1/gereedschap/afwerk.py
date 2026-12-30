# Stap 4: technisch opschonen van de kale reductie (kaal_lab.npy), niets hertekenen.
#  a) palet: elk modellabel -> tint van zijn materiaal (op helderheid); 14 kleuren + transparant. Hue shift: licht
#     richting oranje, schaduw richting paars (Gen 3).
#  b) buitenlijn (lijf: 4 richtingen; poten vanaf rij 25: alleen links/rechts, onder alleen bij de voeten): randpixel (4-buur grenst aan leeg) met leeg rechts/onder -> lijn (zwart; aarde: donkerbruin zoals in het
#     model); randpixel met leeg alleen links/boven -> minstens de selout-tint van zijn materiaal (gekleurde selout).
#     Pixels die al lijn of donkerder zijn blijven.
#  c) ruis: losse pixel waarvan de vier buren allemaal één andere tint van hetzelfde materiaal hebben -> die tint
#     (niet in de ogen, niet op randen/lijnen).
# Uit: afwerk_idx.npy (64x64 paletindex), afwerk.png, telling per zone in afwerk.txt
import numpy as np, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from groepen import groepen
L=np.load('kaal_lab.npy'); P=np.load('natief_pal.npy'); G=groepen(P)
PAL=[(0,0,0),            # 0 transparant (achtergrond)
 (248,104,88),(224,56,56),(176,32,48),(112,24,40),     # 1-4 rood: licht, basis, schaduw, diep/selout
 (248,240,216),(216,200,168),(160,136,112),            # 5-7 crème
 (144,108,76),(100,70,50),(58,40,32),                  # 8-10 aarde (10 = lijn van de aarde, ook pupil)
 (120,40,56),(80,24,36),                               # 11-12 bordeaux (verre poten)
 (60,56,64),                                           # 13 antraciet
 (24,16,24)]                                           # 14 lijn
def tint(k):
    c=P[k]; lum=.299*c[0]+.587*c[1]+.114*c[2]; g=G[k]
    if g=='R': return 1 if lum>=120 else 2 if lum>=95 else 3 if lum>=70 else 4
    if g=='C': return 5 if lum>=225 else 6 if lum>=170 else 7
    if g=='B': return 8 if lum>=90 else 9
    if g=='D': return 11 if lum>=50 else 12
    if g=='K': return 13
    return 10 if c[0]-c[2]>=12 else 14     # L: bruinzwart -> 10, zwart -> 14
I=np.zeros((64,64),int)
for y in range(64):
    for x in range(64):
        if L[y,x]>=0: I[y,x]=tint(L[y,x])
K0=I.copy(); np.save('afwerk_kaal_idx.npy',K0)   # kale reductie op het palet (voor de afwijkingstelling)
MAT={1:'R',2:'R',3:'R',4:'R',5:'C',6:'C',7:'C',8:'B',9:'B',10:'B',11:'D',12:'D',13:'K',14:'L'}
SEL={'R':3,'C':7,'B':9,'D':12,'K':14,'L':14}
DONKER={'R':(3,4),'C':(7,),'B':(9,10),'D':(12,),'K':(13,),'L':(14,)}
LIJN={'R':14,'C':14,'B':10,'D':14,'K':14,'L':14}
OOG=(slice(8,20),slice(18,36))   # oogzone (rijen, kolommen) in sprite-coord.: niet ontruisen
def leeg(y,x): return not(0<=y<64 and 0<=x<64) or I0[y,x]==0
I0=I.copy(); nb=0
for y in range(64):
    for x in range(64):
        v=I0[y,x]
        if v==0: continue
        m=MAT[v]
        if y<=24:   # lijf: alle vier richtingen
            rechtsonder=leeg(y,x+1) or leeg(y+1,x); linksboven=leeg(y,x-1) or leeg(y-1,x)
        else:       # poten: alleen links/rechts (anders wordt een schuine poot over de hele breedte lijn/selout);
            # onder alleen bij de voeten (rij >= 50)
            rechtsonder=leeg(y,x+1) or (y>=50 and leeg(y+1,x)); linksboven=leeg(y,x-1)
        if rechtsonder and v not in (10,14):
            I[y,x]=LIJN[m]; nb+=1
        elif linksboven and v not in DONKER[m] and v not in (10,14):
            I[y,x]=SEL[m]; nb+=1
nr=0; I1=I.copy()
for y in range(1,63):
    for x in range(1,63):
        v=I1[y,x]
        if v in (0,10,14) or (OOG[0].start<=y<OOG[0].stop and OOG[1].start<=x<OOG[1].stop): continue
        n=[I1[y-1,x],I1[y+1,x],I1[y,x-1],I1[y,x+1]]
        if len(set(n))==1 and n[0]!=v and n[0]!=0 and MAT[n[0]]==MAT[v]: I[y,x]=n[0]; nr+=1
np.save('afwerk_idx.npy',I); np.save('palet.npy',np.array(PAL))
from PIL import Image
im=Image.fromarray(I.astype('uint8'),'P'); flat=[c for p in PAL for c in p]; im.putpalette(flat+[0]*(768-len(flat))); im.info['transparency']=0
im.save('afwerk.png',transparency=0)
rgb=np.array(PAL,'uint8')[I]; rgb[I==0]=[255,255,255]
Image.fromarray(rgb).resize((512,512),Image.NEAREST).save('afwerk_8x.png')
open('afwerk.txt','w').write('buitenlijn/selout gewijzigd: %d px\nontruisd: %d px\n'%(nb,nr)); print(open('afwerk.txt').read())
