# Stap 4b: deel per spritepixel (kop, vleugels, bol, poten, staart, scherven) uit de modeldelenkaart (zones.model_delen).
# Elk deel als vervaagd masker (sigma 6 modelpx) in het pixelmidden gemeten, hoogste wint -> vloeiende grenzen tussen delen.
# Uit: mdelen.npy (model), sdelen.npy (64x64, 0 = transparant)
import numpy as np; from scipy import ndimage; from zones import model_delen; from geo import *
D=model_delen(); np.save('mdelen.npy',D)
fig=np.load('kaal_0_0_6_punt_grp.npy')!='.'
ids=[v for v in np.unique(D) if v>0]
B={v:ndimage.gaussian_filter((D==v).astype(float),6) for v in ids}
out=np.zeros((64,64),int)
for j,i in zip(*np.where(fig)):
    my,mx=s2m(j+.5,i+.5); my,mx=int(my),int(mx)
    out[j,i]=max(ids,key=lambda v:B[v][my,mx])
np.save('sdelen.npy',out)
for v in ids: print(v,(out==v).sum())
