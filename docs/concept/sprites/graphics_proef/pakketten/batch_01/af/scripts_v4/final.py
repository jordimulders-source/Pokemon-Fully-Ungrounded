import numpy as np; from PIL import Image; from scipy import ndimage
S='/tmp/claude-0/-home-user-Pokemon-Fully-Ungrounded/baa723ca-9a59-57cb-a7fa-8bc38c6c4272/scratchpad/v4'; SP='../../../../'
FR={'cholucha':'llamauler_lijn/fase3/af/cholucha.png','nocticue':'nocticue/af/nocticue.png'}
SRC={'cholucha':S+'/chol_o2.npy','nocticue':S+'/noc_idx.npy'}
CUT={'cholucha':47,'nocticue':60}
out={}
for s,f in FR.items():
    pal=Image.open(SP+f).getpalette()[:48]; L=[sum(pal[3*i:3*i+3])/3 for i in range(16)]
    a=np.load(SRC[s]).copy()
    if s=='nocticue': a[a==12]=0   # ingesloten wit binnen de open spiraal = achtergrond
    a[CUT[s]:]=0
    ys,xs=np.where(a>0); o=np.zeros((64,64),int)
    dy=63-ys.max(); dx=(64-(xs.max()-xs.min()+1))//2-xs.min(); o[ys+dy,xs+dx]=a[ys,xs]
    base=o.copy(); c=o.copy(); los=0
    for y in range(1,63):
        for x in range(1,63):
            v=c[y,x]
            if v==0 or L[v]<70: continue   # lijnen/vlecht/donker nooit wegpoetsen
            nb=[c[y-1,x],c[y+1,x],c[y,x-1],c[y,x+1]]
            if v not in nb and 0 not in nb:
                m=max(set(nb),key=nb.count)
                if nb.count(m)>=3 and abs(L[v]-L[m])<45: o[y,x]=m; los+=1
    lab,n=ndimage.label(o>0,np.ones((3,3))); sz=ndimage.sum(o>0,lab,range(1,n+1)); comp=0
    for k in range(n):
        if sz[k]<6: o[lab==k+1]=0; comp+=int(sz[k])
    edge=[(x,y,int(o[y,x])) for y in range(63) for x in range(1,63) if o[y,x] and L[o[y,x]]>110 and 0 in (o[y-1,x],o[y+1,x],o[y,x-1],o[y,x+1]) if y>0]
    print(s,'dx',dx,'dy',dy,'ruis',los,'comp',comp,'diff',int((o!=base).sum()),'kleuren',len(set(np.unique(o))-{0}),'lichte rand',edge)
    np.save(S+'/fin_%s.npy'%s,o); out[s]=(o,pal)
