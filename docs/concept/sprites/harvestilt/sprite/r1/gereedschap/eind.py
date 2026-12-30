# Stap 6: vorm-reparatie poten + oplevering.
#  - verste rechterbovenpoot (rijen 29, 30, 32): de rij-runs ongewijzigd 1 px naar rechts geschoven zodat de linkerrand
#    gelijkmatig 1 px per rij daalt (44,45,...,52), zoals de rechte poot in het model (Jordi: "vormen in het model zijn
#    leidend"); geen pixel van kleur veranderd.
#  - twee voetinkepingen terug (zie hieronder).
#  - sprite.png (64x64 geïndexeerd, index 0 = achtergrond), sprite_8x.png, afwijkingen per zone t.o.v. de kale reductie
#    (kaal_lab.npy, op hetzelfde palet gezet) in afwijking.txt.
import numpy as np, sys, os
from PIL import Image
I=np.load('oog_idx.npy'); PAL=[tuple(int(v) for v in c) for c in np.load('palet.npy')]; PAL[0]=(152,208,160)
def schuif(y,x0,x1,d):
    run=I[y,x0:x1+1].copy(); I[y,x0:x1+1]=0; I[y,x0+d:x1+1+d]=run
schuif(29,47,50,1); schuif(30,48,51,1); schuif(32,50,53,1)
# voetinkepingen terug uit de 2x-reductie (2x-rij 83 kol 11 en rij 80 kol 26 zijn leeg tussen de tenen; het schrappen van
# brede runs nam ze niet mee): onderste pixel leeg, de pixel erboven wordt de aardelijn
for y,x in ((59,5),(57,13)): I[y,x]=0; I[y-1,x]=10
np.save('sprite_idx.npy',I)
im=Image.fromarray(I.astype('uint8'),'P'); flat=[c for p in PAL for c in p]; im.putpalette(flat+[0]*(768-len(flat)))
im.save('sprite.png',transparency=0)
rgb=np.array(PAL,'uint8')[I]; rgb[I==0]=[255,255,255]
Image.fromarray(rgb).resize((512,512),Image.NEAREST).save('sprite_8x.png')
# afwijking t.o.v. de kale reductie (zelfde tintafbeelding als afwerk.py stap a)
sys.argv=['x']; import importlib.util
spec=importlib.util.spec_from_file_location('aw',os.path.join(os.path.dirname(os.path.abspath(__file__)),'afwerk.py'))
K=np.load('afwerk_kaal_idx.npy')
d=(K!=I)
zones={'ogen + mond (rijen 11-20, kol 19-32)':(slice(11,21),slice(19,33)),'torentjeplek (rijen 7-11, kol 28-42)':(slice(7,12),slice(28,43))}
m=np.zeros((64,64),bool); out=[]
for n,(a,b) in zones.items():
    z=np.zeros((64,64),bool); z[a,b]=True; z&=~m; out.append('%s: %d px'%(n,(d&z).sum())); m|=z
lijf=np.zeros((64,64),bool); lijf[:29,12:52]=True; lijf&=~m
out.append('lijf/rest (rijen 0-28): %d px'%(d&lijf).sum()); m|=lijf
out.append('poten (rijen 29-63 + randen): %d px'%(d&~m).sum())
out.append('totaal: %d van %d figuurpixels'%(d.sum(),(I>0).sum()))
cnt=len(set(I[I>0].ravel())); out.append('kleuren in gebruik: %d + transparant'%cnt)
open('afwijking.txt','w').write('\n'.join(out)+'\n'); print('\n'.join(out))
