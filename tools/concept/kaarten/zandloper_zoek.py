import random,sys
from collections import deque
# kamers 0..5 (rij 0 = noord): 0 1 2 / 3 4 5.  poorten: paar kamers
P=[(0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5)]
def los(K,start,doel,lift=True):
    """K: boven[7],onder[7] in 'w','o' of (plug,type); ladder set; hendel{plug:kamer}; liften set((v,k))"""
    b,o,L,H,Z=K; s0=(start,0); dist={s0:0}; q=deque([s0]); vor={}; kant={}
    def buren(s):
        (v,k),m=s; r=[]
        for i,(x,y) in enumerate(P):
            if k in(x,y):
                t=(o,b)[v][i]
                if t=='o' or (t!='w' and ((m>>t[0]&1)==t[1])): r.append(((v,y if k==x else x),m))
        if k in L: r.append(((1-v,k),m))
        if v:
            for p,c in H.items():
                if c==k and not m>>p&1: r.append(((v,k),m|1<<p))
        if lift and (v,k) in Z and m: r.append((start,0))
        return r
    while q:
        s=q.popleft(); kant[s]=[]
        for n in buren(s):
            kant[s].append(n)
            if n not in dist: dist[n]=dist[s]+1; vor[n]=s; q.append(n)
    return dist,vor,kant
def goed(K,start,doel):
    dist,vor,kant=los(K,start,doel); E=[s for s in dist if s[0]==doel]
    if not E: return None
    e=min(E,key=dist.get); terug={}
    for s,n in kant.items():
        for t in n: terug.setdefault(t,[]).append(s)
    z=set(E); q=list(E)
    for s in q:
        for t in terug.get(s,[]):
            if t not in z: z.add(t); q.append(t)
    if len(z)<len(dist): return None                       # vastlopen kan
    pad=[e]
    while pad[-1] in vor: pad.append(vor[pad[-1]])
    pad=pad[::-1]; d2,_,k2=los(K,start,doel,False); E2=[s for s in d2 if s[0]==doel]
    if not E2: return None                                 # oplossing mag de lift niet nodig hebben
    # doodlopend zonder lift
    t2={}; 
    for s,n in k2.items():
        for t in n: t2.setdefault(t,[]).append(s)
    z=set(E2); q=list(E2)
    for s in q:
        for t in t2.get(s,[]):
            if t not in z: z.add(t); q.append(t)
    dood=len(d2)-len(z); masks={s[1] for s in E2}
    return pad,dood,len(d2),masks,len(set(s[0] for s in dist))
def maak(r,n):
    pl=r.sample(range(7),n); b=[];o=[]
    for i in range(7):
        if i in pl:
            p=pl.index(i); b.append((p,r.choice((0,0,1)))); o.append((p,r.choice((1,1,0))))      # type = stand waarin je erdoor kunt
        else: b.append(r.choice('wwo')); o.append(r.choice('wwo'))
    L=set(r.sample(range(6),r.choice((1,2,2,3)))); H={p:r.randrange(6) for p in range(n)}; Z={(1,r.randrange(6)),(0,r.randrange(6))}
    return b,o,L,H,Z
def vol(K,start,doel):
    b,o,L,H,Z=K                                            # hoeveel dingen per kamer: noordrij 3, zuidrij 2; geen dingen bij de deuren
    for v in (0,1):
        for k in range(6):
            n=(k in L)+(v and sum(c==k for c in H.values()))+((v,k) in Z)+((v,k)==start)+((v,k)==doel)
            if n>(3 if k<3 else 2): return False
    return True
if __name__=='__main__':
    n,sv,dv,tijd,seed=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]); import time
    r=random.Random(seed); t0=time.time(); best=[]
    while time.time()-t0<tijd:
        K=maak(r,n); start=(sv,r.choice((3,4,5))); doel=(dv,r.choice((0,1,2)))
        if not vol(K,start,doel): continue
        g=goed(K,start,doel)
        if not g: continue
        pad,dood,tot,masks,nk=g; tr=sum(1 for a,c in zip(pad,pad[1:]) if a[1]!=c[1]); la=sum(1 for a,c in zip(pad,pad[1:]) if a[0][0]!=c[0][0])
        if any(c==start and pad[i][1] for i,c in enumerate([s[0] for s in pad]) if i and pad[i][1]==0 and pad[i-1][1]): continue
        volle=(1<<n)-1; sc=len(pad)+3*tr+2*la+min(dood,8)*.8-len(masks)*2+nk*.6-(4 if volle in masks and n>1 else 0); best.append((sc,len(best),K,start,doel,pad,dood,tot,sorted(masks))); best=sorted(best,key=lambda t:-t[0])[:3]
    for q in best: print(round(q[0],1),*q[2:],sep='\n   ')
