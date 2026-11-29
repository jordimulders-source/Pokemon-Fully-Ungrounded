# tintvlakjes < 3 px (8-buren) in vleugels, kop, spriet en achterlijf nemen de meest voorkomende buurtint (geen zwart) aan.
import numpy as np; from scipy import ndimage as nd
A=np.load('stap3.npy'); G=np.load('groepen.npy'); n0=0
for k in range(2,16):
    lab,n=nd.label(A==k,structure=np.ones((3,3)))
    for i in range(1,n+1):
        ys,xs=np.where(lab==i)
        if len(ys)>=3 or not all(G[y,x] in 'VWSAK' for y,x in zip(ys,xs)): continue
        nb=[A[y+dy,x+dx] for y,x in zip(ys,xs) for dy in(-1,0,1) for dx in(-1,0,1) if A[y+dy,x+dx] not in (0,1,k,3,4,5)]
        if nb:
            v=max(set(nb),key=nb.count)
            for y,x in zip(ys,xs): A[y,x]=v; n0+=1
print('ontkorreld',n0); np.save('stap3.npy',A)
