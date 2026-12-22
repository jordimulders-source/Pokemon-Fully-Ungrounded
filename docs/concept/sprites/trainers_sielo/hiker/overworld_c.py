import numpy as np
from PIL import Image
R='docs/concept/sprites/trainers_sielo/hiker/'
im=Image.open(R+'r1/uit/overworld_frontkleur.png'); a=np.array(im)
# index: 1 geel 2 hoed licht 3 huid licht 4 huid mid 5 hoed mid 6 rugzak licht 7 rood 8 hoed donker 9 groen licht a rugzak b huidrand c groen donker d donkerbruin e broek f zwart
P=[(115,197,164),(255,206,66),(238,197,106),(238,164,115),(197,115,82),(189,148,65),(172,123,65),(230,57,49),(131,98,49),(98,189,74),(123,82,41),(115,49,49),(41,106,49),(65,49,32),(115,98,57),(16,16,24)]
haar=0
for f in range(9):
    g=a[:,f*16:f*16+16]; dy=1 if f>2 else 0; kant=[0,1,2,0,0,1,1,2,2][f]
    # haar = rugzakbruin (a) in de gezichtsrijen, onder de hoedrand en boven de kraag
    for y in range(18+dy,(20 if kant==1 else 21)+dy):
        for x in range(16):
            if g[y,x]==10: g[y,x]=15 if (y>18+dy or kant!=1) else 13; haar+=1
o=Image.fromarray(a,'P'); o.putpalette([v for c in P for v in c]); o.save(R+'r1/uit/overworld_c.png',bits=4); print('haarpixels',haar)
