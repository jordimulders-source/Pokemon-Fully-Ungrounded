# Zoekt pitch/fase van het Gemini-raster (randsterkte per kolom/rijgrens). Geen vast bereik.
import numpy as np; from PIL import Image
a=np.asarray(Image.open('../model/model.png').convert('RGB')).astype(int)
gx=np.abs(np.diff(a,axis=1)).sum(axis=2).sum(axis=0).astype(float)
gy=np.abs(np.diff(a,axis=0)).sum(axis=2).sum(axis=1).astype(float)
def fit(g):
    res=[]
    for p in np.arange(4,24,0.01):
        best=(0,0)
        for ph in np.arange(0,p,0.25):
            idx=np.round(np.arange(ph,len(g),p)).astype(int); idx=idx[idx<len(g)]
            s=g[idx].mean()/g.mean()
            if s>best[0]: best=(s,ph)
        res.append((best[0],p,best[1]))
    res.sort(reverse=True); return res[:8]
print('x',fit(gx)); print('y',fit(gy))
