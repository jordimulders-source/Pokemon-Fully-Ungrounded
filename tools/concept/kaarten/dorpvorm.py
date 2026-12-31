"""Dorpen met een eigen vorm (31 dec, Jordi: "alle steden zijn vierkant, dat moet niet"). Geen vlak met een boomrand eromheen: de plek zelf bepaalt de vorm.
San Picante (woestijndorp) = drie kamers in een kronkelende kloof. Terrazul (kloofdorp) = terrassen die verspringen in een kloofwand.
python3 dorpvorm.py <uit.png> <plek> [relief]    (relief = alleen hoogtes als tekst)"""
from landschap import *
import landschap,dorp
from proef7 import G7
from markt import slinger
MESA=hx('ffd0a0','f4b080','d88a5c','a05c44','583034'); MESAP=hx('ffe0b8','f8c898','e0a070','b07050','704038')
BIO.update(kloofz=dict(BIO['woestijn']),mesa=dict(BIO['woestijn'],G=MESA,PP=MESAP),terras=dict(BIO['puna']),top=dict(BIO['puna']))
def baan(W,H,pts,b):
    """strook van b breed met de punten als hartlijn"""
    return weg(W,H,[(x-b//2,y-b//2) for x,y in pts],b=b)
def af(m):
    """afstand (in cellen) tot het masker"""
    d=np.full(m.shape,99); u=m.copy(); d[u]=0
    for q in range(1,12): u=u|sh(u,1,0)|sh(u,-1,0)|sh(u,0,1)|sh(u,0,-1); d[u&(d==99)]=q
    return d
def trede(L):
    """randen in stappen van twee cellen: de stenen herhalen per twee cellen"""
    return np.repeat(np.repeat(L[::2,::2],2,0),2,1)[:L.shape[0],:L.shape[1]]
def gang(hf,S,x,y,d):
    """alle vloercellen naast elkaar rond (x,y): een uitgang is zo breed als de kloof zelf, geen onzichtbare muur naast het pad"""
    L,T,w=hoogtes(S); ok=lambda a,b:0<=a<S['m'][0] and 0<=b<S['m'][1] and L[b,a]==L[y,x] and not w[b,a]; dx,dy=(1,0) if d in 'NZ' else (0,1); i=j=0
    while i<22 and ok(x-dx*(i+1),y-dy*(i+1)): i+=1          # hooguit 45 cellen: warpnummers 126 en 127 zijn van de engine
    while j<22 and ok(x+dx*(j+1),y+dy*(j+1)): j+=1
    W,H=S['m']; return [(a,b) for a,b in ((x+dx*q,y+dy*q) for q in range(-i,j+1)) if 8<=a<=W-9 and 6<=b<=H-7],d
def rand_dicht(q):
    """buiten de uitgangen loopt de kaart nog acht cellen door voor de camera: daar kom je niet"""
    d=q.geb[1]; d[:6]=d[-6:]=True; d[:,:8]=d[:,-8:]=True
# ---- aankleden: eerst het dorp (dorp.py), dan bomen, gras en strooisel
def inrichten(k,S,B,mid,gym=(),bomen=.05,strooisel=.03,grasvl=(),kaal=()):
    W,H=k.W,k.H; st=S['startcel']; verb=k.p|(k.L<0)|k.wand; nat=k.nat.reshape(H,P,W,P).any((1,3))&((k.L<0)|(S.get('buiten')!='zee')); r=random.Random(S['seed'])
    k.houd+=[c for c in S.get('mens',())]; brug=getattr(k,'brugcel',np.zeros((H,W),bool)); verb=verb|kliprand(k)|brug
    for q in range(2): brug=grens(brug)
    verb=verb|brug
    hz=[(x,y,x-geb(n).w//32,(geb(n).w+15)//16) for n,x,y in k.gebouwen if n not in gym and not n.startswith(('pc','mart'))]
    uit=np.zeros((H,W),bool)
    for cs,_ in S['uitg'].values():
        for x,y in cs: uit[max(0,y-3):y+4,max(0,x-3):x+4]=True      # niets voor een uitgang
    los=np.ones((H,W),bool)                                     # alleen spullen waar je kunt komen
    for x,y in k.bereik(st): los[y,x]=False
    k.dorp=dorp.aankleden(k,S['thema'],k.p,st,mid,hz,nat|kliprand(k)|brug|grens(nat)|uit|los)
    verb=verb|nat
    for cs,_ in S['uitg'].values():
        for x,y in cs: verb[max(0,y-2):y+3,max(0,x-2):x+3]=True
    for n_,X,Y in k.dorp: verb[max(0,Y-1):Y+4,max(0,X-2):X+dorp.DING[n_][1]+1]=True
    b=k.bereik(st); vloer=np.zeros((H,W),bool)
    for x,y in b: vloer[y,x]=True
    pts=[(x,y) for y in range(3,H-1) for x in range(1,W-2)]; r.shuffle(pts); BM=B['bm']()+[]; ro=steen_(S['b'])
    boven=[c for c in pts if not vloer[c[1],c[0]]]; onder_=[c for c in pts if vloer[c[1],c[0]]]
    bomen_(k,verb,boven[:int(len(boven)*bomen*1.6)],BM+ro); 
    n0=len(b)
    for x,y in onder_[:int(len(onder_)*bomen)]:                  # op de vloer nooit een doorgang dicht
        oud=k.dicht.copy(); k.dicht[y,x:x+2]=True; z=len(k.bereik(st)); k.dicht=oud
        if z>=n0-3: q=len(k.ob); bomen_(k,verb,[(x,y)],BM); n0=len(k.bereik(st)) if len(k.ob)>q else n0
    gm=np.zeros((H,W),bool)
    for q in grasvl: gm|=vlek(W,H,*q,int(q[0]),.3)
    grasveld(k,gm&vloer,verb|sh(nat,1,0)|sh(nat,-1,0),pol(B['gr']),B['so'])
    strooi(k,verb|~k.rein,B['st'](),strooisel,S['seed'])
def grens(m): return m|sh(m,1,0)|sh(m,-1,0)|sh(m,0,1)|sh(m,0,-1)
def kliprand(k):
    """cellen pal naast een ander hoogtevlak of een wand: daar staat niets, anders hangt het over de rand"""
    m=grens(k.wand)
    for q in ((1,0),(-1,0),(0,1),(0,-1)): m=m|(np.roll(k.L,q,(0,1))!=k.L)
    m[0]=m[-1]=False; m[:,0]=m[:,-1]=False; return m
def zijwand(k,kk,br=9):
    """zijkant van een hoog vlak: smalle rotsband naast de rand, licht rechts en donker links, zodat je de diepte ook opzij ziet"""
    N=int(k.L.max())
    for n in range(N,0,-1):
        R=kk[n]; m=k.L>=n; h=WH_(k)[n]; muur=rond(neer(m,h)); u=muur.copy()
        for q in range(1,br+1):
            for s in (1,-1):
                z=sh(muur,0,s*q)&~u; z&=~rond(k.L>=n)&(~k.nat|(rond(k.L<0) if k.S.get('buiten')=='zee' else False)); t=(k.yy+(q//4)*5)%16
                c=np.full(z.shape,2 if s<0 else 3); c[(t<2)]+=1; c[(t==2)&(s<0)]=1
                if q==br: c[:]=4
                for i in range(1,5): k.zet(z&(c==i),R[min(4,i)])
            u|=sh(muur,0,q)|sh(muur,0,-q)
WH_=lambda k:wanden(k.S,int(k.L.max())+2)
def akkers(k,vakken):
    """omgeploegde bedden met een ronde rand op de vrije cellen van elk vak (x0,y0,x1,y1,gewas)"""
    for x0,y0,x1,y1,s in vakken:
        am=np.zeros((k.H,k.W),bool); v=leeg(k,k.p|k.wand|kliprand(k)|(k.L!=k.L[y0,x0])); am[y0:y1+1,x0:x1+1]=v[y0:y1+1,x0:x1+1]; am=schoon(am)
        m=rond(am); vy=k.yy%8; k.zet(m,MODD[1]); k.zet(m&(vy>=5),MODD[2]); k.zet(m&edge(m,2),MODD[2]); k.zet(m&edge(m,1),MODD[3]); o_=sh(m,3,0)&~m; k.zet(o_,MODD[3])
        for y,x in zip(*np.nonzero(am)): k.zetob(terras.gewas(s),x,y,None); k.dicht[y,x]=True
# ==== San Picante ====
SPW,SPH=62,92
def sp_vloer(W,H):
    v=lambda *q:vlek(W,H,*q)
    F=v(29,58,8,5,2)|v(21,20,12,10,3)|v(36,45,18,13,8)|v(23,71,13,12,4)
    for pts,b in (([(25,0),(24,14)],8),([(22,18),(34,17),(46,20),(62,19)],11),([(17,22),(20,31),(30,40)],11),([(44,48),(62,50)],12),([(37,52),(33,60),(26,66)],10),([(25,76),(29,84),(28,92)],8)): F|=baan(W,H,pts,b)
    return F
def sp_h(W,H):
    F=sp_vloer(W,H); d=af(F); L=np.where(d==0,0,2)
    for q in ((4,47,6,9),(6,8,7,6),(52,71,9,13),(48,6,9,4),(47,32,8,3)): L[vlek(W,H,*q,int(q[0]),.2)&(d>4)]=3      # hogere tafels, los van de rand
    for x0,x1,y0,y1 in ((34,50,28,43),(6,17,56,69)): L[y0:y1+1,x0:x1+1]=np.where(L[y0:y1+1,x0:x1+1]>0,1,L[y0:y1+1,x0:x1+1]); L[y1-9:y1+1,x0:x1+1]=1      # twee bewoonde richels
    return trede(L)
def sp_na(k):
    k.keur=rand_dicht
    for o,x,y,d in ((rotsboom,52,78,(4,1)),(rotsboom,3,50,(4,1)),(rotsboom,50,65,(4,1))): 
        if len(set(k.L[y-1:y+2,x:x+4].ravel()))==1: k.zetob(o(),x,y,'rond',d)
        else: print('  rotsboom niet vlak',x,y)
    k.zetob(slinger(96),23,8,None); k.bezet[6:9,23:29]=True; k.dicht[6:9,23]=k.dicht[6:9,28]=True
    inrichten(k,S1,BIO['woestijn'],(39,53),('g_vuur',),.045,.02)
S1=G7['woestijndorp']=dict(m=(SPW,SPH),b='woestijn',thema='woestijn',startcel=(53,53),vastrots=True,kleingolf=True,grasvlak=False,buiten='rots',seed=5,bio=['kloofz','kloofz','mesa','mesa'],kk=[RAND_,RAND_,RAND_,RAND_],wh=[2,2,3,3],vlak=[(0,'r',0,0,SPW-1,SPH-1)],hf=sp_h,
 slinger=1.4,klein=3,dicht=0,stenen=False,strooi=0,gras=float('inf'),z=[(30,57,3.4,2)],plein=[(39,53,6,2.4)],
 h=[('g_vuur',21,51),('pc_dorp',37,51),('mart',43,51),('adobe',12,24),('adobe3',18,23),('adobe',39,38),('adobe2',45,38),('adobe3',9,66),('adobe',17,74),('adobe2',28,71),('adobe3',28,79),('adobe2',38,21)],
 w=[[(60,53),(46,53),(35,53),(34,60),(25,68),(25,77)],[(27,90),(27,85),(25,77)],[(35,53),(21,53)],[(24,0),(24,25)],[(34,53),(33,44),(24,40),(21,32),(24,25)],[(60,23),(36,23),(24,25)],[(40,40),(35,41),(35,48),(35,52)],[(12,68),(20,72),(25,72)]],
 it=[(20,82)],voor=lambda k:(setattr(k,'S',S1),zijwand(k,S1['kk'])),na=sp_na)
S1['uitg']=dict(oost=gang(sp_h,S1,53,53,'O'),noord=gang(sp_h,S1,24,6,'N'),zuid=gang(sp_h,S1,27,85,'Z'),pas=gang(sp_h,S1,53,23,'O'))
# ==== Terrazul ====
TW,TH=54,90
#      hoogte: linkerrand, rechterrand, eerste vloerrij, laatste vloerrij
TER=[(0,12,54,70,90),(1,20,46,57,66),(2,8,32,46,53),(3,20,45,33,42),(4,0,28,21,29),(5,18,40,9,17)]
def tz_h(W,H):
    """de terrassen zijn uit de helling gehakt: eromheen ligt de rots altijd twee treden hoger, dus je kunt er nergens af"""
    L=np.zeros((H,W),int); r=random.Random(4); gol=np.repeat([r.randint(-3,3) for _ in range(W//4+1)],4)[:W]; niv_=lambda y:next((n for n,*_,y1 in reversed(TER) if y<=y1),0)
    kant=[(np.repeat([r.randint(-1,1) for _ in range(H//4+1)],4)[:H]) for _ in range(2)]
    for y in range(H):
        n0=niv_(y); _,a,b,_,_=TER[n0]; a+=kant[0][y] if a else 0; b-=kant[1][y] if b<W else 0
        if y>70: a=0
        for x in range(W): L[y,x]=n0 if a<=x<b else niv_(min(70,max(0,y+gol[x])))+2
    for n,x0,x1,y0,y1 in TER:
        q=slice(x0+1 if x0 else 0,x1-1 if x1<W else W); L[y0-7:y0-3,q]=np.minimum(L[y0-7:y0-3,q],n+1); L[y0-3:y1+1,q]=np.minimum(L[y0-3:y1+1,q],n)
    L[:2]=7; return trede(L)
ROTSG=hx('e0c898','c0a070','9c7c58','705444','40302c')
def tz_na(k):
    for o,x,y in ((kei(KLEI,1,32,32),4,81),(kei(KLEI,1,32,32),45,79),(kei(KLEI,0,32,24),49,80)): k.zetob(o,x,y,'rond',(2,1))
    k.zetob(apacheta(),25,11,'rond',(2,1))
    k.keur=rand_dicht
    akkers(k,((22,36,25,41,1),(29,42,37,42,2),(12,28,19,29,1),(25,16,31,17,2),(34,15,38,17,1),(26,65,31,66,1)))
    inrichten(k,S2,BIO['puna'],(34,64),(),.08,.03,((14,80,4,1.6),(48,79,3,1.6),(5,23,3,2)))
def tz_voor(k):
    k.S=S2; zijwand(k,S2['kk']); z=np.ones((k.H,k.W),bool); G=BIO['puna']['G']                  # kale rots waar niemand komt: donkerder dan de terrassen
    for x,y in k.bereik(S2['startcel']): z[y,x]=False
    z=np.kron(z,np.ones((P,P),bool)); kl=[(k.a[...,:3]==np.array(G[i][:3])).all(-1)&z for i in range(5)]
    k.gras(kl[1],ROTSG,5,21,spik=4); k.ramps.append(ROTSG)
    for i in (0,2,3): k.zet(kl[i],ROTSG[i])
S2=G7['kloofdorp']=dict(m=(TW,TH),b='puna',thema='puna',startcel=(45,75),vastrots=True,kleingolf=True,grasvlak=False,buiten='rots',seed=9,bio=['terras']*6+['top']*2,kk=[KLEI]*8,wh=[3]*8,vlak=[(0,'r',0,0,TW-1,TH-1)],hf=tz_h,
 slinger=1,klein=3,dicht=0,stenen=False,strooi=0,gras=float('inf'),bed=[([(0,84),(20,83),(36,84),(54,83)],8)],plein=[(34,64,6,2)],
 h=[('pc_hoog',30,61),('mart_steen',38,61),('adobe',21,72),('adobe2',28,72),('adobe3',10,51),('adobe',15,51),('adobe3',35,38),('adobe',31,11)],
 w=[[(52,75),(41,75),(41,63),(23,63),(23,52),(27,50),(27,40),(23,38),(23,26)],[(0,26),(8,26),(23,26)],[(41,75),(23,75)],[(23,52),(12,52)],[(27,40),(36,40)],[(23,26),(23,14),(33,14)]],
 it=[(41,41),(37,13),(30,52)],voor=tz_voor,na=tz_na)
S2['uitg']=dict(oost=([(45,75),(45,76),(45,77)],'O'),west=gang(tz_h,S2,8,26,'W'))
if __name__=='__main__':
    if sys.argv[2] not in G7: import dorpen2; G7=dorpen2.G7
    S=G7[sys.argv[2]]
    if 'relief' in sys.argv:
        L,T,w=hoogtes(S)
        for y in range(L.shape[0]): print('%3d '%y+''.join('#' if w[y,x] else ' 123456'[L[y,x]] if L[y,x] else '.' for x in range(L.shape[1])))
    k=gebied(S,sys.argv[2]); klaar(k,sys.argv[1]); print(k.W,k.H,(k.W+15)*(k.H+14))
