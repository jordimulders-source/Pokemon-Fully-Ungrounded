"""Switi Moksi City (gym 7), ronde 2: Paramaribo als uitgangspunt. Twee kaarten die midden op de rivier op elkaar aansluiten.
Bootjes en Pokémon zijn losse figuren (varend), de rivier stroomt (tegelanimatie): zie rivier.gif.
python3 switimoksi2.py <uitmap> -> geheel.png, noord.png, zuid.png, scherm_*.png (teruggelezen uit de GBA-bestanden)"""
import sys,os
from bouwer import *
import random
from eigen import clump as veld_clump
import veld,gba,jungle,spullen,markt,spullen10 as s10,spullen9 as s9,switi_geb as sg,switi_geb2 as g2
from parasol import terras2
from functools import lru_cache
KLINK=hx('f8dcc0','ecc4a4','deae90','c89478','684840'); RIV=hx('f0f8d8','a0e0c0','58b0a0','388880','205058'); ERF=hx('f0c890','d8a068','c08850','986840','583828')
W=60
GROENL=sg.GROENL
def wissel(o,A,B):
    """zelfde tekening in een andere kleur: kost in de game geen nieuwe tegels, alleen een palet"""
    a=o.a.copy(); 
    for u,v in zip(A,B): a[(o.a[...,:3]==np.array(u[:3])).all(-1),:3]=v[:3]
    o.a=a; return o
@lru_cache(None)
def hoek_(): return tint(hoekpaal())
def reus_():
    """reuzenboom met plankwortels; rechts het spiegelbeeld van links, met een eigen schaduwkant"""
    o=g2.kapok(); o.a[:,48:]=o.a[:,:48][:,::-1]; return o
@lru_cache(None)
def spul(n):
    K=dict(lamp=markt.lantaarn,vlag=lambda:spullen.vlagmast(ROOD),bank=s10.zitbank,bak=s10.bak10,bakr=lambda:s10.bak10(s10.B3),bes=lambda:s10.kraam10(ROOD,'bes'),drank=lambda:s10.kraam10(BLW,'drank'),kar=s10.kar10,ter=lambda:terras2('kruk',ROOD),
        vaten=spullen.vaten,krat=s10.kratten10,kano=jungle.kano,boom=lambda:tree(1,None,R=BLAD),boom2=lambda:tree(2,None,R=BLAD),was=s10.was,struik=lambda:bush(1),boom3=lambda:tree(3,None,R=hx('80c060','489050','306848','204838','182830')),bloeiboom=lambda:tree(1,MAGR[1],R=BLAD),varen=jungle.varen,reus=reus_,tuin=s9.bessentuin,deken=lambda:s10.kraam10(OKER,'deken',48,'punt'),bes2=lambda:wissel(K['bes'](),ROOD,BLW),bes3=lambda:wissel(K['bes'](),ROOD,GROENL),**g2.SPUL2,bloem=lambda:__import__('spullen9').bloemen(ROOD),palm=lambda:sg.palm(),slinger=spullen.slinger)
    if n in K and n not in('boom','boom2','boom3','bloeiboom','palm','struik','varen'): return bescherm(tint(K[n]())) if n in('lamp','ter','bes','bes2','bes3','krat') else tint(K[n]())
    return bescherm(K[n]()) if n in('lamp','bank','bak','bakr','bes','drank','krat') else K[n]()
@lru_cache(None)
def hoekpaal():
    """zware witte paal met plantenbak aan het begin van de brug"""
    c=C(16,32); W_=sg.WIT_; c.r(1,8,14,31,W_[4]); c.r(2,9,13,30,W_[1]); c.r(2,9,13,13,W_[0]); c.r(11,14,13,30,W_[2]); c.r(2,14,13,14,W_[2]); c.r(2,27,13,27,W_[2]); b=C(16,32); veld_clump(b,8,8,6,sg.BLAD,random.Random(2)); b.outline(sg.BLAD[4]); c.at(b,0,0)
    for x,y in((5,5),(9,7),(7,10),(11,10),(4,9)): c.r(x,y,x+1,y+1,MAGR[1])
    return c
def leuning(rechts):
    """stuk brugleuning van een cel: ligger met bovenkant en een paal"""
    c=C(16,24); x=9 if rechts else 0; W_=sg.WIT_
    c.r(x+1,0,x+5,23,HOUT[4]); c.r(x+2,0,x+4,23,HOUT[1]); c.r(x+2,0,x+2,23,HOUT[0]); c.r(x+4,0,x+4,23,HOUT[2])          # ligger, op leuninghoogte
    c.r(x,6,x+6,21,HOUT[4]); c.r(x+1,7,x+5,20,W_[1]); c.r(x+1,7,x+5,10,W_[0]); c.r(x+5,11,x+5,20,W_[2]); c.r(x+1,11,x+5,11,W_[2]); return c   # witte paal: kop en voorkant
def tint(o):
    """bijna gelijke kleuren worden dezelfde kleur: dan passen alle huizen in de 13 paletten (geen vlekken)"""
    a=o.a; k=(a[...,0].astype(int)<<16)|(a[...,1].astype(int)<<8)|a[...,2]; n=k.copy(); h=lambda c:int(c[0])<<16|int(c[1])<<8|int(c[2])
    for A,B in TINT:
        for u,v in zip(A,B): n[k==h(u)]=h(v)
    a[...,0],a[...,1],a[...,2]=n>>16,n>>8&255,n&255; return o
DB_,DK_=hx('403858')[0],hx('482838')[0]
TINT=[(g2.GEEL_,sg.GOUD_),(g2.BAMB,sg.STRO_),(sg.GROENL,sg.BLAD),(g2.TUR,sg.DAKG),(g2.STEENR,sg.BAKST),(sg.STEEN,sg.WIT_)]
_t={}
for A,B in TINT: _t.update({A[i][:3]:B[i][:3] for i in range(4)})
for A in(sg.WIT_,sg.RUIT,g2.LEI,sg.STEEN,sg.BLW,sg.DAKG,g2.TUR): _t[A[4][:3]]=DB_[:3]
for A in(sg.HOUT,sg.ROOD,sg.OKER,sg.TEJA,sg.MAGR,sg.ROZE,sg.GOUD_,g2.GEEL_,sg.STRO_,g2.BAMB,g2.ROZ,g2.STEENR,sg.BAKST,g2.LEEM): _t[A[4][:3]]=DK_[:3]
TINT=[(list(_t),list(_t.values()))]
@lru_cache(None)
def geb_(n):
    o=(g2.GEB2.get(n) or sg.GEBS.get(n) or GEB[n])(); on=np.flatnonzero(o.a[...,3].any(1))[-1]+1; q=C(o.w,on); q.a=o.a[:on].copy(); o=q; w=(o.w+15)//16      # geen lege rijen onderaan: de deur staat op de stoep
    if w%2==0: w+=1
    h=(o.h+7)//8*8; c=C(w*16,h); d=(c.w-o.w)//2; c.a[h-o.h:,d:d+o.w]=o.a; tint(c); m=c.w//2
    oud=c.a.copy()
    if n in SPIEGEL: y0=SPIEGEL[n]; c.a[y0:,m:]=c.a[y0:,:m][:,::-1]      # rechterhelft = linkerhelft gespiegeld: scheelt de helft van de tegels
    if n=='mart': y=c.h-64; c.a[y-8:y+16,m-24:m+24]=oud[y-8:y+16,m-24:m+24]                          # het bord met letters niet spiegelen
    return bescherm(c) if n in('markthal','mart','pc_missie') else c
SPIEGEL=dict(koepel=0,zuilen=0,punt=0,markthal=0,g_blad=48,balkon2=0,balkon2b=0,balkon3=0,trapgevel=0,terras_geel=0,terras_roze=0,winkel=0,bamboe=0,klok=0,ovaal=0,mart=0,pc_missie=0)
MAAT=dict(lamp=(1,1),vlag=(1,1),bank=(2,1),bak=(2,1),bakr=(2,1),bes=(3,2),bes2=(3,2),bes3=(3,2),drank=(3,2),kar=(3,2),ter=(3,2),vaten=(2,1),krat=(2,1),was=(5,1),struik=(1,1),varen=(1,1),reus=(6,2),tuin=(5,4),deken=(3,2),keuken=(6,3),bus=(5,2),banaan=(3,1),bougain=(2,1),bougain2=(2,1),vanen=(3,1),lelie=(2,1),lelieb=(2,1),riet=(1,1),palm=(2,1))
def boven_(p,x0,x1,h):
    """onderste rij voor iets dat met zijn voorkant aan de straat bij rij h staat"""
    y=[min((q for q in range(max(0,h-5),min(p.shape[0],h+6)) if p[q,x]),default=99) for x in range(x0,x1)]; return min(y)-1
def onder_(p,x0,x1,h):
    y=[max((q for q in range(max(0,h-5),min(p.shape[0],h+6)) if p[q,x]),default=0) for x in range(x0,x1)]; return max(y)
ROND=set(); HALDICHT=False; KADE=None      # ronde 4: extra soorten met ronde schaduw; markthal zonder doorloop door de toonbank
def kaart(naam,H,straat,rond_,water,brug,huizen,dingen,bos,volk,varen,groen,steiger=(),vloer=(),erf=(),mon=(),steigerspul=()):
    k=Kaart(W,H,naam); G=GRAS; k.ramps=[G,KLINK,RIV]; k.zuinig=k.vastrots=True; k.padramp=[KLINK]; k.gras(np.ones((k.ph,k.pw),bool),G,6,5)
    p=np.zeros((H,W),bool)
    for b,*pts in straat: p|=weg(W,H,pts,b=b)
    for cx,cy,a,b in rond_: yy,xx=np.mgrid[0:H,0:W]; p|=((xx-cx)/a)**2+((yy-cy)/b)**2<=1
    kant,pts=water; l=lijn(W,pts); yy=np.arange(H)[:,None]; nat=yy>l[None] if kant=='Z' else yy<l[None]; br=k.m(*brug); basis=schoon(p&~nat); p|=k.m(*vloer); p&=~nat; p=schoon(p)
    for q in jungle.stukken(~p&~nat):                           # geen losse graspollen midden in de straat
        if q.sum()<14: p|=q
    for n,x,y in huizen:                                       # stoep van de deur tot de straat
        w=geb_(n).w//16; q=y+1
        if n not in('markthal','ovaal'):
            while q<H and (not erf or q<33 or q==y+1) and not basis[q,x+w//2-1:x+w//2+2].all() and q<y+6: p[q,x+w//2-1:x+w//2+2]=True; q+=1
    p&=~nat; k.pad(p,KLINK,G,'keienvol',4)
    if erf:                                                     # de wijk: rode aarde in plaats van klinkers
        em=np.zeros((H,W),bool)
        for q in erf: em|=vlek(W,H,*q,seed=int(q[0]),ruw=.14)
        em=schoon(em&~nat); em|=p&(np.arange(H)[:,None]>=32); p|=em; k.ramps.append(ERF); k.pad(em,ERF,G,'aarde',6)
    kade=(sh(np.kron(nat,np.ones((P,P),bool)),0,0))
    kade=rond(nat,6); k.water(kade,RIV,True,9); k.dicht|=nat; k._vrij=kade; k.nat|=kade
    if KADE: KADE(k,kade)
    g0=k.g.a.copy(); jungle.vlonder(k,br|k.m(*steiger)); k.nat[np.kron(br,np.ones((P,P),bool))]=False; br=br|k.m(*steiger); k.nat[np.kron(br,np.ones((P,P),bool))]=False; k.dicht[br]=False; k.bezet|=br
    vast=k.m(*brug); rand=0 if kant=='N' else H-1; bron=2 if kant=='N' else H-3      # over de kaartgrens heen lopen de planken gewoon door
    for x in np.flatnonzero(vast[rand]):
        for y in ((0,1) if kant=='N' else (H-1,H-2)): k.g.a[y*P:y*P+P,x*P:x*P+P]=k.g.a[bron*P+(y%2)*0:bron*P+P,x*P:x*P+P]
    xs=np.flatnonzero(vast[rand]); sm=np.zeros((k.ph,k.pw),bool); sm[:,(xs[-1]+1)*P:(xs[-1]+1)*P+6]=True; k.zet(sm&kade&(k.g.a[...,:3]!=np.array(RIV[4][:3])).any(-1)&(k.g.a[...,:3]!=np.array(RIV[3][:3])).any(-1),RIV[3])
    for x0,y0,x1,y1 in steiger:                                # kop van de steiger: twee palen in het water, schaduw, meerpalen erop
        if kant=='Z':
            X0,X1,Y=x0*P,(x1+1)*P,(y1+1)*P; k.g.a[Y+7:Y+16,X0:X1]=g0[Y+7:Y+16,X0:X1]; k.g.a[Y+7:Y+10,X0:X1,:3]=RIV[3][:3]
            for X in(X0+2,X1-8): k.g.r(X,Y+7,X+5,Y+14,HOUT[4]); k.g.r(X+1,Y+7,X+4,Y+13,HOUT[2]); k.g.r(X+1,Y+7,X+1,Y+13,HOUT[1])
    y0_=np.flatnonzero(vast.any(1))
    for y in y0_:
        for x,o in ((xs[0],leuning(0)),(xs[-1],leuning(1))): k.zetob(o,x,y,None)
    hy=y0_[0] if kant=='Z' else y0_[-1]
    for x in(xs[0]-1,xs[-1]+1): k.zetob(hoek_(),x,hy,None,(1,1))
    k.p=p|br; k.bezet|=br; k.p=p|br
    for n,x,y in huizen:
        o=geb_(n); w=o.w//16
        if n=='ovaal': k.zetob(o,x,y,'rond',(6,3)); k.dicht[y-1:y+1,x+2:x+4]=False
        elif n=='markthal': k.zetob(o,x,y,'gebouw',(11,4)); k.dicht[y-1:y+1,x+4:x+7]=HALDICHT; k.dicht[y-1,x:x+11]&=not HALDICHT
        else: k.zetob(o,x,y,'gebouw',(w,6 if n=='g_blad' else 5 if o.h>120 else 4),deur=x+w//2)
    k.fout=[]
    def ding(n,x,y):
        a,b=MAAT[n]; vol=k.dicht[y-b+1:y+1,x:x+a].any() or k.bezet[y,x:x+a].any()
        if vol: k.fout.append((n,x,y))
        o=spul(n); k.zetob(o,x,y,None if n=='vlag' else 'palen' if ROND and n=='was' else 'rond' if n in ROND or n in('lamp','struik','bank','banaan','bougain','bougain2','palm') else None if n in('reus','varen','vanen','tuin','lelie','lelieb','riet') else 'gebouw',(a,b)); 
    for n,x,y,z in dingen: a,b=MAAT[n]; ding(n,x,y if z=='-' else boven_(basis,x,x+a,y) if z=='b' else onder_(basis,x,x+a,y)+b)
    bm=np.zeros((H,W),bool)
    for q in bos: bm|=vlek(W,H,*q,seed=int(q[0]),ruw=.3) if isinstance(q[0],float) else k.m(q)
    vrij_=~(k.p|nat|k.bezet); vrij_&=~sh(k.p,-1,0); vol_=k.p|k.bezet; vol_|=sh(vol_,0,-1); vrij_&=~sh(vol_,1,0)&~sh(vol_,2,0); bos_=bm&vrij_; soort=('boom','boom3','boom3' if naam=='noord' else 'bloeiboom')
    for y in range(H):                                         # oerwoud: vier boomsoorten in een vast patroon (weinig tegels), ervoor varens en bananenplanten
        for x in range(W-1):
            if (x+y)%2==0 and bos_[y,x] and bos_[y,x+1]: k.zetob(spul(soort[((x-y)//2)%3]),x,y,None); k.dicht[y,x:x+2]=True; k.bezet[y,x:x+2]=True
    r=random.Random(4)
    for n,x0,y0,x1,y1,dx,dy in groen:                          # rijen palmen, struiken of bloemen, alleen waar het vrij is
        for j,y in enumerate(range(y0,y1+1,dy)):
            for x in range(x0+(j%2)*(dx//2),x1+1,dx):
                o=spul(n); b=(o.w+15)//16
                if x+b<=W and leeg(k,k.p|nat)[y,x:x+b].all() and not(o.h>32 and k.bezet[y-3:y+1,max(0,x-1):x+b+1].any()): k.zetob(o,x,y,'palen' if ROND and n=='was' else 'rond' if o.h>32 or n in ROND else None); k.dicht[y,x:x+b]=n!='bloem'
    k.volk=volk; k.mon=mon; k.varend=varen; return k
# ---- noord: het centrum en de Waterkant
NH=55
NOORD=dict(H=NH,straat=((3,(5,15),(10,14),(20,13),(30,14),(42,13),(50,15),(53,19),(53,24),(51,27)),(3,(0,27),(10,27),(20,28),(30,27),(40,28),(51,27)),(3,(19,0),(20,4),(19,9),(20,13)),(4,(29,14),(30,20),(28,27)),(4,(28,28),(28,47)),(3,(5,15),(5,21),(5,27)),(3,(5,27),(5,33),(5,39)),(3,(51,27),(53,33),(53,40))),
 rond_=((30,24,9,4.6),),vloer=((5,24,20,27),(36,24,53,28),(4,37,55,47),(4,11,18,15),(23,11,52,15)),water=('Z',[(0,46),(8,46),(16,47),(27,46),(33,46),(43,47),(52,46),(59,45)]),brug=((28,46,31,NH),),steiger=((12,47,13,51),(43,47,44,51)),
 huizen=(('terras_roze',4,12),('winkel',9,12),('balkon2',14,11),('klok',23,12),('balkon2',31,12),('trapgevel',36,12),('terras_geel',41,12),('balkon2',46,13),
  ('pc_missie',5,25),('mart',13,25),('zuilen',39,25),('koepel',46,26),
  ('winkel',5,39),('balkon2',10,39),('terras_geel',15,39),('trapgevel',20,39),('balkon2',34,39),('terras_roze',39,39),('balkon2',44,39),('trapgevel',49,39)),
 dingen=[('keuken',27,24,'-'),('ter',23,26,'-'),('ter',34,26,'-'),('reus',16,20,'-'),('reus',33,20,'-'),('lamp',12,17,'-'),('lamp',26,17,'-'),('lamp',40,17,'-'),('lamp',48,17,'-'),('bougain',12,20,'-'),('bougain',8,18,'-'),('bougain',23,18,'-'),('bougain',46,18,'-'),('lelieb',2,49,'-'),('lelie',24,49,'-'),('lelie',33,49,'-'),('lelie',53,49,'-'),('lelieb',55,50,'-'),('riet',0,48,'-'),('riet',1,48,'-'),('riet',4,48,'-'),('riet',56,48,'-'),('riet',58,47,'-'),('riet',59,48,'-'),
  ('bes',7,45,'-'),('bes',17,45,'-'),('bes',21,45,'-'),('ter',35,45,'-'),('bes',39,45,'-'),('ter',47,45,'-'),('lamp',26,45,'-'),('lamp',33,45,'-'),('lamp',11,45,'-'),('lamp',51,45,'-'),('palm',25,33,'-'),('palm',16,31,'-'),('palm',11,31,'-'),('palm',36,31,'-'),('palm',40,31,'-'),('palm',44,31,'-'),('palm',12,4,'-'),('palm',15,4,'-'),('palm',31,4,'-'),('palm',40,4,'-'),('palm',45,4,'-'),('bougain',32,35,'-'),('palm',14,45,'-'),('palm',24,45,'-'),('palm',42,45,'-')],
 bos=((0,0,17,1),(23,0,W-1,1),(0,0,3,25),(0,31,3,44),(W-4,0,W-1,44),(56.,6.,6.,7.),(2.,6.,3.,6.),(59.,30.,4.,9.),(3.,35.,3.,4.)),
 varen=(('taxi',7,50),('taxi2',46,50),('korjaal',15,50),('korjaal',36,52),('korjaal2',20,53),('bus',4,29)),mon=(('lotad',20,51,3),('lotad',26,53,3),('ducklett',36,49,2),('ducklett',38,50,2),('squawkabilly',17,41,0),('slaking',41,16,0),('lombre',24,28,0)),
 groen=(('struik',5,2,52,5,6,3),('varen',6,3,52,5,5,3),('varen',6,31,52,35,5,3),('struik',5,16,52,22,7,3),('varen',4,17,53,23,6,3)),
 volk=(('cook',26,25,3),('man_3',29,26,1),('girl_1',30,26,1),('old_man',33,25,2),('fat_man',38,28,0),('boy_1',19,27,3),('woman_2',42,28,1),('man_5',49,28,0),('twin',11,15,0),('man_1',42,15,2),('little_boy',29,50,0),('woman_4',18,46,1),('gaucho',8,46,1),('girl_3',55,22,0),('boy_2',40,46,1),('little_girl',31,30,0),('woman_1',22,46,1),('woman_5',12,49,0)))
# ---- zuid: gym, eetmarkt en de wijk aan het oerwoud
ZH=52
ZUID=dict(H=ZH,straat=((3,(5,10),(14,9),(28,9),(44,11),(53,10)),(4,(28,8),(27,16),(28,25)),(3,(5,10),(5,17),(6,25),(18,26),(30,25),(44,26),(53,25)),(3,(53,10),(53,17),(52,25)),(3,(24,27),(26,33),(24,40)),(3,(41,26),(39,33),(41,41),(39,46),(40,51))),
 rond_=((17.5,27,10,3.6),),vloer=((6,7,54,11),(8,21,26,27),(30,22,53,31)),erf=((29.,41.,26.,7.5),(12.,37.,9.,5.),(47.,38.,9.,5.)),water=('N',[(0,8),(10,7),(20,8),(34,8),(46,9),(59,8)]),brug=((28,0,31,8),),steiger=((36,3,37,8),(18,3,19,8)),
 huizen=(('g_blad',11,23),('markthal',32,23),('punt',47,23),('punt',5,38),('ovaal',12,37),('bamboe',18,43),('punt',28,42),('ovaal',33,39),('punt',43,40),('bamboe',49,42)),
 dingen=[('lamp',8,12,'-'),('lamp',24,12,'-'),('lamp',35,13,'-'),('lamp',49,13,'-'),('bes',31,30,'-'),('bes2',34,30,'-'),('bes',37,30,'-'),('bes2',42,30,'-'),('ter',46,31,'-'),('ter',50,30,'-'),('vanen',24,24,'-'),('vanen',8,24,'-'),('lelie',2,6,'-'),('lelieb',4,5,'-'),('lelieb',33,6,'-'),('lelie',54,5,'-'),('lelieb',56,6,'-'),('riet',0,7,'-'),('riet',1,7,'-'),('riet',5,7,'-'),('riet',58,7,'-'),('riet',59,7,'-'),('riet',52,7,'-'),('bougain',10,28,'-'),('bank',13,28,'-'),('bank',19,28,'-'),('bougain',22,28,'-'),('bougain',15,11,'-'),('krat',22,9,'-'),('krat',33,9,'-'),
  ('banaan',6,17,'-'),('bougain',9,15,'-'),('bougain',33,14,'-'),('banaan',43,17,'-'),('bougain',40,16,'-'),('bougain',52,16,'-'),('bougain',22,14,'-'),
  ('tuin',6,45,'-'),('tuin',29,47,'-'),('krat',23,36,'-'),('banaan',37,47,'-'),('banaan',4,27,'-'),('banaan',25,45,'-'),('banaan',53,34,'-'),('bougain',19,34,'-'),('bougain',40,35,'-'),('krat',25,40,'-')],
 bos=((0,10,3,ZH),(W-4,10,W-1,ZH),(0,48,37,ZH),(45,48,W-1,ZH),(59.,16.,3.,6.),(8.,50.,12.,3.6),(56.,49.,8.,4.),(24.,50.,6.,3.),(1.,18.,3.5,4.),(1.,33.,4.,5.),(59.,35.,4.,5.),(59.,24.,3.5,3.)),
 varen=(('taxi2',39,6),('taxi',12,6),('korjaal2',21,5),('korjaal',46,5),('korjaal',4,3),('bus',40,12)),mon=(('lombre',8,27,3),('toucannon',48,28,2),('slaking',24,18,0),('lotad',26,6,0),('ducklett',50,4,3),('squawkabilly',36,4,0),('squawkabilly',28,29,2)),
 groen=(('varen',4,13,54,20,5,3),('struik',5,14,54,20,7,4),('varen',3,34,56,47,6,4)),
 volk=(('woman_5',32,31,1),('man_5',35,31,1),('fat_man',38,31,1),('woman_1',43,31,1),('old_man',36,25,0),('girl_1',30,15,0),('boy_2',17,29,1),('woman_4',15,30,3),('little_girl',30,27,2),('man_1',15,41,0),('expert_f',23,46,2),('girl_2',41,48,1),('gaucho',42,44,0),('boy_1',12,10,3),('girl_3',49,33,2),('twin',27,38,3),('little_boy',36,6,0),('woman_2',17,38,2)))
def figuur(im,o,x,y):
    i=Image.fromarray(o.a.astype('uint8'),'RGBA'); im.paste(i,(x,y),i)
def roeier(im,o,x,y,naam='fisherman'):
    """iemand in de korjaal: een gewoon figuur, tot zijn middel achter de rand, met een peddel"""
    f=REPO+f'graphics/object_events/pics/people/{naam}.png'; q=Image.open(f); a=np.array(q); pal=np.array(q.getpalette()[:48]).reshape(-1,3); h=a.shape[0]; p=a[:h-6,32:48][:,::-1]
    X,Y=x+22,y+o.h-13-(h-6); im.paste(Image.fromarray(pal[p].astype('uint8')),(X,Y),Image.fromarray(((p>0)*255).astype('uint8')))
    for i in range(18): 
        for d,c in((0,HOUT[1]),(1,HOUT[4])): im.putpixel((min(im.width-1,max(0,X+15+i//3+d)),max(0,Y+8+i)),tuple(int(v) for v in c[:3]))
def poppen(im,wie,boven,mon=(),varend=(),t=0):
    """mensen, Pokémon en boten: losse figuren in de game. t = tijdstap van de animatie"""
    kaal=im.copy()
    for n,x,y in varend: o=spul(n); figuur(im,o,x*P,(y+1)*P-o.h); n=='korjaal2' and roeier(im,o,x*P,(y+1)*P-o.h)
    for n,x,y,ri in mon: o=veld.persoon('pokemon/'+n,ri); figuur(im,o,x*P-8,y*P-16)
    for n,x,y,ri in sorted(wie,key=lambda q:q[2]):
        q=Image.open(REPO+f'graphics/object_events/pics/people/{n}.png'); a=np.array(q); pal=np.array(q.getpalette()[:48]).reshape(-1,3); h=a.shape[0]; sp=ri==3; r=2 if sp else ri; f=a[:h,r*16:r*16+16]; f=f[:,::-1] if sp else f
        im.paste(Image.fromarray(pal[f].astype('uint8')),(x*P,y*P+P-h),Image.fromarray(((f>0)*255).astype('uint8')))
    im.paste(kaal,(0,0),Image.fromarray((np.asarray(boven)>0).astype('uint8')*255)); return im
SCH=dict(noord=(('keuken',31,26),('waterkant',23,46),('straat',23,14)),zuid=(('gym',17,26),('markt',40,27),('wijk',16,40)))
def bouw(nm,d,U):
    k=kaart(nm,**d); k.leg(); s=k.bereik((20,0) if nm=='noord' else (30,0)); weg=[q for q in k.deuren if q not in s]; vol=[v for v in d['volk'] if k.dicht[v[2],v[1]]]
    print(nm,'uitgangen',{c:c in s for c in ([(20,0),(0,28),(29,54)] if nm=='noord' else [(29,0),(41,51)])},'lopen',len(s))
    print(nm,'fout',k.fout,'deuren onbereikbaar',weg,'volk in muur',vol); u=f'{U}/rom_{nm}'; q=gba.compileer(k.g.a,k.b.a,u,nm,k.over,lambda *a:None); v,bo=gba.render(u)
    o=k.g.a.copy(); m=k.b.a[...,3]>0; o[m]=k.b.a[m]; Image.fromarray(o[...,:3]).save(f'{U}/tekening_{nm}.png'); e=np.abs(v.astype(int)-(o[...,:3]&0xF8)).sum(2); vl=(e>60).reshape(k.H*2,8,-1,8).sum((1,3)); print(nm,{a:q[a] for a in q if not isinstance(q[a],(list,dict))},'vlekken',int((vl>=4).sum()))
    vk=v//2+100
    for Y_,X_ in np.argwhere(vl>=4): vk[Y_*8:Y_*8+8,X_*8:X_*8+8]=v[Y_*8:Y_*8+8,X_*8:X_*8+8]; vk[Y_*8,X_*8:X_*8+8]=(255,0,0)
    Image.fromarray(vk.astype(np.uint8)).save(f'{U}/vlek_{nm}.png')
    np.savez_compressed(f'{U}/kaal_{nm}.npz',v=v,bo=np.asarray(bo),nat=k.nat); im=poppen(Image.fromarray(v),d['volk'],bo,k.mon,k.varend); im.save(f'{U}/{nm}.png')
    for t,x,y in SCH[nm]: X=min(max(0,x*P-112),W*P-240); Y=min(max(0,y*P-72),k.H*P-160); poppen(Image.fromarray(v),[('brendan/walking',x,y,0)]+[a for a in d['volk'] if a[1:3]!=(x,y)],bo,k.mon,k.varend).crop((X,Y,X+240,Y+160)).resize((720,480),0).save(f'{U}/scherm_{t}.png')
def film(U):
    """rivier.gif: de rivier stroomt (tegelanimatie, acht stappen), taxibootjes en Pokémon varen (losse figuren), bootjes dobberen"""
    d=np.load(f'{U}/kaal_noord.npz'); v,bo,nat=d['v'],d['bo'],d['nat']; T=veld.golven(); k15=lambda R:(np.array([c[:3] for c in R])&0xF8).astype(np.uint8); X0,Y0,FW,FH=230,650,480,NH*P-650; yy,xx=np.mgrid[0:v.shape[0],0:v.shape[1]]; h_,w_=T.shape; K=k15(RIV)
    echt=(K[T[yy%h_,xx%w_]]==v[...,:3]).all(-1).reshape(v.shape[0]//8,8,-1,8).all((1,3)); m=np.kron(echt,np.ones((8,8),bool))&nat; beelden=[]
    for f in range(64):
        a=v.copy(); a[m]=K[T[(yy+(f//4%8>3))%h_,(xx-f)%w_]][m]; im=Image.fromarray(a); vaar=[]
        for n,x,y,s,q in (('taxi',14,54.6,2.5,0),('taxi2',50,54.4,-2.0,0),('korjaal',15,50.2,0,1),('korjaal2',34,52.8,.6,2),('korjaal',46,50.2,0,3)):
            vaar.append((n,x*P+(s*f*1.0 if s else 0),y*P+(1 if (f//8+q)%2 else 0)))
        for n,x,y in vaar:
            o=spul(n); x=int(x); y=int(y)-o.h
            if abs(x)<4000 and n.startswith('taxi'):
                r_=n=='taxi'; e=Image.new('RGBA',(40,12)); px=e.load()
                for i in range(40):
                    if (i+f*2)%9<6: px[i,2+i//10]=(*K[0],255); px[i,9-i//14]=(*K[1],255)
                e=e if not r_ else e.transpose(0); im.paste(e,(x-36 if r_ else x+60,y+o.h-14),e)
            figuur(im,o,x,y)
            if n=='korjaal2':
                roeier(im,o,x,y)
                for i in range(26):
                    if (i+f)%9<6: im.putpixel((max(0,x-4-i),y+o.h-3+i//9),K_:=tuple(int(v) for v in K[0])); im.putpixel((max(0,x-4-i),y+o.h-7-i//9),K_)
        mon=[('lotad',20+f/40,49.9+.12*math.sin(f/5),3),('lotad',21.7+f/40,49.8+.12*math.sin(f/5+2),3),('ducklett',40-f/24,49.1,2),('ducklett',41.8-f/24,49.9,2),('squawkabilly',17,41,0)]
        for n,x,y,ri in mon: o=veld.persoon('pokemon/'+n,ri); figuur(im,o,int(x*P-8),int(y*P-16))
        k_=Image.fromarray(v); im.paste(k_,(0,0),Image.fromarray(((np.asarray(bo)>0)|~nat&(yy>47*P)).astype('uint8')*255)); im=poppen(im,NOORD['volk'],bo)
        beelden.append(im.crop((X0,Y0,X0+FW,Y0+FH)).resize((FW*2,FH*2),0).quantize(128,dither=0))
    beelden[0].save(f'{U}/rivier.gif',save_all=True,append_images=beelden[1:],duration=70,loop=0,optimize=False)
if __name__=='__main__':
    U=sys.argv[1]; os.makedirs(U,exist_ok=True); kind=[]
    for nm,d in (('noord',NOORD),('zuid',ZUID)):
        q=os.fork()
        if not q: bouw(nm,d,U); sys.stdout.flush(); os._exit(0)
        kind.append(q)
    [os.waitpid(q,0) for q in kind]; a,b=(Image.open(f'{U}/{n}.png') for n in('noord','zuid')); v=Image.new('RGB',(a.width,a.height+b.height)); v.paste(a,(0,0)); v.paste(b,(0,a.height)); v.save(f'{U}/geheel.png')
    film(U)
