import numpy as np
from PIL import Image
D='docs/concept/sprites/protagonist/r2/overworld/'
for n in('v1','m2','v1b','m2b'):
    a=np.array(Image.open(D+n+'_gemini.png').convert('RGB')).astype(int); r=[]
    for ax in(1,0):
        d=np.abs(np.diff(a,axis=ax)).sum(2).sum(1-ax).astype(float);d-=d.mean();t=np.arange(len(d))
        ps=np.arange(15,25,.01);s=np.array([abs((d*np.exp(2j*np.pi*t/p)).sum())/np.abs(d).sum() for p in ps]);k=s.argmax()
        z=(d*np.exp(2j*np.pi*t/ps[k])).sum(); ph=(np.angle(z)/(2*np.pi)*ps[k]+1)%ps[k]; r.append((ps[k],s[k],ph))
    print(n,a.shape,[tuple(round(float(q),2) for q in x) for x in r])
    px,_,ox=r[0];py,_,oy=r[1]
    X=np.arange(ox+px/2,a.shape[1],px).astype(int);Y=np.arange(oy+py/2,a.shape[0],py).astype(int)
    g=np.array([[np.median(a[y-4:y+5,x-4:x+5].reshape(-1,3),0) for x in X] for y in Y])
    m=g.min(2)<240; cols=np.where(m.any(0))[0]; grp=np.split(cols,np.where(np.diff(cols)>1)[0]+1)
    rows=np.where(m.any(1))[0]; print('rijen',rows.min(),rows.max(),len(rows),'breedtes',[len(q) for q in grp])
    np.save(f'docs/concept/sprites/protagonist/r2/overworld/{n}_natief.npy',np.array([np.pad(g[rows.min():rows.max()+1,q[0]:q[-1]+1],((0,0),(0,20-len(q)),(0,0)),constant_values=255) for q in grp]))
