# r6 = r5 + de zes keurpunten uit keuring_r5/KEURING.md (posities uit het verkleinde model model64.png).
import numpy as np, os
from PIL import Image
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R5=np.load(os.path.join(D,'r5_idx.npy')); I=R5.copy()
PAL=[tuple(int(v) for v in p) for p in np.load(os.path.join(D,'../r3/palet.npy'))]
CREME={5,6,7}; ROOD={1,2,3,4}
def zet(pts,v):
    for x,y in pts: I[y,x]=v
# 1 glimlach = hele rood/crème-grens: x21-23 rij 21, laagste rij 22 x24-28, weer op rij 21 x29-33 (rood donker 3), crème eronder
for x in range(20,35):            # oude lip weg: rode tint van erboven
    for y in (21,22):
        if I[y,x]==3 and x>20: I[y,x]=2
LIP=[(x,21) for x in (21,22,23)]+[(x,22) for x in range(24,29)]+[(x,21) for x in range(29,34)]
zet(LIP,3)
for x,y in LIP:
    if I[y+1,x] in ROOD and x<34: I[y+1,x]=5          # crème direct onder de lip
for x in range(21,34):                                   # boven de lip rood
    ly=[y for xx,y in LIP if xx==x][0]
    for y in range(20,ly):
        if I[y,x] in CREME: I[y,x]=2
# 2 schaduwgrens rode koepel: donker (3) begint rij 17 x41, rij 18 x41, rij 19 x39, rij 20 x36
for y,start in ((17,41),(18,41),(19,39),(20,36)):
    for x in range(32,start):
        if I[y,x]==3 and I[y,x+1]!=0: I[y,x]=2
    for x in range(start,64):
        if I[y,x+1]==0: break
        if I[y,x] in (1,2): I[y,x]=3
# 3 rechterflank: rij 23-26 tot x46 (lijf 3 erachter), rij 19-22 op x45, rij 27-28 (poot) ongewijzigd
for y in range(23,27):
    I[y,45]=3; I[y,46]=14
# 4 buikbodem 1 px lager: crème (6) tot rij 28 bij x30-32, lijn rij 29 x30-32; x25-26 rij 28 lijf (lijn), rij 27 x25-26 crème
for x in (30,31,32): I[28,x]=6; I[29,x]=14
for x in (25,26): I[27,x]=6; I[28,x]=14
# 5 selout lichtkant: rij 13 x30-34 en x20 rij 20 -> rood donker
for x in range(30,35): I[13,x]=3
I[20,20]=3
# 6 hooglicht 1 rij lager en breder (model64: rij 15 x29-35, rij 16 x31-33; keurder tot x37): rij 14 basisrood
for x in range(30,35):
    if I[14,x]==1: I[14,x]=2
for y,xs in ((15,range(31,38)),(16,range(32,37))):
    for x in xs:
        if I[y,x] in ROOD and I[y-1,x]!=0 and I[y,x+1]!=0: I[y,x]=1
np.save(os.path.join(D,'sprite_idx.npy'),I)
im=Image.fromarray(I.astype('uint8'),'P'); flat=[v for p in PAL for v in p]; im.putpalette(flat+[0]*(768-len(flat)))
im.save(os.path.join(D,'sprite.png'),transparency=0)
rgb=np.array(PAL,'uint8')[I]; rgb[I==0]=[255,255,255]
Image.fromarray(rgb).resize((512,512),Image.NEAREST).save(os.path.join(D,'sprite_8x.png'))
d=I!=R5; R3=np.load(os.path.join(D,'r3_idx.npy'))
poot=np.zeros((64,64),bool); poot[27:]=True; poot[27:30,24:36]=False   # buikbodem x24-35 rij 27-29 is lijf, geen poot
print('t.o.v. r5: totaal %d; poten (rij>=27 buiten buikbodem) %d; buikbodem %d; kleuren %d'%(d.sum(),(d&poot).sum(),(d[27:30,24:36]).sum(),len(set(I[I>0].ravel()))))
for y in range(12,31): print('%2d '%y+''.join('%x'%I[y,x] if I[y,x] else '.' for x in range(16,50)))
