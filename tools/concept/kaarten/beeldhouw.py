"""Grote gebouwen in de vorm van een Pokemon: volumes in 3D (sdf), bekeken in de kijkhoek van Emerald (schuin van boven), en
per pixel omgezet naar pixelart: vaste tinten per materiaal, textuur, slagschaduw, contour. Gebruikt door pokegebouwen.py.
Assen: x rechts, y omhoog, z naar de kijker. 1 eenheid = 1 pixel."""
import numpy as np, math
from PIL import Image
HOEK=math.radians(31); SA,CA=math.sin(HOEK),math.cos(HOEK)
L=np.array([-.52,.68,.52]); L=L/np.linalg.norm(L)
def hx(s): return [tuple(int(q[i:i+2],16)&0xF8 for i in (0,2,4)) for q in s.split()]
def V(*a): return np.array(a,float)
ln=lambda q: np.sqrt((q*q).sum(-1))
# ---- vormen: functie (N,3) -> afstand
def ell(c,r):
    c,r=V(*c),V(*r)
    def f(p): q=(p-c)/r; k=ln(q); g=ln(q/r); return np.where(k<1e-6,-r.min(),k*(k-1)/np.maximum(g,1e-6))
    return f
def doos(c,h,rd=0):
    c,h=V(*c),V(*h)-rd
    def f(p): q=np.abs(p-c)-h; return ln(np.maximum(q,0))+np.minimum(q.max(-1),0)-rd
    return f
def cil(c,r,h,rd=0,r2=None):
    """staande cilinder/kegel, c = midden van de voet"""
    c=V(*c); r2=r if r2 is None else r2
    def f(p):
        q=p-c; d=np.hypot(q[:,0],q[:,2]); t=np.clip(q[:,1]/h,0,1); R=r+(r2-r)*t; k=1/math.hypot(1,(r-r2)/h)
        a=np.stack([(d-R)*k+rd,np.abs(q[:,1]-h/2)-h/2+rd],-1); return ln(np.maximum(a,0))+np.minimum(a.max(-1),0)-rd
    return f
def rolz(c,r,h,rd=0):
    """cilinder met de as naar de kijker"""
    c=V(*c)
    def f(p): q=p-c; a=np.stack([np.hypot(q[:,0],q[:,1])-r+rd,np.abs(q[:,2])-h+rd],-1); return ln(np.maximum(a,0))+np.minimum(a.max(-1),0)-rd
    return f
def ring(c,R,r,ry=None,rz=None):
    """liggende ring"""
    c=V(*c); ry=ry or r; rz=rz or R
    def f(p): q=p-c; d=np.hypot(q[:,0],q[:,2]*R/rz)-R; return ln(np.stack([d,q[:,1]*r/ry],-1))-r
    return f
def buis(pts,rs,k=0):
    """dikte langs een lijn van punten"""
    pts=[V(*q) for q in pts]
    def f(p):
        o=None
        for (a,b),(ra,rb) in zip(zip(pts,pts[1:]),zip(rs,rs[1:])):
            ba=b-a; t=np.clip(((p-a)@ba)/(ba@ba),0,1); d=ln(p-a-t[:,None]*ba)-(ra+(rb-ra)*t); o=d if o is None else glad(o,d,k) if k else np.minimum(o,d)
        return o
    return f
def boog(f,n=14):
    """punten van een kromme, f(t) voor t 0..1"""
    return [f(i/(n-1)) for i in range(n)]
def glad(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b+(a-b)*h-k*h*(1-h)
def samen(*fs,k=0):
    def f(p):
        o=fs[0](p)
        for g in fs[1:]: o=glad(o,g(p),k) if k else np.minimum(o,g(p))
        return o
    return f
def min_(a,*bs):
    def f(p):
        o=a(p)
        for b in bs: o=np.maximum(o,-b(p))
        return o
    return f
def en(*fs): return lambda p: np.max([f(p) for f in fs],0)
def spiegel(f): return lambda p: f(np.concatenate([np.abs(p[:,:1]),p[:,1:]],1))
def draai(f,c,ax,gr):
    """draait de vorm om punt c; ax x/y/z"""
    c=V(*c); a=math.radians(-gr); s,k=math.sin(a),math.cos(a); i,j={'x':(1,2),'y':(2,0),'z':(0,1)}[ax]
    def g(p): q=p-c; o=q.copy(); o[:,i]=q[:,i]*k-q[:,j]*s; o[:,j]=q[:,i]*s+q[:,j]*k; return f(o+c)
    return g
def poort(x,b,h,z0,z1,y=0):
    """gat in de vorm van een deurboog"""
    r=b/2
    def f(p):
        q=np.abs(p[:,0]-x)-r; v=p[:,1]-(y+h-r); d=np.where(v>0,np.hypot(p[:,0]-x,v)-r,q); return np.maximum(d,np.maximum(z0-p[:,2],p[:,2]-z1))
    return f
class Deel:
    def __init__(s,f,ramp,tex=None,lijn=None,dr=(.80,.56,.30,.08),glans=None,vlak=0,schaduw=1,stil=False): s.f,s.R,s.tex,s.lijn,s.dr,s.glans,s.vlak,s.schaduw,s.stil=f,ramp,tex,lijn,dr,glans,vlak,schaduw,stil
def beeld(W,H,delen,grond=46,contour=(24,16,32),stap=110,fijn=False):
    """-> dict met kleuren (H,W,4), deelnummer, plek in 3D, licht. fijn: vloeiende tintranden, zachte slagschaduw, lichtkantjes en
    een contour in de kleur van het deel (zoals de gyms), in plaats van een bijna zwarte rand; 'rond': minder lijnen waar bolle delen in elkaar overlopen"""
    yy,xx=np.mgrid[0:H,0:W]; sx=(xx-W/2+.5).ravel(); sy=(H-grond-yy-.5).ravel()
    U=V(0,CA,-SA); D=V(0,-SA,-CA); O=sx[:,None]*V(1,0,0)+sy[:,None]*U-D*260; t=np.zeros(W*H); idn=np.full(W*H,-1); act=np.arange(W*H)
    def scene(p): A=np.stack([d.f(p) for d in delen]); i=A.argmin(0); return A[i,np.arange(len(p))],i
    for _ in range(stap):
        d,i=scene(O[act]+t[act,None]*D); raak=d<.12; idn[act[raak]]=i[raak]; t[act[~raak]]+=d[~raak]*.8; act=act[~raak]; act=act[t[act]<560]
        if not len(act): break
    hit=np.flatnonzero(idn>=0); P=O+t[:,None]*D; laag=P[:,1]<-.4; idn[laag]=-1; hit=np.flatnonzero(idn>=0)
    N=np.zeros((W*H,3)); licht=np.zeros(W*H); e=.7
    for k,d in enumerate(delen):
        m=np.flatnonzero(idn==k)
        if not len(m): continue
        q=P[m]; n=np.stack([d.f(q+e*V(*u))-d.f(q-e*V(*u)) for u in ((1,0,0),(0,1,0),(0,0,1))],-1); N[m]=n/np.maximum(ln(n),1e-6)[:,None]
    q=P[hit]; n=N[hit]; lam=np.clip(n@L,0,1)
    sch=np.ones(len(hit)); s=np.full(len(hit),3.); werp=[d for d in delen if d.schaduw]
    for _ in range(34):
        w=q+n*1.5+s[:,None]*L; d=np.min([z.f(w) for z in werp],0); sch=np.minimum(sch,np.clip(d/((.11 if fijn else .045)*s)+.35,0,1)); s+=np.clip(d,1.5,14)
    ao=np.ones(len(hit))
    for a in (4,10): ao-=.30*np.clip(1-np.min([z.f(q+n*a) for z in werp],0)/a,0,1)
    licht[hit]=(.16+.92*lam*(.38+.62*sch))*(.5+.5*ao)
    r=dict(W=W,H=H,grond=grond,id=idn.reshape(H,W),P=P.reshape(H,W,3),N=N.reshape(H,W,3),t=t.reshape(H,W),licht=licht.reshape(H,W),delen=delen,fijn=fijn)
    idm,LI=r['id'],r['licht']; img=np.zeros((H,W,4),np.uint8); tint=np.zeros((H,W),int)
    for k,d in enumerate(delen):
        m=idm==k
        if not m.any(): continue
        v=vaag(LI,m,6 if fijn else 2); T=np.zeros((H,W),int)
        for g in d.dr: T+=v<g
        T=netjes(T,m,4 if fijn else 2)
        if d.glans: T=np.where(v>d.glans,0,np.maximum(T,1)); 
        T=np.clip(T+d.vlak,0,len(d.R)-1)
        r['T']=T
        if d.tex: o=d.tex(r,m); T=np.where(m,np.clip(T+o,0,len(d.R)-1),T)
        
        if fijn and not d.stil:                                     # lichtkantje langs de rand die naar het licht wijst, donkere kant eronder
            k_=np.pad(m,1); lb=m&~(k_[:-2,1:-1]&k_[1:-1,:-2]); lb=m&(np.roll(lb,1,0)|np.roll(lb,1,1))&~lb&(LI>.45); T=np.where(lb,np.maximum(T-1,0),T)
        tint[m]=T[m]; img[m]=np.array([c+(255,) for c in d.R],np.uint8)[T[m]]
    r['tint']=tint; r['img']=img; lijnen(r,contour,fijn); return r
def vaag(v,m,n):
    """licht binnen een deel gladstrijken, zodat de tintranden schoon lopen"""
    a=np.where(m,v,0); w=m.astype(float)
    for _ in range(n):
        A=np.pad(a,1); B=np.pad(w,1); a=sum(A[1+j:A.shape[0]-1+j,1+i:A.shape[1]-1+i] for j in (-1,0,1) for i in (-1,0,1)); w_=sum(B[1+j:B.shape[0]-1+j,1+i:B.shape[1]-1+i] for j in (-1,0,1) for i in (-1,0,1)); a=np.where(m,a/np.maximum(w_,1e-6),0); w=m.astype(float)
    return a
def netjes(T,m,n=2):
    """losse pixels in de tintvlakken weg"""
    for _ in range(n):
        A=np.pad(np.where(m,T,-9),1,constant_values=-9); b=[A[:-2,1:-1],A[2:,1:-1],A[1:-1,:-2],A[1:-1,2:]]; g=sum((q==T).astype(int) for q in b); z=np.sort(np.stack(b),0)[2]; T=np.where(m&(g<=1)&(z>=0),z,T)
    return T
def lijnen(r,contour,fijn=False):
    idm,t,img=r['id'],r['t'],r['img']; H,W=idm.shape; I=np.pad(idm,1,constant_values=-1); T=np.pad(np.where(idm<0,1e4,t),1,constant_values=1e4); buiten=np.zeros((H,W),bool); binnen=np.zeros((H,W),bool)
    for j,i in ((-1,0),(1,0),(0,-1),(0,1)):
        n=I[1+j:H+1+j,1+i:W+1+i]; q=T[1+j:H+1+j,1+i:W+1+i]; buiten|=(idm>=0)&(n<0); binnen|=(idm>=0)&(n>=0)&((n!=idm)&(t-q>(.35 if fijn is True else 1.2))|(t-q>9))
    for k,d in enumerate(r['delen']):
        m=(idm==k); c=d.lijn or d.R[-1]
        if not d.stil: img[m&binnen]=c+(255,)
        img[m&buiten]=(d.lijn or (d.R[-1] if fijn else contour))+(255,)
    r['rand']=buiten|binnen
# ---- texturen: functie (r,m) -> verschil in tint
def perplaat(r,m,nr):
    """elke plaat (nummer per pixel) krijgt een eigen, egale basistint: zo lopen schaduwranden niet dwars door de platen"""
    T=r['T']; _,i=np.unique(nr[m],return_inverse=True); i=i.ravel(); g=np.bincount(i,T[m])/np.bincount(i); o=np.zeros(m.shape,int); o[m]=np.round(g[i]).astype(int)-T[m]; return o
def cellen(schaal,seed=1,rek=(1,1,1),b=1.,licht=True,plaat=False):
    """onregelmatige platen (zoutkorst, steen): naad donker, met een lichte kant eronder"""
    def f(r,m):
        q=r['P'][m]/V(*rek)/schaal; g=np.floor(q).astype(int); D=[]; H_=[]
        for a in (-1,0,1):
            for b_ in (-1,0,1):
                for c in (-1,0,1):
                    h=g+[a,b_,c]; s=np.sin(h@V(127.1,311.7,74.7)+seed)*43758.5; j=np.stack([s%1,(s*1.7)%1,(s*2.3)%1],-1); D.append(ln((h+j)-q)); H_.append(h)
        D=np.stack(D); A=np.argsort(D,0); D=np.sort(D,0); e=(D[1]-D[0])*schaal; o=np.zeros(m.shape,int); v=np.zeros(m.shape); v[m]=e; k=np.full(m.shape,99.); k[m]=e
        if plaat: w=np.stack(H_)[A[0],np.arange(len(q))]; n_=np.zeros(m.shape,int); n_[m]=(w@V(1,97,9409)).astype(int); o=perplaat(r,m,n_)
        nd=(k<b)&m; o[nd]+=1+plaat
        if licht: z=np.zeros_like(nd); z[1:]=nd[:-1]; o[z&m&~nd]+=-1
        return o
    return f
def groeven(as_,maat,dik=1.2,golf=0,licht=True,d=1):
    """evenwijdige groeven langs een as ('y' lagen, 'x' planken, 'a' rondom)"""
    def f(r,m):
        P=r['P']; a={'x':P[...,0],'y':P[...,1],'z':P[...,2]}.get(as_); 
        if as_=='a': a=np.arctan2(P[...,0],P[...,2]+1e-6)*60
        if golf: a=a+golf*np.sin(P[...,0]/7.)+golf*.6*np.sin(P[...,2]/5.+1)
        k=(a%maat); o=np.zeros(m.shape,int); o[(k<dik)&m]=d
        if licht: o[(k>=maat-dik)&m]=-1
        return o
    return f
def stenen(w,h,seed=1):
    """metselwerk rondom of op een wand"""
    def f(r,m):
        P,N=r['P'],r['N']; u=np.where(np.abs(N[...,2])>=np.abs(N[...,0]),P[...,0],P[...,2]); j=np.floor(P[...,1]/h); u=u+(j%2)*w/2; i=np.floor(u/w); a=u%w; b=P[...,1]%h; o=np.zeros(m.shape,int); muur=m&(N[...,1]<.8)
        s=(np.sin(i*12.9+j*78.2+seed)*43758)%1; o[muur&(s<.22)]=1; o[muur&((a<1)|(b<1))]=2; o[muur&(b>=h-1.3)&(a>=1)]=-1; return o
    return f
def optel(*fs):
    return lambda r,m: sum(f(r,m) for f in fs)
def doe(r,masker,kleur): r['img'][masker]=kleur+(255,)
def ergens(r,k): return r['id']==k
def krimp(m,n=1):
    for _ in range(n): A=np.pad(m,1); m=m&A[:-2,1:-1]&A[2:,1:-1]&A[1:-1,:-2]&A[1:-1,2:]
    return m
def groei(m,n=1):
    for _ in range(n): A=np.pad(m,1); m=m|A[:-2,1:-1]|A[2:,1:-1]|A[1:-1,:-2]|A[1:-1,2:]
    return m
def vlak2(r,pts):
    """veelhoek in schermpixels (x vanaf het midden, y omhoog vanaf de grond) -> masker"""
    H,W=r['H'],r['W']; yy,xx=np.mgrid[0:H,0:W]; x=xx-W/2+.5; y=H-r['grond']-yy-.5; m=np.zeros((H,W),bool); n=len(pts)
    for i in range(n):
        (a,b),(c,d)=pts[i],pts[(i+1)%n]
        if b!=d: m^=((b>y)!=(d>y))&(x<(c-a)*(y-b)/(d-b)+a)
    return m
def naar(r):
    H,W=r['H'],r['W']; yy,xx=np.mgrid[0:H,0:W]; return xx-W/2+.5,H-r['grond']-yy-.5
def scherm(x,y,z): return x,y*CA-z*SA
def sprite(r,x,y,rijen,pal):
    """pixelplaatje, linksboven op (x,y) in schermpixels vanaf midden/grond"""
    H,W=r['H'],r['W']; X=int(W/2+x); Y=int(H-r['grond']-y)
    for j,rij in enumerate(rijen):
        for i,q in enumerate(rij):
            if q in pal and 0<=Y+j<H and 0<=X+i<W: r['img'][Y+j,X+i]=pal[q]+(255,)
