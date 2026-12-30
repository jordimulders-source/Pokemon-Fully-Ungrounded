import numpy as np
from PIL import Image
def vakken(a):
    s=a.max(2)-a.min(2);wit=(a.min(2)>246);c=np.where(wit.mean(0)<.9)[0];r=np.where(wit[:, :].mean(1)<.7)[0]
    g=np.split(c,np.where(np.diff(c)>4)[0]+1);g=[(q[0],q[-1]+1) for q in g if len(q)>200];return g,(r[0],r[-1]+1)
def rooster(a,x0,x1,y0,y1):
    b=a[y0:y1,x0:x1].astype(int);best=None
    e=(np.abs(np.diff(b,axis=1)).sum(2)).sum(0).astype(float);f=(np.abs(np.diff(b,axis=0)).sum(2)).sum(1).astype(float)
    def fit(e):
        r=[]
        for p in np.arange(6.5,18.5,.02):
            for o in np.arange(0,p,.5):
                k=np.round(np.arange(o,len(e)-1,p)).astype(int);k=k[(k>1)&(k<len(e)-1)]
                r.append(((e[k-1]+e[k]+e[k+1]*.5).sum()/e.sum()-2.5/p*1.0,p,o))
        return max(r)
    return fit(e),fit(f)
if __name__=='__main__':
    import sys
    for p in sys.argv[1:]:
        a=np.asarray(Image.open(p).convert('RGB')).astype(int);g,(y0,y1)=vakken(a);print(p.split('/')[-3],a.shape,g,y0,y1)
        for x0,x1 in g: print('  ',[tuple(round(float(q),2) for q in t) for t in rooster(a,x0,x1,y0,y1)])
