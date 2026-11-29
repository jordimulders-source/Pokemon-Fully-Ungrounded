# r7: alleen de verre (linker) vleugel binnenin (vlakpixels W2 van r6; rand en voelspriet blijven).
# Uit de modelhelderheid (uniform verkleind model ../r4/m_lum.npy, gemeten per pixel):
#  - lichtere binnenrand als gebogen band W1 langs de linkerrand, waar het model >= 136 is (x11 rij 10-13: 138-147,
#    top (9,12): 173, x12 rij 14-16: 132-147);
#  - ader W3 als 1-px lijn op de donkere modelcellen (12,13): 100, (13,13): 99, verder schuin omlaag naar de voet
#    (17,14): 107, (18,15);
#  - de rest W2 (basis; model 106-130), richting voet en rand donkerder door de bestaande W3-selout.
import numpy as np; from PIL import Image
R=np.array(Image.open('../r6/langpootmug.png')); G=np.load('../r3/groepen.npy')
W1,W2,W3=10,11,2
A=R.copy()
B=np.zeros((64,64),bool)
for y,x in zip(*np.where(G=='W')):
    if R[y,x]==W2: B[y,x]=True
LICHT=[(9,11),(9,12),(10,11),(10,12),(11,11),(12,11),(13,11),(14,12),(15,12),(16,12)]
ADER=[(12,13),(13,13),(14,13),(15,14),(16,14),(17,14),(18,15)]
for p in LICHT:
    assert B[p], p; A[p]=W1
for p in ADER:
    assert B[p], p; A[p]=W3
np.save('stap.npy',A)
im=Image.fromarray(A,'P'); im.putpalette(Image.open('../r6/langpootmug.png').getpalette()); im.save('langpootmug.png',transparency=0)
import shutil; shutil.copy('../r6/normal.pal','normal.pal')
f=lambda v:'.' if v==0 else '%x'%v
for y in range(6,24): print('%2d '%y+''.join(f(v) for v in A[y,9:21]))
print('gewijzigd',int((A!=R).sum()),' buiten de vlakpixels van de verre vleugel',int(((A!=R)&~B).sum()),' silhouet-diff',int(((A>0)!=(R>0)).sum()))
from scipy import ndimage as nd
for k in (W1,W2,W3):
    lab,n=nd.label((A==k)&B,structure=np.ones((3,3)))
    print('tint',k,'vlakjes',sorted(np.bincount(lab.ravel())[1:].tolist()))
