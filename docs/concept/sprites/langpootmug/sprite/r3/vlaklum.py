# Modelhelderheid per spritepixel uit het natieve raster, zonder lijncellen (label-lum < 70): het 'vlak' onder de pixel.
import numpy as np; import kaart as K
N=np.load('../r2/natief.npy'); NP=np.load('../r2/natief_pal.npy'); LL=NP@[.299,.587,.114]
V=np.full((64,64),-1.0); D=np.zeros((64,64))  # D = aandeel lijncellen
for y in range(64):
  for x in range(64):
    cs=[N[r,c] for r,c in K.s2n(y+9,x) if 0<=r<N.shape[0] and 0<=c<N.shape[1] and N[r,c]>=0]
    if not cs: continue
    l=[LL[k] for k in cs]; v=[q for q in l if q>=70]
    V[y,x]=np.mean(v) if v else np.mean(l); D[y,x]=sum(q<70 for q in l)/len(l)
np.save('vlaklum.npy',V); np.save('lijnaandeel.npy',D)
