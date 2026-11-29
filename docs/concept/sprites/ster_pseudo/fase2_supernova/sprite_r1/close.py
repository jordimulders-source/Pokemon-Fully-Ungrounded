# hulpje: uitsnede x0,y0,x1,y1 (spritecoord.) van een sprite-png op Z x naast dezelfde uitsnede van het model (zelfde geometrie)
import numpy as np, sys; from PIL import Image, ImageDraw; from geo import *
P=sys.argv[1]; U=sys.argv[2]; x0,y0,x1,y1=map(int,sys.argv[3].split(',')); Z=int(sys.argv[4]) if len(sys.argv)>4 else 16
im=Image.open(P); a=np.array(im); pal=np.array(im.getpalette()[:768]).reshape(-1,3); r=pal[a].astype('uint8'); r[a==0]=(236,236,232)
m=Image.open('../model/model.png').convert('RGB')
(my0,mx0),(my1,mx1)=s2m(y0,x0),s2m(y1,x1)
mc=m.crop((int(mx0),int(my0),int(mx1),int(my1))).resize(((x1-x0)*Z,(y1-y0)*Z),Image.LANCZOS)
sc=Image.fromarray(r).crop((x0,y0,x1,y1)).resize(((x1-x0)*Z,(y1-y0)*Z),Image.NEAREST)
W=Image.new('RGB',(sc.width*2+8,sc.height+14),(255,255,255)); W.paste(sc,(0,14)); W.paste(mc,(sc.width+8,14)); d=ImageDraw.Draw(W)
for i in range(x0,x1):
    if i%2==0: d.text(((i-x0)*Z+2,1),str(i),fill=(0,0,0))
for g in (sc.width+8,):
    for j in range(y1-y0+1): d.line([(g,14+j*Z),(g+sc.width,14+j*Z)],fill=(255,255,255) if False else None) if False else None
W.save(U)
