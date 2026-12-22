"""Gemini-model (zuiver raster) -> 64x64, 15 kleuren. Schrapt hele rijen/kolommen; hertekent niets.
gebruik: python3 omzet.py  (uit de repo-root)"""
import numpy as np, os
from PIL import Image
D='docs/concept/sprites/protagonist/'; N=80; T=(255,0,255)
def natief(p):
    a=np.array(Image.open(p).convert('RGB')).astype(int); c=a.shape[0]/N; o=np.zeros((N,N,3),int)
    for y in range(N):
        for x in range(N):
            b=a[int(y*c+3):int((y+1)*c-3),int(x*c+3):int((x+1)*c-3)].reshape(-1,3); o[y,x]=np.median(b,0)
    # achtergrond = wit dat aan de rand vastzit
    w=o.min(2)>240; bg=np.zeros((N,N),bool); st=[(y,x) for y in range(N) for x in range(N) if (y in(0,N-1) or x in(0,N-1)) and w[y,x]]
    while st:
        y,x=st.pop()
        if bg[y,x]: continue
        bg[y,x]=1
        for v,u in((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
            if 0<=v<N and 0<=u<N and w[v,u] and not bg[v,u]: st.append((v,u))
    return o,~bg
def index(o,m,n=15):
    px=o[m].astype(float); u,c=np.unique(px.round(),axis=0,return_counts=True)
    # samenvoegen: telkens de twee kleuren die het minst verlies geven
    g=[(u[i],c[i]) for i in range(len(u))]
    P=np.array([k for k,_ in g]);W=np.array([w for _,w in g],float)
    while len(P)>n:
        d=((P[:,None]-P[None])**2).sum(2)*(W[:,None]*W[None]/(W[:,None]+W[None])); np.fill_diagonal(d,1e18)
        i,j=np.unravel_index(d.argmin(),d.shape); P[i]=(P[i]*W[i]+P[j]*W[j])/(W[i]+W[j]);W[i]+=W[j];P=np.delete(P,j,0);W=np.delete(W,j)
    ix=((o[:,:,None]-P)**2).sum(3).argmin(2)+1; ix[~m]=0
    err=np.abs(o-P[ix-1])[m].max(1); return ix,P.round().astype(int),err
def schrap(ix,P,k,as_,vrij):
    """k rijen (as_=0) of kolommen weg; vrij: [(a,b)] zones die heel blijven; niet binnen 2 van elkaar."""
    A=ix if as_==0 else ix.T; C=np.vstack([[300,300,300],P]); n=len(A)
    keep=list(range(n)); weg=[]
    cost=np.array([np.abs(C[A[i]]-C[A[i+1]]).sum() if i+1<n else 1e9 for i in range(n)],float)
    for a,b in vrij: cost[a:b+1]=1e9
    for _ in range(k):
        i=int(cost.argmin()); 
        if cost[i]>=1e9: break
        weg.append(i); cost[max(0,i-2):i+3]=1e9
    A=np.delete(A,weg,0); return (A if as_==0 else A.T),sorted(weg)
def plaats(ix,onder=True):
    y,x=np.where(ix>0); f=ix[y.min():y.max()+1,x.min():x.max()+1]; h,w=f.shape
    if h>64: f=f[:64]; h=64
    assert w<=64,(w,h); o=np.zeros((64,64),int); ox=(64-w)//2; oy=64-h if onder=='rug' else (64-h)-1 if h<63 else 64-h
    o[oy:oy+h,ox:ox+w]=f; return o
def bewaar(ix,P,p):
    im=Image.fromarray(ix.astype(np.uint8),'P'); pal=[*T]+[int(v) for v in P.flatten()]; im.putpalette(pal+[0]*(768-len(pal))); im.save(p,bits=4)
def rgb(ix,P):
    return Image.fromarray(np.vstack([[255,255,255],P])[ix].astype(np.uint8))
# naam: rijen weg, kolommen weg, beschermde rijen, beschermde kolommen (in het 80-raster)
R={'v1_front':(8,6,[(6,24)],[(12,20),(31,46)]),
   'm2_front':(12,5,[(4,29)],[(38,52)]),
   'v1_rug':(0,6,[],[(38,53),(60,75)]),
   'm2_rug':(0,0,[],[])}
if __name__=='__main__':
    os.makedirs(D+'r2/uit',exist_ok=True); v=[]
    for n,(r,k,vr,vk) in R.items():
        o,m=natief(D+f'r2/{n}.png'); ix,P,err=index(o,m)
        y,x=np.where(m); Image.fromarray(np.where(m[...,None],o,255).astype(np.uint8)).save(D+f'r2/uit/{n}_natief80.png')
        a,wr=schrap(ix,P,r,0,vr+[(0,y.min()),(y.max()-1,79)]); a,wk=schrap(a,P,k,1,vk+[(0,x.min()),(x.max()-1,79)])
        f=plaats(a,'rug' if 'rug' in n else 'front'); bewaar(f,P,D+f'r2/uit/{n}.png')
        yy,xx=np.where(f>0); print(n,'natief',np.ptp(x)+1,np.ptp(y)+1,'->',np.ptp(xx)+1,np.ptp(yy)+1,'rijen',wr,'kol',wk,'kleurfout gem/max',err.mean().round(1),err.max().round(1),'kleuren',len(np.unique(f))-1)
        v+=[rgb(ix,P),rgb(f,P)]
    s=6; W=Image.new('RGB',(4*(144*s+30),80*s),'white')
    for i,im in enumerate(v): W.paste(im.resize((im.width*s,im.height*s),0),((i//2)*(144*s+30)+(80*s if i%2 else 0),0 if not i%2 else 16*s))
    W.save(D+'r2/uit/vel.png')
