"""Gebouwen als echt volume in de kijkhoek van Emerald. Een vorm is een functie f(x,y,z)<0 = binnen: x opzij, y naar voren, z omhoog.
Op het scherm valt een punt op (x, y-z): je ziet dus altijd bovenkant én voorkant, en de verhouding klopt overal.
Ronde vormen in de diepte platter maken (ry = ±0,5 rx), anders worden ze in deze hoek langgerekt.
Stoffen geven per punt een toonverschuiving (en eventueel een andere kleurreeks); licht en slagschaduw komen uit de vorm zelf."""
import numpy as np
from sielo import C
L=np.array([-.45,.45,.77])
# ---- vormen
def doos(x0,x1,y0,y1,z0,z1): return lambda x,y,z:np.maximum.reduce(np.broadcast_arrays(x0-x,x-x1,y0-y,y-y1,z0-z,z-z1))
def cil(cx,cy,rx,ry,z0,z1): return lambda x,y,z:np.maximum.reduce(np.broadcast_arrays((np.hypot((x-cx)/rx,(y-cy)/ry)-1)*min(rx,ry),z0-z,z-z1))
def bol(cx,cy,cz,rx,ry,rz): return lambda x,y,z:(np.sqrt(((x-cx)/rx)**2+((y-cy)/ry)**2+((z-cz)/rz)**2)-1)*min(rx,ry,rz)
def draai(cx,cy,r,z0,z1,plat=.55): return lambda x,y,z:np.maximum.reduce(np.broadcast_arrays((np.hypot(x-cx,(y-cy)/plat)-r(z))*plat,z0-z,z-z1))
def min_(a,*b): return lambda x,y,z:np.maximum.reduce([a(x,y,z)]+[-q(x,y,z) for q in b])
def plus(*b): return lambda x,y,z:np.minimum.reduce(np.broadcast_arrays(*[q(x,y,z) for q in b]))
def zadel_y(cx,hw,y0,y1,z0,zt):
    """zadeldak met de nok naar achteren (topgevel naar voren)"""
    k=(zt-z0)/hw; n=np.hypot(k,1); return lambda x,y,z:np.maximum.reduce(np.broadcast_arrays((z-zt+abs(x-cx)*k)/n,y0-y,y-y1,z0-z))
def schilddak(x0,x1,y0,y1,z0,zt,ins):
    """dak met de nok opzij en schuine zijkanten"""
    ym=(y0+y1)/2; k=(zt-z0)/(y1-ym); n=np.hypot(k,1); m=(zt-z0)/max(ins,.01); o=np.hypot(m,1)
    return lambda x,y,z:np.maximum.reduce(np.broadcast_arrays((z-zt+abs(y-ym)*k)/n,(z-z0-(x-x0)*m)/o,(z-z0-(x1-x)*m)/o,z0-z))
def punt(cx,cy,r,h,sch=0,z0=0,plat=.6,top=1.7):
    """zeskantig kristal met een spitse top, eventueel schuin"""
    def f(x,y,z):
        X=x-cx-sch*(z-z0)/h; Y=(y-cy)/plat; d=np.maximum(np.abs(X),np.abs(X)*.5+np.abs(Y)*.87); q=z-z0
        return np.maximum(np.maximum(d-r,(d-(h-q)/top)*.6),-q)
    return f
# ---- toneel
class Toneel:
    def __init__(s,W,H,Z=170):
        s.W,s.H,s.Z=W,H,Z; s.z=np.full((H,W),-1e9); s.id=np.full((H,W),-1); s.d=[]
    def zet(s,f,stof,R,x=None,z=None,schaduw=True):
        """vorm f met stof(q)->toonverschuiving of (verschuiving, reeksen, keuze); x en z begrenzen het zoekgebied"""
        x0,x1=x or (0,s.W); x0,x1=max(0,int(x0)),min(s.W,int(x1)+1); z0,z1=z or (0,s.Z); zz=np.arange(int(z1),int(z0)-1,-1)+.5
        X=(np.arange(x0,x1)+.5)[None,:,None]; Zz=zz[None,None,:]; Y=np.arange(s.H)[:,None,None]+.5+Zz
        i=np.broadcast_to(f(X,Y,Zz)<0,(s.H,x1-x0,len(zz))); h=i.any(2); hz=np.where(h,zz[i.argmax(2)],-1e9); n=len(s.d); s.d.append((f,stof,R,schaduw))
        g=hz>s.z[:,x0:x1]; s.z[:,x0:x1][g]=hz[g]; s.id[:,x0:x1][g]=n
    def teken(s,rand=3,slag=60):
        c=C(s.W,s.H); yy,xx=np.nonzero(s.id>=0); z=s.z[yy,xx]; x=xx+.5; y=yy+.5+z; id_=s.id[yy,xx]; N=np.zeros((len(x),3))
        for k,(f,_,_,_) in enumerate(s.d):
            m=id_==k; a=(x[m],y[m],z[m]); e=.6
            if m.any():
                g=np.stack([f(*[q+e*(i==j) for j,q in enumerate(a)])-f(*[q-e*(i==j) for j,q in enumerate(a)]) for i in range(3)],1); N[m]=g/np.maximum(1e-6,np.linalg.norm(g,axis=1,keepdims=True))
        sch=np.zeros(len(x),bool)                               # slagschaduw: stap voor stap naar het licht toe
        for f,_,_,w in s.d:
            if not w: continue
            for t in range(4,slag,3):
                r=~sch
                if r.any(): sch[np.nonzero(r)[0][f(x[r]+L[0]*t+N[r,0]*1.5,y[r]+L[1]*t+N[r,1]*1.5,z[r]+L[2]*t+N[r,2]*1.5)<-.3]]=True
        l=N@L; s.kl=np.zeros((s.H,s.W,3),np.uint8); s.donker=s.kl.copy()
        for k,(f,stof,R,_) in enumerate(s.d):
            m=id_==k
            if not m.any(): continue
            class q: pass
            q.x,q.y,q.z=x[m],y[m],z[m]; q.nx,q.ny,q.nz=N[m].T; q.sch=sch[m]; o=stof(q) if stof else 0; d,RR,w=o if isinstance(o,tuple) else (o,[R],np.zeros(m.sum(),int))
            t=np.clip(np.floor(2.35-2.2*l[m]+(sch[m]&(l[m]>0))*1.0+d),0,4).astype(int); t=np.where((np.asarray(d)<2.5)&(t==4),3,t); P=np.array([[tuple(v)[:3] for v in r_] for r_ in RR]); s.kl[yy[m],xx[m]]=P[w,t]; s.donker[yy[m],xx[m]]=np.array(tuple(R[4])[:3])
        z_=s.z; id2=s.id; r=np.zeros((s.H,s.W),bool)             # lijn waar iets dichterbij ervoor staat
        for dy,dx in ((1,0),(-1,0),(0,1),(0,-1)):
            b=np.roll(np.roll(z_,-dy,0),-dx,1); r|=(b-z_>rand)&(id2>=0)
        s.kl[r]=s.donker[r]; c.a[...,:3]=s.kl; c.a[...,3]=np.where(id2>=0,255,0); c.a[c.a[...,3]==0]=0
        return c
def kabel(P,r):
    """ronde buis langs punten [(x,y,z[,straal])]; ook voor wortels, hoorns en poten. Geeft (vorm, x-bereik, z-bereik)."""
    P=[tuple(p) if len(p)==4 else (*p,r) for p in P]
    def f(x,y,z):
        o=1e9
        for a,b in zip(P,P[1:]):
            A,B=np.array(a[:3],float),np.array(b[:3],float); d=B-A; t=np.clip(((x-A[0])*d[0]+(y-A[1])*d[1]+(z-A[2])*d[2])/(d@d),0,1); o=np.minimum(o,np.sqrt((x-A[0]-t*d[0])**2+(y-A[1]-t*d[1])**2+(z-A[2]-t*d[2])**2)-(a[3]+t*(b[3]-a[3])))
        return np.maximum(o,-z)
    m=max(p[3] for p in P)+1; X=[p[0] for p in P]; Z=[p[2] for p in P]; return f,(min(X)-m,max(X)+m),(max(0,min(Z)-m),max(Z)+m)
