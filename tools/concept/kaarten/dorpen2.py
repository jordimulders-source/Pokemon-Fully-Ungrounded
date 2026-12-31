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
    m=np.zeros((k.H,k.W),bool); m[y0:y1+1,x0:x1+1]=True; w=np.kron(m,np.ones((P,P),bool)); k.nat&=~w; jungle.vlonder(k,m); k.L[m]=0; k.dicht[m]=False; k.bezet|=m; k.p|=m
def zet(k,o,x,y,d=(2,1),sc='rond'): k.zetob(o,x,y,sc,d)
def grens(m): return m|sh(m,1,0)|sh(m,-1,0)|sh(m,0,1)|sh(m,0,-1)
def leegin(m): return ~grens(~m)
def groen(k,m,n='groen',seed=9):
    """gras op het zand (of een andere grond op een vlak); de paden blijven vrij"""
    B=BIO[n]; m=schoon(m&(k.L>=0)&~k.dicht&~k.padcel&~k.wand); px=rond(m,7); k.groenrand=getattr(k,'groenrand',np.zeros_like(m))|(m&~leegin(m))|(~m&grens(m)); k.gras(px,B['G'],B['n'][0],seed,spik=B['n'][1]); k.zet(px&edge(px,1),B['G'][2]); k.ramps.append(B['G']); return m
DRUIF=hx('e8c8f8','a868d8','7840b0','502888','301050')
def rank(i=0,koffie=False):
    """wijnrank aan een draad (1 cel breed, sluit links en rechts aan) of een koffiestruik met rode bessen"""
    c=C(16,22); c.r(0,18,15,21,MODD[2]); c.r(0,18,15,18,MODD[1])
    if not koffie: c.r(7,4,9,20,HOUT[2]); c.r(7,4,7,20,HOUT[1]); c.r(9,6,9,20,HOUT[4])
    for x in range(16):
        a=(0,1,1,0,1,2,1,0,0,1,2,1,0,1,1,0)[x]; b=13 if not koffie else 18
        for y in range(3+a,b-a): c.p(x,y,BLAD[1] if y<7+a else BLAD[2] if y<b-a-2 else BLAD[3])
        c.p(x,2+a,BLAD[4] if len(BLAD)>4 else BLAD[3])
    for x,y in ((1,5),(5,4),(10,6),(13,5)): c.r(x,y,x+1,y,BLAD[0])
    if koffie:
        for x,y in ((2,9),(6,12),(11,8),(13,14),(8,6)): c.r(x,y,x+1,y+1,ROOD[1]); c.p(x,y,ROOD[0])
    else:
        for x in (2,11):
            for y,w in ((10,3),(11,3),(12,3),(13,2),(14,1)): c.r(x,y,x+w,y,DRUIF[1])
            c.p(x+1,10,DRUIF[0]); c.p(x+1,12,DRUIF[0]); c.r(x+3,11,x+3,12,DRUIF[3]); c.p(x+1,15,DRUIF[3])
    return c
def ranken(k,m,koffie=False,om=2,b=3):
    """rijen gewas op het masker, om de `om` rijen, stukken van minstens b breed"""
    v=leeg(k,k.p|k.wand|sh(k.wand,-1,0)|sh(k.wand,1,0)|sh(k.p,0,1)|sh(k.p,0,-1)|sh(k.p,-1,0))&m&(k.L>=0); o=rank(0,koffie); k.ramps+=[BLAD,DRUIF] if not koffie else [BLAD,ROOD]
    for y in range(3,k.H-2):
        if y%om: continue
        x=0
        while x<k.W:
            a=x
            while x<k.W and v[y,x] and k.L[y,x]==k.L[y,a]: x+=1
            if x-a>=b:
                for q in range(a,x): k.zetob(o,q,y,None); k.dicht[y,q]=True; k.bezet[y,q]=True
            x=max(x,a+1)
def boven(k,ob):
    for f,x,y in ob:
        o=f(); w=(o.w+15)//16
        if not k.bezet[y,x:x+w].any(): k.zetob(o,x,y,None); k.bezet[y,x:x+w]=True
# ==== Astrazonas: open plekken als sterren, junglepaden als lijnen ertussen ====
def boeideel():
    c=C(16,18); [c.r(8-b,y,7+b,y,WIT if y in(11,12) else ROOD[2] if y>13 else ROOD[1]) for y,b in zip(range(7,17),(3,5,6,6,7,7,6,6,5,3))]; c.r(7,2,8,7,HOUT[2]); c.r(5,1,10,4,OKER[0]); c.r(5,4,10,4,OKER[1]); c.outline(HOUT[4]); return c
STER=[(37,17,13,12),(13,30,8,6.5),(35,43,13,8),(58,33,9,7),(20,60,10,6.5),(52,60,9,6.5)]
def az_h(W,H):
    L=np.full((H,W),-1); m=np.zeros((H,W),bool)
    for i,q in enumerate(STER): m|=E_(W,H,*q,i+2)
    for a,b in ((0,2),(1,2),(2,3),(2,4),(2,5),(4,5),(1,0)): m|=baan(W,H,[STER[a][:2],STER[b][:2]],5)
    m|=baan(W,H,[(0,31),(13,31)],6)|baan(W,H,[(58,34),(74,34)],6); L[m]=0; L[E_(W,H,37,14,11,8,3)]=1; return trede(L)
def az_na(k):
    zet(k,schotel(),45,19,(5,2))
nieuw('diepejungle',74,72,'jungle','sober',(60,34),az_h,dict(west=(8,31,'W'),oost=(65,34,'O')),buiten='bos',zij=False,bio=['jungle','jungle'],wh=[2,3],bomen=.03,strooisel=.06,mid=(35,45),gym=('g_ster',),na=az_na,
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
def morro(w=96,h=104,groei=.45):
    """hoge ronde rots zoals in een baai: gladde bol met licht van linksboven, groen aan de voet"""
    c=C(w,h); R=hx('d8c8c0','b8a098','907870','685458','403440'); r=random.Random(w)
    for y in range(h):
        u=y/(h-1); b=(w/2-1)*(1-(1-u)**2.4)**.5*(.80+.20*u)
        for x in range(w):
            d=(x-w/2+.5)/max(b,1)
            if abs(d)>1: continue
            v=d*.9+u*.55-.25; i=0 if v<-.75 else 1 if v<-.25 else 2 if v<.42 else 3
            if (x*7+y//9*5+int(5*np.sin(y*.13)))%37==0 and .12<u<.75: i=min(3,i+1)          # verticale strepen van het regenwater
            c.p(x,y,R[i])
    for q in range(int(w*1.3)):
        x=r.randrange(4,w-8); u=1-groei*r.random()**1.5*(1-.5*abs((x-w*.62)/w)); y=int(u*(h-7)); b=(w/2-1)*(1-(1-u)**2.4)**.5*(.80+.20*u)
        if abs(x+3-w/2)<b-3:
            for j,(a,e) in enumerate(((2,5),(1,6),(0,7),(0,7),(1,6))): c.r(x+a,y+j,x+e,y+j,BLAD[1 if j<2 else 2 if j<4 else 3])
            c.p(x+2,y+1,BLAD[0])
    c.outline(HOUT[4]); return c
def rio_voor(k):
    """boulevard met golvend mozaiek langs de hele baai"""
    z=rio_zee(k.W); m=np.zeros((k.H,k.W),bool)
    for x in range(12,80): m[int(z[x])-9:int(z[x])-5,x]=True
    m=schoon(m&(k.L==0)&~k.dicht); k.boul=m; k.padcel|=m; px=rond(m); v=(k.yy+np.round(3*np.sin(k.xx*2*np.pi/32)).astype(int))%16; k.zet(px,GOLF_A[1]); k.zet(px&(v<6),GOLF_A[2]); k.zet(px&(v==6),GOLF_A[0]); k.zet(px&edge(px,2),KALK[2]); k.zet(px&edge(px,1),GOLF_A[3]); k.ramps.append(GOLF_A)
    yy=np.arange(k.H)[:,None]; groen(k,(k.L==0)&(yy<(z-10)[None])&(yy>0))
def rio_na(k):
    k.p|=k.boul
    pier(k,45,33,46,43)
    for f,x,y,w in ((morro,82,47,6),(morro,89,51,6),(morro,1,49,6)): o=f(); k.zetob(o,x,y,None); k.dicht[y-3:y+1,x:x+w]=True; k.bezet[y-3:y+1,x:x+w]=True
    for x,y in ((26,43),(33,37),(55,34),(63,37),(70,42)):
        if not k.bezet[y-3:y+1,x:x+3].any(): zet(k,dorp._o('parasol' if x%2 else 'parasolb',dorp.DING['parasol' if x%2 else 'parasolb'][0]),x,y,(3,2))
nieuw('strandstad',98,60,'strand','krap',(12,30),rio_h,dict(west=(8,30,'W'),oost=(89,22,'O'),noord=(48,6,'N')),extra_uit=dict(zee=([(45,43),(46,43)],'Z')),buiten='zee',zij=False,strand=True,bio=['strand','groen','groen','groen'],wh=[2,3,3,4],bomen=.05,strooisel=.02,mid=(46,24),gym=('g_kever',),voor=rio_voor,na=rio_na,
 h=[('pc_koepel',30,20),('mart',52,21),('g_kever',60,28),('w_strand2',13,25),('w_strand',20,24),('w_strand2',24,33),('w_strand',14,40),('w_strand2',74,26),('w_strand',81,20),('w_strand',38,24),('w_strand2',74,35)],plein=[(46,24,5,2.4)],
 w=[[(0,30),(18,30),(30,28),(46,24),(58,30),(74,28),(89,22)],[(96,22),(88,22)],[(48,0),(48,6),(46,14),(46,28)],[(18,30),(18,41)]],it=[(10,50),(78,46)])
# ==== Puerto Siesta: kromme landtong ====
def ps_h(W,H):
    L=np.full((H,W),-1); m=E_(W,H,10,34,14,16,3)|baan(W,H,[(12,44),(24,50),(38,49),(48,42),(51,32),(47,24),(41,21)],10)|baan(W,H,[(0,34),(12,34)],10)|baan(W,H,[(14,44),(14,66)],12); L[m]=0; return trede(L)
def ps_voor(k): groen(k,E_(k.W,k.H,9,38,11,14,3)|E_(k.W,k.H,51,32,3,9,5)|E_(k.W,k.H,30,52,7,3,6))
def ps_na(k):
    pier(k,27,20,39,21); pier(k,32,22,33,27); boven(k,[(jungle.kano,29,26),(jungle.kano,35,26),(boeideel,23,30)]); zet(k,dorp._o('bank',dorp.DING['bank'][0]),53,31,(2,1)); zet(k,dorp._o('parasol',dorp.DING['parasol'][0]),36,51,(3,2))
nieuw('haven',62,66,'strand','strand',(12,34),ps_h,dict(west=(8,34,'W'),zuid=(14,59,'Z')),buiten='zee',strand=True,bio=['strand'],wh=[2],bomen=.05,strooisel=.02,mid=(15,34),voor=ps_voor,na=ps_na,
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
nieuw('vissersdorp',52,100,'strand','strand',(24,14),up_h,dict(noord=(26,6,'N')),buiten='zee',strand=True,bio=['strand','groen'],wh=[2,3],bomen=.05,strooisel=.03,mid=(28,40),na=up_na,
 h=[('pc_dorp',22,38),('mart',24,49),('w_strand',18,27),('w_strand2',30,25),('w_strand',12,49),('w_strand2',15,66),('w_strand',24,66),('w_strand2',11,38)],
 w=[[(27,0),(27,14),(29,29),(29,41),(20,43),(20,58),(22,69),(23,71)]],plein=[(29,41,4,2)],it=[(10,77),(40,66),(12,84),(38,18)],grasvl=((20,16,4,2),(35,18,3,2)))
# ==== Chocolago: twee meren ====
def ch_h(W,H):
    L=np.full((H,W),-1); m=E_(W,H,24,40,24,21,2)|E_(W,H,64,33,25,22,5)|baan(W,H,[(0,40),(20,40)],8)|baan(W,H,[(70,30),(94,30)],8)|baan(W,H,[(46,0),(46,24)],9)|E_(W,H,45,36,9,14,4); L[m]=0; return trede(L)
def ch_na(k):
    pier(k,24,29,25,35); pier(k,66,21,67,27); pier(k,54,33,58,34); boven(k,[(jungle.kano,27,35),(jungle.kano,20,33),(jungle.kano,69,27),(jungle.kano,59,36),(jungle.kano,72,40)])
    for x,y in ((14,42),(32,44),(56,41),(78,36),(76,41)): k.zetob(riet(),x,y,None)
nieuw('meren',94,68,'herfst','herfst',(45,36),ch_h,dict(west=(8,40,'W'),oost=(85,30,'O'),noord=(46,6,'N')),buiten='bos',bio=['herfst'],wh=[2],brug=True,bomen=.05,strooisel=.04,mid=(45,36),na=ch_na,
 z=[(23,39,12,8.5),(67,34,14,10)],natf=None,
 h=[('pc_hoog',41,27),('mart_steen',49,28),('steen',20,26),('steen2',12,54),('steen3',42,47),('steen2',62,19),('steen',76,49)],plein=[(45,36,4,5)],
 w=[[(0,40),(8,40),(9,38),(12,27),(24,27),(36,31),(45,36)],[(8,40),(7,49),(9,55),(24,56),(36,49),(45,36)],[(45,36),(46,24),(55,22),(66,21),(80,22),(85,30),(92,30)],[(85,30),(82,46),(79,51),(68,50),(54,47),(45,36)],[(46,0),(46,30)]],it=[(24,57),(66,54),(12,30),(84,40)],grasvl=((68,16,4,2),(30,54,4,2)))
G7['meren'].pop('natf')
# ==== Malbeca: het lange wijndal ====
def mb_h(W,H):
    x=np.arange(W); bo=9+3*np.sin(x*.09)+2*np.sin(x*.21+1); on=H-6+2.5*np.sin(x*.075+2); yy=np.arange(H)[:,None]; L=np.where((yy>bo[None])&(yy<on[None]),0,-1); r=17+3*np.sin(x*.07+1.5)+1.5*np.sin(x*.19); L[(yy<r[None])&(L==0)]=1
    return trede(L)
def mb_na(k):
    m=np.zeros((k.H,k.W),bool)
    for a,b,c,d in ((9,12,24,17),(27,8,45,16),(50,8,68,13),(78,10,100,17),(20,21,31,23),(40,20,57,23),(62,31,80,37),(10,33,26,40),(34,35,56,40),(88,20,100,23),(92,34,102,38)): m[b:d+1,a:c+1]=True
    ranken(k,m&~sh(k.p,0,2))
nieuw('wijnvallei',112,46,'groen','groen',(16,29),mb_h,dict(west=(8,29,'W'),oost=(103,29,'O')),buiten='bos',bio=['wijn','wijn'],wh=[2,3],brug=True,bomen=.04,strooisel=.03,mid=(56,28),na=mb_na,
 bed=[([(0,35),(14,33),(28,30),(42,32),(58,34),(72,27),(86,28),(98,34),(111,35)],3)],
 h=[('pc_dorp',52,28),('mart',61,28),('k_geel',34,27),('k_rood',22,28),('k_wit',84,38),('k_roze',12,28),('k_turk',72,16)],plein=[(58,30,5,1.6)],
 w=[[(0,29),(14,29),(28,28),(40,28),(58,30),(66,26),(80,24),(94,28),(103,29),(110,29)],[(80,24),(86,36),(86,40)],[(66,26),(70,17),(48,17)],[(28,28),(28,38),(50,40)]],it=[(96,31),(100,18),(78,38)],grasvl=((62,39,4,2),(102,36,3,2)))
# ==== Buenas Tazas: het kopje ====
def bt_h(W,H):
    yy,xx=np.mgrid[0:H,0:W]; d=np.hypot((xx-33)/29,(yy-38)/33); o=np.hypot((xx-64)/15,(yy-37)/16); L=np.full((H,W),-1); L[(o<1)&(o>.5)]=0; L[d<1]=0; L[d<.76]=1; L[d<.5]=2
    m=baan(W,H,[(0,46),(12,46)],8)|baan(W,H,[(74,37),(92,37)],8); L[m&(L<0)]=0; return trede(L)
def bt_na(k):
    yy,xx=np.mgrid[0:k.H,0:k.W]; d=np.hypot((xx-33)/29,(yy-38)/33); ranken(k,(d<.94)&(d>.79)|(d<.74)&(d>.55),True,2,2)      # koffierijen volgen de ronding
nieuw('koffiedorp',92,76,'nevel','nevel',(33,42),bt_h,dict(west=(8,46,'W'),oost=(83,37,'O')),buiten='mist',bio=['koffie']*3,wh=[3,3,3],bomen=.03,strooisel=.03,mid=(33,40),na=bt_na,
 z=[(33,43,5,2.6)],h=[('pc_dorp',25,36),('mart',37,36),('k_geel',14,38),('k_blauw',50,46),('k_roze',28,62),('k_turk',11,57),('k_rood',72,30),('k_wit',46,56)],plein=[(33,38,6,2)],
 w=[[(0,46),(8,46),(8,40),(14,40),(14,48),(26,54),(28,50),(33,38)],[(33,38),(42,40),(50,38),(58,40),(62,24),(72,32),(74,37),(83,37),(90,37)],[(28,50),(30,64),(14,60)],[(30,64),(46,58),(58,48),(72,48),(74,37)]],it=[(32,22),(33,8),(64,51)])
# ==== Alto Bay: rieteilanden ====
EIL=[(34,46,9,6),(52,40,9,7),(37,28,8,6),(56,21,9,6),(21,31,6,4.4)]
def ab_eil(W,H):
    m=np.zeros((H,W),bool)
    for i,q in enumerate(EIL): m|=E_(W,H,*q,i+3,.12)
    return trede(m)
def ab_h(W,H):
    L=np.full((H,W),-1); yy,xx=np.mgrid[0:H,0:W]; L[(xx<15+3*np.sin(yy*.2)-np.maximum(0,30-yy)*.7)|(yy>60+2*np.sin(xx*.17)+np.maximum(0,xx-44)*.5)|(xx>76+3*np.sin(yy*.17)+np.maximum(0,yy-38)*.3)]=0
    L[ab_eil(W,H)]=0; return trede(L)
def ab_voor(k):
    """rieteilanden, en de verzonken stad: daken met een trap vaag onder het stille water"""
    m=ab_eil(k.W,k.H); groen(k,m,'rieteil'); k.eil=m; W_=HOOGW
    for cx,cy,b in ((45,34,3),(68,33,4),(25,41,3),(44,13,4),(50,13,2),(66,55,3),(27,56,2)):
        for q in range(b):
            x0,x1,y0=(cx*2-(b-q))*8,(cx*2+(b-q))*8,cy*P-q*8; z=(k.xx>=x0)&(k.xx<x1)&(k.yy>=y0)&(k.yy<y0+8)&k.nat; k.zet(z,W_[3]); k.zet(z&(k.yy<y0+2),W_[1]); k.zet(z&(abs(k.xx-cx*P)<5)&(k.yy%4<2),W_[1])
def ab_na(k):
    for q in ((14,48,27,49),(33,33,34,41),(43,42,45,43),(42,26,49,27),(54,26,55,34),(26,30,30,31),(60,38,79,39)): pier(k,*q)
    boven(k,[(jungle.kano,28,37),(jungle.kano,63,30),(jungle.kano,17,53),(jungle.kano,46,51),(jungle.kano,66,43),(jungle.kano,30,20)])
    e=k.eil&grens(~k.eil)&~k.bezet&~k.dicht; r=random.Random(5)
    for y,x in zip(*np.nonzero(e)):
        if r.random()<.3 and not k.bezet[y,x-1:x+2].any(): k.zetob(riet(),x,y,None); k.dicht[y,x]=True; k.bezet[y,x]=True
nieuw('hoogmeer',90,74,'puna','puna',(13,62),ab_h,dict(zuid=(13,67,'Z'),oost=(81,28,'O')),buiten='zee',strand=True,zeek=HOOGW,bio=['puna'],wh=[2],bomen=.08,strooisel=.04,mid=(12,56),voor=ab_voor,na=ab_na,
 h=[('hut2',33,45),('hut2',50,39),('hut2',34,26),('steen',4,42),('steen2',82,45),('pc_hoog',4,55),('mart_steen',4,63)],plein=[(12,57,3,3)],w=[[(13,72),(13,57),(11,45)],[(88,28),(81,28),(80,39),(84,47)],[(11,57),(6,57)]],it=[(21,32),(60,20),(37,29),(9,30)],grasvl=((6,20,3,2),(40,68,6,2),(84,18,3,3)))
# ==== Machu Pikachu: de bergkam ====
MP=[(23,92,20,9),(20,77,13,8),(28,64,13,8),(20,51,12,8),(27,38,13,8),(23,18,17,14)]
def mp_h(W,H):
    L=np.full((H,W),-1)
    for n,q in enumerate(MP): L[E_(W,H,*q,n+2,.1)]=n
    for (x,y,*_),(a,b,*_),n in zip(MP,MP[1:],range(9)): m=baan(W,H,[(x,y),(a,b)],9)&(L<0); L[m]=n
    L[baan(W,H,[(0,92),(20,92)],8)&(L<0)]=0; return trede(L)
def mp_na(k):
    for i,x,y in ((1,31,65),(2,11,52),(1,31,78),(2,12,79)):
        if (k.L[y-3:y+1,x:x+4]==k.L[y,x]).all() and not (k.wand|k.p)[y-3:y+2,x:x+4].any(): k.zetob(ruine.ruinehuis(i),x,y,'rond',(4,3))
    for x,y in ((15,21),(30,21),(13,28),(32,28),(16,41),(35,41),(14,66),(38,67)): k.L[y,x]>=0 and not k.wand[y-1:y+2,x:x+2].any() and not k.bezet[y,x:x+2].any() and zet(k,obelisk(),x,y,(2,1))
nieuw('league',48,104,'ruine','sober',(12,92),mp_h,dict(west=(8,92,'W')),buiten='mist',gym=('league',),bio=['ruine']*6,wh=[4,3,3,3,3,4],zij=False,bomen=.03,strooisel=.04,mid=(23,92),na=mp_na,
 h=[('league',19,20),('pc_hoog',22,90),('mart_steen',31,91)],w=[[(0,92),(12,92),(25,93),(20,78),(27,65),(20,52),(27,39),(23,24)]],plein=[(24,24,6,2.4),(25,93,6,2)],it=[(16,14)])
NIEUW=[n for n in G7 if n in 'diepejungle strandstad haven vissersdorp meren wijnvallei koffiedorp hoogmeer league'.split()]
