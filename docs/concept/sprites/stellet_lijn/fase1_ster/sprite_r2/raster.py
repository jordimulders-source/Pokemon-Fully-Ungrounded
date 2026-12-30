# Rastergeometrie van natief.png (zelfde fit als sprite_r1/natief2.py) -> raster.json
import numpy as np, json; from PIL import Image
a=np.asarray(Image.open('../model/model.png').convert('RGB')).astype(int); g=a.mean(2)
dx=np.abs(np.diff(g,axis=1)).sum(0); dy=np.abs(np.diff(g,axis=0)).sum(1)
def fit(e):
    best=(0,0,0)
    for p in np.arange(15.2,15.5,0.005):
        for ph in np.arange(0,p,0.1):
            idx=np.round(np.arange(ph,len(e),p)).astype(int); idx=idx[idx<len(e)]
            s=e[idx].mean()
            if s>best[0]: best=(s,p,ph)
    return best
_,px,phx=fit(dx); _,py,phy=fit(dy)
json.dump(dict(px=px,phx=phx,py=py,phy=phy),open('raster.json','w')); print(px,phx,py,phy)
