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
        inrichten(k,S,BIO[b],mid or start,gym,bomen,strooisel,grasvl)
    S.update(voor=voor_,na=na_); S['uitg']={u:gang(hf,S,*c) for u,c in uitg.items()}; S['uitg'].update(extra_uit or {}); G7[n]=S; return S
def pier(k,x0,y0,x1,y1):
    """houten pier over het water, te belopen"""
    m=np.zeros((k.H,k.W),bool); m[y0:y1+1,x0:x1+1]=True; w=np.kron(m,np.ones((P,P),bool)); k.nat&=~w; jungle.vlonder(k,m); k.L[m]=0; k.dicht[m]=False; k.bezet|=m; k.p|=m
def zet(k,o,x,y,d=(2,1),sc='rond'): k.zetob(o,x,y,sc,d)
# ==== Astrazonas: open plekken als sterren, junglepaden als lijnen ertussen ====
STER=[(37,17,13,12),(13,30,8,6.5),(35,43,13,8),(58,33,9,7),(20,60,10,6.5),(52,60,9,6.5)]
def az_h(W,H):
    L=np.full((H,W),-1); m=np.zeros((H,W),bool)
    for i,q in enumerate(STER): m|=E_(W,H,*q,i+2)
    for a,b in ((0,2),(1,2),(2,3),(2,4),(2,5),(4,5),(1,0)): m|=baan(W,H,[STER[a][:2],STER[b][:2]],5)
    m|=baan(W,H,[(0,31),(13,31)],6)|baan(W,H,[(58,34),(74,34)],6); L[m]=0; L[E_(W,H,37,14,11,8,3)]=1; return trede(L)
def az_na(k):
    zet(k,jungle.reus(),8,59,(6,2)); zet(k,bol_(),54,60,(4,2)); zet(k,schotel(),45,19,(5,2))
nieuw('diepejungle',74,72,'jungle','sober',(60,34),az_h,dict(west=(8,31,'W'),oost=(65,34,'O')),buiten='bos',bio=['jungle','jungle'],wh=[2,3],bomen=.03,strooisel=.06,mid=(35,45),gym=('g_ster',),na=az_na,
 h=[('g_ster',30,17),('pc_paal',25,43),('mart_hut',38,42),('maloca',14,60),('hut',9,29),('hut2',54,31),('hut',60,32),('hut2',47,59),('hut',56,57)],plein=[(35,46,7,2)],
 w=[[(65,34),(56,34),(42,44),(35,45)],[(8,31),(13,31),(27,45),(35,45)],[(35,45),(37,28),(37,19)],[(35,45),(52,61)],[(52,61),(22,62)],[(20,62),(29,47)]],it=[(17,33),(58,62)])
G7['diepejungle']['w']+=[[(0,31),(8,31)],[(72,34),(65,34)]]
# ==== Rio de Saudade: de baai ====
GOLF_A,GOLF_B=hx('ffffff','f0e8e0','888088','585060','302838'),0
def rio_zee(W):
    x=np.arange(W); return np.interp(x,[0,8,16,24,34,46,58,68,76,84,92,98],[50,51,50,44,37,34,35,40,47,50,48,47])
def rio_h(W,H):
    yy=np.arange(H)[:,None]; L=np.where(yy<rio_zee(W)[None],0,-1); y=np.interp(np.arange(W),[0,10,20,40,56,70,80,97],[13,14,12,9,10,13,11,12]); L[yy<y[None]]=1; L[yy<(y-9)[None]]=2
    for n,q in ((1,(86,40,8,9)),(2,(87,37,6,6)),(3,(88,34,4,4)),(1,(5,43,5,6)),(2,(4,41,3.4,4))): m=E_(W,H,*q,n,.08); L[m]=np.maximum(L[m],n)
    return trede(L)
def rio_voor(k):
    """boulevard met golvend mozaiek langs de hele baai"""
    z=rio_zee(k.W); m=np.zeros((k.H,k.W),bool)
    for x in range(12,80): m[int(z[x])-9:int(z[x])-5,x]=True
    m=schoon(m&(k.L==0)&~k.dicht); k.p|=m; px=rond(m); v=(k.yy+np.round(3*np.sin(k.xx*2*np.pi/32)).astype(int))%16; k.zet(px,GOLF_A[1]); k.zet(px&(v<6),GOLF_A[2]); k.zet(px&(v==6),GOLF_A[0]); k.zet(px&edge(px,2),KALK[2]); k.zet(px&edge(px,1),GOLF_A[3]); k.ramps.append(GOLF_A)
def rio_na(k):
    pier(k,45,33,46,43)
    for x,y in ((26,43),(33,37),(55,34),(63,37),(70,42)):
        if not k.bezet[y-3:y+1,x:x+3].any(): zet(k,dorp._o('parasol' if x%2 else 'parasolb',dorp.DING['parasol' if x%2 else 'parasolb'][0]),x,y,(3,2))
nieuw('strandstad',98,60,'strand','krap',(12,30),rio_h,dict(west=(8,30,'W'),oost=(89,22,'O'),noord=(48,6,'N')),extra_uit=dict(zee=([(45,53),(46,53)],'Z')),buiten='zee',strand=True,bio=['strand','groen','groen','groen'],wh=[2,3,3,4],bomen=.05,strooisel=.02,mid=(46,24),gym=('g_kever',),voor=rio_voor,na=rio_na,
 h=[('pc_koepel',30,20),('mart',52,21),('g_kever',60,28),('w_strand2',13,25),('w_strand',20,24),('w_strand2',24,33),('w_strand',14,40),('w_strand2',74,26),('w_strand',81,20),('w_strand',38,24),('w_strand2',74,35)],plein=[(46,24,5,2.4)],
 w=[[(0,30),(18,30),(30,28),(46,24),(58,30),(74,28),(89,22)],[(96,22),(88,22)],[(48,0),(48,6),(46,14),(46,28)],[(18,30),(18,41)]],it=[(8,48),(80,46)])
# ==== Puerto Siesta: kromme landtong ====
def ps_h(W,H):
    L=np.full((H,W),-1); m=E_(W,H,10,34,14,16,3)|baan(W,H,[(12,44),(24,50),(38,49),(48,42),(51,32),(47,24),(41,21)],10)|baan(W,H,[(0,34),(12,34)],10)|baan(W,H,[(14,44),(14,66)],12); L[m]=0; return trede(L)
def ps_na(k): pier(k,33,19,37,20); zet(k,dorp._o('bank',dorp.DING['bank'][0]),53,31,(2,1)); zet(k,dorp._o('parasol',dorp.DING['parasol'][0]),36,51,(3,2))
nieuw('haven',62,66,'strand','strand',(12,34),ps_h,dict(west=(8,34,'W'),zuid=(14,59,'Z')),buiten='zee',strand=True,bio=['strand'],wh=[2],bomen=.05,strooisel=.02,mid=(15,34),na=ps_na,
 h=[('pc_dorp',10,30),('mart',16,31),('k_blauw',9,42),('k_geel',18,41),('k_roze',26,48),('k_wit',36,47),('k_turk',47,38),('boot',28,19)],
 w=[[(0,34),(15,34),(15,45),(15,64)],[(15,45),(24,51),(38,49),(48,42),(50,32),(46,24),(38,21)]],plein=[(15,35,5,2)],it=[(43,20),(20,28)])
# ==== Último Puerto: de kaap ====
def up_mid(y): return 25+7*np.sin(y*.085+.4)
def up_h(W,H):
    L=np.full((H,W),-1)
    for y in range(H):
        if y>74: break
        c=up_mid(y); b=np.interp(y,[0,12,30,50,66,74],[16,15,14,11,8,5]); L[y,max(0,int(c-b)):int(c+b)]=0
    for q in ((9,14,7,9),(42,16,8,8),(38,40,5,5)): m=E_(W,H,*q,int(q[0]),.2)&(L==0); L[m]=1
    for q in ((8,60,4,2.6),(43,66,4,3),(12,84,3,2)): L[E_(W,H,*q,3)]=0
    return trede(L)
def up_na(k):
    c=int(up_mid(73)); y0=70; pier(k,c-1,y0,c,90); pier(k,c-6,84,c+5,85); pier(k,c-6,80,c-5,85); pier(k,c+4,80,c+5,85)
    for x,y in ((c-9,87),(c+7,83)): k.zetob(boot(BLW),x-4,y+3,None) if 0 else None
nieuw('vissersdorp',52,100,'strand','strand',(24,14),up_h,dict(noord=(26,6,'N')),buiten='zee',strand=True,bio=['strand','strand'],wh=[2,3],bomen=.06,strooisel=.03,mid=(28,42),na=up_na,
 h=[('pc_dorp',22,40),('mart',32,49),('w_strand',19,29),('w_strand2',31,28),('w_strand',18,50),('w_strand2',13,60),('w_strand',22,61),('w_strand2',34,37)],
 w=[[(27,0),(27,14),(29,31),(29,43),(26,53),(20,64),(18,71)]],plein=[(29,43,4,2)],it=[(10,60),(43,66),(12,84),(38,24)],grasvl=((20,18,4,2),(36,20,3,2)))
# ==== Chocolago: twee meren ====
def ch_h(W,H):
    L=np.full((H,W),-1); m=E_(W,H,24,38,22,19,2)|E_(W,H,64,33,25,22,5)|baan(W,H,[(0,40),(20,40)],8)|baan(W,H,[(70,30),(94,30)],8)|baan(W,H,[(46,0),(46,24)],9)|E_(W,H,45,36,9,14,4); L[m]=0; return trede(L)
def ch_na(k): pass
nieuw('meren',94,72,'herfst','herfst',(45,36),ch_h,dict(west=(8,40,'W'),oost=(85,30,'O'),noord=(46,6,'N')),buiten='bos',bio=['herfst'],wh=[2],brug=True,bomen=.05,strooisel=.04,mid=(45,36),na=ch_na,
 z=[(23,39,12,8.5),(67,34,14,10)],natf=None,
 h=[('pc_hoog',41,27),('mart_steen',49,28),('steen',20,26),('steen2',12,54),('steen3',42,47),('steen2',62,19),('steen',78,51)],plein=[(45,36,4,5)],
 w=[[(0,40),(8,40),(9,38),(12,27),(24,27),(36,31),(45,36)],[(9,40),(12,51),(24,53),(36,48),(45,36)],[(45,36),(52,24),(66,19),(80,22),(85,30),(92,30)],[(85,30),(82,44),(68,49),(54,47),(45,36)],[(46,0),(46,30)]],it=[(24,56),(66,54),(6,34),(84,40)],grasvl=((68,16,4,2),(30,54,4,2)))
G7['meren'].pop('natf')
# ==== Malbeca: het lange wijndal ====
def mb_h(W,H):
    x=np.arange(W); bo=9+3*np.sin(x*.09)+2*np.sin(x*.21+1); on=H-6+2.5*np.sin(x*.075+2); yy=np.arange(H)[:,None]; L=np.where((yy>bo[None])&(yy<on[None]),0,-1); r=17+3*np.sin(x*.07+1.5)+1.5*np.sin(x*.19); L[(yy<r[None])&(L==0)]=1
    return trede(L)
def mb_na(k): akkers(k,[(6,13,20,15,3),(28,11,40,14,3),(52,12,66,15,3),(80,11,94,14,3),(22,22,32,24,3),(44,21,56,23,3),(70,30,82,33,3),(12,34,24,36,3),(36,35,46,37,3),(88,22,98,25,3)])
nieuw('wijnvallei',112,46,'groen','groen',(16,29),mb_h,dict(west=(8,29,'W'),oost=(103,29,'O')),buiten='bos',bio=['wijn','wijn'],wh=[2,3],brug=True,bomen=.04,strooisel=.03,mid=(56,28),na=mb_na,
 bed=[([(0,35),(14,33),(28,30),(42,32),(58,34),(72,27),(86,28),(98,34),(111,35)],3)],
 h=[('pc_dorp',52,28),('mart',61,28),('k_geel',34,27),('k_rood',22,28),('k_wit',84,38),('k_roze',12,28),('k_turk',72,16)],plein=[(58,30,5,1.6)],
 w=[[(0,29),(14,29),(28,28),(40,28),(58,30),(66,26),(80,24),(94,28),(103,29),(110,29)],[(80,24),(86,36),(86,40)],[(66,26),(70,17),(48,17)],[(28,28),(28,38),(50,40)]],it=[(30,40),(100,18),(76,40)],grasvl=((62,39,4,2),(102,36,3,2)))
# ==== Buenas Tazas: het kopje ====
def bt_h(W,H):
    yy,xx=np.mgrid[0:H,0:W]; d=np.hypot((xx-33)/29,(yy-38)/33); o=np.hypot((xx-64)/15,(yy-37)/16); L=np.full((H,W),-1); L[(o<1)&(o>.5)]=0; L[d<1]=0; L[d<.76]=1; L[d<.5]=2
    m=baan(W,H,[(0,46),(12,46)],8)|baan(W,H,[(74,37),(92,37)],8); L[m&(L<0)]=0; return trede(L)
def bt_na(k):
    yy,xx=np.mgrid[0:k.H,0:k.W]; d=np.hypot((xx-33)/29,(yy-38)/33); am=((d<.92)&(d>.82)|(d<.68)&(d>.6))&(yy%5<3)&leeg(k,k.p|k.wand|sh(k.wand,-1,0)|sh(k.p,0,1)|sh(k.p,0,-1)); am=schoon(am)      # koffierijen volgen de ronding
    m=rond(am); vy=k.yy%8; k.zet(m,MODD[1]); k.zet(m&(vy>=5),MODD[2]); k.zet(m&edge(m,1),MODD[3])
    for y,x in zip(*np.nonzero(am)): k.zetob(terras.gewas(1),x,y,None); k.dicht[y,x]=True
nieuw('koffiedorp',92,76,'nevel','nevel',(33,42),bt_h,dict(west=(8,46,'W'),oost=(83,37,'O')),buiten='mist',bio=['koffie']*3,wh=[3,3,3],bomen=.03,strooisel=.03,mid=(33,40),na=bt_na,
 z=[(33,43,5,2.6)],h=[('pc_dorp',25,36),('mart',37,36),('k_geel',14,38),('k_blauw',46,36),('k_roze',28,62),('k_turk',11,57),('k_rood',72,30),('k_wit',46,56)],plein=[(33,38,6,2)],
 w=[[(0,46),(8,46),(8,40),(14,40),(14,48),(26,54),(28,50),(33,38)],[(33,38),(42,40),(50,38),(58,40),(62,24),(72,32),(74,37),(83,37),(90,37)],[(28,50),(30,64),(14,60)],[(30,64),(46,58),(58,48),(72,48),(74,37)]],it=[(32,22),(33,8),(64,51)])
# ==== Alto Bay: rieteilanden ====
EIL=[(34,46,9,6),(52,40,9,7),(37,28,8,6),(56,21,9,6),(21,31,6,4.4)]
def ab_h(W,H):
    L=np.full((H,W),-1); yy,xx=np.mgrid[0:H,0:W]; L[(xx<15+3*np.sin(yy*.2)-np.maximum(0,30-yy)*.7)|(yy>60+2*np.sin(xx*.17)+np.maximum(0,xx-44)*.5)]=0; L[xx>76+3*np.sin(yy*.17)+np.maximum(0,yy-38)*.3]=0
    L[L==0]=1; L[(xx>80)&(yy<14)]=1
    for i,q in enumerate(EIL): L[E_(W,H,*q,i+3,.12)]=0
    return trede(L)
def ab_voor(k):
    """de verzonken stad: daken en een trap vaag onder het stille water"""
    W_=HOOGW
    for cx,cy,b in ((44,34,5),(68,33,6),(24,40,4),(46,12,5)):
        for q in range(3):
            X0,X1,Y0,Y1=cx*P-(b-q)*P//2,cx*P+(b-q)*P//2,cy*P-q*12,cy*P-q*12+12; z=(k.xx>=X0)&(k.xx<X1)&(k.yy>=Y0)&(k.yy<Y1)&k.nat; k.zet(z,W_[3]); k.zet(z&(k.yy<Y0+3),W_[1]); k.zet(z&(k.xx//8%4==0)&(k.yy>Y0+4),W_[2])
def ab_na(k):
    for q in ((14,48,27,49),(33,33,34,41),(43,42,45,43),(42,26,49,27),(54,26,55,34),(26,30,30,31),(60,38,77,39)): pier(k,*q)
    for x,y in ((28,37),(63,28),(17,24),(46,50),(66,46),(28,20)): k.zetob(riet(),x,y,None); k.zetob(riet(),x+2,y+1,None)
nieuw('hoogmeer',90,74,'puna','puna',(13,62),ab_h,dict(zuid=(13,67,'Z'),oost=(81,28,'O')),buiten='zee',strand=True,zeek=HOOGW,bio=['rieteil','puna'],wh=[2,2],bomen=.05,strooisel=.03,mid=(12,56),voor=ab_voor,na=ab_na,
 h=[('hut2',33,45),('hut2',50,39),('hut2',34,26),('steen',3,42),('steen2',81,45),('pc_hoog',4,55),('mart_steen',4,63)],plein=[(12,57,3,3)],w=[[(13,72),(13,57),(11,45)],[(88,28),(81,28),(80,46)],[(11,57),(6,57)]],it=[(21,32),(60,20),(37,29),(6,30)])
# ==== Machu Pikachu: de bergkam ====
MP=[(23,92,20,9),(20,77,13,8),(28,64,13,8),(20,51,12,8),(27,38,13,8),(23,18,17,14)]
def mp_h(W,H):
    L=np.full((H,W),-1)
    for n,q in enumerate(MP): L[E_(W,H,*q,n+2,.1)]=n
    for (x,y,*_),(a,b,*_),n in zip(MP,MP[1:],range(9)): m=baan(W,H,[(x,y),(a,b)],9)&(L<0); L[m]=n
    L[baan(W,H,[(0,92),(20,92)],8)&(L<0)]=0; return trede(L)
def mp_na(k):
    for x,y in ((15,21),(30,21),(13,28),(32,28),(16,41),(35,41),(14,66),(38,67)): k.L[y,x]>=0 and not k.wand[y-1:y+2,x:x+2].any() and not k.bezet[y,x:x+2].any() and zet(k,obelisk(),x,y,(2,1))
nieuw('league',48,104,'ruine','sober',(12,92),mp_h,dict(west=(8,92,'W')),buiten='mist',bio=['ruine']*6,wh=[4,3,3,3,3,4],bomen=.03,strooisel=.04,mid=(23,92),na=mp_na,
 h=[('league',19,20),('pc_hoog',22,90),('mart_steen',31,91)],w=[[(0,92),(12,92),(25,93),(20,78),(27,65),(20,52),(27,39),(23,24)]],plein=[(24,24,6,2.4),(25,93,6,2)],it=[(16,14)])
NIEUW=[n for n in G7 if n in 'diepejungle strandstad haven vissersdorp meren wijnvallei koffiedorp hoogmeer league'.split()]
