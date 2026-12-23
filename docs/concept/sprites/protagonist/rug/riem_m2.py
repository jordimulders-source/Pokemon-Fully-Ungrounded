"""Man met de sombrero, worpvak: riem van de verkeerde schouder naar de andere, schuin over de borst (Jordi: de tas "verandert van kant").
Alleen vak 3 (frame 2) verandert, en daarin alleen de riem."""
import numpy as np
from PIL import Image
c='.abcdefghijklmno'; I=c.index
i=Image.open('rug/m2_rug_64_r1.png'); a=np.array(i); o=a.copy(); f=a[128:192]; riem=[I(q) for q in 'fmn']
for y in range(43,47):          # oude riem over de mouw wordt mouw
    for x in range(28,33):
        if f[y,x] in riem: f[y,x]=I('e')
E={47:31,48:31,49:30,50:30,51:30,52:29,53:29}
for y,e in E.items():           # en langs de romp: trui met een nieuwe rand
    f[y,e+1:]=0; f[y,e]=I('a')
    for x in range(28,e): f[y,x]=I('e')
f[54,29:]=0; f[55,29:]=0
for y in range(54,64):
    x=20+int(np.where(f[y,20:]==0)[0][0]); f[y,x:]=0
for y in range(45,64):          # nieuwe riem
    x0=17+round((y-45)*.38)
    for k,q in enumerate('fnnf' if y<56 else 'fnmf'):
        if f[y,x0+k]>0 and f[y,x0+k]!=I('g'): f[y,x0+k]=I(q)
assert (a[:128]==o[:128]).all() and (a[192:]==o[192:]).all()
q=Image.fromarray(a,'P'); q.putpalette(i.getpalette()); q.save('rug/m2_rug_64_r1b.png'); print('gewijzigd',int((a!=o).sum()))
