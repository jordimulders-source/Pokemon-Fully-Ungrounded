# toon elke scherf apart als tekstraster (ek3) met run-analyse van de randen
import sys,numpy as np
a=np.load('ek3.npy'); SH=np.load('scherf_lab.npy')
for i in sorted(set(SH[SH>0].tolist())):
    m=(SH==i)&(a>0); ys,xs=np.where(m)
    print('== scherf',i,'px',m.sum(),'y',ys.min(),ys.max(),'x',xs.min(),xs.max())
    for y in range(ys.min(),ys.max()+1):
        print('%2d '%y+''.join(('%x'%a[y,x]) if m[y,x] else '.' for x in range(xs.min(),xs.max()+1)))
    # randen: per kolom (vlak) of per rij (steil)
    if xs.max()-xs.min()>=ys.max()-ys.min():
        top=[ys[xs==x].min() for x in range(xs.min(),xs.max()+1)]; bot=[ys[xs==x].max() for x in range(xs.min(),xs.max()+1)]
        print('  boven',top); print('  onder',bot)
    else:
        l=[xs[ys==y].min() for y in range(ys.min(),ys.max()+1)]; r=[xs[ys==y].max() for y in range(ys.min(),ys.max()+1)]
        print('  links',l); print('  rechts',r)
