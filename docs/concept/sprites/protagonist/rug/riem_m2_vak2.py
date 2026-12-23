"""Man met de sombrero, vak 2 (frame 1): riem hing over de linkerschouder (Jordi: "niet diagonaal"); nu vanaf de rechterschouder
schuin over de rug naar dezelfde tas, zoals in vak 1 en 4. Alleen de riem verandert. Bouwt op riem_m2.py (vak 3)."""
import numpy as np
from PIL import Image
c='.abcdefghijklmno'; I=c.index
i=Image.open('rug/m2_rug_64_r1b.png'); a=np.array(i); o=a.copy(); f=a[64:128]
for y in range(43,57):      # oude riem weg: mouw/rug, onder de mouw doorzichtig
    r=[x for x in range(20,35) if c[f[y,x]] in 'fmn']
    for x in r: f[y,x]=0 if y>=52 else I('e')
    if r and y<51 and y>43: f[y,r[-1]]=I('d')
    if y==51: f[y,r[0]:r[-1]]=I('a')
    if y in (54,55,56): f[y,20:25]=0
for y in range(43,58):      # nieuwe riem
    x0=round(38-1.36*(y-43))
    for k,q in enumerate('fnnmf'): f[y,x0+k]=I(q)
assert (a[:64]==o[:64]).all() and (a[128:]==o[128:]).all()
q=Image.fromarray(a,'P'); q.putpalette(i.getpalette()); q.save('rug/m2_rug_64_r1c.png'); print('gewijzigd',int((a!=o).sum()))
