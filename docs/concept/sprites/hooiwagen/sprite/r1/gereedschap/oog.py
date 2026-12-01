# Stap 5: ogen en mond per pixel terug naar het model (de 2x-regels maakten de ogen tot vlekken: pupil gebroken,
# glans op de verkeerde plek). Gebouwd uit de modelcellen (natief rijen 39-50; linkeroog kolommen 70-80, rechteroog 85-96),
# 2 natieve cellen = 1 spritepixel in de beschermde gezichtszone:
#  - rechteroog: ring donkerrood (model: d/s rond het oog), oogwit, donkere iris links-onder met bovenaan de donkere
#    irisrand (model 'bbbb' rij 42), pupil zwart, glans op de modelplek (natief 86-87, rij 44-45 = links-boven in het
#    donker), bruine iris onder (model 'BBB' rij 48), crème schaduw rechts in het oogwit (model 'tcc').
#  - linkeroog: zelfde opbouw, ring crème-schaduw (model 't' rond het linkeroog, dat op de lijfrand staat).
#  - mond: de modelglimlach (natief rij 57: 'KK' + 'xxxx') als doorlopende lijn (de reductie brak hem in K-W-x).
# Kleuren = paletindices: 2 rood, 3 rood schaduw, 4 rood diep, 5 wit, 6 crème, 7 crème schaduw, 8 bruin, 10 bruinzwart,
# 13 antraciet, 14 zwart.
import numpy as np
I=np.load('afwerk_idx.npy'); K=I.copy()
W,C2,C3,R3,R4,B1,B3,X,AN=5,6,7,3,4,8,10,14,13
rechts={  # (rij,kolom): index
 (11,27):R4,(11,28):R4,(11,29):R4,(11,30):R4,
 (12,26):R4,(12,27):B3,(12,28):B3,(12,29):W,(12,30):W,(12,31):R4,
 (13,26):R4,(13,27):W,(13,28):X,(13,29):W,(13,30):C2,(13,31):R4,
 (14,26):R4,(14,27):X,(14,28):X,(14,29):W,(14,30):C2,(14,31):R4,
 (15,26):R4,(15,27):B1,(15,28):B3,(15,29):W,(15,30):C2,(15,31):R4,
 (16,27):R4,(16,28):R4,(16,29):R4,(16,30):R4}
links={
 (11,21):C3,(11,22):C3,(11,23):C3,
 (12,20):C3,(12,21):B3,(12,22):B3,(12,23):W,(12,24):C3,
 (13,20):C3,(13,21):W,(13,22):X,(13,23):W,(13,24):C3,
 (14,20):C3,(14,21):X,(14,22):X,(14,23):W,(14,24):C3,
 (15,20):C3,(15,21):B1,(15,22):B3,(15,23):C2,(15,24):C3,
 (16,21):C3,(16,22):C3,(16,23):C3}
mond={(20,23):AN,(20,24):X,(20,25):X}
n={}
for naam,d in (('rechteroog',rechts),('linkeroog',links),('mond',mond)):
    n[naam]=sum(1 for (y,x),v in d.items() if I[y,x]!=v)
    for (y,x),v in d.items(): I[y,x]=v
np.save('oog_idx.npy',I)
open('oog.txt','w').write(''.join('%s: %d px gewijzigd\n'%kv for kv in n.items())); print(open('oog.txt').read())
