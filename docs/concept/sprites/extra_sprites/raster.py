#!/usr/bin/env python3
"""Gemini-beeld terug naar echte pixels zonder iets te hertekenen: meet het rooster (maat en begin) per as, neemt per vakje de mediaan en voegt bijna gelijke kleuren samen.
raster.lees(pad, max_kleuren) -> RGBA op ware grootte, (px,py). Wit of het lichte vakgrijs dat aan de rand vastzit wordt doorzichtig."""
import numpy as np
from PIL import Image
def as_(a,ax):
    d=np.abs(np.diff(a,axis=ax)).sum(2).sum(1-ax).astype(float);n=len(d);d=np.minimum(d,np.quantile(d,.985)*1.5+1);t=np.arange(1,n+1);L=[]
    P=np.arange(5,70,.02)
    c=np.array([(d*np.exp(2j*np.pi*t/p)).sum() for p in P])/d.sum();m=np.abs(c)
    top=m.max();k=[i for i in range(1,len(P)-1) if m[i]>.8*top and m[i]>=m[i-1] and m[i]>=m[i+1]];i=max(k,key=lambda i:P[i])
    p=P[i];o=(np.angle(c[i])/(2*np.pi)*p)%p
    return p,o,m[i]
def lees(pad,k=15,pitch=None,grijs=False):
    a=np.asarray(Image.open(pad).convert('RGB')).astype(int);px,ox,sx=as_(a,1);py,oy,sy=as_(a,0)
    if pitch: px=py=pitch
    X=np.arange(ox-px,a.shape[1],px);Y=np.arange(oy-py,a.shape[0],py);R=np.zeros((len(Y),len(X),3),int)
    for j,y in enumerate(Y):
        for i,x in enumerate(X):
            b=a[max(0,int(y+py*.3)):max(1,int(np.ceil(y+py*.7))),max(0,int(x+px*.3)):max(1,int(np.ceil(x+px*.7)))]
            R[j,i]=np.median(b.reshape(-1,3),axis=0) if b.size else 255
    bg=(R.min(-1)>240)|(grijs&((R.max(-1)-R.min(-1)<8)&(R.min(-1)>214)));vrij=np.zeros(bg.shape,bool);st=[(j,i) for j in range(bg.shape[0]) for i in range(bg.shape[1]) if bg[j,i] and (j in(0,bg.shape[0]-1) or i in(0,bg.shape[1]-1))]
    while st:
        j,i=st.pop()
        if vrij[j,i]: continue
        vrij[j,i]=1
        for v,w in((j+1,i),(j-1,i),(j,i+1),(j,i-1)):
            if 0<=v<bg.shape[0] and 0<=w<bg.shape[1] and bg[v,w] and not vrij[v,w]: st.append((v,w))
    p=R[~vrij];C=[];N=[]
    for u in p:                                              # samenvoegen: ruis van Gemini is < 14 per kleur
        q=[i for i,c in enumerate(C) if np.abs(c-u).max()<14]
        if q: i=min(q,key=lambda i:np.abs(C[i]-u).sum());C[i]=(C[i]*N[i]+u)/(N[i]+1);N[i]+=1
        else: C.append(u.astype(float));N.append(1)
    o=np.argsort(N)[::-1];C=np.array(C)[o];N=np.array(N)[o]
    while len(C)>k:                                          # minst zichtbare samenvoeging eerst
        D=((C[:,None]-C[None])**2).sum(-1)*np.minimum(N[:,None],N[None]);D[np.arange(len(C)),np.arange(len(C))]=1e18;i,j=np.unravel_index(D.argmin(),D.shape);i,j=min(i,j),max(i,j)
        C[i]=(C[i]*N[i]+C[j]*N[j])/(N[i]+N[j]);N[i]+=N[j];C=np.delete(C,j,0);N=np.delete(N,j)
    U=np.zeros(R.shape[:2]+(4,),'uint8');q=((R[:,:,None]-C)**2).sum(-1).argmin(-1);U[...,:3]=np.round(C[q]);U[...,3]=(~vrij)*255;return Image.fromarray(U),(round(px,2),round(py,2),round(sx,2),round(sy,2))
if __name__=='__main__':
    import sys
    for p in sys.argv[1:]:
        g,m=lees(p,grijs='_ow_' in p);print(p.split('/')[-1],'rooster',m,'doos',g.getbbox(),'maat',[g.getbbox()[2]-g.getbbox()[0],g.getbbox()[3]-g.getbbox()[1]])
