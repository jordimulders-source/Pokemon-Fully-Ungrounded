"""Hoogvlakte: de route van de Startstad naar de Zoutvlakte. Hoofdpad onder, optionele route over het plateau. python3 tools/concept/kaarten/hoogvlakte.py"""
from sielo import *
W,H=68,42; G=PUNA; PP=hx('f8ecd0','e8d0a0','c8a878','987858','584038'); LW=hx('e0f8f8','a8e0f0','68b8e0','4080b8','284878')
def bouw():
    k=Kaart(W,H,'Hoogvlakte'); k.ramps=[PUNA,PP,LW]; k.gras(np.ones((k.ph,k.pw),bool),G,8,5)
    for q in (('hiker',44,27),('picnicker',21,30),('camper',34,16),('old_man',62,27),('fisherman',50,33),('brendan/walking',57,28)): k.mensen(*q)
    top=lijn(W,[(0,6),(6,6),(12,9),(20,10),(27,8),(36,8),(43,11),(52,10),(60,7),(67,7)],((30,32),(62,63)))
    mid=lijn(W,[(0,-4),(6,-4),(8,9),(15,18),(20,20),(28,21),(35,19),(42,20),(49,22),(53,21),(58,12),(61,5),(67,5)],((25,26),(47,48))); mid=np.maximum(mid,top)
    p=weg(W,H,[(66,27),(60,27),(55,30),(47,31),(40,28),(33,27),(26,30),(22,27),(15,25),(8,26),(4,29),(0,29)],[(47,31),(47,25)],[(25,29),(25,24)],[(47,20),(44,16),(37,15),(31,16),(26,17),(25,19)],[(31,16),(31,9)],[(63,27),(64,21),(61,16),(62,11)]); door(p,(25,22),(47,23),(62,8))
    k.houd=[(12,33),(44,15),(58,4),(64,38)]
    k.pad(p,PP,G,'aarde'); pm=rond(p)
    meer=vlek(W,H,57,36,8,3.6,3,.22)|vlek(W,H,50,37,4,2.4,9); meer&=~weg(W,H,[(47,31),(56,30)],b=3); m2=vlek(W,H,20,14.5,3.6,1.9,4)
    wm=rond(meer|m2); k.zet((sh(wm,3,0)|sh(wm,-3,0)|sh(wm,0,3)|sh(wm,0,-3)|sh(wm,2,2)|sh(wm,-2,2)|sh(wm,2,-2)|sh(wm,-2,-2))&~wm,PP[1]); k.water(wm,LW,True,5); k.dicht|=meer|m2; k._vrij=wm|pm
    hv=vlek(W,H,14.5,33.5,5.4,2.7,4,.5)|vlek(W,H,12,32.8,3,1.8,2)|vlek(W,H,14.5,35,1.8,1.2,1); hv[2:]|=hv[:-2]
    klifset(k,[hv,onder(W,H,mid),onder(W,H,top)],KLEI,ROTS,G,pm)
    for x,y in ((25,21),(47,22)): trapop(k,x,y,KLEI)
    # trap naar de losse heuvel aan de voorkant
    xh=14; trapop(k,xh,36,KLEI)
    for x in (31,): y=next(q for q in range(2,20) if k.dicht[q,x]); k.zetob(grotmond(KLEI),x-1,y+1,None,(3,2)); k.dicht[y+1,x]=False; GROT=(x,y+1)
    y=next(q for q in range(2,20) if k.dicht[q,62]); k.stairs(62,y,2,KLEI)
    k.zetob(chullpa(),35,14,'gebouw',(3,2),dy=0); k.zetob(chullpa(),40,14,'gebouw',(3,2)); k.zetob(apacheta(),28,26,'rond',(2,1)); k.zetob(apacheta(),59,9 if 0 else 5,'rond',(2,1))
    k.zetob(steenhuis(TURK),58,25,'gebouw',(5,3),deur=60); k.zetob(bordje(),64,26,None,(1,1)); k.zetob(bordje(),3,28,None,(1,1))
    k.zetob(item(),12,32,None,(1,1)); k.zetob(item(),44,14,None,(1,1)); k.zetob(item(),64,38,None,(1,1)); k.zetob(item(),58,3,None,(1,1))
    BM=[tree(1,None,R=QUE),tree(2,None,R=QUE)]; bomen(k,p,((62,33),(65,31),(43,34),(40,37),(36,33),(30,36),(26,39),(3,24),(0,20),(3,15),(10,20),(63,18),(65,13),(65,22),(17,29) if 0 else (21,33),(52,16),(16,16),(2,36),(5,39),(47,39) if 0 else (34,39)),BM)
    ro=[kei(KLEI),kei(KLEI,1)]; gro=[kei(KLEI,0,32,32),kei(KLEI,1,32,32)]
    for i,x,y in ((0,28,33),(1,11,15),(0,53,24),(1,41,24),(0,61,11),(1,5,34),(0,32,23),(1,22,38)): leeg(k,p)[y-1:y+1,x:x+2].all() and k.zetob(gro[i],x,y,'rond',(2,1))
    gr=vlek(W,H,36,32,6,3.5,11,.3)|vlek(W,H,52,27,4,2.2,12,.3)|vlek(W,H,30,24.5,3,1.6,13)|vlek(W,H,4,22,3.4,3.4,14,.3)|vlek(W,H,42,18,3.4,2,15)|vlek(W,H,33,18,2.6,1.4,16)|vlek(W,H,61,15,3,2.6,17,.3)|vlek(W,H,24,34,3,2.6,18,.3)|vlek(W,H,9,38,5,2,19)|vlek(W,H,61,30.5,3,1.5,20)
    ca=[cactus(),cactus(40,((1,14,12),),True),cactus(32,(),False)]
    for i,x,y in ((0,2,4),(1,9,5),(2,16,7),(0,23,6),(1,34,5),(2,40,7),(0,47,7),(1,60,38) if 0 else (1,44,4),(2,49,18),(1,19,24),(0,38,39)): leeg(k,p)[y-1:y+1,x:x+2].all() and k.zetob(ca[i],x,y,None,(2,1))
    grasveld(k,gr,p,pol(ICHU)); strooi(k,p,[ro[0],ro[1],bush(1),bush(2,MAG),bush(3,GEEL)],.045,11)
    k.extra=[(66,27),(0,29),(GROT[0],GROT[1]),(12,33),(44,15),(58,4),(37,16)]; return k
if __name__=='__main__': k=bouw(); toon4(k,'hoogvlakte',(57,28),k.extra)
