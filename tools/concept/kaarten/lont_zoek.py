"""Zoekt zalen voor De Lont (lont.py). Raster van 4 kolommen x `rij` rijen kruispunten met gangen van één cel ertussen; de oven staat onderin het midden.
Een lont is een route van L (links van de oven) naar R (rechts) die geen kruispunt twee keer aandoet: elke kruising snijdt er immers een lus af.
python3 lont_zoek.py <rijen> <touwen> <korven> <aantal keer aansteken> <seed> <seconden>"""
import random,sys
from functools import lru_cache
def randen(rij):
    e=[((c,r),(c+1,r)) for r in range(rij) for c in range(3) if not(c==1 and r==rij-1)]+[((c,r),(c,r+1)) for r in range(rij-1) for c in range(4)]; return e
def routes(e,open_,A,B):
    """alle routes A -> B zonder kruising, als bitmasker van randen"""
    b={}
    for i,(p,q) in enumerate(e):
        if open_>>i&1: b.setdefault(p,[]).append((q,i)); b.setdefault(q,[]).append((p,i))
    uit=[]; gez={A}
    def f(p,m):
        if p==B: uit.append(m); return
        for q,i in b.get(p,()):
            if q not in gez: gez.add(q); f(q,m|1<<i); gez.discard(q)
    f(A,0); return uit
def open_(z,m):
    o=0
    for i,s in enumerate(z['s']):
        if s=='o' or s[0]=='b' and m>>s[1]&1 or s[0]=='v' and not m>>s[1]&1: o|=1<<i
    return o
def speel(z,rij,mem={}):
    """alle standen van de touwen -> (stappen tot winst, winnende routes, standen zonder uitweg)"""
    e=randen(rij); A,B=(1,rij-1),(2,rij-1); K=sum(1<<i for i in z['k']); T=z['t']; naar={}; win={}; q=[0]; d={0:0}
    for m in q:
        R=mem.get((rij,open_(z,m)))
        if R is None: R=mem[rij,open_(z,m)]=routes(e,open_(z,m),A,B)
        naar[m]=set()
        for r in R:
            n=m
            for t,i in enumerate(T):
                if r>>i&1: n|=1<<t
            if r&K==K: win.setdefault(m,[]).append((r,n))
            naar[m].add(n)
            if n not in d: d[n]=d[m]+1; q.append(n)
    if not win: return None
    kan=set(win); 
    while True:
        x={m for m in naar if m not in kan and naar[m]&kan}
        if not x: break
        kan|=x
    return min(d[m] for m in win)+1,win,set(d)-kan,d,naar,mem
def bereikt(z,rij,m,van):
    e=randen(rij); o=open_(z,m); q=[van]
    for p in q:
        for i,(a,b) in enumerate(e):
            if o>>i&1 and p in (a,b): n=b if p==a else a; n in q or q.append(n)
    return q
def score(z,rij,K,mem):
    """hoe hoger hoe leuker: veel standen, een paar doodlopende keuzes, zo min mogelijk oplossingen; None = ongeldig"""
    e=randen(rij); s=z['s']; ui=e.index(((1,0),(2,0))); x=z['t']+z['k']
    if s[ui]!='o' or len(set(x))<len(x) or any(s[p]!='o' or p==ui for p in x) or {q[1] for q in s if q not in('o','w')}!=set(range(len(z['t']))): return None
    if any(q[0]=='v' and e[i][0][0]!=e[i][1][0] for i,q in enumerate(s)): return None
    u=speel(z,rij,mem)
    if not u or u[0]!=K: return None
    n,win,dood,d,naar,_=u; w=[(m,a) for m in win for a in win[m]]
    if any((1,0) not in bereikt(z,rij,f,(1,rij-1)) for m,(a,f) in w): return None
    hek=sum(q[0]=='v' for q in s); nr=len(mem[rij,open_(z,0)])
    return min(len(dood),5)*2+min(len(d),12)*.5-len(w)*2+min(nr,5)+min(hek,3)*2-s.count('w')*.7,len(dood),len(d),len(w),nr
if __name__=='__main__':
    rij,nt,nk,K,seed=map(int,sys.argv[1:6]); r=random.Random(seed); e=randen(rij); mem={}; eind=[]; import time; T0=time.time(); lim=float(sys.argv[6])
    def nieuw():
        s=['o' if r.random()<.8 else 'w' for _ in e]; s[e.index(((1,0),(2,0)))]='o'; pl=r.sample(range(len(e)),nt+nt+nk)
        for t,p in enumerate(pl[:nt]): s[p]=('v' if e[p][0][0]==e[p][1][0] and r.random()<.5 else 'b',t)
        for p in pl[nt:]: s[p]='o'
        return dict(s=s,t=pl[nt:2*nt],k=pl[2*nt:])
    def anders(z):
        z=dict(s=list(z['s']),t=list(z['t']),k=list(z['k']))
        for _ in range(r.choice((1,1,2,3))):
            q=r.random(); i=r.randrange(len(e))
            if q<.3: j=r.randrange(len(e)); z['s'][i],z['s'][j]=z['s'][j],z['s'][i]
            elif q<.5: z['s'][i]=r.choice('oow')
            elif q<.6 and z['s'][i] not in ('o','w'): z['s'][i]=('b' if z['s'][i][0]=='v' else 'v',z['s'][i][1])
            else: l=r.choice((z['t'],z['k'])); l[r.randrange(len(l))]=i
        return z
    while time.time()-T0<lim:
        z=nieuw(); sc=score(z,rij,K,mem)
        if not sc: continue
        for _ in range(1500):
            y=anders(z); q=score(y,rij,K,mem)
            if q and q[0]>=sc[0]-(r.random()<.03)*2: z,sc=y,q
        eind.append((sc,z))
    eind.sort(key=lambda t:-t[0][0])
    for b in eind[:4]: print(b)
