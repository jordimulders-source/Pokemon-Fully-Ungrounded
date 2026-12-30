"""Startstad, benedenstad: vier niveaus tegen een helling, met de kabelbaan naar de bovenstad. python3 tools/concept/kaarten/startstad.py"""
from sielo import *
W,H=56,60; G=ANDES
def bouw():
    k=Kaart(W,H,'Startstad'); k.ramps=[ANDES,KEI,WV]; k.gras(np.ones((k.ph,k.pw),bool),G,2,8,16,1)
    for q in (('mom',12,58) if 0 else ('old_woman',22,48),('little_boy',31,49),('girl_1',35,47),('man_2',7,35),('hiker',26,21),('expert_m',43,20),('little_girl',14,29),('brendan/walking',28,53)): k.mensen(*q)
    A=lijn(W,[(0,13),(7,13),(13,11),(22,10),(30,12),(38,11),(47,9),(55,10)])
    B=lijn(W,[(0,27),(8,26),(16,24),(25,24),(33,25),(41,23),(49,22),(55,22)],((13,14),(38,39)))
    D=lijn(W,[(0,40),(6,40),(14,38),(24,37),(32,38),(40,37),(48,35),(55,35)],((5,6),(27,28),(50,51)))
    trap=((13,24),(38,23),(5,40),(27,37),(50,35))
    p=weg(W,H,[(0,51),(8,51),(15,50),(24,50),(38,50),(46,49),(54,49)],[(27,50),(27,59)],[(5,42),(5,46),(6,51)],[(27,40),(27,44)],[(50,37),(50,42),(49,49)],
      [(5,38),(5,34),(12,33),(20,33),(28,32),(38,32),(46,30),(53,30)],[(27,37),(27,33)],[(50,34),(50,31)],[(13,26),(13,33)],[(38,25),(38,32)],
      [(13,23),(12,20),(4,20),(0,20)],[(13,20),(20,19),(28,20),(38,19),(46,17),(55,17)],[(38,22),(38,19)])
    plein=vlek(W,H,28,47,9,4.4,5,.1); p|=plein; door(p,*[(x,y+(x==5)) for x,y in trap]); k.pad(p,KEI,G,'keienvol'); pm=rond(p)
    klifset(k,[onder(W,H,D),onder(W,H,B)],IN,PIRCA,G,pm,True); klifset(k,[onder(W,H,A)],KLEI,ROTS,G,pm)
    for x,y in trap: trapop(k,x,y,IN)
    h=bergwoning
    # dal
    k.zetob(missie(),13,48,'gebouw',(6,4),dx=8,deur=16); k.zetob(bescherm(koloniaal(BLW,KALK,BLW,mart=True)),38,48,'gebouw',(5,4),deur=40)
    k.zetob(kabelstation(),17,31,'gebouw',(7,5),deur=20)
    T={'b':(BAKS,TURK,1,'tank'),'B':(BAKS,TURK,2,'was'),'o':(OKER,TURK,1,'tank'),'O':(OKER,TURK,2,'was'),'r':(ROZE,TURK,1,'tank'),'R':(ROZE,TURK,2,'was')}; M_={q:h(*z[:3],dak_=z[3]) for q,z in T.items()}
    def rij(s_,x,y,deur=True):                                   # aaneengesloten rij huizen; cijfer = verspringing in y
        for q in s_.split():
            dy=int(q[1:] or 0); k.zetob(M_[q[0]],x,y+dy,'gebouw',(4,3),deur=x+2 if deur else None); x+=4
    # dal
    rij('b',0,48); rij('O',8,48); rij('R',52,47); rij('b',46,55) if 0 else None
    rij('b R b B',1,57); rij('o b',18,56); rij('B b O b R b',30,57)
    # tweede en derde niveau
    rij('o1 B',0,32) ; rij('b B',29,30) if 0 else rij('B b',29,30); rij('b O b B',40,29)
    rij('B r B',0,18); rij('b B',14,17); rij('O b',30,17); rij('B r',46,15)
    k.zetob(cholet(),39,17,'gebouw',(6,5),deur=42)
    k.houd=[((20*P+8+(26*P-y*P)//4)//P,y) for y in range(26)]+[((20*P+8+(26*P-y*P)//4)//P-1,y) for y in range(26)]
    # kabelbaan: van het station schuin omhoog naar de bovenstad (alleen per cabine bereikbaar)
    X0,Y0=20*P+8,26*P
    def kabel(y): return X0+(Y0-y)//8*4//1
    for y in range(0,Y0-8):
        x=X0+((Y0-y)//4)
        for d in (-9,8): k.b.p(x+d,y,IJZER[4]); k.b.p(x+d+1,y,IJZER[1])
    k.zetob(fontein(),26,49,None,(4,2),dx=8)
    for K,n,x,y in ((ROOD,0,21,46),(BLW,0,33,46),(ROOD,0,22,53) if 0 else (ROOD,0,33,50)): k.zetob(kraam(K,n),x,y,'gebouw',(3,2))
    m=mast(); k.zetob(m,25,16 if 0 else 22,'rond',(2,1),dx=0) if 0 else None
    for K,x,y in ((ROOD,24,11),(ROOD,28,6)):
        yy=y*P; X=X0+((Y0-yy)//4); o=bescherm(cabine(K)); k.ob.append((9999,X-24,yy,o,None))
    BM=[tree(1,None,R=QUE),tree(2,None,R=QUE)]; verb=p
    for x,y,R in ((3,45,0),(12,43,0),(18,42,0),(35,42,0),(40,42,0),(44,41,0),(53,41,0),(23,42,0),(1,37,0),(17,36,0),(22,36,0),(33,36,0),(37,35,0),(43,34,0),(1,24,0),(8,23,0),(20,22,0),(30,23,0),(45,20,0),(50,20,0),(28,17,0),(1,54,0),(53,53,0),(39,58,0),(24,58,0)): bomen(k,verb,[(x,y)],BM)
    # bovenstad: zichtbaar, niet te voet bereikbaar
    rij('b r b o b b',0,7,False); rij('B b',29,7,False); rij('r b o b',37,6,False); rij('B b B r b B',2,1,False); rij('b O B b B b',30,1,False)
    for x,y in ((17,43),(38,43) if 0 else (37,45),(24,34),(44,33),(7,36) if 0 else (11,35),(30,21),(45,19),(10,53),(45,52)):
        l=C(8,40); lamp(l,0,1); leeg(k,verb)[y,x] and k.zetob(l,x,y,None,(1,1))
    verb=verb.copy(); verb[57:]=True                                   # strook voor de onderste huizen vrij: een struik sloot hier zeven huizen af
    strooi(k,verb,[bush(1),bush(1,MAG),kei(KLEI)],.06,3)
    return k
if __name__=='__main__': toon4(bouw(),'startstad',(28,53),((0,51),(54,49),(27,59),(2,20),(53,17),(54,30)))
