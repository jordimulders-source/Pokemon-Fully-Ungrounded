"""Proefronde 1 van de interieurs (27 dec): zes kamers uit zes hoeken van Sielo. python3 -B binnen_r1.py <uitmap> [naam ...]"""
import sys,os
from binnen import *
def center():
    """Pokémon Center van La Caltura: warm leem, uitzicht op de bergen, geweven kleden"""
    k=Kamer('center',['..............','..............','..............','..............','..............','..............','..............',' ............ ','      mm      '],(tegels_(16),PAD),(pleister(1),ADO),TEJA,lambriz=(11,KALK,blokken(8,16)),titel='La Caltura: Pokémon Center')
    k.aan(scherm(),6,y=3,dx=2); [k.aan(raam_(22,20,uit='bergen',gord=ROOD),x,y=2) for x in (1,)]; k.aan(raam_(22,20,uit='bergen',gord=ROOD),10,y=2,dx=2)
    k.straal(1,1,28); k.straal(10,1,28)
    k.kleed(bal_(4,3),5,3); k.kleed(aguayo(4,3,BLW,ROOD),0,2,dy=8); k.kleed(rondkleed(4,3,(TURK,KALK,OKER)),10,3)
    k.ding(bovenop(toonbank(6,LICHTH,d=9),(bel(),30,9),(blad_ballen(),62,10)),4,1,6); k.ding(heler(),4,0,2); k.dicht[3,5:11]=True
    k.ding(plant('blad',ROOD),3,0); k.ding(kruik(TURK,KALK,20),10,0); k.ding(pc_(),12,0); k.ding(koffie(),13,0); k.ding(kast(1,wat='boeken'),0,0); k.ding(bank(2,ROOD),1,2,2); k.ding(tijdschriften(),1,4,2); k.ding(plant('cactus'),0,6); k.ding(kruk(K=OKER),0,4); k.ding(kruk(K=OKER),3,4)
    k.ding(bovenop(tafel(2,rond=True),(mok(ROOD),5,10),(mok(BLW),17,11)),11,4,2); k.ding(kruk(K=TURK),10,4); k.ding(kruk(K=TURK),13,4); k.ding(plant('palm',TURK),13,6,dy=0); k.ding(kruik(),1,7); k.ding(kruik(KLEI),12,7)
    k.achter=[(7,0)]; k.npc=[('nurse',7,0,0),('old_man_1',4,2,2),('hiker',9,3,0),('girl_1',11,5,1)]; return k
def wever():
    """wevershuis in La Caltura: groot weefgetouw, wol, lemen oven, slaapnis"""
    k=Kamer('wever',['..........   ','..........   ','..........   ','.............','.............','.............',' ........... ','    mm       '],(keitjes(),PAD),(pleister(1),TURK),TEJA,lambriz=(9,ADO,blokken(8,16)),titel='La Caltura: huis van de wever')
    k.vloer=(keitjes(),hx('f8d8b0','e8b890','d09878','a87060','603840'))
    k.aan(raam_(22,20,uit='bergen',gord=OKER),6,dx=3,y=2); k.straal(6,1,28,40); k.aan(koord(1,[OKER,ROZE]),2,y=4); k.aan(schilderij(),10,dx=8,y=7)
    k.kleed(aguayo(4,2,ROOD,TURK),3,3); k.kleed(aguayo(2,2,BLW,ROOD),10,4)
    k.ding(weefstoel(),3,0,3); k.ding(kruk(K=ROOD),4,1,dy=2); k.ding(kast(2,wat='wol'),0,0,2); k.ding(mand(),2,0); k.ding(mand(wat=(ROZE,BLW,OKER)),0,2)
    k.ding(oven(),8,0,2); k.ding(houtstapel_(1,2),9,2); k.ding(kruik(KLEI,TURK),0,4)
    k.ding(bovenop(tafel(2,kleed=OKER),(schaal(),6,12)),4,4,2); k.ding(stoel(K=BLW),3,4); k.ding(kruk(K=BLW),6,4); k.ding(bed(ROOD,B=OKER),12,4,1,2); k.ding(plant('cactus'),1,6); k.ding(mand(wat=(TURK,ROZE,GOUD)),10,3); k.ding(krat(wat=[ROOD,OKER]),11,6)
    k.npc=[('old_woman',4,2,1),('little_girl',7,5,2)]; return k
def streng_():
    c=C(9,22); c.r(4,0,4,3,HOUT[4])
    for i,(x,y) in enumerate(((1,3),(4,4),(1,8),(4,9),(1,13),(4,14))): q=ROOD if i%3 else TEJA; c.r(x,y,x+2,y+4,q[1]); c.p(x,y,q[0]); c.r(x+2,y+2,x+2,y+4,q[2]); c.p(x+1,y+5,q[2]); c.p(x+1,y-1,BLAD[2])
    c.outline(ROOD[4]); return c
def samba():
    """atelier van een sambaschool in Rio de Saudade: veren, trommels, golven van Copacabana"""
    k=Kamer('samba',['.............','.............','.............','.............','.............','  ........   ','  ........   ','     mm      '],(planken(8),LICHTH),(latten(),ROZE),TURK,lambriz=(12,TURK,latten()),titel='Rio de Saudade: sambaschool')
    k.aan(raam_(22,18,uit='zee',gord=GOUD),4,dx=2,y=8); k.aan(raam_(22,18,uit='zee',gord=GOUD),6,dx=2,y=8); k.straal(4,1,24,38); k.straal(6,1,24,38); k.aan(schilderij(16,14,'zon'),2,dx=10,y=12); k.aan(slingers(7,2),2,y=0)
    k.kleed(golf(8,2),2,5); k.kleed(rondkleed(5,3,(GOUD,ROZE,TURK)),4,2)
    k.ding(pop(ROZE,GOUD,TURK),0,0,2); k.ding(pop(PAARS,TURK,ROZE),11,0,2); k.ding(spiegel_(),9,0,2); k.ding(kruk(K=ROZE),9,1,dx=8,dicht=False); k.dicht[4,10]=True
    k.ding(trommels(),0,4,2); k.ding(trom(ROOD,18,7.6),2,4); k.ding(trom(GOUD,13,6),3,4,dy=-1); k.ding(naaimachine(),10,4,2); k.ding(krat(wat=[ROZE,GOUD,TURK]),9,4); k.ding(plant('palm',ROOD),12,2); k.ding(kruk(K=TURK),10,3); k.ding(kruik(TURK,KALK),2,6); k.ding(krat(wat=[ROOD,BLW]),9,6)
    k.npc=[('beauty',6,2,0),('woman_1' if os.path.exists(REPO+'graphics/object_events/pics/people/woman_1.png') else 'girl_3',7,3,0),('little_boy',4,3,0)]; return k
def zout():
    """huis van zoutblokken op Salterra"""
    k=Kamer('zout',['   ......   ','   ......   ','............','............','............','............',' .......... ','     mm     '],(tegels_(16,False),ZOUTB),(blokken(8,16),hx('fff8f8','f0e0e8','d8c0d0','b098b8','584870')),ZOUTB,titel='Salterra: huis van zout')
    k.vloer=(korrel(),hx('fff0e8','f8dcd4','e8c4c0','c8a0a8','704860')); k.plint=STEEN
    k.aan(raam_(22,20,uit='zout',gord=ROZE),4,dx=2,y=2); k.aan(raam_(22,20,uit='zout',gord=ROZE),6,dx=2,y=2); k.straal(4,1,26,46); k.straal(6,1,26,46); k.aan(wandkleed(28,20,ROZE,BLW,GOUD),0,dx=8,y=2); k.aan(schilderij(16,14,'berg'),11,dx=0,y=6)
    k.kleed(rondkleed(5,3,(BLW,KALK,TURK)),3,3,dx=8)
    k.ding(kristal_(),3,0); k.ding(kristal_(h=22),8,0); k.ding(zoutbed(ROOD),0,3,1,2); k.ding(zoutbed(BLW),2,3,1,2); k.ding(zoutblok(1,10,13),1,2); k.ding(lamp_zout(),1,2,dy=-9,dicht=False,sch=False)
    k.ding(zouttafel(),5,4,2); k.ding(zoutblok(1,7,10),4,4); k.ding(zoutblok(1,7,10),7,4); k.ding(kast(2,ZT,'potten'),9,2,2); k.ding(kruik(TEJA),11,2); k.ding(oven(ZT),10,5,2); k.ding(kristal_(PAARS,20),0,5); k.gloedt(10.5,6,26,16); k.ding(ton(),1,6)
    k.npc=[('old_man_1',8,3,2),('girl_2',3,5,0)]; return k
def korrel():
    """zoutkorst: grote veelhoeken met een opstaand randje"""
    t=np.ones((32,32),int); q=[(4,5),(18,2),(28,12),(11,16),(23,24),(3,25),(14,29)]
    for y in range(32):
        for x in range(32):
            d=sorted(math.hypot(min(abs(x-a),32-abs(x-a)),min(abs(y-b),32-abs(y-b))) for a,b in q); e=d[1]-d[0]; t[y,x]=2 if e<1.3 else 0 if e<2.6 else 1
    return t
def boom():
    """boomhut in Astrazonas: een levende stam dwars door de kamer"""
    k=Kamer('boom',['    .......    ','  ...........  ',' ............. ','...............','...............',' ............. ','  ...........  ','    .......    ','       m       '],(planken(8),HOUT),(latten(),DONKERH),HOUT,plint=LICHTH,buiten=jungle_,titel='Astrazonas: boomhut')
    k.vloer=(planken(8),hx('e8b880','d09860','b07848','805038','402430'))
    for x in (4,9): k.aan(raam_(26,20,uit='jungle'),x,dx=0,y=8); k.straal(x,1,26,34)
    k.aan(hangplant(),2,y=0); k.aan(hangplant(ROOD),13,y=0); k.aan(hangplant(OKER),7,y=1); k.aan(schilderij(16,14,'zon'),1,y=8)
    k.kleed(rondkleed(7,4,(BLAD,OKER,ROOD)),4,3)
    k.ding(boomstam(100),6,4,3,2); k.ding(kroon(),6,-1,3,1,dy=-8,dicht=False,sch=False); k.ding(hangmat(),2,2,3,2); k.ding(kast(2,DONKERH,'kruiden'),8,0,2) if 0 else None
    k.ding(plant('blad',ROOD),14,3); k.ding(kast(2,HOUT,'kruiden'),11,1,2); k.ding(bovenop(tafel(2),(schaal((OKER,ROOD,GOUD),TEJA),4,11),(mok(),20,12)),11,5,2); k.ding(kruk(K=ROOD),10,5); k.ding(kruk(K=ROOD),13,5)
    k.ding(ton(),1,5); k.ding(plant('blad',BLW),4,7); k.ding(krat(wat=[BLAD,OKER]),2,6); k.ding(mand(wat=(OKER,ROOD,BLAD)),3,6); k.ding(kruik(),0,4); k.ding(plant('bloem',OKER),0,3); k.ding(plant('bloem',TEJA),10,7)
    k.npc=[('hex_maniac',9,3,0),('ninja_boy',7,6,0)]; return k
def berghut():
    """blokhut in Helado Heights: open haard, slaapvloer met trap"""
    k=Kamer('berghut',['.........====','.........====','.........rsrr','.............','.............','.............',' ........... ','     mm      '],(planken(8),HOUT),(stammen(),hx('f0b878','d09050','a86c40','784830','402430')),SNEEUW,hoog=(planken(8,32,4),LICHTH),titel='Helado Heights: berghut')
    k.vloer=(planken(8),hx('e8b880','d09860','b07848','805038','402430')); k.plint=DONKERH
    k.aan(raam_(22,20,uit='sneeuw',gord=ROOD),0,dx=6,y=3); k.straal(0,1,28,34); k.aan(raam_(22,20,uit='sneeuw',gord=ROOD),6,dx=10,y=3); k.straal(6,1,28,34,.3); k.aan(skis(),2,dx=3,y=1); k.gloedt(4,2,34,20); k.aan(raam_(18,16,uit='sneeuw',gord=BLW),11,dx=-6,y=5)
    k.kleed(rondkleed(5,3,(ROOD,KALK,BLW)),2,2,dx=8)
    k.ding(bovenop(haard(3,STEEN,34),(sneeuwbol(),4,18),(sneeuwbol(),31,18)),3,0,3); k.ding(houtstapel_(2,2),0,0,2); k.ding(plant('bloem',ROOD),8,0) ; k.ding(bank(2,ROOD),0,3,2); k.ding(stoel(K=ROOD),7,3)
    k.ding(bovenop(tafel(2,kleed=ROOD),(ketel(),2,12),(mok(BLW),19,12)),10,4,2); k.ding(stoel(K=BLW),9,4); k.ding(stoel(K=BLW),12,4); k.ding(bed(BLW,B=KALK),12,1,1,2); k.ding(bed(ROOD,B=KALK),9,1,1,2); k.ding(kast(1,HOUT,'boeken'),11,0) if 0 else k.ding(knuffel(BLW),11,0); 0
    k.ding(kast(2,HOUT,'borden',24),0,5,2) if 0 else k.ding(ton(),0,5); k.ding(krat(wat=[ROOD]),1,6); k.ding(staandelamp(),2,3) if 0 else None; k.ding(plant('palm',BLW),11,6)
    k.npc=[('hiker',4,3,0),('little_boy',10,2,0)]; return k
ALLE=dict(center=center,wever=wever,samba=samba,zout=zout,boom=boom,berghut=berghut)
def maak(a):
    groep,uit=a; ks=[ALLE[n]() for n in groep]; L=[]; r=set_maken('binnen_'+groep[0],ks,f'{uit}/set_{groep[0]}',lambda *a:L.append(' '.join(map(str,a)))); print(*L,sep='\n',flush=True)
    for k in ks: Image.fromarray(poppen(k)).save(f'{uit}/{k.naam}.png'); a=np.where(k.b.a[...,3:]>0,k.b.a,k.g.a)[...,:3]; Image.fromarray(a).save(f'{uit}/{k.naam}_getekend.png')
if __name__=='__main__':
    from multiprocessing import Pool
    uit=sys.argv[1]
    if 'snel' in sys.argv:                                       # alleen de tekening, zonder GBA-omzetting (1 s, om in te delen)
        sys.argv.remove('snel')
        for n in sys.argv[2:] or ALLE:
            k=ALLE[n]().teken(); k.beeld=np.where(k.b.a[...,3:]>0,k.b.a,k.g.a)[...,:3].copy(); k.boven=(k.b.a[...,3]>0)&np.repeat(np.repeat(k.over,P,0),P,1); z=bereik(k); print(n,[(int(x)-1,int(y)-3) for y,x in zip(*np.nonzero(~k.dicht)) if (x,y) not in z]); os.makedirs(uit,exist_ok=True); Image.fromarray(poppen(k)).save(f'{uit}/{n}.png')
        sys.exit()
    os.makedirs(uit,exist_ok=True); K=sys.argv[2:] or list(ALLE)
    with Pool(3) as p: p.map(maak,[(K[i:i+2],uit) for i in range(0,len(K),2)],chunksize=1)
