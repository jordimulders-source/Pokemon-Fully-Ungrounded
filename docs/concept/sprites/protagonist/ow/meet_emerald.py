"""Zijn de negen overworlds anders dan Emerald? Meet elke stilstaande pose tegen alle 16x32-mensen (144 breed) en maakt een vel met alles door elkaar. Uit de repo-root."""
import numpy as np, glob, os
from PIL import Image
B='docs/concept/sprites/protagonist/'; G='graphics/object_events/pics/people/'; BG=(136,192,112)
EIGEN={'hiker','fisherman','gaucho','fisherman_frlg'}
def meet(p):
    i=Image.open(p); a=np.array(i)[:,:48]; q=np.array((i.getpalette()+[0]*768)[:768]).reshape(-1,3).astype(float); Y=q@[.299,.587,.114]; R=[]
    los=n=kl=0; con=[]; onder=[]
    for f in range(3):
        x=a[:,f*16:f*16+16]; m=x>0; z=np.pad(x,1); b=[z[:-2,1:-1],z[2:,1:-1],z[1:-1,:-2],z[1:-1,2:]]
        g=sum((k==x) for k in b); los+=((g==0)&m).sum(); n+=m.sum(); kl+=len(np.unique(x[m]))
        con+=[abs(Y[x]-Y[k])[m&(k>0)].mean() for k in b]
        l=(g==0)&m; l[:22]=0; onder.append(l.sum()/max(m[22:].sum(),1))
    y=Y[a[a>0]]; e=q[a[a>0]]
    return [100*los/n,100*np.mean(onder),kl/3,y.std(),np.mean(con),100*(y<45).mean(),(e.max(1)-e.min(1)).mean()]
NM=['losse px %','los lijf %','kleuren/pose','spreiding','randcontrast','donker %','verzadiging']
E={}
for p in sorted(glob.glob(G+'*.png')+[G+'brendan/walking.png',G+'may/walking.png']):
    i=Image.open(p)
    if i.mode=='P' and i.size[1]==32 and i.size[0]>=144 and os.path.basename(p)[:-4] not in EIGEN: E[p]=meet(p)
M=np.array(list(E.values())); lo,me,hi=np.percentile(M,[10,50,90],0)
print(len(E),'Emerald/FRLG'); print('%-14s'%''+' '.join('%-13s'%x for x in NM)); print('%-14s'%'p10-p90'+' '.join('%-13s'%('%.0f-%.0f (%.0f)'%(a,c,b)) for a,b,c in zip(lo,me,hi)))
N=dict(m1='Blonde man',m2='Sombrero',m3='Gele muts',m4='Vissershoedje',v1='Blonde vrouw',v2='Rugzak',v3='Vlechten',v4='Baret',alien='Alien')
for k,n in N.items():
    v=meet(B+f'af/{k}_overworld.png'); print('%-14s'%n+' '.join('%-13s'%('%.0f%s'%(x,'' if a<=x<=c else ' <<' if x<a else ' >>')) for x,a,c in zip(v,lo,hi)))
def off(p): x=Image.open(p); a=np.array(x)[:,:16]; c=np.array(x.convert('RGB'))[:,:16]; c[a==0]=BG; return c
rng=np.random.default_rng(4); keus=[G+n for n in ('brendan/walking.png','may/walking.png','lass.png','school_kid_m.png','bug_catcher.png','rocket_f.png','beauty.png','youngster.png','boy_3.png')]
A=[off(p) for p in keus if os.path.exists(p)]+[off(B+f'af/{k}_overworld.png') for k in N]; o=rng.permutation(len(A)); s=8
W=Image.new('RGB',(9*18*s,2*26*s),BG)
for j,k in enumerate(o): W.paste(Image.fromarray(A[k][8:32]).resize((16*s,24*s),0),(j%9*18*s+8,j//9*26*s+8))
W.save(B+'ow/door_elkaar.png')
