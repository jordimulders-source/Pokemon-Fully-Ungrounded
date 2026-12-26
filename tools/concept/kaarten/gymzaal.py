"""Binnenkant van een gym met tegels die tijdens het spel van stand wisselen.
Een zaal wordt in meerdere standen onder elkaar getekend en in één keer omgezet naar tegels (gba.py). De kaart zelf gebruikt stand 0; de andere standen
leveren alleen de metatile-nummers op voor `setmetatile`. Elke wisselende cel hoort bij een groep (bijv. één stop): zie `Zaal.eigenaar`.
Uitvoer in <uit>/: tegels, paletten, metatiles, map + zaal.json (W, H, dicht, warps, wissels per groep en stand). Voorbeeld: zandloper.py. In de ROM: tools/grounded/maptools/gymzalen.py."""
import json
from gyms import *
import gba
from spel import MBN
def gelijk(G,B,tab):
    """kleuren die in deze zaal bewust één tint zijn: {'van':'naar'}"""
    for A in (G,B):
        k=((A[...,0]&0xF8).astype(int)<<16)|((A[...,1]&0xF8).astype(int)<<8)|A[...,2]&0xF8
        for v,n in tab.items(): A[(k==int(v,16))&(A[...,3]>0),:3]=[int(n[i:i+2],16) for i in (0,2,4)]
def _inpakken(S,n,keer):
    """hoeveel paletten van 15 zijn er nodig als elke tegel al zijn kleuren exact houdt (S: kleurverzamelingen)"""
    r=random.Random(1); top=[s for s in S if not any(s<q for q in S)]; top.sort(key=lambda s:(-len(s),sorted(s))); beste=99
    for k in range(keer):
        b=[]
        for s in (sorted(top,key=lambda s:-len(s)+r.random()*8) if k else top):
            m=min((q for q in b if len(q|s)<=15),key=lambda q:len(q|s)-len(q)+r.random()*.5,default=None)
            if m is None: b.append(set(s))
            else: m|=s
            if len(b)>=beste: break
        beste=min(beste,len(b))
        if beste<=n: break
    return beste
def _ver(K):
    """afstand tussen kleuren: licht zoals gba.W3, plus tint (crème naar roze valt meer op dan crème naar lichter crème)"""
    F=np.asarray(K,float); V=np.concatenate([F*gba.W3,(F[:,:1]-F[:,1:2])*.55,(F[:,1:2]-F[:,2:])*.42],1); D=np.sqrt(((V[:,None]-V[None])**2).sum(-1)); l=F@np.array([.30,.59,.11])<66
    return np.where(l[:,None]&l[None],D*.75,D)                     # donkere randen lijken op elkaar, welke tint ze ook hebben
def kleuren_delen(G,B,naam,grens=14,n=gba.MAXP,keer=60,beurten=200000,log=print):
    """Bijna gelijke tinten van verschillende reeksen (alle donkere randen, hout/klei, kalk/zout) worden overal één tint, het goedkoopste paar eerst, tot elke tegel zonder verlies in een palet past
    of het volgende paar verder dan `grens` uit elkaar ligt; dan zoekt palet_zoeken() de indeling met de minste zichtbare sprongen. Tinten die samen in één tegel staan (schaduwtrappen) blijven het langst apart. Past G en B zelf aan."""
    G[...,:3]&=0xF8; B[...,:3]&=0xF8; B[B[...,3]==0]=0; h,w=G.shape[0]//8,G.shape[1]//8; vol=(B[...,3]>0).reshape(h,8,w,8).all((1,3)); G[np.kron(vol,np.ones((8,8),bool))]=(0,0,0,255)
    code=lambda A:(A[...,0].astype(int)<<16)|(A[...,1].astype(int)<<8)|A[...,2]; cg,cb=code(G),np.where(B[...,3]>0,code(B),-1); alle=np.concatenate([cg.ravel(),cb.ravel()]); u,c=np.unique(alle[alle>=0],return_counts=True); nr={int(v):i for i,v in enumerate(u)}; m=len(u); zijn=np.arange(m)
    S=set()
    for A in (cg,cb):
        T=np.unique(A.reshape(h,8,w,8).transpose(0,2,1,3).reshape(-1,64),axis=0); S|={frozenset(nr[int(v)] for v in np.unique(t) if v>=0) for t in T}
    S.discard(frozenset()); F=np.stack([u>>16,u>>8&255,u&255],1).astype(float); D=_ver(F)**2; samen=np.zeros((m,m)); leef=np.ones(m,bool); g=c.astype(float)**.5
    for s in S: q=sorted(s); samen[np.ix_(q,q)]+=1
    K=D*(1+4*samen/np.maximum(1,np.minimum.outer(np.diag(samen),np.diag(samen)))); np.fill_diagonal(K,np.inf); k=0; ergste=0
    while True:
        if k%2==0 or m-k<60:
            p=_inpakken({frozenset(int(zijn[i]) for i in s) for s in S},n,keer)
            if p<=n: break
        Q=K*np.minimum.outer(g,g)**.5; Q[~leef]=np.inf; Q[:,~leef]=np.inf; Q[D>grens**2]=np.inf; 
        if not np.isfinite(Q.min()): break
        i,j=np.unravel_index(Q.argmin(),Q.shape); i,j=(i,j) if g[i]>=g[j] else (j,i); ergste=max(ergste,D[i,j]**.5); leef[j]=False; zijn[zijn==j]=i; g[i]+=g[j]; k+=1
    for A,cd in ((G,cg),(B,cb)):
        z=cd>=0; v=u[zijn[np.searchsorted(u,cd[z])]]; A[z,0],A[z,1],A[z,2]=v>>16,v>>8&255,v&255
    if p>n: gba.KLAARPAL[naam]=palet_zoeken(G,B,n,beurten,log)
    log(f'  kleuren gedeeld: {m} -> {m-k}, grootste sprong {ergste:.0f}, paletten zonder verlies {p}'); s_={f'{int(u[i]):06x}>{int(u[zijn[i]]):06x}' for i in range(m) if zijn[i]!=i}; return s_
def palet_zoeken(G,B,n,beurten,log=print,keren=None,heet=.03,zaad=3):
    """n rijtjes van 15 kleuren waarbij zo min mogelijk pixels zichtbaar verspringen: kleine sprongen tellen licht, grote zwaar. Vaste loting, dus elke bouw geeft hetzelfde."""
    h,w=G.shape[0]//8,G.shape[1]//8; tel={}
    for A in (G,B):
        for t in A.reshape(h,8,w,8,4).transpose(0,2,1,3,4).reshape(-1,8,8,4):
            if t[...,3].any(): k=t.tobytes(); tel[k]=tel.get(k,0)+1
    T=[np.frombuffer(k,np.uint8).reshape(8,8,4) for k in tel]; cnt=np.array(list(tel.values())) if keren is None else keren; P0,_=gba.paletten(T,cnt,n,log=lambda *a:0); L=[np.unique(t[t[...,3]>0][:,:3],axis=0,return_counts=True) for t in T]
    K=np.unique(np.concatenate([u for u,_ in L]+[p for p in P0]),axis=0); m=len(K); nr={tuple(k):i for i,k in enumerate(K.tolist())}; H=np.zeros((len(T),m),np.float32)
    for i,(u,k) in enumerate(L): H[i,[nr[tuple(q)] for q in u.tolist()]]=np.minimum(k,14)
    H*=(np.minimum(cnt,8)**.5)[:,None]; d=_ver(K); D=((d/10)**2*np.where(d>18,4,1)+(d>24)*60).astype(np.float32)
    P=[[nr[tuple(q)] for q in p.tolist()] for p in P0]; r=random.Random(zaad)
    for p in P:
        while len(p)<15: c=r.randrange(m); c in p or p.append(c)
    kost=lambda q:H@D[:,q].min(1); E=np.stack([kost(p) for p in P],1); nu=begin=float(E.min(1).sum()); beste=(nu,[list(p) for p in P]); warm0=begin*heet; alles=np.arange(m)
    for b in range(beurten):
        warm=warm0*max(0,1-b/beurten*1.15)**2; a=E.argmin(1); e=E[np.arange(len(a)),a]
        if r.random()<.7: t=r.choices(range(len(a)),e+1e-6)[0]; i=int(a[t]) if r.random()<.7 else r.randrange(n); mis=[c for c in np.flatnonzero(H[t]).tolist() if c not in P[i]]; c=r.choice(mis) if mis else r.randrange(m)
        else: i=r.randrange(n); c=r.randrange(m)
        if c in P[i]: continue
        X=D[:,P[i]]; o=X.argsort(1,kind='stable'); e1=X[alles,o[:,0]]; M=np.repeat(e1[:,None],15,1); M[alles,o[:,0]]=X[alles,o[:,1]]; F=H@np.minimum(M,D[:,c:c+1])       # alle vijftien plekken tegelijk proberen
        Zs=np.minimum(np.delete(E,i,1).min(1)[:,None],F).sum(0); j=int(Zs.argmin()); z=float(Zs[j])
        if z<=nu or warm>0 and r.random()<math.exp(-(z-nu)/warm):
            P[i]=[*P[i][:j],c,*P[i][j+1:]]; E[:,i]=F[:,j]; nu=z
            if nu<beste[0]: beste=(nu,[list(p) for p in P])
    log(f'  paletten gezocht: afwijking {begin:.0f} -> {beste[0]:.0f}'); P=beste[1]
    for A in (G,B):                                             # elke tegel meteen in zijn palet, met dezelfde afstandsmaat
        X=A.reshape(h,8,w,8,4).transpose(0,2,1,3,4).copy()
        for i in np.ndindex(h,w):
            t=X[i]; m_=t[...,3]>0
            if m_.any(): X[i]=naar[t.tobytes()] if t.tobytes() in (naar:=palet_zoeken.naar) else naar.setdefault(t.tobytes(),_om(t,m_,P,K,nr,D))
        A[:]=X.transpose(0,2,1,3,4).reshape(A.shape)
    palet_zoeken.naar={}; return [K[p] for p in P]
palet_zoeken.naar={}
def _om(t,m,P,K,nr,D):
    c=np.array([nr[tuple(v)] for v in t[m][:,:3].tolist()]); e=[D[c][:,p] for p in P]; b=int(np.argmin([q.min(1).sum() for q in e])); o=t.copy(); o[m,:3]=K[np.array(P[b])[e[b].argmin(1)]]; return o
class Zaal:
    def __init__(s,W,H,standen,naam):
        s.W,s.H,s.n,s.naam=W,H,standen,naam; s.deel=True; s.gelijk={}; s.g=[C(W*P,H*P) for _ in range(standen)]; s.b=[C(W*P,H*P) for _ in range(standen)]
        s.dicht=np.ones((standen,H,W),bool); s.gedrag=np.zeros((H,W),int); s.eigenaar=np.full((H,W),-1); s.yy,s.xx=np.mgrid[0:H*P,0:W*P]; s.ob=[[] for _ in range(standen)]
        # gelijk: kleuren die bewust één tint worden; deel: kleuren gelijktrekken vóór het omzetten (kleuren_delen); uit als een zaal zijn paletten zelf al regelt (dakraam.py)
    def cel(s,x0,y0,x1,y1): m=np.zeros((s.H*P,s.W*P),bool); m[y0*P:(y1+1)*P,x0*P:(x1+1)*P]=True; return m
    def tex(s,k,m,t,R):
        """indextegel t (herhaalt naadloos) met kleurreeks R in pixelmasker m, in stand k"""
        a=s.g[k].a; h,w=t.shape; q=np.array([tuple(c)[:3] for c in R],np.uint8)[t[s.yy[m]%h,s.xx[m]%w]]; a[m,:3]=q; a[m,3]=255
    def ding(s,k,o,x,y,dx=0,dy=0):
        """voorwerp o, onderkant op de onderrand van cel (x,y), in het midden; komt in de laag boven de vloer (en vóór de speler waar de cel open is)"""
        s.ob[k].append((y*P+P+dy,x*P+8-o.w//2+dx,y*P+P-o.h+dy,o))
    def bouw(s,uit,log=print):
        for k in range(s.n):
            for v,x,y,o in sorted(s.ob[k],key=lambda t:t[0]): s.b[k].at(o,x,y)
        W,H,n=s.W,s.H,s.n; G=np.vstack([g.a for g in s.g]); B=np.vstack([b.a for b in s.b]); leeg=G[...,3]==0; G[leeg]=(0,0,0,255); d=np.vstack(list(s.dicht))
        over=(B[...,3]>0).reshape(H*n,P,W,P).any((1,3))&~d; s.gelijk and gelijk(G,B,s.gelijk); s.deel and kleuren_delen(G,B,s.naam,log=log); gba.PROEF=400; r=gba.compileer(G,B,uit,s.naam,over,log,np.vstack([s.gedrag]*n)); s.beeld,_=gba.render(uit)
        mp=np.fromfile(uit+'/map.bin','<u2').reshape(n,H,W); wis={}
        for y in range(H):
            for x in range(W):
                if len({(int(mp[k,y,x]),bool(s.dicht[k,y,x])) for k in range(n)})>1:
                    e=int(s.eigenaar[y,x]); assert e>=0,('wisselende cel zonder groep',x,y); wis.setdefault(e,[]).append((x,y,[(int(mp[k,y,x]),int(s.dicht[k,y,x])) for k in range(n)]))
        (mp[0]|s.dicht[0].astype('<u2')<<10|3<<12).astype('<u2').tofile(uit+'/zaal.bin'); leeg_=int(mp[0][s.dicht[0]&~(np.vstack([g.a for g in s.g[:1]])[...,3]>0).reshape(H,P,W,P).any((1,3))][0])
        s.uit=dict(W=W,H=H,rand=leeg_,wissels=wis); return r
    def klaar(s,map_,**kw): json.dump(dict(s.uit,**kw),open(map_+'/zaal.json','w')); im=Image.fromarray(s.beeld); return im
