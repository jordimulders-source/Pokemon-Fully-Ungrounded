# Kop r4: nabij oog naar de modelplek x19-22, y22-26 (4x5, donkere iris B4, pupil zwart, witte pixel in de onderhoek
# van de pupil); vrijgekomen pixels kop-tinten naar de modelhelderheid (rechts van het oog donkerder: model 111-146);
# hooglicht als bolling linksboven (model 160-184 op rij 20-23 links); verre oog: iris -> B4.
import numpy as np
from onder import ZW,H0,H1,H2,H3,B4
A=np.load('stapB.npy'); WIT=3
K={'z':ZW,'0':H0,'1':H1,'2':H2,'3':H3,'i':2,'w':WIT}
RIJ={20:(17,'3001'),21:(17,'00001112'),
     22:(16,'100'+'1zz1'+'11223'),
     23:(17,'01'+'ziiz'+'12223'),
     24:(17,'11'+'zzzz'+'12223'),
     25:(17,'11'+'zzwz'+'12223'),
     26:(17,'112zz2'+'22223'),
     27:(17,'222222223333')}
for y,(x0,s) in RIJ.items():
    for i,c in enumerate(s): A[y,x0+i]=K[c]
# pupil: rij 24 x20-21 en rij 25 x20 zwart = pupil, ring = zwart; iris rij 23
for y in range(22,28):
    for x in range(13,17):
        pass
np.save('stapC.npy',A)
