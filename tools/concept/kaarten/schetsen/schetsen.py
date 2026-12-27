"""Zes routeschetsen (voorstel Claude, 27 dec). python3 schetsen.py [naam ...]"""
import sys; from kit import *
def bergroute():
    k=K(54,98,4); k.uit=dict(west=(0,88),oost=(53,10),grot=(43,29))
    k.slinger([(0,88),(8,87),(18,91),(28,87),(36,88),(42,81)],[5,6,9,5,8,6])                      # 1 dalbodem
    k.slinger([(42,81),(45,76),(39,72),(31,77),(24,75),(18,70),(14,65)],[6,5,4,5,4,6,5])             # 2 terug, golvend
    k.slinger([(14,65),(11,58),(17,53),(20,46)],[5,4,5,4]); k.vlek(29,60,8,5); k.slinger([(17,54),(22,57),(28,60)],3)   # 3 omhoog, weitje opzij
    k.slinger([(20,46),(25,44),(31,48),(38,45),(45,50),(49,43)],[4,5,6,5,6,5])                      # 4
    k.slinger([(49,43),(47,36),(43,31),(36,34),(29,30)],[5,4,6,4,4])                               # 5 langs de grot
    k.slinger([(29,30),(22,32),(17,28),(18,22)],[4,5,4,6],zone=1)                                   # 6 sneeuwgrens
    k.slinger([(18,22),(16,14),(24,10),(32,16),(41,11),(47,13),(53,10)],[6,8,7,8,6,7,5],zone=1)       # 7 sneeuwveld
    k.vlek(9,37,4,2.2); k.slinger([(17,28),(12,30),(9,33)],3,zone=1)                               # plankje: zie je vanaf 3, pak je vanaf 6
    k.slinger([(34,19),(34,33)],3)
    for x0,x1,ys in ((33,35,(21,24,27)),(37,39,(38,41)),(29,31,(66,69,72)),(36,38,(79,83))):
        for y in ys: k.richel(x0,x1,y)
    k.richel(8,10,34); k.slinger([(9,38),(8,46),(11,56)],2.4); k.richel(7,9,43); k.richel(8,10,50)     # en vandaar in één ruk naar beneden
    k.rij(33,51,34,56,TRAP)
    k.slinger([(0,88),(8,87),(18,90),(28,87),(36,87),(42,81),(44,77),(39,72),(31,77),(24,75),(18,71),(14,65),(12,59),(17,54),(20,46),(25,44),(31,47),(38,45),(45,49),(49,42),(47,36),(43,31),(36,34),(29,30),(22,32),(18,28),(18,22),(17,15),(24,11),(32,16),(41,11),(47,13),(53,10)],2,PAD,(VLOER,),0)
    k.rij(43,29,43,30,TRAP)
    for a in ((18,93,5,2),(31,89,3,2.4),(43,80,3,2),(31,77,2,3),(18,70,3.4,2.4),(28,61,4,2.6),(38,43,4,2),(45,51,3,2),(22,32,2,3),(15,12,3,3),(30,17,4,2),(40,9,3,1.6)): k.vlek(*a,soort=GRAS,op=(VLOER,PAD) if a[0] in(31,22) else (VLOER,))
    k.trainer(24,87,'O',5); k.trainer(38,73,'W',4); k.trainer(10,60,'O',3); k.trainer(39,47,'W',5); k.trainer(20,24,'W',4); k.trainer(37,15,'W',5)
    k.item(7,37); k.item(35,60); k.item(20,94); k.item(24,58,True); k.item(24,8); k.item(46,78,True)
    f=k.keur('bergroute'); H=k.loopkaart('west','oost'); T=k.loopkaart('oost','west')
    k.label(1,92,'WEST: La Caltura'); k.label(38,3,'OOST: Helado Heights'); k.label(40,25,'IJsgrot'); k.label(40,57,'blauw = heen'); k.label(40,59,'wit = terug'); k.label(1,31,'plankje')
    k.teken('bergroute','Nevado Pass (Bergroute)',dict(vloer=[(222,200,128),(236,244,250)],massa=[(150,112,92),(168,178,200)],wand=(176,104,80),pad=(240,222,176),gras=(140,176,84),water=(80,160,220),blok=(120,100,90),n_massa='rots',n_vloer='gras of sneeuw'),12,((H,(40,90,230)),(T,(255,255,255)))); return f
def hogepas():
    k=K(134,34,7); k.uit=dict(west=(0,17),zuid=(119,33),krater=(27,8),disco=(67,2))
    M=[(0,17),(9,15),(18,19),(27,12),(38,16),(47,14),(56,9),(66,12),(76,15),(86,9),(95,8),(104,13),(112,12),(118,19),(116,26),(119,33)]
    k.slinger(M,[6,4,5,8,3,2.6,5,10,4,2.6,6,3,5,7,4,5]); k.slinger([(27,12),(27,8)],2.6)
    k.slinger([(34,22),(42,25),(50,23),(58,20),(65,21)],[4,6,3,3,5],zone=1); k.rij(65,14,66,20,TRAP)          # onderpad 1: erin met een sprong, eruit met een trap
    k.slinger([(77,24),(88,20),(98,23),(108,20),(117,22)],[6,3,5,3,4],zone=1); k.rij(84,11,85,20,TRAP)        # onderpad 2: eindigt op de afdaling
    k.slinger([(94,8),(88,4),(80,6),(73,3),(67,4)],[3,2.6,4,2.6,4],zone=2)                              # over de top naar de Discogrot
    for x0,x1,y in ((36,38,19),(56,58,14),(56,58,17),(77,79,19),(103,105,17)): k.richel(x0,x1,y)
    k.richel(69,71,7)
    k.slinger(M,2,PAD,(VLOER,),0); k.rij(27,8,27,8,TRAP); k.rij(67,2,67,3,TRAP)
    for a in ((18,20,3,1.6),(30,14,3,1.6),(68,15,4,1.6),(95,8,2,3),(118,20,3,2),(46,24,2,3),(97,22,3,2),(80,6,2,1.6)): k.vlek(*a,soort=GRAS,op=(VLOER,PAD) if a[0]==95 else (VLOER,))
    k.vlek(63,10,2,1.4,BLOK,ruw=0)
    k.trainer(33,13,'O',6); k.trainer(82,11,'W',5); k.trainer(110,14,'N',3); k.trainer(56,20,'W',4)
    k.item(42,27); k.item(76,26); k.item(72,2); k.item(98,24,True); k.item(24,13); k.item(4,15,True)
    f=k.keur('hogepas'); H=k.loopkaart('west','zuid')
    k.label(1,21,'WEST: San Picante'); k.label(121,30,'ZUID: La Caltura'); k.label(20,4,'Kratergrot'); k.label(56,0,'Discogrot'); k.label(59,5,'berghut'); k.label(36,29,'onderpad 1: sprong erin, trap eruit'); k.label(82,27,'onderpad 2: komt uit op de afdaling')
    k.teken('hogepas','Hoge pas',dict(vloer=[(240,246,252),(206,214,232),(250,238,250)],massa=(176,196,222),pad=(206,192,224),gras=(150,186,206),water=(80,160,220),blok=(150,96,70),n_massa='mist (afgrond)',n_vloer='sneeuw'),13,((H,(40,90,230)),)); return f
def woestijn():
    k=K(112,54,12); k.uit=dict(oost=(111,37),west=(0,19),grot=(61,6))
    k.vlek(30,22,27,15,ruw=.9); k.vlek(60,27,30,17,ruw=.8); k.vlek(88,33,21,13,ruw=.9); k.slinger([(0,19),(10,19)],[5,9]); k.slinger([(100,36),(111,37)],[9,5]); k.slinger([(61,14),(61,7)],[8,3]); k.vlek(20,43,9,5,ruw=.6); k.slinger([(20,43),(26,35)],[4,5]); k.vlek(98,14,7,5); k.slinger([(98,14),(94,22)],[4,5])
    def duin(x,y,h,bol,staart=3):                             # halve maan, steile kant naar het oosten of westen
        n=len(range(-h,h+1)); vx=None
        for i in range(-h,h+1):
            X=round(x+bol*(1-(i/h)**2)); 
            if k.t[y+i,X] in(VLOER,): k.t[y+i,X]=RO if bol>0 else RW
            if vx is not None and abs(X-vx)>1:
                for q in range(min(X,vx)+1,max(X,vx)):
                    if k.t[y+i,q]==VLOER: k.t[y+i,q]=RZ if (i>0)==(True) else RN
            vx=X
    for q in ((14,17,4,2),(24,28,7,5),(36,15,5,4),(44,33,8,4),(57,19,3,2),(63,31,5,2),(68,36,6,4),(77,24,7,5),(90,36,5,3),(31,10,3,2)): duin(*q)
    for a in ((31,20,2.4,1.6),(52,27,3,2),(70,16,3,2),(83,30,2.4,2.2),(18,28,2.4,1.5),(100,33,1.6,1.4),(60,40,3,1.5)): k.vlek(*a,soort=BLOK,op=(VLOER,),ruw=.3)
    for a in ((8,15,4,2),(33,31,7,3),(40,22,4,3),(63,25,4,3),(72,38,6,2.4),(84,38,4,2),(97,38,5,1.8),(74,20,4,2),(22,12,5,2)): k.vlek(*a,soort=GRAS,op=(VLOER,))
    k.vlek(20,43,4,2.2,WATER); 
    ST=[(105,35),(99,38),(93,42),(86,41),(79,40),(73,42),(71,38),(72,33),(67,30),(61,27),(55,26),(49,24),(43,22),(37,23),(31,23),(25,20),(20,22),(17,24),(11,24),(5,21)]
    for x,y in ST: k.t[y,x]=BLOK
    assert all(abs(a-c)<=7 and abs(b-d)<=5 for (a,b),(c,d) in zip(ST,ST[1:])),'steenstapels te ver uit elkaar'
    k.t[24:30,2:8]=MASSA; k.t[29,81]=VLOER
    k.trainer(98,34,'ZNW',5); k.trainer(80,34,'NOZW',5); k.trainer(65,16,'NZOW',5); k.trainer(49,20,'ZOW',6); k.trainer(29,33,'NOW',5); k.trainer(12,22,'NOZ',5)
    k.item(98,12); k.item(26,43); k.item(64,42); k.item(35,19,True); k.item(83,33,True); k.item(18,30,True); k.item(43,8); k.item(70,14,True)
    f=k.keur('woestijnroute'); H=k.loopkaart('oost','west'); T=k.loopkaart('west','oost')
    k.label(97,42,'OOST: Locro Lagoon'); k.label(1,24,'WEST: San Picante'); k.label(64,5,'Lagunegrot'); k.label(27,47,'oase achter de duinen'); k.label(1,1,'geen pad: elke losse bruine cel is een steenstapel, vanaf de ene zie je de volgende'); k.label(1,3,'blauw = heen (om de duinen), wit = terug (eroverheen)')
    k.teken('woestijnroute','Woestijnroute',dict(vloer=[(246,222,164)],massa=(188,120,84),wand=(160,88,60),pad=(250,236,200),gras=(222,184,104),water=(80,170,220),blok=(130,84,60),n_massa='rots',n_vloer='zand',n_gras='rimpelzand: wilde Pokémon'),14,((H,(40,90,230)),(T,(255,255,255)))); return f
def tafelberg():
    k=K(74,86,3); k.uit=dict(noord=(23,0),oost=(73,63),zuid=(27,85))
    cx,cy=36,37; yy,xx=np.mgrid[0:k.H,0:k.W]; hoek=np.arctan2(yy-cy,xx-cx)
    k.slinger([(23,0),(24,7),(16,12),(12,20),(13,31),(8,41),(10,52),(18,62),(29,67),(41,69),(53,64),(64,56),(67,45),(62,34),(66,24),(57,15),(48,11),(37,8),(27,9)],[4,6,6,9,3,7,13,7,8,9,7,5,3,5,12,5,7,3,5])
    k.slinger([(57,60),(65,64),(73,63)],[6,5,5]); k.slinger([(33,66),(28,74),(31,80),(27,85)],[6,5,7,4])
    pl=((xx-cx)/18.5)**2+((yy-cy)/16)**2+k.ruis*.9+.22*np.sin(3*hoek+.6)+.1*np.sin(5*hoek)<=1; kr=((xx-cx)/21)**2+((yy-cy+.5)/19.5)**2+k.ruis*.8+.18*np.sin(3*hoek+.6)+.08*np.sin(5*hoek)<=1
    k.t[kr]=MASSA; k.zet(pl,VLOER,zone=1)
    k.t[29:38,11:18]=MASSA; k.slinger([(13,28),(11,33),(9,38)],2.6); k.slinger([(12,32),(15,35),(19,36)],2.4,TRAP,(MASSA,))                                      # kloof aan de westkant, waar de weg naar de gym niet langs komt
    k.vlek(33,33,5,3.4,WATER,(VLOER,)); k.slinger([(33,34),(37,41),(35,48),(35,60)],[3,2.4,3,4],WATER); k.vlek(34,63,8,3.6,WATER); k.slinger([(37,64),(42,71),(46,78),(44,85)],[3,3,4,4],WATER); k.rij(39,68,44,69,BRUG); k.rij(36,42,39,43,BRUG)
    pass
    k.slinger([(50,48),(51,53),(52,62)],3,VLOER,(MASSA,),ruw=0)
    for y,x0,x1 in ((52,49,51),(55,50,52),(58,51,53)): k.richel(x0,x1,y,vrij=1)
    P=[(23,0),(24,7),(18,13),(12,20),(9,31),(7,42),(11,53),(19,61),(28,68),(41,69),(53,64),(65,64),(73,63)]; k.slinger(P,2,PAD,(VLOER,),0); k.slinger([(29,68),(28,74),(31,80),(27,85)],2,PAD,(VLOER,),0)
    k.slinger([(24,8),(33,10),(44,11),(51,14),(59,22),(62,34),(67,45),(63,56),(56,63)],2,PAD,(VLOER,),0)
    for x,y in ((9,31),): k.vlek(x,y,1.5,1.5,BLOK,(VLOER,PAD),ruw=0)
    for a in ((13,18,3,2.4),(8,43,2.4,4),(19,60,4,2.4),(45,70,5,2),(68,25,4,4),(50,12,2,3),(30,78,2.4,3),(28,42,4,3),(45,34,5,3),(42,46,3,2)): k.vlek(*a,soort=GRAS,op=(VLOER,PAD) if a[0] in(50,64) else (VLOER,))
    k.vlek(66,49,6,2,GRAS,(VLOER,PAD)); k.vlek(12,28,5,1.6,GRAS,(VLOER,PAD))
    k.trainer(14,17,'W',4); k.trainer(13,52,'W',5); k.trainer(43,67,'Z',3); k.trainer(66,42,'Z',4); k.trainer(61,21,'O',5); k.trainer(48,40,'NW',4); k.trainer(29,80,'O',4)
    k.item(24,37); k.item(50,30); k.item(29,30,True); k.item(5,40,True); k.item(38,72); k.item(70,24); k.item(41,67) if k.t[67,41]==VLOER else k.item(43,66)
    f=k.keur('tafelberg'); H=k.loopkaart('noord','oost'); T=k.loopkaart('noord','zuid')
    k.label(26,1,'NOORD: Nevelwoud'); k.label(56,67,'OOST: Switi Moksi City'); k.label(33,82,'ZUID: Kruinwoud'); k.label(1,27,'kloof omhoog'); k.label(46,55,'sprongen terug') ; k.label(26,24,'plateau')
    k.teken('tafelberg','Tafelberg',dict(vloer=[(176,212,116),(206,226,150)],massa=(64,112,76),wand=(150,86,64),pad=(234,212,164),gras=(92,164,84),water=(80,180,220),blok=(40,84,60),n_massa='bos of rotswand',n_vloer='gras; plateau lichter'),13,((H,(40,90,230)),(T,(255,255,255)))); return f
def rivier():
    k=K(50,124,9); k.uit=dict(noord=(31,0),west=(0,113))
    R=[(6,0),(13,13),(29,25),(36,39),(21,54),(12,68),(25,82),(35,96),(24,110),(12,123)]
    k.slinger([(31,0),(34,10),(42,20),(45,33),(42,46),(32,55),(25,64),(25,72)],[5,6,6,3,7,9,6,5])                    # oostoever
    k.slinger([(26,70),(36,77),(43,88),(45,100),(37,110),(31,116)],[4,7,5,6,8,5])                             # oostoever, doodloper met visser
    k.slinger([(14,79),(17,90),(20,99),(11,106),(0,113)],[6,9,12,9,5])                                    # westoever beneden
    k.slinger([(12,80),(4,72),(4,60),(12,50),(20,42),(17,31),(7,24)],[5,3,5,8,6,5,7])                          # westoever boven
    for a in ((35,24,7,5),(42,40,4,4),(24,60,5,5),(18,88,6,5),(38,90,7,6),(17,44,6,4),(10,62,6,5),(14,22,6,4)): k.vlek(*a,op=(MASSA,))
    k.slinger(R,[5,6,9,11,6,5,8,10,7,9],WATER); k.vlek(35,37,2,1.6,GRAS,(WATER,),ruw=.2); k.vlek(30,97,3,3,WATER)
    k.slinger([(27,74),(20,76),(13,78)],2.6,BRUG,(WATER,MASSA)); k.slinger([(38,111),(29,107),(20,103)],2,BRUG,(WATER,MASSA)); k.slinger([(33,53),(24,49),(16,46)],2,BRUG,(WATER,MASSA))
    k.slinger([(31,0),(34,10),(42,20),(44,33),(42,46),(33,55),(26,64),(25,72),(27,74)],2,PAD,(VLOER,),0); k.slinger([(13,78),(16,90),(18,99),(11,107),(0,113)],2,PAD,(VLOER,),0)
    k.richel(5,7,66); 
    for a in ((40,18,3,3),(31,54,6,4),(27,65,3,2),(17,92,8,4),(17,101,7,4),(8,106,4,2.4),(40,84,3,4),(41,106,4,4),(8,54,4,4),(16,34,4,4),(43,48,2.4,2)): k.vlek(*a,soort=GRAS,op=(VLOER,PAD) if a[0] in(31,17) else (VLOER,))
    k.item(35,37,False,True); k.trainer(31,8,'O',4); k.trainer(45,28,'W',3); k.trainer(38,47,'O',5); k.trainer(23,68,'O',3); k.trainer(13,90,'O',5); k.trainer(23,97,'W',5); k.trainer(6,108,'Z',4); k.trainer(45,95,'W',2); k.trainer(10,50,'O',4)
    k.item(6,22); k.item(20,36); k.item(3,61,True); k.item(32,117); k.item(46,103,True); k.item(37,56); k.item(24,94) if k.t[94,24]!=WATER else None; k.item(16,103,True)
    f=k.keur('rivier'); H=k.loopkaart('noord','west')
    k.label(20,1,'NOORD: Switi Moksi City'); k.label(1,117,'WEST: Verdronken woud'); k.label(28,71,'hangbrug'); k.label(17,43,'boomstam'); k.label(27,112,'stapstenen'); k.label(38,37,'eilandje: later'); k.label(32,119,'vissershut')
    k.teken('rivierroute','Corriente Walk (Rivierroute)',dict(vloer=[(132,196,92)],massa=(50,104,68),pad=(196,150,100),gras=(74,146,70),water=(62,150,140),blok=(40,84,60),n_massa='dicht oerwoud',n_vloer='open grond'),12,((H,(40,90,230)),)); return f
def kleurenberg():
    k=K(76,70,5); k.uit=dict(west=(0,61),oost=(75,40),noord=(47,0))
    def boog(pts,w,z): k.slinger(pts,w,zone=z); k.slinger(pts,1.6,PAD,(VLOER,)) if False else None
    boog([(0,61),(9,58),(17,62),(29,65),(43,64),(56,59),(66,51),(75,40)],[5,7,5,6,5,8,5,5],0)            # rood: de voet, helemaal rond
    boog([(17,60),(15,51),(21,46),(29,53),(40,56),(51,52),(59,44)],[3,4,6,4,5,4,5],1)                     # oker
    boog([(21,46),(19,37),(24,31),(30,41),(38,46),(48,43),(56,36),(66,37),(70,43)],[4,4,5,4,4,5,4,4,4],2)      # groen: knoopt links aan oker, rechts aan rood
    boog([(24,31),(23,22),(30,20),(36,31),(45,33),(53,26),(55,17)],[4,4,4,5,4,5,4],3)                      # paars
    boog([(55,17),(49,12),(41,16),(39,9),(47,5),(47,0)],[4,5,6,4,5,4],4)                                 # wit: de top
    boog([(62,28),(68,22),(66,13),(60,9)],[4,4,5,4],2); k.slinger([(55,36),(61,32),(62,28)],[3,3,4],zone=2)      # uitloper met uitzicht
    for p,z in (([(43,16),(43,33)],3),([(42,33),(42,46)],2),([(34,44),(34,55)],1),([(46,55),(46,64)],0),([(28,53),(28,64)],0)): k.slinger(p,3,VLOER,(MASSA,),ruw=0,zone=z)
    for x0,x1,ys in ((42,44,(22,25)),(41,43,(38,)),(33,35,(49,)),(45,47,(60,)),(27,29,(59,))):
        for y in ys: k.richel(x0,x1,y)
    for a in ((9,57,3,1.8),(30,66,4,1.6),(55,59,3,3),(21,47,3,2),(40,56,2,3),(24,32,2.4,2),(48,43,2,3),(67,13,2.4,2.4),(45,33,2.4,1.6),(24,23,1.6,3)): k.vlek(*a,soort=GRAS,op=(VLOER,PAD))
    k.trainer(35,64,'O',6); k.trainer(62,54,'NO',4); k.trainer(16,53,'N',4); k.trainer(37,45,'O',5); k.trainer(29,21,'W',4); k.trainer(52,27,'NW',4)
    k.item(60,8); k.item(58,46); k.item(43,18,True); k.item(18,41,True); k.item(71,21) if k.t[21,71]==VLOER else k.item(68,20); k.item(52,61); k.item(33,24) if k.t[24,33]==VLOER else None
    f=k.keur('kleurenberg'); H=k.loopkaart('west','noord'); T=k.loopkaart('noord','west')
    k.label(1,66,'WEST: Helado Heights'); k.label(60,44,'OOST: Las Ruincas'); k.label(50,1,'NOORD: Wolken'); k.label(62,5,'uitzichtpunt'); k.label(1,1,'elke kleur grond = één laag'); k.label(1,3,'blauw = klimmen, wit = terug')
    k.teken('kleurenberg','Kleurenberg',dict(vloer=[(214,120,104),(232,190,96),(128,184,150),(180,142,200),(244,240,232)],massa=(150,124,112),wand=(120,92,86),pad=(240,222,176),gras=(104,136,84),water=(80,160,220),blok=(120,100,90),n_massa='rots',n_vloer='laag (kleur)'),13,((H,(40,90,230)),(T,(255,255,255)))); return f
ALLE=dict(bergroute=bergroute,hogepas=hogepas,woestijn=woestijn,tafelberg=tafelberg,rivier=rivier,kleurenberg=kleurenberg)
if __name__=='__main__':
    print('TOTAAL FOUTEN',sum(ALLE[n]() or 0 for n in sys.argv[1:] or ALLE))
