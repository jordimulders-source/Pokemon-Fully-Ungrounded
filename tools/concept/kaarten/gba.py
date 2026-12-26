"""Zet een getekende kaart om naar echte GBA-tilesetdata (tegels, paletten, metatiles, map) en rendert het beeld UIT die data.
Wat niet past, kan dus niet op het plaatje staan.
Invoer: grond (h,w,4) dekkend, boven (h,w,4) met doorzicht, dicht/boven-speler per cel. Grenzen: include/fieldmap.h, src/field_door.c."""
import numpy as np, os
from PIL import Image
BESCHERM=set()                          # tegels die niet met een lijkende tegel mogen samengaan (letters, cabines); zie sielo.bescherm
ZACHT={}                                 # tegel -> gewicht: liever niet samenvoegen, maar ook niet ten koste van alles
LEEFKLEUR=set()                          # kleuren die in de game bewegen (paletwissels): blijven exact en gaan nooit samen met een gewone kleur
MAXT,MAXP,MAXM=1024-16,13,1024          # laatste 16 tegels zijn van de deuranimatie (DOOR_TILE_START_SIZE2)
TINT=0                                  # >0: tegels van een andere kleur (grijze en rode rots) niet samenvoegen, hoe gelijk ze in licht ook zijn
PROEF=0                                 # >0: zoveel volgordes proberen als de paletten niet passen
W3=np.array([.30,.59,.11])**.5
def _d(a,b): return (((a[:,None]-b[None])*W3)**2).sum(-1)
def reduce15(cols,wt,n=15):
    """kleurenlijst met gewichten -> hooguit n kleuren; voegt steeds het goedkoopste paar samen, de zwaarste blijft exact"""
    o=np.argsort(-wt); cols=cols[o].astype(float); wt=wt[o].astype(float)
    if len(cols)>90: cols,wt=cols[:90],wt[:90]
    D=_d(cols,cols); lk=np.array([tuple(int(v) for v in c) in LEEFKLEUR for c in cols],bool); wt=np.where(lk,wt*50+1e4,wt); D[lk[:,None]!=lk[None]]+=1e6; np.fill_diagonal(D,np.inf); leef=np.ones(len(cols),bool)
    while leef.sum()>n:
        K=D*np.minimum(wt[:,None],wt[None]); K[~leef]=np.inf; K[:,~leef]=np.inf
        i,j=np.unravel_index(np.argmin(K),K.shape); i,j=(i,j) if wt[i]>=wt[j] else (j,i)
        wt[i]+=wt[j]; leef[j]=False
    return cols[leef].astype(np.uint8)
def paletten(T,cnt,n=MAXP,it=14,log=print):
    """T: lijst tegels (8,8,4). Geeft n paletten en per tegel de keuze. Eerst inpakken, dan samenvoegen, dan bijschaven (k-means)."""
    H=[]
    for t,c in zip(T,cnt):
        px=t[t[...,3]>0][:,:3]; u,k=np.unique(px,axis=0,return_counts=True); H.append((u,k*float(c)**.5))
    sets=[frozenset(map(tuple,u.tolist())) for u,_ in H]; uniek=sorted(set(sets),key=lambda s:(-len(s),sorted(s))); bak=[]
    for s in uniek:
        m=min((q for q in bak if len(q|s)<=15),key=lambda q:len(q|s)-len(q),default=None)
        if m is None: bak.append(set(s))
        else: m|=s
    if len(bak)>n and PROEF:                                # beter inpakken: andere volgordes proberen
        import random; r=random.Random(1); top=[s for s in uniek if not any(s<q for q in uniek)]
        for _ in range(PROEF):
            o=sorted(top,key=lambda s:-len(s)+r.random()*8); b=[]
            for s in o:
                m=min((q for q in b if len(q|s)<=15),key=lambda q:len(q|s)-len(q)+r.random()*.5,default=None)
                if m is None: b.append(set(s))
                else: m|=s
                if len(b)>=len(bak): break
            if len(b)<len(bak): bak=b
            if len(bak)<=n: break
    vooraf=len(bak); P=[np.array(sorted(b)) for b in bak]
    alles,inv=np.unique(np.concatenate([u for u,_ in H]),axis=0,return_inverse=True); g=np.cumsum([0]+[len(u) for u,_ in H]); hist=np.zeros((len(H),len(alles)))
    for i,(u,k) in enumerate(H): hist[i,inv[g[i]:g[i+1]]]=k
    def kies(P):
        E=np.stack([hist@_d(alles.astype(float),p.astype(float)).min(1) for p in P],1); return E.argmin(1),E
    a,_=kies(P); per=[hist[a==i].sum(0) for i in range(len(P))]; F=alles.astype(float); eigen=[0.]*len(P); prijs={}
    def paar(i,j):
        h=per[i]+per[j]; m=h>0
        if not m.any(): return 0.,P[j]
        q=reduce15(alles[m],h[m]); return h[m]@_d(F[m],q.astype(float)).min(1)-eigen[i]-eigen[j],q
    leef=set(range(len(P)))
    while len(leef)>n:                                      # goedkoopste twee paletten samenvoegen
        for i in leef:
            for j in leef:
                if j<i and (i,j) not in prijs: prijs[i,j]=paar(i,j)
        i,j=min(prijs,key=lambda k:prijs[k][0]); e,q=prijs[i,j]; per.append(per[i]+per[j]); eigen.append(e+eigen[i]+eigen[j]); P.append(q); leef-={i,j}; leef.add(len(P)-1); prijs={k:v for k,v in prijs.items() if i not in k and j not in k}
    P=[P[i] for i in sorted(leef)]
    beste=None
    for _ in range(it):
        a,E=kies(P); e=E.min(1).sum()
        if beste is None or e<beste[0]-1e-6: beste=(e,a,[p.copy() for p in P])
        P=[reduce15(alles[hist[a==i].sum(0)>0],hist[a==i].sum(0)[hist[a==i].sum(0)>0]) if (a==i).any() else P[i] for i in range(len(P))]
    log('  paletten: zonder verlies nodig',vooraf,'-> gebruikt',len(P)); return beste[2],beste[1]
def ordenen(T,a,P):
    """kleurplaatsen gelijk leggen: dezelfde tekening in andere kleuren wordt dan dezelfde tegel met een ander palet"""
    def patroon(q):
        o=[]
        for f in (q,q[:,::-1],q[::-1],q[::-1,::-1]):
            u,e,i=np.unique(f,return_index=True,return_inverse=True); r=np.argsort(np.argsort(e)); o.append((r[i].astype(np.uint8).tobytes(),u[np.argsort(e)]))
        return min(o,key=lambda z:z[0])
    pt=[patroon(q) for q in T]; vol=sorted(range(len(P)),key=lambda p:-(a==p).sum()); plek={}; perm=[None]*len(P)
    for p in vol:
        V=np.zeros((16,16)); leden=np.flatnonzero(a==p)
        for i in leden:
            k,kl=pt[i]
            for sl in plek.get(k,()):
                for c,z in zip(kl,sl): V[c,z]+=1/len(sl)
        V[0]=0; V[:,0]=0; m=[0]+[None]*15; vrij=set(range(1,16))
        while V.max()>0:
            c,z=np.unravel_index(V.argmax(),V.shape); m[c]=int(z); vrij.discard(int(z)); V[c]=0; V[:,z]=0
        for c in range(1,16):
            if m[c] is None: m[c]=min(vrij,key=lambda z:abs(z-c)); vrij.discard(m[c])
        perm[p]=np.array(m)
        for i in leden: k,kl=pt[i]; plek.setdefault(k,set()).add(tuple(int(perm[p][c]) for c in kl))
    N=[]
    for p,q in enumerate(P): n=np.zeros_like(q); n[perm[p]]=q; N.append(n)
    return [perm[a[i]][q].astype(np.uint8) for i,q in enumerate(T)],N
def compileer(grond,boven,uit,naam,over=None,log=print,gedrag=None):
    """over: celmasker waar de bovenlaag vóór de speler hoort (kruinen, daken). Schrijft tegels/paletten/metatiles/map naar uit/."""
    h,w=grond.shape[0]//16,grond.shape[1]//16; g=grond.copy(); b=boven.copy(); g[...,:3]&=0xF8; b[...,:3]&=0xF8; b[b[...,3]==0]=0; g[...,3]=255
    def knip(a): return a.reshape(h*2,8,w*2,8,4).transpose(0,2,1,3,4)
    G,B=knip(g).copy(),knip(b); vol=(B[...,3]>0).all((-1,-2)); G[vol]=0       # onder een dekkende tegel is geen grond nodig
    alle={}; plek={}
    for L,A in ((0,G),(1,B)):
        for y in range(h*2):
            for x in range(w*2):
                t=A[y,x]
                if not t[...,3].any(): plek[L,y,x]=None; continue
                k=t.tobytes()
                if k not in alle: alle[k]=[len(alle),t,0]
                alle[k][2]+=1; plek[L,y,x]=alle[k][0]
    T=[v[1] for v in alle.values()]; cnt=np.array([v[2] for v in alle.values()]); P,a=paletten(T,cnt,log=log)
    P=[np.vstack([np.zeros((1,3),np.uint8),p,np.zeros((15-len(p),3),np.uint8)]) for p in P]; n=[int((p[1:].any(1)).sum()) for p in P]
    ix=[]; fout=np.zeros(len(T))
    for i,t in enumerate(T):
        m=t[...,3]>0; p=P[a[i]]; nn=max(1,max(np.flatnonzero(p.any(1)),default=1)); D=_d(t[...,:3].reshape(-1,3).astype(float),p[1:nn+1].astype(float)); q=(D.argmin(1)+1).reshape(8,8); fout[i]=(D.min(1).reshape(8,8)*m).sum(); q[~m]=0; ix.append(q.astype(np.uint8))
    ix,P=ordenen(ix,a,P)
    # ontdubbelen met spiegelen
    uniek={}; ref=[]
    flips=[(0,lambda t:t),(1,lambda t:t[:,::-1]),(2,lambda t:t[::-1]),(3,lambda t:t[::-1,::-1])]
    for q in ix:
        for f,fn in flips:
            k=fn(q).tobytes()
            if k in uniek: ref.append((uniek[k],f)); break
        else: uniek[q.tobytes()]=len(uniek); ref.append((len(uniek)-1,0))
    U=[np.frombuffer(k,np.uint8).reshape(8,8) for k in uniek]; echt=len(U)+1
    weg=0
    if echt>MAXT:                                         # laatste redmiddel: bijna gelijke tegels samenvoegen
        weg=echt-MAXT; nodes=sorted({(u,int(a[i])) for i,(u,f) in enumerate(ref)}); geb={n:0 for n in nodes}
        for i,(u,f) in enumerate(ref): geb[u,int(a[i])]+=cnt[i]*(1000 if T[i].tobytes() in BESCHERM else ZACHT.get(T[i].tobytes(),1))
        per={}; [per.setdefault(u,[]).append(p) for u,p in nodes]          # een tegel mag alleen weg als hij in één palet voorkomt
        Q=np.stack([np.where((U[u]>0)[...,None],P[p][U[u]],[255,0,255]) for u,p in nodes]).astype(np.float32); Q=np.concatenate([Q*W3.astype(np.float32),(Q[...,:1]-Q[...,1:2])*TINT,(Q[...,1:2]-Q[...,2:])*TINT],-1) if TINT else Q*W3.astype(np.float32); nr={n:k for k,n in enumerate(nodes)}; par=[]; plat=[np.stack([fn(q) for q in Q]).reshape(len(Q),-1) for _,fn in flips]; kw=(plat[0]**2).sum(1)
        for f in range(4):
            E=kw[:,None]+kw[None]-2*(plat[0]@plat[f].T); np.fill_diagonal(E,1e18)
            for k,(u,p) in enumerate(nodes):
                if len(per[u])>1: continue
                E[k,[nr[u,x] for x in per[u]]]=1e18
                for t_ in np.argpartition(E[k],6)[:6]: par.append((max(0,float(E[k,t_]))*geb[u,p],u,int(t_),f))
        door={}; vast=set()
        for e,u,t_,f in sorted(par):
            if len(door)>=weg: break
            v=nodes[t_][0]
            if u in door or v in door or u in vast or u==v: continue
            door[u]=(t_,f); vast.add(v)
        blijf=[i for i in range(len(U)) if i not in door]; nw={o:k for k,o in enumerate(blijf)}; a=a.copy()
        for i,(u,f) in enumerate(ref):
            if u in door: t_,ff=door[u]; ref[i]=(nw[nodes[t_][0]],f^ff); a[i]=nodes[t_][1]
            else: ref[i]=(nw[u],f)
        U=[U[i] for i in blijf]; weg-=len(door)
        if weg>0: log('  LET OP: nog',weg,'te veel')
        weg=len(door)
    U=[np.zeros((8,8),np.uint8)]+U
    def ent(i):
        if i is None: return 0
        u,f=ref[i]; return (u+1)|(f&1)<<10|(f>>1)<<11|int(a[i])<<12
    MT={}; mp=np.zeros((h,w),np.uint16); lay=[]
    for y in range(h):
        for x in range(w):
            k=tuple(ent(plek[L,y*2+j,x*2+i]) for L in (0,1) for j in (0,1) for i in (0,1)); ov=bool(over is not None and over[y,x]); k=(k,ov,int(gedrag[y,x]) if gedrag is not None else 0)
            if k not in MT: MT[k]=len(MT); lay.append(0 if ov else 1)         # 0 NORMAL (voor de speler), 1 COVERED (eronder)
            mp[y,x]=MT[k]
    os.makedirs(uit,exist_ok=True)
    # wegschrijven zoals de game het leest
    ti=np.zeros((1024,8,8),np.uint8); ti[:len(U)]=U[:1024]; im=Image.fromarray(ti.reshape(64,16,8,8).transpose(0,2,1,3).reshape(512,128)); im.putpalette(sum([[i*17]*3 for i in range(16)],[])); im.save(f'{uit}/tiles.png')
    with open(f'{uit}/paletten.pal','w') as f: f.write('\n'.join(' '.join(f'{r},{gg},{bb}' for r,gg,bb in p.tolist()) for p in P))
    np.array([k[0] for k in MT],'<u2').tofile(f'{uit}/metatiles.bin'); np.array([k[2] for k in MT],'<u2').tofile(f'{uit}/gedrag.bin'); np.array(lay,'<u2').tofile(f'{uit}/lagen.bin'); mp.astype('<u2').tofile(f'{uit}/map.bin'); open(f'{uit}/maat.txt','w').write(f'{w} {h}')
    r=dict(naam=naam,cellen=f'{w}x{h}',tegels=len(U),tegels_getekend=echt,paletten=len(P),kleuren=sum(n),metatiles=len(MT),mapdata=(w+15)*(h+14),afwijkend=float((fout>0).mean()*100),samengevoegd=weg)
    r['past']=len(U)<=MAXT and len(P)<=MAXP and len(MT)<=MAXM and (gedrag is not None or r['mapdata']<=10240)
    log(' ',r); return r
def render(uit):
    """leest ALLEEN de weggeschreven bestanden, zoals de hardware"""
    w,h=map(int,open(f'{uit}/maat.txt').read().split()); t=np.array(Image.open(f'{uit}/tiles.png')).reshape(64,8,16,8).transpose(0,2,1,3).reshape(-1,8,8)
    P=np.array([[list(map(int,c.split(','))) for c in l.split()] for l in open(f'{uit}/paletten.pal')],np.uint8); m=np.fromfile(f'{uit}/metatiles.bin','<u2').reshape(-1,8); mp=np.fromfile(f'{uit}/map.bin','<u2').reshape(h,w)
    o=np.zeros((h*16,w*16,3),np.uint8); boven=np.zeros((h*16,w*16),bool); lay=np.fromfile(f'{uit}/lagen.bin','<u2')
    for y in range(h):
        for x in range(w):
            for i,e in enumerate(m[mp[y,x]]):
                e=int(e); q=t[e&1023]; q=q[:,::-1] if e&1024 else q; q=q[::-1] if e&2048 else q; Y,X=y*16+(i%4//2)*8,x*16+(i%2)*8; k=q>0
                o[Y:Y+8,X:X+8][k]=P[e>>12][q][k]
                if i>3 and lay[mp[y,x]]==0: boven[Y:Y+8,X:X+8]=k
    return o,boven
