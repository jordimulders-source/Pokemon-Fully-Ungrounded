# r4: lijf en gezicht opnieuw uit het model op r3's schaal; poten/knieën/voeten van r3 (rijen >= 27 en de linkerpoot
# naast de kaak) blijven 1-op-1.
#  1 omtrek = lijf_sprite.npy (masker.py: modellijf zonder poten/torentje, gladde curve, dekking >= 0,5)
#  2 binnenkant = klassen.npy (klassen.py: meest voorkomende modeltint per pixel, geen menging); lijnen in het lijf -> rood diep
#  3 ogen als ronde vormen op de modelplek (variant A/B/C), glimlachboog door de gemeten modelpunten
#  4 buitenlijn: zwart rechts/onder, selout links/boven (rood 3, crème 7)
import numpy as np, sys, os
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from basis import *
var=sys.argv[1] if len(sys.argv)>1 else 'A'
R3=np.load(os.path.join(D,'r3_idx.npy')); K=np.load(os.path.join(D,'klassen.npy')); M=np.load(os.path.join(D,'lijf_sprite.npy'))
PAL=[tuple(int(v) for v in p) for p in np.load(os.path.join(D,'../r3/palet.npy'))]
ROOD={1,2,3,4}; CREME={5,6,7}
I=R3.copy(); tel={}
ZR=26                                   # rijen <= ZR worden opnieuw opgebouwd
def r3poot(y,x): return 21<=y<=ZR and x<=21 and R3[y,x]>0 and K[y,x] not in ('5','6','7')
# ---- 1+2 lijf
for y in range(0,ZR+1):
    for x in range(64):
        if r3poot(y,x): continue
        I[y,x]=0
        if not M[y,x]: continue
        k=K[y,x]
        if y<=13 and 27<=x<=38: k=K[14,x]   # rij 13 = schaduwrand onder het torentje (weg): koepeltint van de rij eronder
        I[y,x]={'1':1,'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'L':4,'B':6}.get(k,-1)
# '.' (wit/achtergrond onder de pixel, oogwit): dichtstbijzijnde rode/crème modeltint in dezelfde rij
for y in range(ZR+1):
    for x in range(64):
        if I[y,x]==-1:
            for d in range(1,8):
                c=[I[y,x+e] for e in (d,-d) if 0<=x+e<64 and I[y,x+e]>0]
                if c: I[y,x]=c[0]; break
# ---- 3a ogen: oogzone eerst rood met de modeltint van de dichtstbijzijnde pixel buiten de zone
OOG=dict(A=dict(L=(20,14,["...."]),),)
def oogvorm(v):
    o,W,c,G,P,Ir='o','W','c','G','P','I'
    if v=='A':
        Rr=[".oooo.","oWWWWo","oGPWco","oPPWco","oIIIWo",".oooo."]; Ll=[".ooo.","oWWWo","oGPWo","oPPco","oIIWo",".ooo."]
        return (26,15,Rr),(20,15,Ll)
    if v=='B':
        Rr=[".ooooo.","oWWWWWo","oGPPWco","oPPPWco","oIPPWco","oWIIIWo",".ooooo."]
        Ll=[".oooo.","oWWWWo","oGPPWo","oPPPco","oIPPWo","oWIIco",".oooo."]
        return (26,14,Rr),(19,14,Ll)
    if v=='C':   # leesbaarheid: zwarte pupil 2x2 + bruine iris eromheen, glanspixel in de onderhoek (KERN-regel)
        Rr=[".oooo.","oWWWWo","oPPIco","oPGIco","oIIWWo",".oooo."]; Ll=[".ooo.","oWWWo","oPPIo","oPGco","oIIWo",".ooo."]
        return (26,15,Rr),(20,15,Ll)
ogen=oogvorm(var)
zone=np.zeros((64,64),bool)
for ox,oy,v in ogen:
    for j,r in enumerate(v):
        for i,ch in enumerate(r): zone[oy+j,ox+i]=True
for y,x in zip(*np.where(zone)):
    if not M[y,x]: I[y,x]=0; continue
    if K[y,x] in '1234': I[y,x]=int(K[y,x]); continue      # modeltint onder het oog (rood achter/naast de oogbol)
    best=None
    for d in range(1,6):
        c=[int(K[yy,xx]) for yy in range(y-d,y+d+1) for xx in range(x-d,x+d+1)
           if 0<=yy<64 and 0<=xx<64 and not zone[yy,xx] and M[yy,xx] and K[yy,xx] in '1234']
        if c: best=max(set(c),key=c.count); break
    I[y,x]=best or 2
# ---- 3b glimlach (1 rij omlaag t.o.v. het model omdat de ogen 6 hoog zijn en op het modelmidden staan): modelpunten linkerhoek (21,8;20,5), bodem (23,4-26,0;21,5), rechterhoek (28,1;20,5)
LIP=[(22,21),(23,21),(24,22),(25,22),(26,22),(27,21),(28,21)]   # model: hoeken stijgen over x 21,8-23 en 26,6-28, vlakke bodem x 23,4-26
CREMEBOVEN={21:22,22:22,23:22,24:23,25:23,26:23,27:22,28:22,29:22,30:22,31:22,32:22,33:22}   # eerste crèmerij per kolom
n=0
for x,top in CREMEBOVEN.items():
    for y in range(18,top):
        if I[y,x] in CREME and not zone[y,x]: I[y,x]=2; n+=1
    for y in range(top,top+2):
        if M[y,x] and I[y,x] in ROOD|{0}: I[y,x]=5; n+=1
for x,y in LIP: I[y,x]=3; n+=1   # lip in rood donker (3), niet rood diep: anders loopt hij over in de oogomlijning (4)
tel['glimlach']=n
# ---- 4 buitenlijn van het nieuwe lijf (rijen <= ZR)
I0=I.copy(); n=0
def leeg(y,x): return not(0<=y<64 and 0<=x<64) or I0[y,x]==0
for y in range(ZR+1):
    for x in range(64):
        v=I0[y,x]
        if v==0 or r3poot(y,x) or zone[y,x]: continue
        if leeg(y,x+1) or leeg(y+1,x): I[y,x]=14; n+=1
        elif leeg(y,x-1) or leeg(y-1,x):   # selout één stap donkerder dan de eigen modeltint (glans 1 -> 2, anders 3)
            I[y,x]=(2 if v==1 else 3) if v in ROOD else 7; n+=1
tel['buitenlijn']=n
# ---- 3c ogen zetten
KL={'o':4,'W':5,'c':6,'G':5,'P':14,'I':8}
for ox,oy,v in ogen:
    for j,r in enumerate(v):
        for i,ch in enumerate(r):
            if ch=='.': continue
            col=KL[ch]
            if ch=='o':   # omlijning: tegen de achtergrond links/boven selout (tan), rechts/onder zwart; anders rood diep
                buiten=[(yy,xx) for yy,xx in ((oy+j-1,ox+i),(oy+j+1,ox+i),(oy+j,ox+i-1),(oy+j,ox+i+1)) if I[yy,xx]==0 and not zone[yy,xx]]
                if buiten: col=7 if all(yy<oy+j or xx<ox+i for yy,xx in buiten) else 14
            I[oy+j,ox+i]=col
# open hoeken van het oog: als die buiten het lijf vallen leeg laten, anders de rode tint houden
np.save(os.path.join(D,'sprite_%s_idx.npy'%var),I)
im=Image.fromarray(I.astype('uint8'),'P'); flat=[v for p in PAL for v in p]; im.putpalette(flat+[0]*(768-len(flat)))
im.save(os.path.join(D,'sprite_%s.png'%var),transparency=0)
rgb=np.array(PAL,'uint8')[I]; rgb[I==0]=[255,255,255]
Image.fromarray(rgb).resize((512,512),Image.NEAREST).save(os.path.join(D,'sprite_%s_8x.png'%var))
d=I!=R3
mond=np.zeros((64,64),bool); mond[20:24,20:35]=True; mond&=~zone
zones={'ogen':zone,'mond/kaakrand':mond,'lijf rest (rij<=%d)'%ZR:(np.arange(64)[:,None]<=ZR)&~zone&~mond,'poten/voeten (rij>%d)'%ZR:np.arange(64)[:,None]>ZR}
open(os.path.join(D,'afwijking_%s.txt'%var),'w').write('afwijkend van r3 per zone: '+', '.join('%s %d'%(k,(d&z).sum()) for k,z in zones.items())+'; kleuren %d + transparant\n'%len(set(I[I>0].ravel())))
print(open(os.path.join(D,'afwijking_%s.txt'%var)).read())
print(var,tel,'afwijkend van r3: lijf/kop (rij<=%d) %d, rest %d'%(ZR,d[:ZR+1].sum(),d[ZR+1:].sum()))
for y in range(10,30): print('%2d '%y+''.join('%x'%I[y,x] if I[y,x] else '.' for x in range(14,52)))
