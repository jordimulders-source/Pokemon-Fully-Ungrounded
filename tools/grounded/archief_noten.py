# noten.py rolbestand t0 t1 : boven-, midden- en baslijn als noten met tijd/duur
import os,sys,glob,numpy as np
from scipy.ndimage import median_filter
S=os.environ['S'];NM='C C# D D# E F F# G G# A A# B'.split();FR=22050/1024
n=lambda p:NM[p%12]+str(p//12-1)
f=glob.glob(f'{S}/roll/{glob.escape(sys.argv[1])}*.npz')[0];t0,t1=float(sys.argv[2]),float(sys.argv[3])
A=np.load(f)['A'][:,int(t0*FR):int(t1*FR)]
A=median_filter(A,(1,3)); th=.18*np.percentile(A.max(0),90)
def lijn(lo,hi,mode):
    B=A[lo-28:hi-28]; o=[]
    for c in B.T:
        k=np.where(c>th)[0]; o.append(-1 if len(k)==0 else lo+(k[0] if mode=='l' else c.argmax()))
    r=[];s=0
    for i in range(1,len(o)+1):
        if i==len(o) or o[i]!=o[s]:
            if o[s]>=0 and i-s>=3: r.append(f'{t0+s/FR:.1f}:{n(o[s])}{"_" if (i-s)/FR>.8 else ""}')
            s=i
    return ' '.join(r)
print(sys.argv[1]);print(' BOVEN',lijn(64,96,'m'));print(' BAS',lijn(35,57,'m'))
