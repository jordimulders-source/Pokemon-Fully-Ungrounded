# tintvlakjes < 3 px (8-buren) nemen de meest voorkomende buurtint aan; niet in ogen, vals oog, zwart en wit.
import numpy as np, sys; from scipy import ndimage as nd
src,dst=sys.argv[1],sys.argv[2]
A=np.load(src); G=np.load('../r3/groepen.npy'); n0=0
oog=np.zeros((64,64),bool); oog[22:27,19:23]=True; oog[22:28,13:17]=True
for rnd in range(3):
  for k in range(2,16):
    if k in (3,4,5): continue
    lab,n=nd.label(A==k,structure=np.ones((3,3)))
    for i in range(1,n+1):
        ys,xs=np.where(lab==i)
        if len(ys)>=3 or any(oog[y,x] or G[y,x]=='F' for y,x in zip(ys,xs)): continue
        nb=[A[y+dy,x+dx] for y,x in zip(ys,xs) for dy in(-1,0,1) for dx in(-1,0,1) if A[y+dy,x+dx] not in (0,1,3,4,5,k)]
        if nb:
            v=max(set(nb),key=nb.count)
            for y,x in zip(ys,xs): A[y,x]=v; n0+=1
print('ontkorreld',n0); np.save(dst,A)
lab=0
for k in range(2,16):
    if k in (3,4,5): continue
    l,n=nd.label(A==k,structure=np.ones((3,3)))
    for i in range(1,n+1):
        ys,xs=np.where(l==i)
        if len(ys)<3 and not any(oog[y,x] or G[y,x]=='F' for y,x in zip(ys,xs)): lab+=1; print('over',k,list(zip(ys.tolist(),xs.tolist())))
print('resterend',lab)
