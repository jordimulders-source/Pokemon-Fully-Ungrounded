# Pitch per beeld meten (geen vast bereik): randsterkte per kolom/rij, kamfunctie over 3..40 px.
import numpy as np; from PIL import Image
a=np.asarray(Image.open('../../model/model.png').convert('RGB')).astype(int); g=a.mean(2)
dx=np.abs(np.diff(g,axis=1)).sum(0); dy=np.abs(np.diff(g,axis=0)).sum(1)
def scan(e):
    res=[]
    for p in np.arange(3.0,40.0,0.01):
        best=0;bph=0
        for ph in np.arange(0,p,0.25):
            idx=np.round(np.arange(ph,len(e)-1,p)).astype(int); s=e[idx].mean()
            if s>best: best,bph=s,ph
        res.append((best/e.mean(),p,bph))
    return sorted(res,reverse=True)
for n,e in (('x',dx),('y',dy)):
    r=scan(e); print(n,[('%.2f'%s,'%.2f'%p,'%.2f'%ph) for s,p,ph in r[:12]])
