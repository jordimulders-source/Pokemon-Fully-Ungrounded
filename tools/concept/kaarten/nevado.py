"""Nevado Pass (Bergroute): één berghelling in plaats van gangen. Elke bocht van het pad is een plateau dat boven het vorige ligt.
De lijnen in LIJN zijn de randen van die plateaus; waar twee randen elkaar raken loopt een plateau dood in een hoge wand.
Omhoog via trappen aan wisselende kanten, terug langs geulen in de wand (alleen omlaag). python3 nevado.py <uit.png>"""
from landschap import *
import landschap
from proef7 import G7,ROTG,ROTP
from markt import bank,slinger
W,H=66,108; WAND=3
ALP=hx('d8dcb0','b4bc8c','8c9870','5c6850','384038'); ALPP=hx('f0e8d8','d8ccb4','b4a48c','847460','504440')          # hooggras vlak onder de sneeuw
BIO.update(berg0=dict(BIO['puna']),berg1=dict(BIO['puna'],G=ALP,PP=ALPP),berg2=dict(BIO['sneeuw']))
# rand van plateau n (laatste rij grond), van beneden naar boven
LIJN=[
 [(0,86),(7,87),(12,92),(17,94),(22,94),(27,93),(33,91),(40,92),(47,92),(51,97),(56,103),(66,104)],                      # 1
 [(0,81),(7,81),(12,77),(17,74),(22,75),(27,80),(33,82),(39,82),(45,77),(51,72),(57,71),(66,72)],                              # 2
 [(0,64),(7,63),(13,60),(18,58),(24,60),(30,66),(37,68),(43,62),(48,59),(52,60),(56,66),(60,68),(66,68)],               # 3
 [(0,50),(8,49),(12,51),(15,54),(18,54),(22,47),(30,44),(38,48),(45,49),(51,47),(57,46),(66,43)],                       # 4
 [(0,34),(8,33),(14,31),(22,30),(28,33),(35,36),(40,42),(47,44),(52,42),(58,40),(66,38)],                               # 5
 [(0,20),(9,20),(15,18),(23,19),(31,22),(38,21),(45,18),(50,19),(55,18),(66,18)],                                       # 6
 [(0,14),(7,14),(12,9),(18,5),(28,4),(37,5),(43,9),(48,13),(55,13),(66,12)]]                                            # 7: de top zelf, niet te beklimmen
VAL=[(4,28,3),(3,32,3),(2,33,3),(1,28,3)]                    # smeltwater: per plateau de kolom en breedte van de waterval; ertussen slingert de beek
GEUL=[(34,36,5),(40,42,4),(37,39,3),(20,22,2),(16,18,1),(44,46,6),(9,10,4),(10,11,3)]     # kolommen en plateau waar je vanaf springt
MOND=(54,4)                                                   # IJsgrot: kolom, onder plateau
def randen():
    r=np.random.default_rng(3); vorig=np.full(W,H+9); o=[]
    for n,p in enumerate(LIJN,1):
        y=np.interp(np.arange(W),*zip(*p)); g=np.repeat(r.integers(-1,2,W//3+2),3)[:W]                                    # rafelig, maar in stappen van een paar cellen
        y=np.round(y+g*.8).astype(int); y=np.repeat(y[::2],2)[:W];                                                      # treden op even kolommen: de stenen herhalen per twee cellen
        y=np.minimum(y,vorig-WAND-2)
        for q,x,b in VAL: 
            if q==n: y[(x-2)//2*2:(x+b+3)//2*2]=y[x+1]
        for x0,x1,q in [*GEUL,(MOND[0]-1,MOND[0]+1,MOND[1])]:                                                          # onder een geul en rond de grot loopt de rand recht
            if q==n: y[(x0-1)//2*2:(x1+3)//2*2]=y[x0+1]
        vast={i for x,b,q in [(x,b,q) for q,x,b in VAL]+[] if q==n for i in range((x-2)//2*2,(x+b+3)//2*2)}|{i for x0,x1,q in [*GEUL,(MOND[0]-1,MOND[0]+1,MOND[1])] if q==n for i in range((x0-1)//2*2,(x1+3)//2*2)}
        for rg in (range(2,W,2),range(W-4,-1,-2)):              # een trede is nooit hoger dan de wand zelf, anders valt er een gat in de wand
            for i in rg: z=y[i-2 if rg.step>0 else i+2]; i in vast or y.__setitem__(slice(i,i+2),min(max(y[i],z-WAND),z+WAND))
        g_=[i for i in range(2,W,2) if abs(int(y[i])-int(y[i-2]))>WAND]; g_ and print('  gat in wand',n,g_)
        vorig=y; o.append(y)
    return o
RD=randen(); val_y=lambda n,x:int(RD[n-1][x+1])
def hf(W_,H_):
    L=np.zeros((H_,W_),int)
    for n,y in enumerate(RD,1): L[np.arange(H_)[:,None]<=y[None]]=n
    return L
def muur(k,x,n):
    """eerste rij van de wand onder plateau n in kolom x"""
    q=np.flatnonzero(k.L[:,x]>=n); return int(q[-1])+1
DEN,BOOM=[den(1)],BIO['puna']['bm']()
steen=lambda k,x,y:BROTS if k.L[y,x]>=5 or k.L[y,x]==4 and y<45 else KLEI
def naleg(k):
    """hoog gras op de rand van een plateau: de lichte rand van de klif blijft eronderuit komen"""
    for y,x in zip(*np.nonzero(k.grascel[:-1]&k.wand[1:])): k.b.a[y*P+12:y*P+P,x*P:x*P+P]=0
def pirca(b):
    """los gestapeld muurtje, b cellen breed: bovenkant licht, voorkant van stenen in verband"""
    c=C(b*16,24); K_=KEI
    for x in range(b*16):
        e=(0,1,1,0,0,1,0,0)[x//8%8]; c.r(x,4+e,x,9,K_[0 if x%8 else 1]); c.r(x,10,x,22,K_[2])
    for r_,y in enumerate((10,14,18)):
        for x in range(-4*(r_%2),b*16,8): c.r(max(0,x),y,min(b*16-1,x+6),y+2,K_[1 if (x//8+r_)%3 else 2]); c.r(max(0,x),y+3,min(b*16-1,x+7),y+3,K_[3]); c.r(max(0,min(b*16-1,x+7)),y,max(0,min(b*16-1,x+7)),y+3,K_[3])
    c.outline(K_[4]); return c
def pircazij(h):
    """hetzelfde muurtje van opzij gezien: h cellen diep, je kijkt op de bovenkant"""
    c=C(16,h*16+12); c.r(4,0,11,h*16+11,KEI[1])
    for y in range(0,h*16+12,7): c.r(4,y+6,11,y+6,KEI[3]); c.r(5,y,9 if y//7%2 else 10,y+1,KEI[0]); c.p(7+y//7%3,y+4,KEI[2])
    c.r(10,0,11,h*16+11,KEI[2]); c.outline(KEI[4]); return c
def zijkant(k):
    """dicht bos (onder) en dennen (boven) langs de zijkanten, golvend; alleen waar de hele boom op kale grond staat. Gaten: rotsblokken."""
    r=random.Random(5); g=lambda n,a,b:[int(v) for v in np.round(np.interp(np.arange(n),np.arange(0,n+6,6),[r.uniform(a,b) for _ in range(0,n+6,6)]))]
    l,re,o=g(H,7,10.4),g(H,7,10.4),g(W,3,5.4); m=np.zeros((H,W),bool)
    for y in range(H): m[y,:l[y]]=True; m[y,W-re[y]:]=True
    for x in range(W): m[H-o[x]:,x]=True
    m[:4]=True; c_=k.a[...,:3].reshape(H,P,W,P,3).transpose(0,2,1,3,4); rein=(c_==c_[:,:,:1,:1]).all((-1,-2,-3)); goed=rein&~k.dicht&~k.bezet&~k.p&~k.trap
    for y,x in zip(*np.nonzero(k.p)): goed[max(0,y-1):y+2,max(0,x-1):x+2]=False
    for x0,x1,n in GEUL: y=muur(k,x0,n); goed[y-5:y+WAND+4,x0-1:x1+2]=False
    for y in range(1,H+3):
        for x in range(W-1):
            if (x+y)%2: continue
            Y=min(y,H-1)
            if not(m[Y,x:x+2].all() and goed[max(0,y-2):min(H,y+1),x:x+2].all()): continue
            if len(set(k.L[max(0,y-2):min(H,y+1),x:x+2].ravel()))>1: continue
            k.zetob((DEN if k.L[Y,x]>=5 else BOOM)[0],x,y,None)
            if y<H: k.dicht[y,x:x+2]=True; k.bezet[y,x:x+2]=True
    for y in range(1,H):                                        # wat overblijft aan de voet van een wand
        for x in range(W-1):
            z=(slice(y,y+1),slice(x,x+2))
            if m[z].all() and goed[z].all() and not k.bezet[z].any() and not k.dicht[z].any(): k.zetob(kei(steen(k,x,y),0,32,24),x,y,None); k.dicht[z]=True; k.bezet[z]=True
DWARS=[(21,1,6),(39,3,5)]                       # strook hoog gras dwars over een plateau (kolom, plateau, halve breedte): hier loop je doorheen
GRASPLEK=[(17,42,3.4,3),(43,74,3,2),(55,90,2,2),(8,100,3,1.2),(44,101,3,1.6),(20,67,3,3),(55,73,3,2),(52,54,2.4,1.6),(38,45,3,1.6),(45,28,3.6,5),(18,28,3,2),(41,37,3,2.4),(33,14,4,2.4)]
def na(k):
    k.keur=keuren
    for x0,x1,n in GEUL:
        ys={muur(k,x,n) for x in range(x0,x1+1)}; assert len(ys)==1,('geul scheef',x0,n,ys); y=ys.pop(); b=[BIO[q] for q in S['bio']]; glijbaan(k,x0,x1,y,WAND,b[n],b[n-1],n-1)
    y=muur(k,MOND[0],MOND[1]); assert UITG['grot'][0][0]==(MOND[0],y+WAND-1),y; k.zetob(grotmond(KLEI),MOND[0]-1,y+WAND-1,None,(3,2)); k.dicht[y+WAND-1,MOND[0]]=False
    for o,x,y,d in DECOR: k.zetob(o(),x,y,'rond',d)
    k.zetob(slinger(96),21,12,None); k.dicht[12,21]=k.dicht[12,26]=True; k.bezet[10:13,21:27]=True
    x,y=KRAAL; k.zetob(pirca(8),x,y,None,(8,1)); k.zetob(pirca(3),x,y+5,'rond',(3,1)); k.zetob(pirca(3),x+5,y+5,'rond',(3,1))
    for a in (x,x+7): k.zetob(pircazij(4),a,y+4,None); k.dicht[y+1:y+5,a]=True; k.bezet[y+1:y+5,a]=True
    k.bezet[y+1:y+6,x+1:x+7]=True
    vol=k.dicht|k.bezet|k.trap|k.p|k.nat.reshape(H,P,W,P).any((1,3))
    for x0,x1,n in GEUL: y=muur(k,x0,n); vol[y-2:y+WAND+2,x0-1:x1+2]=True
    k.dwars=[]
    for x,n,b in DWARS:                                         # een brok aan de voet van de wand sluit het randje waar geen gras kan staan
        ys=[y for y in range(H) if k.L[y,x]==n and not k.wand[y,x]]; k.dwars.append((x,min(ys),max(ys),b)); y=max(min(q for q in range(H) if k.L[q,c]==n and not k.wand[q,c]) for c in(x,x+1))
        if not vol[y:y+1,x:x+2].any(): k.zetob(kei(steen(k,x,y),0,32,24),x,y,'rond',(2,1)); vol[y,x:x+2]=True
        else: print('  dwars: geen plek voor brok',x,n,y)
    for lijst,o in ((BOMEN,BOOM),(DENNEN,DEN),(KEIEN,None)):
        for i,(x,y) in enumerate(lijst):
            z=(slice(y-(2 if o else 0),y+1),slice(x,x+2))
            if vol[z].any() or len(set(k.L[z].ravel()))>1: print('  geen plek',x,y,end=''); continue
            k.zetob(o[i%len(o)] if o else kei(steen(k,x,y),0,32,24),x,y,'rond',(2,1)); vol[z]=True
    zijkant(k)
    vrij=k.dicht|k.bezet|k.trap|(k.nat.reshape(H,P,W,P).any((1,3))); vrij|=sh(k.wand,1,0)
    for x0,x1,n in GEUL: y=muur(k,x0,n); vrij[y-2:y+WAND+2,x0-1:x1+2]=True
    for x,y in [*S['it'],*VRIJ]: vrij[y-1:y+2,x-1:x+2]=True
    for lo,hi,R,so in ((0,4,ICHU,1),(5,7,SGR,2)):
        m=np.zeros((H,W),bool)
        for q in GRASPLEK: m|=vlek(W,H,*q,int(q[0]),.3)&(k.L==k.L[int(q[1]),int(q[0])])
        for x,y0,y1,b in k.dwars: m|=vlek(W,H,x+.5,(y0+y1)/2,b,(y1-y0)/2+1.6,x,.35)&(k.L==k.L[y0,x])
        grasveld(k,m&(k.L>=lo)&(k.L<=hi),vrij,pol(R),so)
UITG=dict(west=([(8,98),(8,99)],'W'),oost=([(57,25),(57,26)],'O'),grot=([(MOND[0],int(RD[MOND[1]-1][MOND[0]])+WAND)],'D'))
VRIJ=[]
BOMEN=[(36,65),(21,58),(53,57),(17,38),(11,71),(54,78)]
DENNEN=[(31,32),(41,34),(44,33),(50,32),(53,31),(52,36),(18,15),(41,14),(36,18)]
KEIEN=[(14,58),(16,58),(15,36),(43,47),(57,64),(33,97),(37,19)]                           # gevallen brokken aan de voet van een wand
KRAAL=(47,82)                                                 # hoek linksboven van de schaapskraal
DECOR=[(apacheta,28,10,(2,1)),(apacheta,57,53,(2,1)),(chullpa,14,65,(3,2))]
VERBORGEN=[(56,52),(49,85),(30,9),(26,40),(13,66)]                                 # verborgen items (inhoud: sielo_inhoud.py)
S=G7['bergroute']=dict(m=(W,H),vastrots=True,dekgrond=(12,97),naleg=naleg,kleingolf=True,grasvlak=False,buiten='rots',seed=4,bio=['berg0','berg0','berg0','berg1','berg1','berg2','berg2','berg2'],wh=[2]+[WAND]*7,vlak=[(0,'r',0,0,W-1,H-1)],hf=hf,slinger=1.6,brug=True,klein=3,dicht=0,stenen=False,strooi=0,gras=float('inf'),
 w=[[(0,98),(8,98),(16,100),(24,100),(36,100),(42,97),(42,87),(40,87),(30,87),(22,87),(14,84),(14,71),(18,66),(22,70),(24,75),(32,76),(40,75),(48,67),(48,55),(38,55),(24,53),(22,52),(22,41),(12,40),(12,27),(22,25),(34,28),(46,27),(57,25),(64,25)],[(48,55),(54,53)],[(22,25),(26,14),(25,12)]],
 z=[(29,97,4,1.4),(29,39,4,2.4)],bed=[([(28,40),(28,val_y(4,28))],3),([(28,val_y(4,28)+4),(29,54),(32,57),(32,val_y(3,32))],3),([(32,val_y(3,32)+4),(33,val_y(2,33))],3),([(33,val_y(2,33)+4),(33,89),(28,91),(28,val_y(1,28))],3),([(28,val_y(1,28)+4),(28,97)],3)],
 stroom=[(x,b,val_y(n,x)-1,val_y(n,x)+WAND+2) for n,x,b in VAL],
 it=[(9,58),(24,13),(52,85),(40,97),(55,71),(47,41),(47,47),(33,17)],verborgen=VERBORGEN,ook=[(9,57),(38,44)],na=na)
def keuren(q):
    """loopt de kaart na zoals in het spel, met de sprongen erbij: alles bereikbaar, nergens vast, en hoeveel gras kun je niet ontwijken"""
    from spel import MBN
    import heapq
    G,D,E=q.geb; J=MBN['MB_JUMP_SOUTH']; gr=MBN['MB_TALL_GRASS']
    def buren(c):
        x,y=c
        for a,b in ((0,1),(0,-1),(1,0),(-1,0)):
            X,Y=x+a,y+b
            if not(0<=X<q.W and 0<=Y<q.H): continue
            if b==1 and G[Y,X]==J: yield (X,Y+1); continue
            if D[Y,X]: continue
            m,n=E[y,x],E[Y,X]
            if 1 in(m,n) or m and n and m!=n or (m==0)!=(n==0) and b==0: continue
            yield X,Y
    def dijk(s,kost=False):
        d={}; h=[(0,0,s)]
        while h:
            g,l,c=heapq.heappop(h)
            if c in d: continue
            d[c]=(g,l)
            for n in buren(c): n in d or heapq.heappush(h,(g+(kost and G[n[1],n[0]]&255==gr),l+1,n))
        return d
    U={u:cs[0] for u,cs in q.uit.items()}; al=dijk(U['west']); fout=[]
    for u,c in U.items():
        for v,e in U.items():
            if u!=v: d,g=dijk(c),dijk(c,True); fout+=[] if e in d else [(u,v)]; e in d and print(f'   {u}->{v}: {d[e][1]} stappen, minst gras {g[e][0]}')
    terug={}
    for c in al:
        for n in buren(c): terug.setdefault(n,[]).append(c)
    z={U['west']}; st=[U['west']]
    while st:
        for n in terug.get(st.pop(),()):
            if n not in z: z.add(n); st.append(n)
    vast=set(al)-z; los=[c for c in q.items if c not in al]; print('   bereikbaar',len(al),'vast',len(vast),sorted(vast)[:4],'items los',los,'fout',fout,'per vondst',len(al)//max(1,len(q.items)+len(VERBORGEN))); assert not(vast or los or fout)
    for t in VERBORGEN: assert any((t[0]+a,t[1]+b) in al for a,b in((0,0),(0,1),(0,-1),(1,0),(-1,0))),t
if __name__=='__main__': k=gebied(S,'bergroute'); klaar(k,sys.argv[1]); print(k.W,k.H,(k.W+15)*(k.H+14),k.trappen)
