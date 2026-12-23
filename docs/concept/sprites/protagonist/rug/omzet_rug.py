"""Natief rugmodel (vakken van 80x80) -> 4 frames 64x64, 15 kleuren (palet van het eigen front). Schrapt hele rijen/kolommen, hertekent niets.
Het hoofd verliest in elk frame dezelfde rijen/kolommen, zodat het niet verspringt in de worp.
gebruik (map protagonist): python3 rug/omzet_rug.py"""
import numpy as np
from PIL import Image
from scipy import ndimage as nd
G='/home/user/Pokemon-Fully-Ungrounded/graphics/trainers/back_pics/'
o=np.load('rug/m1_rug_v1_168.npy')
VAK={'stil':(3,3),'laag':(3,86),'hoog':(86,3),'los':(86,86)}   # rij, kolom van het vak
F={k:o[y:y+80,x:x+80] for k,(y,x) in VAK.items()}
pi=Image.open('af/m1_front.png'); PAL=np.array(pi.getpalette()[:48]).reshape(-1,3); used=sorted(set(np.array(pi).ravel())-{0})
def idx(f,k):
    d=((f[:,:,None]-PAL[used][None,None])**2).sum(-1); r=np.array(used)[d.argmin(-1)]
    w=f.min(2)>236; l,n=nd.label(w); rand=set(l[0])|set(l[:,0])|set(l[:,-1]); rand.discard(0)
    bg=np.isin(l,list(rand)); r[bg]=0
    for i in range(1,n+1):
        if i not in rand and (l==i).sum()>5:
            y,x=np.where(l==i); print(k,'wit vlak',i,'n',len(y),'x',x.min(),x.max(),'y',y.min(),y.max())
    return r
I={k:idx(f,k) for k,f in F.items()}
_l,_n=nd.label(I['stil']==used[-1]); _m=(_l==_l[75,53]); assert _m.sum()<30; I['stil'][_m]=0   # opening tussen romp en arm
HK={'stil':(16,22),'laag':(21,28),'hoog':(21,22),'los':(18,12)}   # linkerboven van het hoofd (40 breed, 30 hoog)
def c_(r,g,b): return int([i for i in used if tuple(PAL[i])==(r,g,b)][0])
ROOD,BRUIN,HUID2,IRIS=c_(213,82,57),c_(106,49,49),c_(230,156,123),c_(32,82,106)
for k in I:   # tussentinten van de huidlijn werden rood: naar bruin of donkere huid
    f=F[k]; m=(I[k]==ROOD)&(f[:,:,0]-f[:,:,2]<115); q=I[k]==c_(197,148,57); q[HK[k][0]:HK[k][0]+30,HK[k][1]:HK[k][1]+40]=0; m|=q   # oker hoort alleen in het haar
    d=np.stack([((f-PAL[c])**2).sum(-1) for c in (BRUIN,HUID2)]); I[k][m]=np.where(d[0]<d[1],BRUIN,HUID2)[m]
    print(k,'rood hersteld',m.sum())
_y,_x=HK['stil']; _f=F['stil'][_y:_y+30,_x:_x+40]; _e=_f[14:21,26:33]
_b=(_f[:,:,2]-_f[:,:,0]>25)&(_f.min(2)<120); _b[:14]=0; _b[21:]=0; _b[:,:26]=0   # blauwe iris = iriskleur van het front
I['stil'][_y:_y+30,_x:_x+40][_b]=IRIS; print('iris',np.argwhere(_b).tolist())
for k in ('laag','hoog','los'):   # zelfde hoofd: alleen waar het model hetzelfde is (ruis), wijkt het niet af
    y,x=HK[k]; g=F[k][y:y+30,x:x+40]; m=np.abs(g-_f).max(2)<70; m&=(I[k][y:y+30,x:x+40]>0)&(I['stil'][_y:_y+30,_x:_x+40]>0); I[k][y:y+30,x:x+40][m]=I['stil'][_y:_y+30,_x:_x+40][m]
    print(k,'hoofd afwijkend',(I[k][y:y+30,x:x+40]!=I['stil'][_y:_y+30,_x:_x+40]).sum())
def lap(a,ax):
    'verlies per kolom/rij: hoeveel pixels daar anders zijn dan beide buren'
    a=a if ax==1 else a.T; n=a.shape[1]; c=np.zeros(n)
    for x in range(n):
        l=a[:,max(x-1,0)]; r=a[:,min(x+1,n-1)]; m=a[:,x]
        c[x]=((m!=l)&(m!=r)).sum()*2+(m!=l).sum()*.3+(m!=r).sum()*.3+((m==0)!=(l==0)).sum()*.5+((m==0)!=(r==0)).sum()*.5
    return c
def kies(c,n,mag,ruimte=2):
    'n posities met het minste verlies, minstens `ruimte` uit elkaar (DP)'
    P=[i for i in range(len(c)) if mag(i)]; INF=1e9
    from functools import lru_cache
    import sys; sys.setrecursionlimit(5000)
    @lru_cache(None)
    def g(i,n):
        if n==0: return (0,())
        if i>=len(P): return (INF,())
        a=g(i+1,n); j=i+1
        while j<len(P) and P[j]-P[i]<ruimte: j+=1
        b=g(j,n-1); b=(b[0]+c[P[i]],(P[i],)+b[1])
        return min(a,b)
    r=g(0,n); assert r[0]<INF,('past niet',n); return list(r[1])
def versie(hk,hr,top,breed=64,schaal=0):
    '''hk/hr: kolommen/rijen uit het hoofd (overal dezelfde); top: rij van de pet bij stilstaan; schaal: rijen uit de romp per 10'''
    y0,x0=HK['stil']; h=I['stil'][y0:y0+30,x0:x0+40]
    kc=np.mean([lap(I[k][HK[k][0]:HK[k][0]+30,HK[k][1]:HK[k][1]+40],1) for k in I],0)
    ks=kies(kc,hk,lambda i:0<i<39 and not 27<=i<=31); rs=kies(lap(h,0),hr,lambda i:0<i<29 and not 14<=i<=20)
    uit={}
    for k in I:
        a=I[k]; y0,x0=HK[k]; x=np.where((a>0).any(0))[0]; b=x[-1]-x[0]+1
        dk=[x0+i for i in ks]; nog=max(b-hk-breed,0)
        if schaal: nog=max(nog,round((b-40)*schaal))
        if nog: dk+=kies(lap(a,1),nog,lambda i:x[0]<i<x[-1] and not x0<=i<x0+40)
        dr=[y0+i for i in rs]
        if schaal: dr+=kies(lap(a,0),round((80-y0-30)*schaal),lambda i:y0+30<=i<79)
        a=np.delete(np.delete(a,dr,0),dk,1); x=np.where((a>0).any(0))[0]
        kop=x0-sum(d<x0 for d in dk)
        uit[k]=(a,y0,x[0],x[-1],kop)
    out=[]
    for k in ('laag','hoog','los','stil'):   # gamevolgorde: frame 0,1,2 en 3 = stilstaan
        a,y0,l,r,kop=uit[k]; w=r-l+1; t=top+(y0-16)
        d={'laag':20,'hoog':18,'los':5,'stil':18}[k]   # gewenste plaats van het hoofd in het vak
        d=min(max(d,kop-l),64-(r-kop)-1); f=np.zeros((64,64),int)
        for y in range(64):
            yy=y-t+y0
            if 0<=yy<a.shape[0]:
                for q in range(l,r+1): f[y,q-kop+d]=a[yy,q]
        if t-y0+a.shape[0]<64: print('GAT onderaan',k,t-y0+a.shape[0])
        l_,n_=nd.label(f>0,np.ones((3,3)))
        for i in range(1,n_+1):
            if (l_==i).sum()<25: print(k,'los stukje weg',(l_==i).sum()); f[l_==i]=0
        assert w<=64,(k,w); out.append(f)
    return out
P=PAL.copy(); P[0]=(200,216,200)
def bewaar(fr,naam):
    im=Image.fromarray(np.vstack(fr).astype('uint8'),'P'); q=PAL.copy(); im.putpalette(q.astype('uint8').ravel().tolist()); im.save(f'rug/{naam}.png'); return im
def rgb(im):
    a=np.array(im); q=np.array(im.getpalette()).reshape(-1,3)[a].astype('uint8'); q[a==0]=(200,216,200); return q
if __name__=='__main__':
    V=[('Brendan',np.array(rgb(Image.open(G+'brendan.png')))),('May',rgb(Image.open(G+'may.png')))]
    for n,t,kw in (('a','A  Brendan-maat',dict(hk=8,hr=6,top=13,schaal=.2)),('b','B  tussenmaat',dict(hk=4,hr=3,top=11,schaal=.1)),('c','C  hoofd heel',dict(hk=0,hr=0,top=10))):
        try: V.append((t,rgb(bewaar(versie(**kw),'m1_rug_64_v1'+n))))
        except AssertionError as e: print(t,'mislukt',e)
    from PIL import ImageDraw
    S=5; W=Image.new('RGB',(90+4*64*S+30,len(V)*(64*S+8)),(230,230,230)); d=ImageDraw.Draw(W)
    for i,(t,a) in enumerate(V):
        d.text((4,i*(64*S+8)+150),t,fill=(0,0,0))
        for j,f in enumerate((3,0,1,2)):
            W.paste(Image.fromarray(a[64*f:64*f+64]).resize((64*S,64*S),0),(110+j*(64*S+3),i*(64*S+8)))
    fr=[];du=[]
    for f,t in ((3,60),(0,16),(1,6),(2,16),(0,6),(3,50)):   # sBackAnims_Hoenn, in frames van 1/60 s
        b=np.full((64,64*5+16,3),230,'uint8')
        for i,(_,a) in enumerate(V): b[:,i*68:i*68+64]=a[64*f:64*f+64]
        fr.append(Image.fromarray(b).resize((b.shape[1]*4,256),0)); du.append(round(t*1000/60/10)*10)
    fr[0].save('rug/worp_m1_v1.gif',save_all=True,append_images=fr[1:],duration=du,loop=0)
    for t,a in V[2:]: print(t,'kleuren',len(set(map(tuple,a.reshape(-1,3))))-1)
    W.save('rug/vel_m1_v1.png'); print(W.size)
