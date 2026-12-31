"""Tweede kaartenbouwer (ronde 7): geen rechthoek met kliflijnen, maar een vrije vorm met vlakken boven elkaar.
Een gebied (dict): m=(breed,hoog)  buiten='mist'|'zee'|'lucht'|'sterren'|'diep'|'bos'|'rots' (wat er om het speelgebied ligt)
 bio=[biome per hoogte, laag naar hoog]  vlak=[(hoogte,vorm...)] met vorm ('v',cx,cy,a,b) vlek | ('s',[(x,y)..],breed) strook ; hoger wint
 w=[[(x,y)..]] = punten waar het pad langs moet; het pad zoekt zelf zijn weg en legt trappen waar het een wand op gaat
 z=[(vlek)] water; stroom=[(x,breed,y0,y1)] rivier met watervallen; o=[(functie,x,y,(b,d))]; h=[(gebouw,x,y)]; rand=[(x0,x1,y)] sprongrand (alleen omlaag)
 it=[(x,y)] items; wandh=rijen wand naar buiten; na=functie(k). Beelden: proef7.py"""
from bouwer import *
BIO={k:dict(v) for k,v in BIO.items()}                       # eigen kopie: proef7.py past biomen aan, de oude plekken (bouwer.plek) houden de hunne
def steen_(b): R=BIO[b]['ro']; return [kei(R,0,32,32),kei(R,1,32,32)]
import heapq
MIST=hx('ffffff','e8f0f8','d0e0f0','b0c8e0','90a8d0'); STERR=hx('f8f8ff','a8a0f0','382870','201848','100828'); DIEPZ=hx('a8f0f0','58c0d8','3888b8','285890','183060')
BUITEN={'mist':MIST,'zee':WV,'lucht':LUCHTB,'sterren':STERR,'diep':DIEPZ,'bladdiep':hx('387048','285840','204838','183830','102828')}
ZWEEFMIST={'mist'}                                            # achtergronden die als mistbanken getekend worden (dungeons.py voegt eigen kleuren toe)
def neer(m,n):
    o=m.copy()
    for d in range(1,n+1): o|=sh(m,d,0)
    return o
def wanden(S,N):
    """rijen wand onder elk vlak"""
    return (list(S.get('wh',[2]*N))+[2]*N)[:N]
def rechthoek(W,H,x0,y0,x1,y1): m=np.zeros((H,W),bool); m[max(0,y0):y1+1,max(0,x0):x1+1]=True; return m
def bollig(m,seed):
    """breekt lange rechte zijkanten en bovenkanten van een wolk: om en om steekt er een koepel uit (Jordi, 31 dec: "de rechte lijnen aan de zijkanten, waardoor de wolken een beetje afgekapt worden", "bovenkanten zien de rechte lijnen er soms ook gek uit"). De voorkant blijft recht: daar staan de trappen."""
    r=random.Random(seed); o=m.copy(); H,W=m.shape
    def rand(lijn,zet,maat):
        n=len(lijn); i=0
        while i<n:
            if not lijn[i]: i+=1; continue
            j=i
            while j<n and lijn[j]: j+=1
            if j-i>=maat[0]+2:
                a=i+r.randrange(0,2)
                while a+maat[0]<=j-1:
                    b=min(a+r.choice(maat),j-1)
                    for c in range(a,b): zet(c,1)
                    if b-a>=maat[0]+2:
                        for c in range(a+1,b-1): zet(c,2)
                    a=b+r.choice((1,2,2,3))
            i=j
    def bij(y,x):
        if 3<=y<H and 1<=x<W-1: o[y,x]=True
    for y in range(1,H): rand([bool(m[y,x] and not m[y-1,x]) for x in range(W)],lambda c,d,y=y:bij(y-d,c),(3,4,5,6))
    for x in range(1,W-1):
        for s in (-1,1): rand([bool(m[y,x] and not m[y,x+s]) for y in range(H)],lambda c,d,x=x,s=s:bij(c,x+s*d),(2,3,4,5))
    for _ in range(3): o|=sum(sh(o,a,c).astype(int) for a,c in ((1,0),(-1,0),(0,1),(0,-1)))>=3       # geen gaatjes van een vakje tussen twee bulten
    return o
def hoogtes(S):
    W,H=S['m']; L=np.full((H,W),-1)
    for q in S['vlak']:
        n,s=q[0],q[1]; m=vlek(W,H,*q[2:6],seed=len(L)+int(q[2]*3+q[3]),ruw=.2) if s=='v' else rechthoek(W,H,*q[2:6]) if s=='r' else weg(W,H,q[2],b=q[3])
        L[m]=np.maximum(L[m],n)
    for x,b,y0,y1 in [*S.get('stroom',()),*S.get('recht',())]: c=L[:,x+b//2].copy(); L[max(0,y0):y1+1,x-1:x+b+1]=c[max(0,y0):y1+1,None]
    if 'weg' in S: L[S['weg'](W,H)]=-1                            # daar komt geen vloer (dungeons.py: rand van de kaart)
    if 'hf' in S: L=np.maximum(L,S['hf'](W,H))                    # eigen hoogtefunctie (contouren), zie lacaltura.py
    N=L.max(); T=[None]*(N+1); boven=np.zeros((H,W),bool); WH=wanden(S,N+1)
    for n in range(N,-1,-1):                                    # onder elk vlak is plaats voor zijn wand en een richel
        m=schoon(L>=n); b=neer(boven,(WH[n+1] if n<N else 2)+1); m|=b if n<N else False
        for _ in range(2): m=~schoon(~m)
        if S.get('bollig'): m=bollig(m,S.get('seed',5)*31+n)
        T[n]=m; boven=m
    L[:]=-1
    for n in range(N+1): L[T[n]]=n
    wand=np.zeros((H,W),bool)                                   # de rijen onder een vlak zijn wand
    for n in range(N+1): wand|=neer(T[n],WH[n])&~T[n]
    return L,T,wand
def zoekpad(L,vrij,wand,a,b,WH,ruis,glad):
    """goedkoopste pad van 2 breed; een wand mag alleen recht omhoog of omlaag, met een trap"""
    H,W=L.shape; van={a:None}; D={a:0}; q=[(0,a)]
    ok=lambda x,y:0<=x<W-1 and 0<=y<H-1 and vrij[y:y+2,x:x+2].all() and L[y,x]==L[y+1,x]==L[y,x+1]==L[y+1,x+1]
    while q:
        d,(x,y)=heapq.heappop(q)
        if d>D[x,y]: continue
        if abs(x-b[0])+abs(y-b[1])<=1: b=(x,y); break
        kan=[]
        for dx,dy in ((0,-1),(0,1),(-1,0),(1,0)):
            n=(x+dx,y+dy)
            if ok(*n) and L[n[1],n[0]]==L[y,x]: kan.append((n,1+ruis[n[1],n[0]]+glad[n[1],n[0]],None))
        for s in (-1,1):                                        # trap: 2 rijen wand ertussen
            n_=L[y,x]+(s<0)
            if not 0<=n_<len(WH): continue
            h=WH[n_]; Y=y-2-h if s<0 else y+2+h
            if ok(x,Y) and L[Y,x]-L[y,x]==-s:
                t=y-h if s<0 else y+2; c=wand[t:t+h,max(0,x-1):x+3]
                if c.all() and (L[t+h,max(0,x-1):x+3]==L[t+h,x]).all() and (L[t-1,max(0,x-1):x+3]==L[t-1,x]).all(): kan.append(((x,Y),7+h,(x,t,h)))
        for n,c,t in kan:
            e=d+c
            if e<D.get(n,1e9): D[n]=e; van[n]=((x,y),t); heapq.heappush(q,(e,n))
    else: return None
    p=[b]; tr=[]
    while van[p[-1]]: c,t=van[p[-1]]; p.append(c); t and tr.append(t)
    return p,tr
def wolkstukken():
    """verschillende stukken wolkenvloer van 32x32 (Jordi, 31 dec: "zorg ervoor dat niet elk stukje wolk hetzelfde eruit ziet"): 0 licht, 1 vlak, 2 schaduw"""
    yy,xx=np.mgrid[0:32,0:32]; U=[]
    def bult(t,B):                                              # platte wolkenbult: licht bovenop, zachte schaduw onder de bollen
        v=np.zeros((32,32),bool)
        for x,y,R in B: v|=(xx-x)**2+((yy-y)*1.25)**2<=R*R
        o=np.zeros_like(v); o[:-2]=v[2:]; ond=v&~o; o2=np.zeros_like(v); o2[2:]=v[:-2]; t[v&~o2]=0; t[ond]=2
    def veeg(t,x,y,b):                                          # dunne sliert
        t[y,x:x+b]=2; t[y+1,x+2:x+b-3]=2; t[y-1,x+1:x+b-2]=0
    for B,V in (([(10,15,7),(19,12,8),(25,17,5)],[]),([],[(5,9,13),(12,23,9)]),([(8,9,5),(14,8,4)],[(17,25,11)]),([(21,21,7),(13,23,5)],[(3,8,9)]),([],[(14,14,14)]),
                ([(8,20,5),(16,17,8),(24,21,5)],[]),([(23,8,5)],[(4,19,8)]),([],[(3,26,10)]),([(12,12,8),(20,15,6)],[(16,27,10)]),([],[]),([],[(2,7,10)]),([],[(19,25,9)])):   # ook rustige stukken: daar mag een los wolkje liggen
        L=[]                                                    # los per vorm, zodat een vorm er heel staat of helemaal niet
        for q in ([B] if B else []): t=np.ones((32,32),int); bult(t,q); L.append(t)
        for q in V: t=np.ones((32,32),int); veeg(t,*q); L.append(t)
        U.append(L)
    return U
def wolkland(k,T,d=26,hoger=None):
    """vlak van bolle wolken: ronde randen, dikke zachte onderkant"""
    W_=WOLKR; m=np.zeros((k.ph+64,k.pw+64),bool); yy,xx=np.mgrid[-15:16,-15:16]
    for y,x in zip(*np.nonzero(T)):
        R=(13,10,12,11)[(x+2*y)%4]; Y,X=y*P+8+32,x*P+8+32; m[Y-15:Y+16,X-15:X+16]|=xx**2+yy**2<=R*R
        if y+1<k.H and x+1<k.W and T[y:y+2,x:x+2].all(): m[Y:Y+17,X:X+17]=True
    m=m[32:-32,32:-32]; u=m.copy(); dep=np.zeros(m.shape,int)
    for q in range(1,d+1): s=sh(m,q,0); nw=s&~u; dep[nw]=q; u|=s
    rondje=((k.xx%16-8)**2)//9; w=u&~m; z=dep+rondje; k.zet(w,W_[2]); k.zet(w&(z>9),W_[3]); k.zet(w&(z>19),W_[4]); k.zet(w&(dep<=2),W_[1]); lk=w&(sh(~u,0,2)|sh(~u,0,-2)); k.zet(lk,W_[3])
    binnen=m.copy()
    if hoger is not None:                                       # en niet half onder de hogere laag en zijn wand door
        z=np.zeros(m.shape,bool); q=np.kron(hoger,np.ones((P,P),bool))
        for a in (0,16,32): z|=sh(q,a,0)
        binnen&=~z
    #                                             # alleen hele vakjes van 8 ver van de rand: rust langs de rand, en minder losse tegels
    for a in range(1,4): binnen&=sh(m,a*4,0)&sh(m,-a*4,0)&sh(m,0,a*4)&sh(m,0,-a*4)
    h8,w8=m.shape[0]//8,m.shape[1]//8; binnen=np.kron(binnen[:h8*8,:w8*8].reshape(h8,8,w8,8).all((1,3)),np.ones((8,8),bool))
    ST=wolkstukken(); r=random.Random(k.W*7+k.H); BH,BW=m.shape[0]//32+1,m.shape[1]//32+1; keus=np.zeros((BH,BW),int); t=np.ones((BH*32,BW*32),int)
    for y in range(BH):                                         # nooit hetzelfde stuk naast, boven of schuin naast elkaar
        for x in range(BW):
            buur={keus[v,u] for v,u in ((y,x-1),(y-1,x),(y-1,x-1),(y-1,min(BW-1,x+1)),(y,x-2)) if v>=0 and u>=0}; keus[y,x]=r.choice([q for q in range(len(ST)) if q not in buur]); 
            for v in ST[keus[y,x]]:
                yy_,xx_=np.nonzero(v!=1); Y=yy_+y*32; X=xx_+x*32
                if Y.max()<m.shape[0] and X.max()<m.shape[1] and binnen[Y,X].all(): t[Y,X]=v[yy_,xx_]
    t=t[:m.shape[0],:m.shape[1]]
    for q in range(3): k.zet(m&(t==q),W_[q])
    k.zet(m&edge(m,4)&~sh(m,-5,0),W_[0]); k.zet(m&edge(m,3),W_[0]); return m
WOLKR=hx('ffffff','fff4f8','f8d8f0','d8b0e8','a088d0'); NEVELP=hx('783090','c04890','c04890','c04890','c04890')
def achtergrond(k,soort,seed=3,ramp=None):
    R=ramp or BUITEN[soort]; v=np.ones((k.ph,k.pw),bool); t=np.full((32,32),2); yy,xx=np.mgrid[0:32,0:32]
    if soort in ZWEEFMIST:
        for px,py,L_ in ((0,5,20),(16,14,18),(4,25,16)):
            u=(xx-px)%32; b=(yy-py)%32; h=(4*np.sin(np.clip(u/L_,0,1)*3.14)).astype(int); t[(u<L_)&(b<=h+1)&(b>=0)]=1; t[(u<L_)&((py+0-yy)%32<h)]=0; t[(u<L_)&(b==h+2)&(h>0)]=3
        k.textuur(v,t,R,2)
    elif soort=='sterren':
        r=random.Random(seed); t=np.full((64,64),3)
        for i in range(34): t[r.randrange(1,63),r.randrange(1,63)]=(1,2,1,2,2)[i%5]
        for x,y in ((12,20),(47,51),(40,9)): t[y,x-1:x+2]=1; t[y-1:y+2,x]=1; t[y,x]=0
        k.textuur(v,t,R,3)
        for X,Y,a,b in ((.2,.35,20,8),(.62,.5,26,9),(.45,.9,24,7),(.85,.12,16,6)):   # nevels
            m=vlek(k.W,k.H,int(X*k.W),int(Y*k.H),a,b,int(a),.35); q=rond(m); k.zet(q&((k.xx+k.yy)%2==0),R[2]); q=erod(q,14); k.zet(q&((k.xx+k.yy)%2==0),NEVELP[0]); q=erod(q,12); k.zet(q&((k.xx+k.yy)%2==0),NEVELP[1])
    elif soort=='lucht':                                        # avondlucht in banden, met verre wolken op elke grens
        ba=[LUCHT_[0]]*3+[LUCHT_[1]]*3+[LUCHT_[2]]*2+[LUCHT_[3]]*2; n=len(ba); hh=k.ph//n+1
        for i,c in enumerate(ba): k.zet((k.yy>=i*hh)&(k.yy<i*hh+hh),c)
        r=random.Random(2)
        for i in range(1,n):
            c=ba[i]; o=ba[i-1]
            if c==o:                                            # losse verre wolkjes
                for q in range(3): X,Y=r.randrange(k.pw//16)*16,i*hh//16*16; k.zet(((k.xx-X)/26)**2+((k.yy-Y)/7)**2<=1,LUCHT_[4]); k.zet((((k.xx-X-14)/16)**2+((k.yy-Y+5)/7)**2<=1),LUCHT_[4])
            else: X=(k.xx%64); d=np.minimum.reduce([np.hypot(X-a,(k.yy-i*hh-4)*1.3)-q for a,q in ((8,12),(30,17),(52,11),(72,12),(-12,11))]); k.zet((d<=0)&(k.yy<i*hh+4),c)
    elif soort=='bladdiep':                                     # de jungle diep onder je: donkere kruinen
        for cx,cy,a in ((6,7,7),(22,5,8),(14,20,8),(30,20,7),(-2,20,7),(6,30,7),(6,-2,7),(24,31,6),(24,-1,6)):
            d=np.hypot(xx-cx,(yy-cy)*1.1); q=d<=a; l=(-(xx-cx)*.5-(yy-cy)*.9)/a; t[q]=np.where(l>.45,1,np.where(l>-.3,2,3))[q]; t[q&(d>a-1)&(l<0)]=4
        k.textuur(v,t,R,2)
    elif soort=='diep': 
        for px,py in ((4,6),(20,22)): u=(xx-px)%32; b=(yy-py)%32; t[(b==0)&(u<8)]=3; t[(b==1)&(u>2)&(u<11)]=3
        k.textuur(v,t,R,3)
    else: k.nat|=v; k.water(v,R,False)
def paar(b): B=BIO[b]; return B['G'],B['PP']
def gebied(S,naam):
    W,H=S['m']; k=Kaart(W,H,naam); r=random.Random(S.get('seed',5)); L,T,wand=hoogtes(S); N=len(T); WH=wanden(S,N); bio=(S['bio']+[S['bio'][-1]]*N)[:N]; bt=S.get('buiten','rots'); zweef=bt in BUITEN; k.L=L; k.zuinig=True; k.kleingolf=S.get('kleingolf',False); k.grasvlak=S.get('grasvlak',k.kleingolf); k.vastrots=S.get('vastrots',False); k.padramp=[BIO[b]['PP'] for b in bio]
    leegm=np.zeros((H,W),bool); land=(L>=0)&~wand if not zweef else (L>=0)&~(neer(np.zeros_like(wand),0)|np.any([neer(T[n],WH[n])&~T[n]&(L<n) for n in range(1,N)]+[leegm],0))
    if bt=='rots':
        rots=L<0; 
        for _ in range(3):
            for y in range(1,H-3):
                for x in range(W):
                    if rots[y,x] and not rots[y-1,x] and not(rots[y+1,x] and rots[y+2,x]): rots[y,x]=False
        achter=~rots&(sh(rots,-1,0)|sh(rots,-2,0)); L[(L<0)&~rots]=0; L[achter]=-1; land=~rots&~achter&~np.any([neer(T[n],WH[n])&~T[n] for n in range(1,N)]+[leegm],0)
    if S.get('zij'):                                            # wanden met zijkant (als Emerald): de cel ernaast is ook wand
        for n in range(1,N): E=neer(T[n],WH[n]); land&=~((sh(T[n],0,1)|sh(T[n],0,-1))&~E)
    wd=(L>=0)&~land
    # water: vijvers en stromen
    nat=leegm.copy()
    for q in S.get('z',()): nat|=vlek(W,H,*q[:4],seed=int(q[0]),ruw=.22)
    for q in S.get('bed',()): nat|=weg(W,H,q[0],b=q[1])
    if 'natf' in S: nat|=S['natf'](W,H)&(L>=0)
    nw=wd.copy(); nw|=sh(wd,1,0)|sh(wd,-1,0); nat=schoon(nat&land&~nw); str_=leegm.copy()
    for x,b,y0,y1 in S.get('stroom',()): str_[max(0,y0):y1+1,x:x+b]=True
    str_&=L>=0; nat|=str_&land; val=str_&wd; val|=str_&(sh(val,1,0)&(sh(val,-1,0)|sh(val,-2,0))|sh(val,2,0)&sh(val,-1,0)); nat&=~val      # een richel van 1 of 2 rijen in een val valt weg: één doorgaande val
    bez=leegm.copy(); huizen=[]; ob=[]
    for n,x,y in S.get('h',()):
        o=geb(n); w,h=(o.w+15)//16,(o.h+7)//16; bez[max(0,y-h+1):y+1,x:x+w+(1 if S.get('erf') and w%2==0 else 0)]=True; huizen.append((n,o,x,y,w,h))
        if not land[y-1:y+2,x:x+w].all() or len(set(L[y-2:y+2,x:x+w].ravel()))>1: print(naam,'gebouw',n,x,y,'staat niet vlak')
    for q in S.get('o',()):
        o=q[0](); x,y=q[1:3]; d=q[3]; ob.append((o,x,y,d,q[4] if len(q)>4 else 'gebouw')); 
        if d[0]: bez[max(0,y-d[1]):y+1,x:x+(o.w+15)//16]=True
    # paden
    ruis=np.random.default_rng(S.get('seed',5)).random((H//4+2,W//4+2)); ruis=np.kron(ruis,np.ones((4,4)))[:H,:W]*S.get('slinger',2.5); rand=~land|nat; glad=sum(sh(rand,a,b,True).astype(int) for a,b in ((1,0),(-1,0),(0,1),(0,-1),(-2,0),(0,-2)))*.5
    p=leegm.copy(); trap=[]; vr=land&~(nat&~leegm)&~bez if not S.get('brug') else land&~bez; ruis=ruis+np.where(nat,5,0)
    def leg(a,b):
        q=zoekpad(L,vr,wd,a,b,WH,np.where(p,-.6,ruis)+.7,np.where(p,0,glad))
        if not q: print('  ',naam,'geen pad',a,b,'vrij',vr[a[1],a[0]],vr[b[1],b[0]],'hoogtes',L[a[1],a[0]],L[b[1],b[0]]); return
        for x,y in q[0]: p[y:y+2,x:x+2]=True
        for t in q[1]:
            if t not in trap: trap.append(t)
    for pts in S.get('w',()):
        for a,b in zip(pts,pts[1:]): leg(a,b)
    for n,o,x,y,w,h in huizen:
        if n=='boot': continue
        c=sorted(((abs(a-x-w//2)+abs(b-y-1),int(a),int(b)) for b,a in zip(*np.nonzero(p&((L==L[min(y+1,H-1),x+w//2]) if S.get('zij') else True)))))
        if c and y+2<H: leg((x+w//2,y+1),c[0][1:]) if vr[y+1:y+3,x+w//2:x+w//2+2].all() else leg((x+w//2-1,y+1),c[0][1:])
    if S.get('erf'):                                            # pad loopt in een strook van drie cellen door tot onder de drempel
        for n,o,x,y,w,h in huizen: d=x+w//2; p[y:min(H,y+3),max(0,d-1):d+2]|=land[y:min(H,y+3),max(0,d-1):d+2]
    if 'grot' in S and S.get('padtrap'): x,y=S['grot']; p[y+1:y+4,x:x+2]|=land[y+1:y+4,x:x+2]      # tot aan de grotmond
    for cx,cy,a,b in S.get('plein',()): p|=vlek(W,H,cx,cy,a,b,5,.12)&land&~nat&(~bez if not S.get('erf') else True)
    if zweef: achtergrond(k,bt,ramp=S.get('zeek'))
    k.ramps=[MIST] if bt=='mist' else [S.get('zeek') or BUITEN[bt]] if zweef else []
    for b in set(bio): k.ramps+=[*paar(b),BIO[b]['W']]
    wolk='wolk' in bio; pm=rond(p) if p.any() else np.zeros((k.ph,k.pw),bool); brug,nat=jungle.bruggen(p,nat,S.get('klein',6)) if S.get('brug') else (p&nat,nat); k._vrij=pm|(rond(nat) if nat.any() else False)
    for n in range(N):
        B=BIO[bio[n]]; G,PP=B['G'],B['PP']; tm=T[n] if n or zweef or bt=='rots' else np.ones((H,W),bool)
        if bt=='rots' and n==0: tm=np.ones((H,W),bool)
        if 'landf' in S: S['landf'](k,T[n])
        elif bio[n]=='wolk': wolkland(k,T[n],hoger=T[n+1] if n+1<N else None)
        else: k.gras(rond(tm),G,B['n'][0],8+n,spik=B['n'][1])
        pn=p&(L==n)
        for x,y,h in trap:
            if S.get('padtrap'): pn[y+h:y+h+2,x:x+2]&=L[y+h,x]==n; pn[max(0,y-2):y+h,x:x+2]|=L[y-1,x]==n; pn[y:y+h+2,x:x+2]|=L[y+h,x]==n
            else: pn[max(0,y-2):y+h+2,x:x+2]|=(L[y-1,x]==n)|(L[y+h,x]==n)
        pn&=~(nat&~brug)
        if pn.any() and bio[n] not in('wolk','diepzee'): k.pad(pn&neer(T[n],WH[n]+1),PP,G,B['pad'])
        nn=nat&(L==n)
        if nn.any():
            wm=rond(nn|val&(neer(T[n],WH[n])|sh(nn,2,0)|sh(nn,-2,0))) if val.any() else rond(nn); oev=(sh(wm,3,0)|sh(wm,-3,0)|sh(wm,0,3)|sh(wm,0,-3))&~wm; k.zet(oev,PP[1]); k.water(wm,B['W'],True,5); k.dicht|=nn
        h=WH[n]
        if bio[n]!='wolk' and 'landf' not in S and (n or zweef):
            q=T[n]|neer(T[n],h); R=S['kk'][n] if 'kk' in S else B['K']
            if n==0 and zweef and S.get('strand'): 
                m=rond(T[0]); 
                for e,c in ((7,(S.get('zeek') or WV)[1]),(4,(S.get('zeek') or WV)[0])):
                    q_=m.copy()
                    for a,b in ((e,0),(-e,0),(0,e),(0,-e),(e*7//10,e*7//10),(-e*7//10,e*7//10),(e*7//10,-e*7//10),(-e*7//10,-e*7//10)): q_|=sh(m,a,b)
                    k.zet(q_&~m,c)
            else: k.klif(q,R,ROTS if bio[n]!='ruine' else PIRCA,G,h=h*16,gras=bio[n] not in('ruimte','diepzee'),deksteen=bio[n]=='ruine',topcel=T[n])
    if bt=='rots':
        WA=S.get('wandk',BIO[bio[0]]['K']); DAK=S.get('dak',DK_); k.ramps.append(DAK); vr_=k._vrij; k._vrij=np.zeros((k.ph,k.pw),bool); klifset(k,[rots],WA,ROTS,DAK,k._vrij,vol=True); top=rond(np.vstack([rots[2:],np.repeat(rots[-1:],2,0)])); k.gras(top,DAK,0,0,spik=0); k.zet(top&edge(top,2),WA[2]); k.zet(top&edge(top,1),WA[4]); k._vrij=vr_; k.dicht|=rots
    k.dicht|=wd
    if zweef: k.dicht|=(L<0) if bt!='zee' else False
    k.dicht|=(L<0)&~leegm if bt!='zee' else False
    k.wand|=wd; k.niv=np.where(L>=0,L%5,0)
    for y in range(H):                                          # watervallen
        x=0
        while x<W:
            if val[y,x] and not val[y-1,x]:
                a=x
                while x+1<W and val[y,x+1] and not val[y-1,x+1]: x+=1
                e=y
                while e+1<H and val[e+1,a]: e+=1
                S.get('watervalf',terras.val)(k,a*P,(x+1)*P,y*P-2,(e-y+1)*P+4,BIO[bio[max(0,L[y-1,a])]]['W'])
            x+=1
    k.dicht|=val; k.bezet|=val
    for x,y,h in trap: k.stairs(x,y,2,(WOLKR if bio[L[y-1,x]]=='wolk' else BIO[bio[L[y-1,x]]]['ro'] if bio[L[y-1,x]] not in('ruine','puna','gloed','wolk') else STEEN),h)
    if brug.any(): k.nat[:]&=~np.kron(brug,np.ones((P,P),bool)); jungle.vlonder(k,brug); k.bezet|=brug
    if S.get('voor'): S['voor'](k)
    k.gebouwen=[]
    for n,o,x,y,w,h in huizen: k.zetob(o,x,y,'gebouw' if n!='boot' else None,(w,min(5,max(3,(o.h-24)//16))),deur=x+w//2,dx=0); k.gebouwen.append((n,x+w//2,y))
    for o,x,y,d,sc in ob: k.zetob(o,x,y,sc,d if d[0] else None)
    for x0,x1,y in S.get('rand',()): sprongrand(k,x0,x1,y,BIO[bio[max(0,L[y,x0])]])
    k.houd=list(S.get('it',())); 
    for x,y in k.houd: k.zetob(item(),x,y,None,(1,1))
    # begroeiing per hoogte
    verb=p|nat|(L<0)|wd|bez|(S['vrij'](W,H) if 'vrij' in S else leegm); k.p=p; k.trappen=trap
    c_=k.a[...,:3].reshape(H,16,W,16,3).transpose(0,2,1,3,4); k.rein=(c_==c_[:,:,:1,:1]).all((-1,-2,-3))    # effen cellen: daar mag een boom staan
    for n in range(N):
        B=BIO[bio[n]]; hier=(L==n); anders=verb|~hier; BM=B['bm'](); area=hier.sum(); f=S.get('dicht',1)*B['dicht']
        for cx,cy,a,b in S.get('bos',()): m=vlek(W,H,cx,cy,a,b,int(cx),.3)&leeg(k,anders); m.any() and bosrand(k,m,BM[:1])
        pts=[(int(x),int(y)) for y,x in zip(*np.nonzero(hier))]; r.shuffle(pts); bomen_(k,anders,pts[:int(area*.08*f)],BM); bio[n] not in('stad','baai') and S.get('stenen',True) and bomen_(k,anders,pts[-int(area/100)-1:],steen_(bio[n]))
        rm=pts[:]; r.shuffle(rm); gm=leegm.copy(); gp=[]
        for x,y in rm[:400]:
            if len(gp)>=area/S.get('gras',150): break
            if all(abs(x-a)+abs(y-b)*1.5>10 for a,b in gp): gp.append((x,y)); gm|=vlek(W,H,x,y,r.uniform(2.5,5),r.uniform(1.5,3),x,.3)
        near=nat|sh(nat,1,0)|sh(nat,-1,0)
        if B['gr']: grasveld(k,gm&hier,anders|near,pol(B['gr']) if not callable(B['gr']) else B['gr'](),B['so'])
        strooi(k,anders|~k.rein,B['st'](),S.get('strooi',.05),S.get('seed',7)+n)
    if bt=='bos':
        m=(L<0)&~k.bezet; BM=BIO[bio[0]]['bm'](); bosrand(k,m,BM)
    if S.get('na'): S['na'](k)
    return k
LUCHT_=[hx(*[c]*5)[0] for c in ('68a8f0','98c0f8','d8c8f8','f8d0d8','c8e0ff')]
def bomen_(k,verb,pts,objs):
    """als bomen, maar het hele beeld (ook kruin en schaduw) staat op effen grond en niet over een andere boom"""
    vol=getattr(k,'vol',None); vol=k.vol=np.zeros((k.H,k.W),bool) if vol is None else vol; v=leeg(k,verb)
    for x,y in pts:
        o=objs[(x+y)%len(objs)]; w,h=(o.w+15)//16,(o.h+15)//16
        if x+w>=k.W or y-h+1<1 or y+1>=k.H: continue
        z=(slice(y-h+1,y+1),slice(x,x+w))
        if k.rein[y-h+1:y+2,x:x+w+1].all() and not vol[z].any() and v[y,x:x+w].all() and not k.bezet[z].any(): k.zetob(o,x,y,'rond',(w,1)); vol[z]=True; v[z]=False
DK_=hx('584868','483858','382848','281c38','180c28')
def sprongrand(k,x0,x1,y,B):
    """lage rand waar je alleen omlaag overheen springt"""
    R=B['K']; X0,X1,Y=x0*P,(x1+1)*P,y*P; k.g.r(X0,Y+4,X1-1,Y+13,R[4]); k.g.r(X0+1,Y+5,X1-2,Y+12,R[2]); k.g.r(X0+1,Y+5,X1-2,Y+6,B['G'][0])
    for x in range(X0+4,X1-2,8): k.g.r(x,Y+8,x,Y+11,R[3]); k.g.r(x+2,Y+8,x+4,Y+9,R[1])
    k.g.r(X0,Y+14,X1-1,Y+14,B['G'][2]); k.dicht[y,x0:x1+1]=True; k.bezet[y,x0:x1+1]=True; k.sprong=getattr(k,'sprong',[])+[(x,y) for x in range(x0,x1+1)]
def glijbaan(k,x0,x1,y,h,B,O,laag=2):
    """aardverschuiving in een wand van h rijen (oneven): een baan losse aarde met lage randen waar je alleen omlaag overheen springt.
    y = eerste rij van de wand; B = bioom boven, O = bioom eronder"""
    G,R,A=B['G'],B['K'],O['PP']; X0,X1=x0*P,(x1+1)*P-1; Y0=y*P; HH=h*P; zij=(1,1,2,3,3,2,2,3,4,4,3,2,1,1,2,2)
    if B['G'] is BIO['sneeuw']['G']: A=B['PP']                        # vanaf de sneeuw komt er sneeuw mee
    for j in range(HH):
        l,r=X0+zij[j//2%16],X1-zij[(j//2+7)%16]; k.g.r(X0,Y0+j,l,Y0+j,R[3]); k.g.r(r,Y0+j,X1,Y0+j,R[2]); k.g.p(l,Y0+j,R[4]); k.g.p(r,Y0+j,R[4]); k.g.r(l+1,Y0+j,r-1,Y0+j,A[1]); k.g.p(l+1,Y0+j,A[2]); k.g.p(l+2,Y0+j,A[2])
    for i,x in ((i,X0+q) for i,q in enumerate((3,9,14,19,25,30,35,41,46)) if 6<q<X1-X0-6):                   # strepen in de richting waarin de aarde schuift
        for j0 in range(3+i*5%9,HH-7,13): k.g.r(x,Y0+j0,x,Y0+j0+3+i%2*2,A[2]); k.g.r(x+1,Y0+j0+1,x+1,Y0+j0+3,A[0])
    for x in range(X0,X1+1): f=(3,4,5,4,3,2,3,5,4,3,4,5,3,2,3,4)[x%16]-1; k.g.r(x,Y0,x,Y0+f,G[1 if x%2 else 2]); k.g.p(x,Y0+f+1,A[3])
    for j in range(0,h,2):                                      # de rand zelf: licht van boven, donkere voorkant
        for x in range(X0+4,X1-3):
            Y=Y0+j*P+8+(0,0,1,1,1,0,0,-1)[x%16//2]; k.g.p(x,Y-1,A[0]); k.g.r(x,Y,x,Y+4,A[3]); k.g.p(x,Y+5,A[4]); (x%16//2+j)%5==0 and k.g.r(x,Y+1,x,Y+3,A[2])
        k.dicht[y+j,x0:x1+1]=True; k.sprong=getattr(k,'sprong',[])+[(x,y+j) for x in range(x0,x1+1)]
    for q in range(11):                                         # waaier van losse grond aan de voet
        e=int(3-3*q/10*(1 if q<6 else 2.6)); k.g.r(X0-e+1,Y0+HH+q,X1+e-1,Y0+HH+q,A[1] if q<9 else A[2])
    for x,q in ((X0+6,3),(X0+15,6),(X1-9,4),(X1-20,2)): k.g.r(x,Y0+HH+q,x+1,Y0+HH+q,A[2]); k.g.p(x,Y0+HH+q-1,A[0])
    for j in range(y,y+h):
        for x in range(x0,x1+1): k.dicht[j,x]=(j-y)%2==0; k.wand[j,x]=False; k.bezet[j,x]=True; k.niv[j,x]=laag
    k.bezet[y+h,x0-1:x1+2]=True; k.geul=getattr(k,'geul',[])+[(x0,x1,y,h)]
def klaar(k,uit,s=1): k.leg(); a=k.g.a.copy(); m=k.b.a[...,3]>0; a[m]=k.b.a[m]; i=Image.fromarray(a).convert('RGB'); i.save(uit); return i
