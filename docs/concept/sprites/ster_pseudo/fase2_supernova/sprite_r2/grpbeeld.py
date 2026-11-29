# hulpje: groepskaart als plat beeld (12x, met raster en coordinaten). Gebruik: python3 grpbeeld.py grp.npy uit.png
import sys, numpy as np; from PIL import Image, ImageDraw
g=np.load(sys.argv[1]); C={'.':(236,236,236),'Z':(0,0,0),'P':(110,60,150),'R':(200,40,40),'O':(245,140,60),'Y':(250,235,170)}
ys,xs=np.where(g!='.'); y0,y1,x0,x1=ys.min()-1,ys.max()+2,xs.min()-1,xs.max()+2; Z=12
im=Image.new('RGB',((x1-x0)*Z+30,(y1-y0)*Z+20),(255,255,255)); d=ImageDraw.Draw(im)
for y in range(y0,y1):
    for x in range(x0,x1):
        d.rectangle([30+(x-x0)*Z,20+(y-y0)*Z,30+(x-x0+1)*Z-2,20+(y-y0+1)*Z-2],fill=C[g[y,x]])
    d.text((2,20+(y-y0)*Z),str(y),fill=(0,0,0))
for x in range(x0,x1,2): d.text((30+(x-x0)*Z,4),str(x%100),fill=(0,0,0))
im.save(sys.argv[2])
