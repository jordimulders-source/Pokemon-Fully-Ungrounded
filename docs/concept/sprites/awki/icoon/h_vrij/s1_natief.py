# Stap 1: natief 64x64 raster uit r2b halen (cel 16 px, mediaan van het celmidden)
from PIL import Image; import numpy as np, collections
a=np.asarray(Image.open('../gemini/h_r2b.png').convert('RGB')).astype(int)
N=np.zeros((64,64,3),int)
for y in range(64):
  for x in range(64):
    c=a[y*16+4:y*16+12, x*16+4:x*16+12].reshape(-1,3)
    N[y,x]=np.median(c,0)
np.save('natief.npy',N)
Image.fromarray(N.astype('uint8')).resize((512,512),0).save('natief_8x.png')
bg=(np.abs(N-250).sum(2)<25)
cnt=collections.Counter(tuple((N[y,x]//12*12)) for y in range(64) for x in range(64) if not bg[y,x])
for c,n in cnt.most_common(40): print(c,n)
