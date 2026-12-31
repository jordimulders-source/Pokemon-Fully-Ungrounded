# Dichte witte vlakken in frame 2 doorzichtig maken. Zonder zaden: alle witte vlakken tonen. Gebruik: wit_vlak.py <soort> [rij,kolom ...]
import sys,numpy as np
from PIL import Image
import scipy.ndimage as nd
n=sys.argv[1]; im=Image.open(f'graphics/pokemon/{n}/anim_front.png'); a=np.array(im); p=im.getpalette()
wit=[i for i in range(1,16) if min(p[3*i:3*i+3])>=180 and sum(p[3*i:3*i+3])>=640]; f=a[64:].copy()
l,c=nd.label(np.isin(f,wit)); print(n,'wit-index',wit)
for i in range(1,c+1):
    y,x=np.where(l==i); print(f'  {len(y)} px, zaad {y[0]},{x[0]}, rijen {y.min()}-{y.max()}, kolommen {x.min()}-{x.max()}')
for z in sys.argv[2:]:
    y,x=map(int,z.split(',')); assert l[y,x]; f[l==l[y,x]]=0
if sys.argv[2:]:
    o=Image.fromarray(np.vstack([a[:64],f]),'P'); o.putpalette(p); o.save(f'docs/concept/sprites/graphics_proef/frame2/r3/script/{n}_anim_front.png',transparency=0)
