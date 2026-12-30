# Modelhelderheid per spritepixel: sprite (y,x) -> natieve 2x2-cellen (kaart.s2n(y+9,x)) -> modelpixels (kern van de cel).
# Uit: modellum.npy (gem. luminantie, -1 = geen model), modelrgb.npy.
import numpy as np; from PIL import Image
import kaart as K
a=np.asarray(Image.open('../../model/model.png').convert('RGB')).astype(float)
bg=np.abs(a-255).sum(2)<30
P=1408/240; H,W=131,240
occ=np.zeros((H,W),bool)
for j in range(H):
    for i in range(W):
        y0,y1=int(np.ceil(j*P-0.5+1)),int(np.floor((j+1)*P-0.5-1)); x0,x1=int(np.ceil(i*P-0.5+1)),int(np.floor((i+1)*P-0.5-1))
        b=bg[max(y0,0):y1+1,max(x0,0):x1+1]
        occ[j,i]=(~b).sum()*2>b.size
ys,xs=np.where(occ); OY,OX=ys.min(),xs.min(); print('offset',OY,OX)
lum=a@[.299,.587,.114]
L=np.full((64,64),-1.0); C=np.zeros((64,64,3))
for y in range(64):
    for x in range(64):
        vs=[];cs=[]
        for r,c in K.s2n(y+9,x):
            j,i=r+OY,c+OX
            y0,y1=int(np.ceil(j*P-0.5+1)),int(np.floor((j+1)*P-0.5-1)); x0,x1=int(np.ceil(i*P-0.5+1)),int(np.floor((i+1)*P-0.5-1))
            if j<0 or i<0: continue
            m=~bg[y0:y1+1,x0:x1+1]
            vs+=list(lum[y0:y1+1,x0:x1+1][m]); cs+=list(a[y0:y1+1,x0:x1+1][m])
        if vs: L[y,x]=np.mean(vs); C[y,x]=np.mean(cs,0)
np.save('modellum.npy',L); np.save('modelrgb.npy',C)
S=np.array(Image.open('../r2/langpootmug.png'))
print('sprite px zonder model',((S>0)&(L<0)).sum())
for y in range(7,56): print('%2d '%y+''.join(' ' if L[y,x]<0 else str(min(9,int(L[y,x]/26))) for x in range(8,56)))
