# hulpje: middellijnen van de modelbarsten (groen) + gloedkern (geel) over een sprite-png, 16x. Gebruik: python3 barst_overlay.py in.png uit.png
import sys, numpy as np; from PIL import Image, ImageDraw; from scipy import ndimage; from skimage.morphology import skeletonize
from geo import *; from zones import bolzone
L=np.load('mlab.npy'); Z=16; x0,y0,x1,y1=15,30,44,58
cy,cx,r=BOL; Zm=np.zeros(G.shape,bool)
for y in range(int(cy-r-8),int(cy+r+8)):
    for x in range(int(cx-r-8),int(cx+r+8)): Zm[y,x]=bolzone(y,x,extra=-3)
helder=np.isin(L,[16,3,7,19,22,0,15,9,2])&Zm
sk=np.load('sk_alle.npy'); st=np.load('sk_straal.npy')
im=Image.open(sys.argv[1]); a=np.array(im); pal=np.array(im.getpalette()[:48]).reshape(-1,3); rr=pal[a].astype('uint8'); rr[a==0]=(236,236,232)
p=Image.fromarray(rr[y0:y1,x0:x1]).resize(((x1-x0)*Z,(y1-y0)*Z),Image.NEAREST); d=ImageDraw.Draw(p)
for y,x in zip(*np.where(sk)):
    sy,sx=m2s(y,x); d.point(((sx-x0)*Z,(sy-y0)*Z),fill=(0,255,0) if st[y,x] else (255,0,255))
for i in range(x1-x0): d.text((i*Z+2,2),str(i+x0),fill=(255,255,255))
for j in range(y1-y0): d.text((2,j*Z+4),str(j+y0),fill=(255,255,255))
p.save(sys.argv[2])
