# Stap 3b: per spritecel (zelfde cellen als verklein.py 0 0) de fractie van elke groep en de gemiddelde modelhelderheid
# van die groep in de cel -> frac.npy (5,64,64) en glum.npy (5,64,64), volgorde Z P R O Y. Meting, geen beeld.
import numpy as np
G=np.load('mgrp.npy'); L=np.load('mlab.npy'); PAL=np.load('natief_pal.npy'); LUMP=PAL@np.array([.299,.587,.114])
lum=np.where(L>=0,LUMP[np.maximum(L,0)],255.)
M=G!='.'; ys,xs=np.where(M); X0,X1,Y0,Y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
S=(X1-X0)/54.0; nh=int(np.ceil((Y1-Y0)/S)); ox=X0; oy=Y1-nh*S
F=np.zeros((5,64,64)); GL=np.zeros((5,64,64))
for j in range(nh):
    for i in range(54):
        a0,a1=int(round(oy+j*S)),int(round(oy+(j+1)*S)); b0,b1=int(round(ox+i*S)),int(round(ox+(i+1)*S))
        g=G[max(a0,0):a1,b0:b1]; l=lum[max(a0,0):a1,b0:b1]
        for n,k in enumerate('ZPROY'):
            m=g==k; F[n,62-nh+1+j,5+i]=m.mean()
            if m.any(): GL[n,62-nh+1+j,5+i]=l[m].mean()
np.save('frac.npy',F); np.save('glum.npy',GL)
