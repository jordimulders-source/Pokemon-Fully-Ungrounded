# r3: reparaties op de BEVROREN r2 (r2_idx.npy = r2/sprite_idx.npy). Buiten de vier zones hieronder pixeldiff 0.
# Kleuren = r2-palet: 1-4 rood (licht, basis, schaduw, diep), 5-7 crème, 8-10 aarde, 11-12 bordeaux, 13 antraciet,
# 14 lijn, 15 donkere knie.
#  1 GEZICHT: ogen als ronde vormen (coördinator r3: ±6x6, linkeroog smaller in perspectief, bruine iris 3x3, zwarte pupil
#    2x2, 1 glanspixel linksboven in de pupil (raakt het oogwit niet), lichte ring (crème schaduw) binnen een omlijning van 1 px donkerrood,
#    oogbol wit). Linkeroog 1 rij hoger op de lijfrand (steekt boven de rand uit zoals in het model). Donkere randpixels
#    die rond de ogen overbleven (r2-oogomlijning en lijfrand tussen/onder de ogen) -> lijfrood van de buurpixel.
#  2 KAAK/MOND: rood/crème-grens als glimlachboog (U, 3 rijen diep, laagste punt onder het rechteroog/tussen de ogen zoals
#    in het model) met 1 px lip in rood diep (geen zwart); crème eronder, rood erboven; onderkaak 1 px naar voren bol.
#  3 POTEN: elke rode/bordeaux run per rij (rij 29-56, geen knie, geen aarde) opnieuw ingekleurd op zijn plek:
#    rood 3 px [schaduw, basis, lijn], 4 px [selout, glans, basis, lijn], 5 px [selout, glans, basis, basis, lijn];
#    bordeaux 3 px [licht, donker, lijn], 4 px [licht, licht, donker, lijn]. Twee runs 1 px verschoven voor gelijke stappen.
#  4 VOETEN: twee voetinkepingen uit het model terug (zoals r1).
import numpy as np
from PIL import Image
I=np.load('r2_idx.npy'); R2=I.copy(); PAL=[tuple(int(v) for v in c) for c in np.load('palet.npy')]
MAT={0:'.',1:'R',2:'R',3:'R',4:'R',5:'C',6:'C',7:'C',8:'B',9:'B',10:'B',11:'D',12:'D',13:'K',14:'L',15:'C'}
tel={}
# ---- 3 poten (eerst verschuiven, dan inkleuren)
def schuif(y,x0,x1,d):
    run=I[y,x0:x1+1].copy(); I[y,x0:x1+1]=0; I[y,x0+d:x1+1+d]=run
schuif(30,20,22,-1); schuif(30,47,51,1)
PR={3:[3,2,14],4:[3,1,2,14],5:[3,1,2,2,14]}; PD={3:[11,12,14],4:[11,11,12,14]}
for y in range(29,57):
    x=0
    while x<64:
        if I[y,x]==0: x+=1; continue
        e=x
        while e<64 and I[y,e]: e+=1
        run=[MAT[v] for v in I[y,x:e]]; w=e-x
        kern=[m for m in run if m not in 'L']
        if 'C' not in run and kern and w in PR:
            if kern.count('R')*2>len(kern) and 'B' not in run: I[y,x:e]=PR[w]
            elif kern.count('D')*2>len(kern) and w in PD and 'B' not in run and 'K' not in run: I[y,x:e]=PD[w]
        x=e
# ---- 4 voeten
for y,x in ((59,5),(57,15)): I[y,x]=0; I[y-1,x]=10
d=I!=R2; z=np.zeros((64,64),bool); z[28:,:]=True; tel['poten + voeten']=int((d&z).sum())
# ---- 2 kaak/mond
B={20:21,21:21,22:22,23:22,24:23,25:23,26:23,27:23,28:23,29:22,30:22,31:21,32:21,33:21}
for c,b in B.items():
    for y in range(18,b-1):
        if MAT[I[y,c]]!='R' or I[y,c]==4: I[y,c]=2
    I[b-1,c]=4
    for y in range(b,24):
        if MAT[I[y,c]]!='C': I[y,c]=5 if y<=b+1 else 6
# onderkaak bol naar voren: kolom 19 crème, kolom 18 crème-selout
I[21,19]=4; I[22,19]=5; I[23,19]=6; I[22,18]=7; I[23,18]=7
# ---- 1 ogen
o,c,W,G,P,Ir=4,6,5,5,14,8
# oogbol boven (wit + lichte ring), iris links-onder (3x3 rechts), glans = pupilpixel linksboven die nergens aan oogwit grenst
RECHTS=[".oooo.","ocWWco","oIIIWo","oIGPWo","oIPPco",".oooo."]
LINKS=[".ooo.","ocWco","oIIWo","oGPWo","oPPco",".ooo."]
KL={'o':o,'c':c,'W':W,'G':G,'P':P,'I':Ir}
# eerst de oude r2-ogen en donkere randjes in de oogstreek naar lijfrood (rij 12-19, kol 19-33)
for y in range(12,20):
    for x in range(19,34):
        v=I[y,x]
        if v in (4,5,6,7,8,10,14) or (v==3 and y>=14):
            if not(y<=13 and x>=28) and not(x==19): I[y,x]=2 if y>=15 else 1 if x<28 else 2
oogvlak=np.zeros((64,64),bool)
for (ox,oy),vorm in (((26,12),RECHTS),((20,11),LINKS)):
    for j,r in enumerate(vorm):
        for i,ch in enumerate(r):
            if ch!='.': I[oy+j,ox+i]=KL[ch]; oogvlak[oy+j,ox+i]=True
# lijfrand onder het linkeroog: randpixel die door het ontdonkeren zijn selout verloor terug naar selout
for y,x in ((17,20),):
    I[y,x]=3
d=I!=R2; z=np.zeros((64,64),bool); z[:28,:]=True
tel['gezicht + kaak (rij 0-27)']=int((d&z).sum())
np.save('sprite_idx.npy',I)
im=Image.fromarray(I.astype('uint8'),'P'); flat=[v for p in PAL for v in p]; im.putpalette(flat+[0]*(768-len(flat)))
im.save('sprite.png',transparency=0)
rgb=np.array(PAL,'uint8')[I]; rgb[I==0]=[255,255,255]
Image.fromarray(rgb).resize((512,512),Image.NEAREST).save('sprite_8x.png')
out=['afwijking t.o.v. r2: '+', '.join('%s %d px'%kv for kv in tel.items()),'kleuren %d + transparant'%len(set(I[I>0].ravel()))]
open('afwijking.txt','w').write('\n'.join(out)+'\n'); print('\n'.join(out))
