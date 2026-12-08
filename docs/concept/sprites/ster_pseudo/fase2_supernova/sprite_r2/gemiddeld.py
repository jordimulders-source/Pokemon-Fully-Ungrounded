# hulpje: model per spritecel gemiddeld (vlakgemiddelde, alleen figuurpixels) -> modelgem.npy (64,64,3) + beeld; ter vergelijking
import numpy as np; from PIL import Image; from geo import *
a=np.asarray(Image.open('../model/model.png').convert('RGB')).astype(float); f=G!='.'
o=np.full((64,64,3),236.)
for j in range(64):
    for i in range(64):
        a0,b0=s2m(j,i); a1,b1=s2m(j+1,i+1); sl=(slice(max(int(round(a0)),0),max(int(round(a1)),0)),slice(max(int(round(b0)),0),max(int(round(b1)),0)))
        m=f[sl]
        if m.size and m.mean()>=0.5: o[j,i]=a[sl][m].mean(0)
np.save('modelgem.npy',o); Image.fromarray(o.astype('uint8')).resize((512,512),Image.NEAREST).save('modelgem_8x.png')
