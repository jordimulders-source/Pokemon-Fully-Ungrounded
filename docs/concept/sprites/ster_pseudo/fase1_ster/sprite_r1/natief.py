# Natief raster van model.png terughalen (pitch/fase via randsterkte), mediane kleur per cel
import numpy as np, sys; from PIL import Image
a=np.asarray(Image.open('model/model.png').convert('RGB')).astype(int); g=a.mean(2)
dx=np.abs(np.diff(g,axis=1)).sum(0); dy=np.abs(np.diff(g,axis=0)).sum(1)
def fit(e,lo,hi):
    best=(0,0,0)
    for p in np.arange(lo,hi,0.01):
        for ph in np.arange(0,p,0.25):
            idx=np.round(np.arange(ph,len(e),p)).astype(int); idx=idx[idx<len(e)]
            s=e[idx].mean()/e.mean()
            if s>best[0]: best=(s,p,ph)
    return best
for lo,hi in [(7,9),(9.5,11),(14,17)]:
    print(lo,hi,fit(dx,lo,hi),fit(dy,lo,hi))
