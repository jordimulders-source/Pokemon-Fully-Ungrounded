import numpy as np
from PIL import Image
D='docs/concept/sprites/protagonist/r2/overworld/'
for n in('v1','m2','v1b','m2b','v1c'):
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
# m2c: twee keer zo fijn getekend (10,5 beeldpixel per pixel): eerst natief, dan per stand 2x2 naar 1 (meerderheid, bij gelijk de donkerste)
a=np.array(Image.open(D+'m2c_gemini.png').convert('RGB')).astype(int); p=10.5
g=np.array([[np.median(a[int(y*p+3):int(y*p+8),int(x*p+3):int(x*p+8)].reshape(-1,3),0) for x in range(int(a.shape[1]/p))] for y in range(int(a.shape[0]/p))])
m=g.min(2)<236; r=np.where(m.any(1))[0]; c=np.where(m.any(0))[0]; grp=np.split(c,np.where(np.diff(c)>1)[0]+1); uit=[]
print('m2c fijn: rijen',len(r),'breedtes',[len(q) for q in grp])
for q in grp:
    f=g[r[0]:r[-1]+1,q[0]:q[-1]+1]; f=np.pad(f,((0,len(f)%2),(0,f.shape[1]%2),(0,0)),constant_values=255); H,W=f.shape[0]//2,f.shape[1]//2; o=np.full((H,20,3),255.)
    for y in range(H):
        for x in range(W):
            b=f[y*2:y*2+2,x*2:x*2+2].reshape(-1,3); v=b[b.min(1)<236]
            if len(v)<2: continue
            n=[(np.abs(v-k).sum(1)<40).sum() for k in v]; o[y,x]=min((k for k,z in zip(v,n) if z==max(n)),key=lambda k:k.sum())
    uit.append(o)
np.save(D+'m2c_natief.npy',np.array(uit))
