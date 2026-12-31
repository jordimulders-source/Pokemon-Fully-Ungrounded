"""Meer plaatsen met een eigen vorm (31 dec, Jordi: "elke plek moet echt tof en uniek voelen"). Elke vorm komt uit de plek zelf:
Astrazonas = sterrenbeeld van open plekken; Rio de Saudade = halvemaanbaai met golvende boulevard; Puerto Siesta = kromme landtong; Último Puerto = kaap die uitloopt in een pier;
Chocolago = twee meren met het dorp op de landbrug; Malbeca = lang wijndal; Buenas Tazas = ronde heuvel in de mist, van boven een kopje; Alto Bay = rieteilanden; Machu Pikachu = bergkam boven de mist.
python3 dorpvorm.py <uit.png> <plek>   (gereedschap en aankleding: dorpvorm.py)"""
from dorpvorm import *
import jungle,ruine
ALLES=('woestijndorp','kloofdorp')
RIET=hx('fff0b0','f0d880','d0b058','907038','504028'); HOOGW=hx('d0f0f8','90d0e8','50a0c8','306898','204068')
BIO.update(rieteil=dict(BIO['puna'],G=RIET,PP=hx('f8e8c8','e0c898','c0a070','886848','504030')),wijn=dict(BIO['groen']),koffie=dict(BIO['nevel']),hutland=dict(BIO['herfst']))
def E_(W,H,cx,cy,a,b,s=1,ruw=.14): return vlek(W,H,cx,cy,a,b,s,ruw)
def nieuw(n,w_,h_,b,thema,start,hf,uitg,bomen=.05,strooisel=.03,mid=None,gym=(),grasvl=(),voor=None,na=None,extra_uit=None,zij=True,**q):
    """een plek met de gewone instellingen; hf(W,H) geeft de hoogte per cel (-1 = buiten)"""
    S=dict(m=(w_,h_),b=b,thema=thema,startcel=start,vastrots=True,kleingolf=True,grasvlak=False,seed=len(n)*3+1,hf=hf,slinger=1.4,klein=3,dicht=0,stenen=False,strooi=0,gras=float('inf'),vlak=[(0,'r',0,0,1,1)] if q.get('buiten')=='rots' else [(-1,'r',0,0,1,1)],w=[]); S.update(q)
    def voor_(k):
        k.S=S
        if S.get('buiten')=='zee': k.nat&=~np.kron(k.L>=0,np.ones((P,P),bool))      # alleen echt water is water: anders geen schaduw, en riet op het zand
        if zij: zijwand(k,S.get('kk') or [BIO[(S['bio']+[S['bio'][-1]]*9)[i]]['K'] for i in range(9)],min(9,9))
        if voor: voor(k)
    def na_(k):
        k.keur=rand_dicht
        if na: na(k)
        for n_ in range(int(k.L.max())+1): m=(k.L==n_)&~k.p&~k.wand&~k.bezet; k.rein|=m&~getattr(k,'groenrand',np.zeros_like(m)) if S.get('strand') else False
        inrichten(k,S,BIO[b],mid or start,gym,bomen,strooisel,grasvl)
    S.update(voor=voor_,na=na_); S['uitg']={u:gang(hf,S,*c) for u,c in uitg.items()}; S['uitg'].update(extra_uit or {}); G7[n]=S; return S
def pier(k,x0,y0,x1,y1):
    """houten pier over het water, te belopen"""
    m=np.zeros((k.H,k.W),bool); m[y0:y1+1,x0:x1+1]=True; w=np.kron(m,np.ones((P,P),bool)); k.nat&=~w; jungle.vlonder(k,m); k.L[m]=0; k.dicht[m]=False; k.bezet|=m; k.p|=m; k.brugcel=getattr(k,'brugcel',np.zeros_like(m))|m
def zet(k,o,x,y,d=(2,1),sc='rond'): k.zetob(o,x,y,sc,d)
def leegin(m): return ~grens(~m)
def groen(k,m,n='groen',seed=9):
    """gras op het zand (of een andere grond op een vlak); de paden blijven vrij"""
    B=BIO[n]; m=schoon(m&(k.L>=0)&~k.dicht&~k.padcel&~k.wand); px=rond(m,7); k.groenrand=getattr(k,'groenrand',np.zeros_like(m))|(m&~leegin(m))|(~m&grens(m)); k.gras(px,B['G'],B['n'][0],seed,spik=B['n'][1]); k.zet(px&edge(px,1),B['G'][2]); k.ramps.append(B['G']); return m
DRUIF=hx('e8c8f8','a868d8','7840b0','502888','301050')
def rank(kant=0,koffie=False):
    """wijnrank aan een draad (1 cel breed, sluit links en rechts aan) of een koffiestruik met rode bessen"""
    c=C(16,24); c.r(0,19,15,22,MODD[2]); c.r(0,19,15,19,MODD[1]); c.r(0,23,15,23,MODD[3])
    if not koffie: c.r(7,4,9,20,HOUT[2]); c.r(7,4,7,20,HOUT[1]); c.r(9,6,9,20,HOUT[4])
    for x in range(16):
        a=(0,1,1,0,1,2,1,0,0,1,2,1,0,1,1,0)[x]; b=13 if not koffie else 18
        e=min(x if kant&1 else 9,15-x if kant&2 else 9); a+=(5,3,2,1)[e] if e<4 else 0
        for y in range(3+a,b-a): c.p(x,y,BLAD[1] if y<7+a else BLAD[2] if y<b-a-2 else BLAD[3])
        c.p(x,2+a,HOUT[4]); c.p(x,b-a,HOUT[4])
    if koffie: c.r(3,8,3,16,BLAD[3]); c.r(8,7,8,17,BLAD[3]); c.r(13,8,13,16,BLAD[3])
    for x,y in ((1,6),(5,5),(10,6),(13,6)): c.r(x,y,x+1,y,BLAD[0])
    if kant&1: c.r(0,19,0,23,(0,0,0,0)) if 0 else None
    if koffie:
        for x,y in ((2,9),(6,12),(11,8),(13,14),(8,6)): c.r(x,y,x+1,y+1,ROOD[1]); c.p(x,y,ROOD[0])
    else:
        for x in (2,11):
            for y,w in ((10,3),(11,3),(12,3),(13,2),(14,1)): c.r(x,y,x+w,y,DRUIF[1])
            c.p(x+1,10,DRUIF[0]); c.p(x+1,12,DRUIF[0]); c.r(x+3,11,x+3,12,DRUIF[3]); c.p(x+1,15,DRUIF[3])
    return c
def ranken(k,m,koffie=False,om=2,b=3):
    """rijen gewas op het masker, om de `om` rijen, stukken van minstens b breed"""
    nat=k.nat.reshape(k.H,P,k.W,P).any((1,3)); v=leeg(k,k.p|k.wand|sh(k.wand,-1,0)|sh(k.wand,1,0)|sh(k.p,0,1)|sh(k.p,0,-1)|sh(k.p,-1,0)|kliprand(k)|grens(nat))&m&(k.L>=0); o=[rank(q,koffie) for q in range(4)]; k.ramps+=[BLAD,DRUIF] if not koffie else [BLAD,ROOD]
    for y in range(3,k.H-2):
        if y%om: continue
        x=0
        while x<k.W:
            a=x
            while x<k.W and v[y,x] and k.L[y,x]==k.L[y,a]: x+=1
            if x-a>=b:
                for q in range(a,x): k.zetob(o[(q==a)+2*(q==x-1)],q,y,None); k.dicht[y,q]=True; k.bezet[y,q]=True
            x=max(x,a+1)
def boven(k,ob):
    """dingen in het water, met een schuimrand; alleen waar rondom echt water is"""
    br=getattr(k,'brugcel',np.zeros((k.H,k.W),bool)); water=((k.L<0) if k.S.get('buiten')=='zee' else k.nat.reshape(k.H,P,k.W,P).all((1,3)))&~k.wand; vrij=water|br; kl=k.S.get('zeek') or (WV if k.S.get('buiten')=='zee' else BIO[k.S['b']]['W'])
    for f,x,y in ob:
        o=f(); w,h=(o.w+15)//16,(o.h+15)//16
        if not vrij[y-h+1:y+2,x-1:x+w+1].all() or not water[y-h+1:y+1,x:x+w].all() or k.bezet[y-h+1:y+1,x:x+w].any(): print('  niet in het water:',x,y); continue
        X,Y=x*P,(y+1)*P; k.zetob(o,x,y,None); a=np.nonzero(o.a[-6:,:,3].any(0))[0]; x0,x1=X+a[0],X+a[-1]; b=(x1-x0)/2+4; m=((k.xx-(x0+x1)/2)/b)**2+((k.yy-(Y-3))/5)**2<=1
        k.zet(m,kl[0]); k.zet(m&edge(m,1),kl[1]); k.bezet[y,x:x+w]=True
def rietje(k,ob):
    br=grens(getattr(k,'brugcel',np.zeros((k.H,k.W),bool)))|k.p; nat=k.nat.reshape(k.H,P,k.W,P).all((1,3))
    for x,y in ob:
        z=(slice(y-1,y+1),slice(x,x+2))
        if br[z].any() or k.bezet[z].any() or not nat[z].all(): continue
        k.zetob(riet(),x,y,None); k.dicht[y,x:x+2]=True; k.bezet[y,x:x+2]=True
# ==== Astrazonas: open plekken als sterren, junglepaden als lijnen ertussen ====
def boeideel():
    c=C(16,18); [c.r(8-b,y,7+b,y,WIT if y in(11,12) else ROOD[2] if y>13 else ROOD[1]) for y,b in zip(range(7,17),(3,5,6,6,7,7,6,6,5,3))]; c.r(7,2,8,7,HOUT[2]); c.r(5,1,10,4,OKER[0]); c.r(5,4,10,4,OKER[1]); c.outline(HOUT[4]); return c
STER=[(37,17,13,12),(13,30,8,6.5),(35,43,13,8),(58,33,9,7),(20,60,10,6.5),(52,60,9,6.5)]
def az_h(W,H):
    L=np.full((H,W),-1); m=np.zeros((H,W),bool)
    for i,q in enumerate(STER): m|=E_(W,H,*q,i+2)
    for a,b in ((0,2),(1,2),(2,3),(2,4),(2,5),(4,5),(1,0)): m|=baan(W,H,[STER[a][:2],STER[b][:2]],7)
    m|=baan(W,H,[(0,31),(13,31)],6)|baan(W,H,[(58,34),(74,34)],6); L[m]=0; L[E_(W,H,37,14,11,8,3)]=1; return trede(L)
def az_na(k):
    zet(k,schotel(),43,14,(4,2))
nieuw('diepejungle',74,72,'jungle','sober',(60,34),az_h,dict(west=(8,31,'W'),oost=(65,34,'O')),buiten='bos',zij=False,bio=['jungle','jungle'],wh=[2,3],bomen=.09,strooisel=.08,grasvl=((24,64,3,1.6),(60,37,3,1.6),(8,34,3,1.4)),mid=(35,45),gym=('g_ster',),na=az_na,
 h=[('g_ster',30,17),('pc_paal',25,43),('mart_hut',38,42),('maloca',14,60),('hut',9,29),('hut',54,31),('hut',60,32),('hut',47,59),('hut',56,57)],plein=[(35,46,7,2)],
 w=[[(65,34),(56,34),(42,44),(35,45)],[(8,31),(13,31),(27,45),(35,45)],[(35,45),(37,28),(37,19)],[(35,45),(52,61)],[(52,61),(22,62)],[(20,62),(29,47)]],it=[(17,33),(58,62)])
G7['diepejungle']['w']+=[[(0,31),(8,31)],[(72,34),(65,34)]]
# ==== Rio de Saudade: de baai ====
GOLF_A,GOLF_B=hx('ffffff','f0e8e0','888088','585060','302838'),0
def rio_zee(W):
    x=np.arange(W); return np.interp(x,[0,8,16,24,34,46,58,68,76,84,92,98],[50,51,50,44,37,34,35,40,47,50,48,47])
def rio_h(W,H):
    yy=np.arange(H)[:,None]; L=np.where(yy<rio_zee(W)[None],0,-1); y=np.interp(np.arange(W),[0,10,20,40,56,70,80,97],[13,14,12,9,10,13,11,12]); L[yy<y[None]]=1; L[yy<(y-8)[None]]=2
    return trede(L)
def morro(w=96,h=112):
    """hoge ronde rots in de baai: gladde bol met licht van linksboven, dichte struiken als kraag en op de top"""
    c=C(w,h); R=hx('e0d0c0','c0a898','987868','685048','403038'); G=BLAD; cx=w/2-.5
    def br(y): u=min(1,max(0,y/(h-18))); return (w/2-6)*(1-(1-u)**2.6)**.5*(.82+.18*u)
    voet=lambda x:h-4-int(9*(abs(x-cx)/(w/2))**2.4)                       # ronde onderkant
    for y in range(h):
        b=br(y)
        for x in range(w):
            d=(x-cx)/max(b,1)
            if abs(d)>1 or y>voet(x): continue
            u=y/h; v=d*1.0+u*.35-.12+.05*np.sin(x*.55+y*.05); i=0 if v<-.72 else 1 if v<-.2 else 2 if v<.38 else 3 if v<.86 else 4
            c.p(x,y,R[i])
    for x,y0,l in ((34,24,34),(47,14,46),(58,30,30),(68,40,26),(25,48,20)):      # waterstrepen
        for q in range(l): c.p(x+int(1.5*np.sin(q*.2)),y0+q,R[3] if x<56 else R[4])
    def bol(X,Y,r):
        for y in range(-r,r+1):
            for x in range(-r-1,r+2):
                if x*x/(r+1)**2+y*y/r**2<=1 and 0<=X+x<w and 0<=Y+y<h: v=x+1.5*y; c.p(X+x,Y+y,G[0] if v<-r*1.1 else G[1] if v<-r*.1 else G[2] if v<r*.9 else G[3])
    for X in range(10,w-8,9): bol(X,voet(X)-12-(X*5)%7,6)
    for X in range(6,w-4,8): bol(X,min(h-8,voet(X)-5),6)
    for X,Y,r in ((40,7,5),(50,6,5),(58,10,4)): bol(X,Y,r)
    c.outline(HOUT[4]); return c
def rio_voor(k):
    """boulevard met golvend mozaiek langs de hele baai"""
    z=rio_zee(k.W); m=np.zeros((k.H,k.W),bool)
    for x in range(k.W): m[int(z[x])-9:int(z[x])-5,x]=True
    m=schoon(m&(k.L==0)&~k.dicht); k.boul=m; k.padcel|=m; px=rond(m); v=(k.yy+np.round(3*np.sin(k.xx*2*np.pi/32)).astype(int))%16; k.zet(px,GOLF_A[1]); k.zet(px&(v<6),GOLF_A[2]); k.zet(px&(v==6),GOLF_A[0]); k.zet(px&edge(px,2),KALK[2]); k.zet(px&edge(px,1),GOLF_A[3]); k.ramps.append(GOLF_A)
    yy=np.arange(k.H)[:,None]; groen(k,(k.L==0)&(yy<(z-10)[None])&(yy>0))
def rio_na(k):
    k.p|=k.boul
    pier(k,45,29,46,43)
    boven(k,[(morro,79,56),(morro,14,58),(morro,59,49)])
    for x,y in ((22,43),(27,40),(33,35),(38,33),(53,32),(60,33),(65,36),(71,41)):
        if not k.bezet[y-3:y+1,x:x+3].any() and (k.L[y-1:y+2,x-1:x+4]>=0).all(): zet(k,dorp._o('parasol' if x%2 else 'parasolb',dorp.DING['parasol' if x%2 else 'parasolb'][0]),x,y,(3,2))
nieuw('strandstad',98,60,'strand','krap',(12,30),rio_h,dict(west=(8,30,'W'),oost=(89,22,'O'),noord=(48,6,'N')),extra_uit=dict(zee=([(45,43),(46,43)],'Z')),buiten='zee',zij=False,strand=True,bio=['strand','groen','groen','groen'],wh=[2,3,3,4],bomen=.13,strooisel=.05,grasvl=((20,9,4,1.6),(70,8,4,1.6),(88,30,4,2),(6,35,3,2)),mid=(46,24),gym=('g_kever',),voor=rio_voor,na=rio_na,
 h=[('pc_koepel',30,20),('mart',52,21),('g_kever',60,26),('w_strand2',13,25),('w_strand',20,24),('w_strand2',22,31),('w_strand',14,38),('w_strand2',74,26),('w_strand',81,20),('w_strand',38,24),('w_strand2',74,35)],plein=[(46,24,5,2.4)],
 w=[[(0,30),(18,30),(30,28),(46,24),(58,28),(74,28),(89,22)],[(96,22),(88,22)],[(48,0),(48,6),(46,14),(46,28)],[(18,30),(18,39)]],it=[(10,50),(78,46)])
# ==== Puerto Siesta: kromme landtong ====
def ps_h(W,H):
    L=np.full((H,W),-1); m=E_(W,H,10,34,14,16,3)|baan(W,H,[(12,44),(24,50),(38,49),(48,42),(51,32),(47,24),(41,21)],10)|baan(W,H,[(0,34),(12,34)],10)|baan(W,H,[(14,44),(14,66)],12); L[m]=0; return trede(L)
def ps_voor(k): groen(k,E_(k.W,k.H,9,38,11,14,3)|E_(k.W,k.H,51,32,3,9,5))
def ps_na(k):
    m=((k.xx-28*P)/46)**2+((k.yy-18*P)/7)**2<=1; k.zet(m,WV[0]); k.zet(m&edge(m,1),WV[1]); pier(k,27,20,38,21); pier(k,32,22,33,27); boven(k,[(jungle.kano,29,26),(jungle.kano,34,28),(boeideel,29,31),(boeideel,24,23)]); zet(k,dorp._o('parasol',dorp.DING['parasol'][0]),40,53,(3,2))
nieuw('haven',62,66,'strand','strand',(12,34),ps_h,dict(west=(8,34,'W'),zuid=(14,59,'Z')),buiten='zee',strand=True,bio=['strand'],wh=[2],bomen=.12,strooisel=.02,mid=(15,34),voor=ps_voor,na=ps_na,
 h=[('pc_dorp',10,30),('mart',16,31),('k_blauw',9,42),('k_geel',18,41),('k_roze',26,48),('k_wit',36,47),('k_turk',47,38),('boot',25,19)],
 w=[[(0,34),(15,34),(15,45),(15,64)],[(15,45),(24,51),(38,49),(48,42),(50,32),(46,24),(38,21)]],plein=[(15,35,5,2)],it=[(43,20),(50,45)])
# ==== Último Puerto: de kaap ====
def up_mid(y): return 25+7*np.sin(y*.085+.4)
def up_h(W,H):
    L=np.full((H,W),-1)
    for y in range(75):
        c=up_mid(y); b=np.interp(y,[0,12,30,50,66,74],[15,15,14,12,9,6]); L[y,max(0,int(c-b)):int(c+b)]=1 if y<56 else 0
    for q in ((10,77,3.4,2.6),(40,66,4,3),(12,84,3,2)): L[E_(W,H,*q,3)]=0
    return trede(L)
def up_na(k):
    c=int(up_mid(73)); pier(k,c-1,70,c,90); pier(k,c-6,84,c+5,85); pier(k,c-6,80,c-5,83); pier(k,c+4,80,c+5,83); boven(k,[(jungle.kano,c-4,82),(jungle.kano,c+1,82),(jungle.kano,c+2,88),(jungle.kano,c-10,82),(boeideel,c+10,90)])
    BM=steen_('strand'); boven(k,[(lambda i=i:BM[i%len(BM)],x,y) for i,(x,y) in enumerate(((4,30),(44,36),(46,50),(40,56),(6,50),(5,20),(45,22),(3,40),(38,76),(8,70),(42,80),(6,91),(46,60),(44,10)))])
nieuw('vissersdorp',52,100,'strand','strand',(24,14),up_h,dict(noord=(26,6,'N')),buiten='zee',strand=True,bio=['strand','groen'],wh=[2,3],bomen=.13,strooisel=.03,mid=(28,40),na=up_na,
 h=[('pc_dorp',22,38),('mart',24,49),('w_strand',18,27),('w_strand2',30,25),('w_strand',12,49),('w_strand2',15,66),('w_strand',24,66),('w_strand2',11,38)],
 w=[[(27,0),(27,14),(29,29),(29,41),(20,43),(20,58),(22,68)],[(27,69),(22,68)]],plein=[(29,41,4,2)],it=[(10,77),(40,66),(12,84),(38,18)],grasvl=((20,16,4,2),(35,18,3,2)))
# ==== Chocolago: twee meren ====
def ch_h(W,H):
    L=np.full((H,W),-1); m=E_(W,H,24,40,24,21,2)|E_(W,H,64,33,25,22,5)|baan(W,H,[(0,40),(20,40)],8)|baan(W,H,[(70,30),(94,30)],8)|baan(W,H,[(46,0),(46,24)],9)|E_(W,H,45,36,9,14,4); L[m]=0; return trede(L)
def ch_na(k):
    pier(k,24,29,25,35); pier(k,66,23,67,28); pier(k,51,33,58,34); boven(k,[(jungle.kano,27,35),(jungle.kano,20,33),(jungle.kano,69,27),(jungle.kano,59,36),(jungle.kano,72,40)])
    rietje(k,[(14,43),(30,45),(57,38),(76,39),(74,42),(60,28),(16,35),(29,34)])
nieuw('meren',94,68,'herfst','herfst',(45,36),ch_h,dict(west=(8,40,'W'),oost=(85,30,'O'),noord=(46,6,'N')),buiten='bos',zij=False,bio=['herfst'],wh=[2],brug=True,bomen=.1,strooisel=.04,mid=(45,36),na=ch_na,
 z=[(23,39,12,8.5),(67,34,14,10)],natf=None,
 h=[('pc_hoog',41,27),('mart_steen',48,28),('steen',20,26),('steen2',12,54),('steen3',42,47),('steen2',62,19),('steen',76,49)],plein=[(45,36,4,5)],
 w=[[(0,40),(8,40),(9,38),(12,27),(24,27),(36,31),(45,36)],[(8,40),(7,49),(9,55),(24,56),(36,49),(45,36)],[(45,36),(46,24),(55,22),(66,21),(80,22),(85,30)],[(93,30),(85,30)],[(85,30),(82,46),(79,51),(68,50),(54,47),(45,36)],[(46,0),(46,30)]],it=[(24,57),(66,54),(12,30),(84,40)],grasvl=((68,16,4,2),(30,54,4,2)))
G7['meren'].pop('natf')
# ==== Malbeca: het lange wijndal ====
def mb_h(W,H):
    x=np.arange(W); bo=9+3*np.sin(x*.09)+2*np.sin(x*.21+1); on=H-6+2.5*np.sin(x*.075+2); yy=np.arange(H)[:,None]; L=np.where((yy>bo[None])&(yy<on[None]),0,-1); r=17+3*np.sin(x*.07+1.5); L[(yy<r[None])&(L==0)]=1
    return trede(L)
def mb_na(k):
    m=np.zeros((k.H,k.W),bool)
    for a,b,c,d in ((9,12,24,17),(27,8,45,16),(50,8,68,13),(78,10,100,17),(20,21,31,23),(40,20,57,23),(62,31,80,37),(10,33,26,40),(34,35,56,40),(88,20,100,23),(92,34,102,38)): m[b:d+1,a:c+1]=True
    ranken(k,m&~sh(k.p,0,2))
nieuw('wijnvallei',112,46,'groen','groen',(16,29),mb_h,dict(west=(8,29,'W'),oost=(103,29,'O')),buiten='bos',zij=False,bio=['wijn','wijn'],wh=[2,3],brug=True,bomen=.04,strooisel=.03,mid=(56,28),na=mb_na,
 bed=[([(0,35),(14,33),(28,30),(42,32),(58,34),(72,27),(86,28),(98,34),(111,35)],3)],
 h=[('pc_dorp',52,28),('mart',61,28),('k_geel',34,27),('k_rood',22,28),('k_wit',84,38),('k_roze',12,28),('k_turk',72,16)],plein=[(58,30,5,1.6)],
 w=[[(0,29),(14,29),(28,28),(40,28),(58,30),(66,26),(80,24),(94,28),(103,29)],[(111,29),(103,29)],[(80,24),(86,36),(86,40)],[(66,26),(70,17),(48,17)],],it=[(96,31),(100,18),(78,38)],grasvl=((62,39,4,2),(102,36,3,2)))
# ==== Buenas Tazas: het kopje ====
def bt_h(W,H):
    yy,xx=np.mgrid[0:H,0:W]; d=np.hypot((xx-33)/29,(yy-38)/33); o=np.hypot((xx-64)/15,(yy-37)/16); L=np.full((H,W),-1); L[(o<1)&(o>.5)]=0; L[d<1]=0; L[d<.76]=1; L[d<.5]=2
    m=baan(W,H,[(0,46),(12,46)],8)|baan(W,H,[(74,37),(92,37)],8); L[m&(L<0)]=0; return trede(L)
def bt_na(k):
    yy,xx=np.mgrid[0:k.H,0:k.W]; d=np.hypot((xx-33)/29,(yy-38)/33); ranken(k,(d<.94)&(d>.79)|(d<.74)&(d>.55),True,2,2)      # koffierijen volgen de ronding
nieuw('koffiedorp',92,76,'nevel','nevel',(33,39),bt_h,dict(west=(8,46,'W'),oost=(83,37,'O')),buiten='mist',bio=['koffie']*3,wh=[3,3,3],bomen=.07,strooisel=.03,mid=(33,40),na=bt_na,
 z=[(33,43,5,2.6)],h=[('pc_dorp',25,36),('mart',37,36),('k_geel',14,38),('k_blauw',50,46),('k_roze',25,59),('k_turk',63,50),('k_rood',66,27),('k_wit',50,35)],plein=[(33,38,6,2)],
 w=[[(0,46),(8,46),(8,40),(14,40),(14,48),(26,54),(28,50),(33,38)],[(33,38),(42,40),(50,38),(58,40),(60,28),(70,28),(74,37),(83,37)],[(91,37),(83,37)],[(28,50),(30,64)],[(30,64),(46,58),(58,51),(66,51),(73,46),(74,37)]],it=[(32,22),(33,8),(64,51)])
# ==== Alto Bay: rieteilanden ====
AV=8                                # alles acht cellen naar rechts: de buitenste acht cellen zijn dicht (camera)
EIL=[(x+AV,*q) for x,*q in ((34,46,9,6),(52,40,9,7),(37,28,8,6),(56,21,9,6),(21,31,6,4.4))]
def ab_eil(W,H):
    m=np.zeros((H,W),bool)
    for i,q in enumerate(EIL): m|=E_(W,H,*q,i+3,.12)
    return trede(m)
def ab_h(W,H):
    L=np.full((H,W),-1); yy,xx=np.mgrid[0:H,0:W]; xx=xx-AV; L[(xx<15+3*np.sin(yy*.2)-np.maximum(0,30-yy)*.7)|(yy>60+2*np.sin(xx*.17)+np.maximum(0,xx-44)*.5)|(xx>71+3*np.sin(yy*.17)+np.maximum(0,yy-38)*.3)]=0
    L[ab_eil(W,H)]=0; return trede(L)
def ab_voor(k):
    """rieteilanden, en de verzonken stad: daken met een trap vaag onder het stille water"""
    m=ab_eil(k.W,k.H); groen(k,m,'rieteil'); k.eil=m
    for f,x,y in ((leaguepoort,41,16),(lambda:ruine.ruinehuis(1),47,57),(lambda:ruine.poort(),23,41),(lambda:ruine.ruinehuis(1),64,55)):      # gebouwen onder water: hun eigen beeld in de kleuren van het water
        x+=AV; o=f(); a=o.a; l=a[...,:3].mean(-1); y0=(y+1)*P-o.h; x0=x*P; z=(a[...,3]>0); q=np.where(l>165,1,np.where(l>95,9,3)); D=np.zeros((k.ph,k.pw),int); D[y0:y0+o.h,x0:x0+o.w]=np.where(z,q,0); D[~k.nat]=0
        D[(k.yy%8>=6)&((k.xx//8+k.yy//8)%3==0)]=0
        k.zet(D==1,HOOGW[1]); k.zet(D==3,HOOGW[3])
def ab_na(k):
    for q in ((14,48,27,49),(41,33,42,41),(43,42,45,43),(43,24,49,25),(58,25,59,35),(26,30,30,31),(60,38,74,39)): pier(k,q[0]+AV,q[1],q[2]+AV,q[3])
    boven(k,[(f,x+AV,y) for f,x,y in ((jungle.kano,28,37),(jungle.kano,63,30),(jungle.kano,17,53),(jungle.kano,46,51),(jungle.kano,66,43),(jungle.kano,30,20))])
    e=grens(grens(k.eil))&~k.eil; r=random.Random(5); c=list(zip(*np.nonzero(e))); r.shuffle(c); rietje(k,[(x,y) for y,x in c[:70]])
_v=lambda l:[(x+AV,y,*q) for x,y,*q in l]
nieuw('hoogmeer',101,74,'puna','puna',(21,62),ab_h,dict(zuid=(21,67,'Z'),oost=(92,28,'O')),buiten='zee',strand=True,zeek=HOOGW,bio=['puna'],wh=[2],bomen=.13,strooisel=.06,mid=(20,56),voor=ab_voor,na=ab_na,
 h=[(n,x+AV,y) for n,x,y in (('hut2',33,45),('hut2',50,39),('hut2',34,26),('steen',4,42),('steen2',78,47),('pc_hoog',4,55),('mart_steen',4,63))],plein=_v([(12,57,3,3)]),
 w=[[(21,73),(21,57),(19,45)],[(100,28),(92,28),(86,28),(84,40),(88,49)],[(19,57),(14,57)]],it=_v([(21,32),(60,20),(37,29),(9,30)]),grasvl=_v([(6,20,3,2),(40,68,6,2),(80,18,3,3)]))
# ==== Machu Pikachu: de bergkam ====
MP=[(23,20,84,101),(20,13,68,83),(27,13,56,67),(20,13,42,55),(27,13,30,41),(23,15,8,29)]      # midden, halve breedte, eerste en laatste rij
def mp_h(W,H):
    """bergkam: terrassen boven elkaar, om en om naar links en rechts; elk terras begint waar het vorige ophoudt, dus geen losse brokken opzij"""
    L=np.full((H,W),-1)
    for n,(cx,b,y0,y1) in enumerate(MP):
        for x in range(W):
            for y in range(y0-(4 if n<5 else 0),y1+1):
                e=max(0,4-(y-y0))//2*2 if n==5 else max(0,4-(y1-y))//2*2 if n==0 else 0
                if cx-b+e<=x<=cx+b-e: L[y,x]=max(L[y,x],n)
    L[88:98,:10]=0; return trede(L)
def mp_na(k):
    def ding(f,x,y,w,d):
        if (k.L[y-d:y+2,x-1:x+w+1]==k.L[y,x]).all() and not (k.wand|k.p|k.bezet)[y-d:y+2,x-1:x+w+1].any(): k.zetob(f(),x,y,'rond',(w,d))
        else: print('  geen plek:',x,y)
    for x,y in ((15,24),(30,24),(12,18),(33,18)): ding(obelisk,x,y,2,1)
    for f,x,y,w,d in ((apacheta,37,96,2,1),(lambda:ruine.monoliet(0),10,79,2,1),(lambda:ruine.monoliet(1),35,64,2,1),(chullpa,10,50,3,2),(chullpa,34,37,3,2),(lambda:ruine.monoliet(0),11,45,2,1)): ding(f,x,y,w,d)
    k.zetob(slinger(96),24,89,None); k.bezet[87:90,24:30]=True; k.dicht[87:90,24]=k.dicht[87:90,29]=True
nieuw('league',48,104,'ruine','sober',(12,92),mp_h,dict(west=(8,92,'W')),buiten='mist',gym=('league',),bio=['ruine']*6,wh=[4,3,3,3,3,4],zij=False,bomen=.07,strooisel=.06,mid=(23,92),na=mp_na,
 h=[('league',19,20),('pc_hoog',12,90),('mart_steen',31,91)],w=[[(0,92),(12,92),(23,93),(20,78),(27,65),(20,52),(27,39),(23,24)]],plein=[(24,24,6,2.4),(25,93,6,2)],it=[(16,14)])
NIEUW=[n for n in G7 if n in 'diepejungle strandstad haven vissersdorp meren wijnvallei koffiedorp hoogmeer league'.split()]
