# tintvlakjes < 3 px (4-buren, zelfde index), zonder zwart/oog/vals oog
import numpy as np; from PIL import Image; from scipy import ndimage as nd
A=np.array(Image.open('langpootmug.png')); G=np.load('groepen.npy')
for k in range(2,16):
    lab,n=nd.label(A==k,structure=np.ones((3,3)))
    for i in range(1,n+1):
        ys,xs=np.where(lab==i)
        if len(ys)<3 and not all(G[y,x] in 'OF' for y,x in zip(ys,xs)): print(k,len(ys),list(zip(ys.tolist(),xs.tolist())),set(G[y,x] for y,x in zip(ys,xs)))
