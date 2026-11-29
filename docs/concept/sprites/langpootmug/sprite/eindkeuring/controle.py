# Controle: silhouet-diff t.o.v. r5, kleurenaantal, tintvlakjes < 3 px (8-buren) buiten poten/ogen, diff per zone.
import sys, numpy as np; from PIL import Image; from scipy import ndimage as nd
A=np.load(sys.argv[1]); R5=np.array(Image.open('../r5/langpootmug.png')); R3=np.array(Image.open('../r3/langpootmug.png')); G=np.load('../r3/groepen.npy')
print('silhouet-diff t.o.v. r5:',int(((A>0)!=(R5>0)).sum()),' t.o.v. r3-groep W (verre vleugel):',int((((A>0)!=(R3>0))&(G=='W')).sum()))
print('kleuren incl. transparant:',len(set(A.ravel())),' pixels anders dan r5:',int((A!=R5).sum()))
uit=np.isin(G,['P','Q','F','O'])   # poten, vals oog, ogen: niet meegeteld
kl=[]
for k in sorted(set(A.ravel())-{0,1}):
    lab,n=nd.label(A==k,structure=np.ones((3,3)))
    for i in range(1,n+1):
        ys,xs=np.where(lab==i)
        if len(ys)<3 and not uit[ys,xs].all(): kl.append((int(k),[(int(x),int(y)) for y,x in zip(ys,xs)]))
print('tintvlakjes < 3 px buiten poten/ogen:',len(kl)); [print('  idx',k,p) for k,p in kl]
