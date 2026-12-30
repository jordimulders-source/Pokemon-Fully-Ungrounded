# hulpje: sprite (Z x) met de modelomtrek als rode lijn erover (zelfde geometrie). Gebruik: python3 omtrek.py in.png uit.png [Z] [x0,y0,x1,y1]
import sys, numpy as np; from PIL import Image, ImageDraw; from scipy import ndimage; from geo import *
Z=int(sys.argv[3]) if len(sys.argv)>3 else 12
im=Image.open(sys.argv[1]); a=np.array(im); pal=np.array(im.getpalette()[:768]).reshape(-1,3); r=pal[a].astype('uint8'); r[a==0]=(236,236,232)
x0,y0,x1,y1=map(int,sys.argv[4].split(',')) if len(sys.argv)>4 else (0,0,64,64)
p=Image.fromarray(r[y0:y1,x0:x1]).resize(((x1-x0)*Z,(y1-y0)*Z),Image.NEAREST); d=ImageDraw.Draw(p)
M=ndimage.gaussian_filter((G!='.').astype(float),3)>=0.5
rand=M&~ndimage.binary_erosion(M)
ys,xs=np.where(rand)
for y,x in zip(ys,xs):
    sy,sx=m2s(y,x); X,Y=(sx-x0)*Z,(sy-y0)*Z
    if 0<=X<p.width and 0<=Y<p.height: d.point((X,Y),fill=(255,0,0))
for i in range(x1-x0):
    if (i+x0)%5==0: d.text((i*Z+1,1),str(i+x0),fill=(0,140,0))
for j in range(y1-y0):
    if (j+y0)%5==0: d.text((1,j*Z+1),str(j+y0),fill=(0,140,0))
p.save(sys.argv[2])
