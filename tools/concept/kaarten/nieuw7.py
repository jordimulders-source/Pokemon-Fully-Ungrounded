"""Ronde 7 in de game: maakt van een landschap (landschap.py, plekken in proef7.py) beloopbare kaarten voor spel.py.
UIT[plek] = uitgangen in coördinaten van de hele tekening: naam=([(x,y),..],'N'|'O'|'Z'|'W'|'D')  (D = deur)
Een plek met delen wordt opgeknipt; je wisselt op een trap die in beide delen staat (uitgangen op<i>/neer<i>)."""
from types import SimpleNamespace as NS
import veld; veld.SPEL=True
from proef7 import *
import kruinwoud,nevado,dorpvorm,dorpen2,wolkenzones; G7.update(kruinwoud.G7); G7.update(wolkenzones.G7); G7.update(bergroute=nevado.S)
PIJL=dict(G='MB_MT_PYRE_HOLE',V='MB_NORMAL',N='MB_NORTH_ARROW_WARP',Z='MB_SOUTH_ARROW_WARP',W='MB_WEST_ARROW_WARP',O='MB_EAST_ARROW_WARP',D='MB_NON_ANIMATED_DOOR')
NAMEN=dict(inkaklim=['inkapad','inkapad2','inkapad3'],jungleafdaling=['jungleafdaling','jungleafdaling2','jungleafdaling3','jungleafdaling4'],havenstad=['havenstad','havenstad2'],
 wolken=['wolken'],waterval=['waterval'],zeeroute=['zeeroute'],onderwater=['onderwater'],ruimte=['ruimte'],oerwouddorp=['oerwouddorp'],bergroute=['bergroute'],woestijndorp=['woestijndorp'],kloofdorp=['kloofdorp'])
NAMEN.update({n:[n] for n in [*kruinwoud.UIT7,*dorpen2.NIEUW,*wolkenzones.UIT7]})
PLEKVAN={n:(p,i) for p,l in NAMEN.items() for i,n in enumerate(l)}
R2=lambda x,y,d='v':[(x,y),(x+1,y)] if d=='h' else [(x,y),(x,y+1)]
UIT=dict(
 inkaklim=dict(west=(R2(0,139),'W'),noord=(R2(57,81),'O'),oost=([(29,17)],'D')),
 jungleafdaling=dict(sneeuw=(R2(28,0,'h'),'N'),noord=(R2(55,38),'O'),oost=(R2(55,120),'O'),zuid=(R2(30,165,'h'),'Z'),zwam=([(17,148)],'D')),
 havenstad=dict(west=(R2(0,42),'W'),oost=(R2(91,43),'O'),zee=(R2(60,66,'h'),'Z')),
 wolken=dict(zuid=(R2(33,79,'h'),'Z'),holte=([(61,8),(62,8)],'D'),grot=([(82,4)],'D')),
 waterval=dict(west=(R2(0,76),'W'),zuid=(R2(82,80,'h'),'Z'),spoor=([(87,22)],'D')),
 zeeroute=dict(west=(R2(0,31),'W'),oost=(R2(127,31),'O')),
 onderwater={},ruimte={})
UIT.update(kruinwoud.UIT7); UIT.update(wolkenzones.UIT7); UIT['bergroute']=nevado.UITG; UIT.update({q:dorpvorm.G7[q]['uitg'] for q in ('woestijndorp','kloofdorp',*dorpen2.NIEUW)}); UIT['oerwouddorp']=dict(noord=(R2(30,0,'h'),'N'),zuid=(R2(30,55,'h'),'Z'))
RAND=dict(wolkholte=(2,2),diepejungle=(2,2),strandstad=(40,58),haven=(40,62),vissersdorp=(2,96),meren=(2,2),wijnvallei=(40,2),koffiedorp=(2,2),hoogmeer=(40,2),league=(2,2),bergroute=(2,2),woestijndorp=(2,88),kloofdorp=(2,10),kruinwoud=(2,38),kruinen=(2,2),oerwouddorp=(20,2),waterval=(2,78),inkaklim=(2,110),jungleafdaling=(2,20),havenstad=(4,68),wolken=(88,2),donderwolken=(2,30),zeeroute=(60,2),onderwater=(2,2),ruimte=(40,74))
GROT={'kruinen','ruimte','wolken','donderwolken'}                        # overal wilde Pokémon, geen grasvelden
def dicht7(k,S,n):
    """botsing, gedrag en hoogte van de hele tekening"""
    from spel import MBN
    H,W=k.H,k.W; bt=S.get('buiten'); g=np.zeros((H,W),int); d=k.dicht.copy(); el=np.where(k.trap,0,3+2*np.where(k.L>=0,k.L%5,0)); zee=bt=='zee'
    nat=(k.L<0)&~k.bezet if zee else k.nat.reshape(H,P,W,P).mean((1,3))>=.6; w=nat&(k.L<0) if zee else nat&k.dicht&(k.L>=0)&~k.wand
    if zee:                                                     # klifwand onder de kade is geen water
        if not S.get('strand'):
            for q in range(1,S['wh'][0]+1): w&=~sh(k.L>=0,q,0)
        w&=~k.trap; d|=(k.L<0)&~w
    for v,x,y,o,sc in k.ob:
        if getattr(o,'licht',False): continue
        a=o.a[...,3]>0; X,Y=x//P,y//P
        for cy in range(max(0,Y),min(H,(y+o.h-1)//P+1)):
            for cx in range(max(0,X),min(W,(x+o.w-1)//P+1)):
                if w[cy,cx] and a[max(0,cy*P-y):max(0,cy*P-y+P),max(0,cx*P-x):max(0,cx*P-x+P)].mean()>.15: w[cy,cx]=False; d[cy,cx]=True
    g[w]=MBN['MB_POND_WATER' if not zee else 'MB_OCEAN_WATER']; d[w]=False; el[w]=1; dp=getattr(k,'diep',None)
    if dp is not None: g[w&dp]=MBN['MB_DEEP_WATER']
    land=~d&~w
    if n in GROT: g[land]=MBN['MB_CAVE']
    q=k.grascel&land; g[q]=MBN['MB_TALL_GRASS']|k.grassoort[q]<<8
    if bt=='diep': g[land]=MBN['MB_NO_SURFACING']; g[q]=MBN['MB_SEAWEED_NO_SURFACING']; g[k.boven&land]=0
    for x,y in getattr(k,'sprong',()): g[y,x]=MBN['MB_JUMP_SOUTH']; d[y,x]=True
    g[k.trap]=0; k.over|=w&(k.b.a[...,3].reshape(H,P,W,P).any((1,3))); return g,d,el
def loop(g,d,el,a,water=False):
    z={a}; st=[a]; H,W=d.shape
    while st:
        x,y=st.pop()
        for q in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if q in z or not(0<=q[0]<W and 0<=q[1]<H) or d[q[1],q[0]]: continue
            m,n=el[y,x],el[q[1],q[0]]
            if m==1 or n==1:
                if not water or m!=n and {m,n}!={1,3}: continue
            elif m and n and m!=n or (m==0)!=(n==0) and q[1]==y: continue
            z.add(q); st.append(q)
    return z
def delen(n):
    """alle kaarten van een plek, klaar voor spel.groep()"""
    from spel import MBN
    S=G7[n]; k=gebied(S,n); uit=UIT[n]; bord=[]
    for u,(cs,r) in uit.items():                                # wegwijzer naast elke uitgang
        if r in 'DGV' or n in('onderwater','ruimte','wolkholte'): continue
        x,y=next((c for c in cs if k.p[c[1],c[0]]),cs[0]); dx,dy=dict(N=(0,1),Z=(0,-1),W=(1,0),O=(-1,0))[r]
        c=[(x+dx*i+q*(dy!=0),y+dy*i+q*(dx!=0)) for i in (3,2,4,5,6,7,8,9) for q in (-1,2)]; c=[(a,b) for a,b in c if 0<=a<k.W and 0<=b<k.H and not(k.bezet|k.dicht|k.p|k.trap)[b,a] and k.L[b,a]>=0]
        if c: k.zetob(bordje(),*c[0],None,(1,1)); bord.append((c[0],u))
        else: print('  geen plek voor bord',n,u)
    from spel import vrijmaken
    vrijmaken(k,k.items+k.borden+[tuple(c) for c in getattr(k,'mens',())])
    k.leg(); S['naleg'](k) if 'naleg' in S else None
    if S.get('dekgrond'):                                       # onder een dichte tegel (hoog gras, bos) ziet niemand de grond: overal dezelfde, dat scheelt tegels
        v=(k.b.a[...,3]>0).reshape(k.H,P,k.W,P).all((1,3)); k.g.a[np.kron(v,np.ones((P,P),bool))]=k.g.a[S['dekgrond'][1]*P+8,S['dekgrond'][0]*P+8]
    g,d,el=dicht7(k,S,n)
    for u,(cs,r) in uit.items():
        for x,y in cs: g[y,x]=MBN[PIJL[r]]; d[y,x]=False; el[y,x]=el[y,x] if el[y,x]!=1 else 3; r in 'DG' and k.over.__setitem__((y,x),False)
    deur=[(x,y-1) for x,y in k.deuren]
    for x,y in deur: g[y,x]=MBN['MB_NON_ANIMATED_DOOR']; d[y,x]=False
    D=S.get('deel',[(0,k.H)]); ks=[]
    for i,(a,b) in enumerate(D):
        q=NS(); s=slice(a,b); q.W,q.H=k.W,b-a; q.pw=k.pw; q.g=NS(a=k.g.a[a*P:b*P].copy()); q.b=NS(a=k.b.a[a*P:b*P].copy()); q.over=k.over[s].copy(); q.geb=(g[s].copy(),d[s].copy(),el[s].copy()); q.a0,q.b0=a,b
        in_=lambda y,m=0:a+m<=y<b-m; q.uit={u:[(x,y-a) for x,y in cs] for u,(cs,r) in uit.items() if in_(cs[0][1]) and all(in_(y) for _,y in cs)}; q.richt={u:uit[u][1] for u in q.uit}; q.naar={}; ks.append(q)
    for i in range(len(D)-1):                                   # wissels op trappen
        N_,Z_=(i,i+1) if D[i][0]<D[i+1][0] else (i+1,i); a,b=D[Z_][0],D[N_][1]; T={}
        for x,y,h in k.trappen: T.setdefault(int(k.L[y-1,x]),[]).append((x,y,h))
        ok=[(min(min(y-a,b-y-h) for x,y,h in t),t) for l,t in T.items() if all(y-a>=4 and b-y-h>=4 for x,y,h in t)]
        if not ok: raise SystemExit(f'{n}: geen trap voor de wissel tussen deel {i+1} en {i+2}: {a}-{b} {T}')
        for j,(x,y,h) in enumerate(max(ok)[1]):
            r=y+h//2; z,o=ks[Z_],ks[N_]; e=f'{chr(97+j)}{min(i,i+1)}'
            for q,u,dy,ri in ((z,'op'+e,-1,'N'),(o,'neer'+e,1,'Z')):
                q.uit[u]=[(x,r-q.a0),(x+1,r-q.a0)]; q.richt[u]=ri
                for c in (x,x+1): q.geb[0][r-q.a0,c]=MBN[PIJL[ri]]; q.geb[1][r-q.a0,c]=False; q.geb[1][r+dy-q.a0,c]=True; q.geb[2][r-q.a0,c]=0
            z.naar['op'+e]=(NAMEN[n][N_],'neer'+e); o.naar['neer'+e]=(NAMEN[n][Z_],'op'+e)
    vol=set(); r=random.Random(1)
    for i,q in enumerate(ks):
        nm=NAMEN[n][i]; G_,Dd,E=q.geb; u0=next(iter(q.uit.values()),None)
        if n=='onderwater': st=(18,52)
        elif n=='ruimte': st=(46,34)                            # nog geen ingang: pas laat in het spel (Jordi, 31 dec)
        else: x,y=u0[0]; st=(x,y+1) if q.richt[next(iter(q.uit))]=='D' else (x,y)
        if len(D)>1:                                            # uitgangen die bij een ander deel horen vervallen hier
            w=next(u for u in q.uit if u in q.naar); st=q.uit[w][0]; z_=loop(*q.geb,st)
            for u in [u for u,cs in q.uit.items() if cs[0] not in z_]:
                for x,y in q.uit.pop(u): q.geb[1][y,x]=True
        q.start=tuple(map(int,st)); los=loop(*q.geb,q.start); nat=loop(*q.geb,q.start,True); q.ook=[(int(x),int(y-q.a0)) for x,y in S.get('ook',()) if q.a0<=y<q.b0]
        for c in q.ook:
            if c in nat: print('  LET OP: dichte plek is gewoon te bereiken',c)
            los|=loop(*q.geb,c); nat|=loop(*q.geb,c,True)
        lokaal=lambda c:(int(c[0]),int(c[1]-q.a0)); bin_=lambda c:q.a0<=c[1]<q.b0
        fout={u:[c for c in cs if c not in los] for u,cs in q.uit.items()}; fout={u:c for u,c in fout.items() if c}
        q.items=[lokaal(c) for c in k.items if bin_(c) and c not in vol and lokaal(c) in nat]; vol|={(x,y+q.a0) for x,y in q.items}
        q.deuren=[(x,y+1-q.a0) for x,y in deur if bin_((x,y)) and (x,y+1-q.a0) in los]; dd={(x,y-1) for x,y in q.deuren}
        for x,y in deur:
            if bin_((x,y)) and (x,y-q.a0) not in dd: q.geb[1][y-q.a0,x]=True
        q.gebouwen=[(a,int(x),int(y-q.a0)) for a,x,y in k.gebouwen if (x,y-q.a0) in dd]
        q.borden=[lokaal(c) for c,u in bord if u in q.uit]; q.bordnaar=[u for c,u in bord if u in q.uit]; q.npc=[]; q.off=(0,0)
        ps=k.p[q.a0:q.b0]; na=(sh(ps,1,0)|sh(ps,-1,0)|sh(ps,0,1)|sh(ps,0,-1)) if ps.any() else np.ones_like(ps); uc=[c for cs in q.uit.values() for c in cs]+sorted(dd)+q.items+[(x+i,y+1) for x,y in q.borden for i in (0,)]
        cs=[c for c in sorted(los) if na[c[1],c[0]] and not ps[c[1],c[0]] and G_[c[1],c[0]] in(0,MBN['MB_CAVE'],MBN['MB_NO_SURFACING']) and E[c[1],c[0]] and all(abs(c[0]-a)+abs(c[1]-b)>4 for a,b in uc)]; r.shuffle(cs); m=[]
        while cs and len(m)<9: c=max(cs,key=lambda c:min([abs(c[0]-a)+abs(c[1]-b) for a,b in m] or [0])) if m else cs[0]; m.append(c); cs.remove(c)
        if hasattr(k,'keur'): k.keur(q)
        q.mens=m; q.randc=RAND.get(n); q.y0=0; q.nr7=True; q.verborgen=[lokaal(c) for c in S.get('verborgen',()) if bin_(c)]
        print(f'  {nm} {q.W}x{q.H} mapdata {(q.W+15)*(q.H+14)} uit {({u:(c[0],q.richt[u]) for u,c in q.uit.items()})} onbereikbaar {fout} huizen {len(q.deuren)}/{sum(bin_((x,y)) for x,y in deur)} items {len(q.items)} plekken {len(m)}')
        if (q.W+15)*(q.H+14)>10240: raise SystemExit('te veel mapdata')
    q=[c for c in k.items if c not in vol]
    if q: print('  nog onbereikbare items (niet geplaatst):',q)
    return ks
if __name__=='__main__':
    """overzicht van wat bereikbaar is: python3 nieuw7.py <uit.png> <plek>"""
    ks=delen(sys.argv[2]); L=[]
    for q in ks:
        a=q.g.a.copy(); m=q.b.a[...,3]>0; a[m]=q.b.a[m]; a=a[...,:3].astype(float); z=loop(*q.geb,q.start); zw=loop(*q.geb,q.start,True)
        for c in q.ook: zw|=loop(*q.geb,c,True)
        for y in range(q.H):
            for x in range(q.W):
                s_=(slice(y*P,y*P+P),slice(x*P,x*P+P)); c=(0,255,0) if (x,y) in z else (0,0,255) if (x,y) in zw else (255,0,0) if not q.geb[1][y,x] else None
                if c: a[s_]=a[s_]*.6+np.array(c)*.4
        i=Image.fromarray(a.astype(np.uint8)); L.append(i.resize((i.width//2,i.height//2)))
    v=Image.new('RGB',(sum(i.width+8 for i in L),max(i.height for i in L))); x=0
    for i in L: v.paste(i,(x,0)); x+=i.width+8
    v.save(sys.argv[1])
