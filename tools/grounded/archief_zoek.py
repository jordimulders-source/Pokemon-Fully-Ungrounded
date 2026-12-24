# zoekt gedeelde passages (melodieband) tussen nummers, getransponeerd en op ander tempo
import os,glob,sys,numpy as np
from multiprocessing import Pool
S=os.environ['S']; pat=sys.argv[1]; W=int(sys.argv[2]) if len(sys.argv)>2 else 44
FR=22050/1024; ST=3; HZ=FR/ST
SC=[.67,.75,.8,.85,.92,.96,1,1.04,1.09,1.18,1.25,1.33,1.5]
def ch(f):
    A=np.load(f)['A'][:, :int(150*FR)]; A=A[27:63]
    A=A[:,:A.shape[1]//ST*ST].reshape(36,-1,ST).mean(2); A=A**.7
    c=A.reshape(3,12,-1).sum(0); c-=c.mean(0); return c
def win(c,idx):
    X=c[:,idx].transpose(1,0,2).reshape(idx.shape[0],-1).astype('f4')
    e=np.linalg.norm(X,axis=1,keepdims=True); return X/(e+1e-3),e[:,0]
fs=sorted(glob.glob(f'{S}/roll/{pat}*.npz')); D=[ch(f) for f in fs]; nm=[os.path.basename(f)[5:33] for f in fs]
def pair(ij):
    i,j=ij; a,b=D[i],D[j]
    if min(a.shape[1],b.shape[1])<W+4: return None
    ib=np.arange(b.shape[1]-W)[:,None]+np.arange(W); Xb,eb=win(b,ib); Xb[eb<np.median(eb)*.5]=0
    best=(0,)
    for s in SC:
        L=int(W*s)
        if a.shape[1]<=L+1: continue
        q=np.arange(0,a.shape[1]-L,4); ia=q[:,None]+np.minimum((np.arange(W)*s).astype(int),L)
        for t in range(12):
            Xa,ea=win(np.roll(a,t,0),ia); Xa[ea<np.median(ea)*.5]=0
            M=Xa@Xb.T; k=M.argmax(); v=M.flat[k]
            if v>best[0]: u,w=divmod(k,M.shape[1]); best=(v,q[u]/HZ,w/HZ,s,t)
    return i,j,best
if __name__=='__main__':
    P=[(i,j) for i in range(len(fs)) for j in range(i+1,len(fs))]
    with Pool(3) as p: R=[r for r in p.imap_unordered(pair,P) if r]
    v=np.array([r[2][0] for r in R]); m,sd=np.median(v),1.4826*np.median(abs(v-np.median(v)))
    print('mediaan',m.round(3),'spreiding',sd.round(3))
    for i,j,b in sorted(R,key=lambda r:-r[2][0])[:26]: print(f'{(b[0]-m)/sd:5.1f}s {b[0]:.3f} | {nm[i]:28s} @{b[1]:5.1f}s | {nm[j]:28s} @{b[2]:5.1f}s | tempo x{b[3]} +{b[4]}')
