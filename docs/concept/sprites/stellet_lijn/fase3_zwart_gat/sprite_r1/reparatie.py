# Stap 8: losse reparaties per pixel, elk met reden (naar het model).
import numpy as np; from PIL import Image
T='00'   # gekozen fase (zie NOTITIES)
k=np.load('afwerk_%s.npy'%T).copy()
REP=[((28,13),1,'onderrand kop: modellabel lichtgrijs (189,188,185) is een witte anti-aliasvlek in het gat tussen kop en scherf (natief y76 x52); hoort bij de zwarte onderlijn van de kop -> 1'),
     ((23,17),2,'oog: losse zwarte pixel linksboven tegen het oranje oog las als pupil (ontwerp: geen pupil). In het model is het de donkere ooglidlijn boven het oog -> binnenlijn in de donkerste kleur van de kop (2)'),
     ((42,57),11,'staartspies: na het schrappen was rij 42 maar 1 px breed (model: lemmet overal +-2 px op 64-maat); lichtkant van het lemmet aangevuld zoals rij 41/43 (11)'),
     ((42,58),10,'staartspies: zelfde rij, de bestaande pixel wordt de schaduwkant zoals rij 41/43 (10)')]
log=[]
for (y,x),v,r in REP:
    log.append('(%d,%d) %d -> %d: %s'%(y,x,k[y,x],v,r)); k[y,x]=v
np.save('sprite_r1.npy',k)
pal=Image.open('kleur_%s.png'%T).getpalette()[:13*3]
im=Image.fromarray(k.astype('uint8'),'P'); im.putpalette(pal+[0]*(48-len(pal)//1) if False else pal+[0]*(16*3-len(pal))); im.save('sprite_r1.png',transparency=0)
open('reparatie.txt','w').write('\n'.join(log)+'\n'); print('\n'.join(log))
