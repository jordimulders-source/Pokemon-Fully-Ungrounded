"""Zoeker voor de zalen van Het Dakraam (gym 7). python3 dakraam_zoek.py <rijen> <luiken> <startkolom of -1> <seconden> <seed> <aantal keer trekken> <soorten, bijv. rank,blad,haag,lift>
Vakken in een raster van 3 kolommen en R terrassen (rij 0 = zuid = laag). Een luik schijnt op één kruispunt (c,r): de hoek tussen vier vakken. Alleen één luik is open.
hor[c,r]  tussen vak (c,r) en (c+1,r): 'w' dicht, 'o' altijd open, ('blad',k) open bij luik k, ('haag',k) open zolang k dicht is
ver[c,r]  tussen (c,r) en (c,r+1): 'w', 'o' trap, ('rank',k), ('lift',k,t) blad dat optilt bij luik k; t = luik van het touw naast het blad
          t==k: je staat op het blad, trekt en gaat omhoog. t!=k: je staat boven op het grote blad, trekt en zakt mee omlaag.
Eis: uit elke bereikbare stand is het einde haalbaar, zonder te resetten."""
import random,sys,time
from collections import deque
def buren(K,s):
    (c,r),w=s; H,V,T=K['hor'],K['ver'],K['touw']; u=[]
    def h(e): return e=='o' or e[0]=='blad' and e[1]==w or e[0]=='haag' and e[1]!=w
    if (c,r) in H and h(H[c,r]): u.append(((c+1,r),w))
    if (c-1,r) in H and h(H[c-1,r]): u.append(((c-1,r),w))
    for a,b,e in (((c,r),(c,r+1),V.get((c,r),'w')),((c,r-1),(c,r),V.get((c,r-1),'w'))):
        op=a==(c,r); z=b if op else a
        if e=='o' or e[0]=='rank' and e[1]==w: u.append((z,w))
        if e[0]=='lift':
            if op and e[2]==e[1]!=w: u.append((z,e[1]))
            if not op and e[1]==w!=e[2]: u.append((z,e[2]))
    for t in T.get((c,r),()):
        if t!=w: u.append(((c,r),t))
    return u
def los(K):
    s0=(K['start'],0); D={s0:0}; vor={}; q=deque([s0]); rug={}
    while q:
        s=q.popleft()
        for t in buren(K,s):
            rug.setdefault(t,[]).append(s)
            if t not in D: D[t]=D[s]+1; vor[t]=s; q.append(t)
    E=[s for s in D if s[0]==K['doel']]
    if not E: return None
    e=min(E,key=D.get); z=set(E); l=list(E)
    for s in l:
        for t in rug.get(s,()):
            if t not in z: z.add(t); l.append(t)
    if len(z)<len(D): return None
    pad=[e]
    while pad[-1] in vor: pad.append(vor[pad[-1]])
    return pad[::-1],D
def maak(r,R,n,sc,luik=None,gat=None,dc=None):
    hoek=[(c,y) for y in range(R-1) for c in (0,1)]; luik=luik or r.sample(hoek,n); H={};V={}
    gat=gat or r.sample(('water','bed'),2)
    for y in range(R):
        for c in (0,1):
            k=[i for i,(a,b) in enumerate(luik) if a==c and b in(y,y-1)]; H[c,y]=(('blad' if gat[c]=='water' else 'haag'),r.choice(k)) if k and r.random()<.6 else r.choice('wwo')
    for y in range(R-1):
        for c in range(3):
            k=[i for i,(a,b) in enumerate(luik) if b==y and a in(c,c-1)]; q=r.random()
            V[c,y]=(('rank',r.choice(k)) if q<.42 else ('lift',(j:=r.choice(k)),j if r.random()<.6 else r.randrange(n))) if k and q<.72 else r.choice('wwwo')
    T={}
    for y in range(R):
        for c in range(3):
            e=V.get((c,y),'w'); v=[e[2]] if e[0]=='lift' else []
            for _ in range(2-len(v)):
                if r.random()<.42: v.append(r.randrange(n))
            T[c,y]=v if len(set(v))==len(v) else v[:1]
    return dict(R=R,n=n,luik=luik,gat=gat,hor=H,ver=V,touw=T,start=(sc if sc>=0 else r.randrange(3),0),doel=(r.randrange(3) if dc is None else dc,R-1))
def score(K):
    g=los(K)
    if not g: return None
    pad,D=g; trek=sum(a[1]!=b[1] for a,b in zip(pad,pad[1:])); vak=[s[0] for s in pad]; E=[]
    for a,b in zip(pad,pad[1:]):
        if a[0]!=b[0]:
            (c,r),(d,q)=min(a[0],b[0]),max(a[0],b[0]); lo=(min(a[0][0],b[0][0]),min(a[0][1],b[0][1])); e=K['hor'][lo] if a[0][1]==b[0][1] else K['ver'][lo]; E.append((e[0] if e!='o' else 'o')+('-' if e[0]=='lift' and b[0][1]<a[0][1] else ''))
    soort=set(E); terug=len(vak)-len(set(vak)); kap=sum(len(v) for v in K['touw'].values())
    if len(K['touw'][K['doel']])>1: return None
    if len({s[1] for s in pad})<K['n']: return None
    gebruikt={e[1] for e in list(K['hor'].values())+list(K['ver'].values()) if e not in('w','o')}
    if len(gebruikt)<K['n']: return None
    return 2.2*trek+.8*len(pad)+2.5*len(soort-{'o'})+.5*len(D)-1.2*sum(e=='o' for e in E)-.35*kap+(3 if 'lift-' in soort else 0),trek,E,pad
def klim(r,R,n,sc,eis,mn,tijd):
    """steeds één onderdeel anders; houdt wat niet slechter is"""
    def w(K):
        g=score(K)
        if not g: return -1e9,None
        t=set(g[2]); return g[0]-12*len(eis-t)-8*abs(g[1]-mn)-(30 if 'lift-' in t and 'lift-' not in eis else 0),g
    B=[]; t0=time.time()
    while time.time()-t0<tijd:
        K=maak(r,R,n,sc); s=w(K)
        if not s[1]: continue
        st=0
        while st<2500:
            N=maak(r,R,n,K['start'][0],K['luik'],K['gat'],K['doel'][0]); M=dict(K); st+=1
            for _ in range(r.choice((1,1,2,3))):
                d=r.choice(('hor','ver','touw')); k=r.choice(list(K[d])); M[d]=dict(M[d]); M[d][k]=N[d][k]
            for k,e in M['ver'].items():                         # touw naast een liftblad staat altijd vooraan in de lijst
                if e[0]=='lift': M['touw']=dict(M['touw']); M['touw'][k]=([e[2]]+[t for t in M['touw'][k] if t!=e[2]])[:2]
            q=w(M)
            if q[0]>=s[0]: st=0 if q[0]>s[0] else st; K,s=M,q
        B.append((s[0],r.random(),K,s[1])); B=sorted(B,key=lambda t:-t[0])[:5]
    return B
if __name__=='__main__':
    R,n,sc,tijd,seed,mn=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); r=random.Random(seed)
    for q in klim(r,R,n,sc,set(sys.argv[7].split(',')),mn,tijd): print(round(q[0],1),'trek',q[3][1],q[3][2]); print('  ',q[2]); print('  ',q[3][3])
