# r7b: verre (linker) vleugel tweedelig zoals het model, als vlakken (geen per-pixel-tint): buitenste ±1/3 W1
# (lichte modelcellen 132-173 langs de linkerrand en de top), midden W2, ader W3 doorlopend van top (11,13) tot voet,
# rechts van de ader W2, schaduwsikkel W3 aan de voet (rij 19-22, model donker 87-113). Rand en voelspriet blijven.
import numpy as np; from PIL import Image; from scipy import ndimage as nd
R=np.array(Image.open('../r6/langpootmug.png')); G=np.load('../r3/groepen.npy')
W1,W2,W3=10,11,2; T={'1':W1,'2':W2,'3':W3}
A=R.copy(); B=(G=='W')&(R==W2)
RIJ={9:(11,'11'),10:(11,'112'),11:(11,'1123'),12:(11,'123'),13:(11,'1232'),14:(12,'123'),15:(12,'1232'),
     16:(12,'1232'),17:(13,'1232'),18:(13,'2232'),19:(14,'23'),20:(14,'233'),21:(15,'33'),22:(15,'33')}
for y,(x0,s) in RIJ.items():
    for i,c in enumerate(s):
        assert B[y,x0+i],(y,x0+i); A[y,x0+i]=T[c]
assert ((A!=R)&~B).sum()==0
np.save('stap.npy',A)
im=Image.fromarray(A,'P'); im.putpalette(Image.open('../r6/langpootmug.png').getpalette()); im.save('langpootmug.png',transparency=0)
import shutil; shutil.copy('../r6/normal.pal','normal.pal')
f=lambda v:'.' if v==0 else '%x'%v
for y in range(6,24): print('%2d '%y+''.join(f(v) for v in A[y,9:21]))
print('vlakpixels verre vleugel',int(B.sum()),' gewijzigd t.o.v. r6',int((A!=R).sum()),' t.o.v. r7',int((A!=np.array(Image.open('../r7/langpootmug.png'))).sum()),' silhouet-diff',int(((A>0)!=(R>0)).sum()))
for k in (W1,W2,W3):
    lab,n=nd.label((A==k)&B,structure=np.ones((3,3))); print('tint',k,sorted(np.bincount(lab.ravel())[1:].tolist()))
