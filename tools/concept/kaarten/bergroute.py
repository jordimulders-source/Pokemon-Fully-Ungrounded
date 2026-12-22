"""Bergroute: van de Startstad omhoog naar de Sneeuwbergen; onder gras, halverwege sneeuwplekken, boven alles wit. python3 tools/concept/kaarten/bergroute.py"""
from sielo import *
W,H=64,50; G=PUNA; PP=hx('f8ecd0','e8d0a0','c8a878','987858','584038'); LW=hx('e0f8f8','a8e0f0','68b8e0','4080b8','284878'); SGR=hx('ffffff','d8e8f0','a0b8c8','6880a0','384868')
def bouw():
    k=Kaart(W,H,'Bergroute'); k.ramps=[PUNA,PP,LW,SN]
    hoog=lijn(W,[(0,9),(8,10),(15,13),(22,14),(29,12),(35,13),(41,17),(48,19),(56,18),(63,18)],((11,13),(43,45)))
    mid=lijn(W,[(0,23),(6,24),(13,28),(21,30),(28,28),(35,29),(42,33),(50,34),(57,32),(63,32)],((9,11),(37,39)))
    k.gras(~rond(onder(W,H,hoog)),G,8,5); k.gras(rond(onder(W,H,hoog)),SN,4,8)
    sn=(vlek(W,H,30,21,6,3,3,.3)|vlek(W,H,52,25,6,3,5,.3)|vlek(W,H,18,18.5,4,2,7,.3)|vlek(W,H,40,26,3,2,9))&onder(W,H,mid)&~onder(W,H,hoog)
    sm=rond(sn); k.gras(sm,SN,4,8); k.zet(sm&edge(sm,1),SN[2]); k.zet((sh(sm,1,0)|sh(sm,2,0))&~sm,G[2])
    p=weg(W,H,[(0,40),(7,40),(12,38),(18,38),(25,42),(33,41),(38,38),(38,31)],[(10,38),(10,26)],[(38,41),(46,43),(53,41),(57,36)],
      [(10,24),(16,24),(23,25),(31,24),(38,25),(38,28)],[(38,25),(44,24),(44,18)],[(12,24),(12,15)],[(44,16),(44,13),(52,11),(58,10),(63,10)],[(12,11),(12,8),(20,6),(28,7),(35,9),(44,12)])
    door(p,(10,26),(38,31),(12,12),(44,18)); k.pad(p,PP,G,'aarde'); pm=rond(p)
    meer=vlek(W,H,24,34.8,5,2,3,.2); meer&=~onder(W,H,mid+1); wm=rond(meer); k.zet((sh(wm,3,0)|sh(wm,-3,0)|sh(wm,0,3)|sh(wm,0,-3)|sh(wm,2,2)|sh(wm,-2,2)|sh(wm,2,-2)|sh(wm,-2,-2))&~wm,PP[1]); k.water(wm,LW,True,5); k.dicht|=meer; k._vrij=wm|pm
    k.houd=[(55,44),(30,20),(4,5),(57,6)]
    klifset(k,[onder(W,H,mid)],KLEI,ROTS,G,pm); klifset(k,[onder(W,H,hoog)],BROTS,ROTS,SN,pm)
    for x,y,R in ((10,26,KLEI),(38,31,KLEI),(12,12,BROTS),(44,18,BROTS)): trapop(k,x,y,R)
    y=next(q for q in range(24,40) if k.dicht[q,57]); k.zetob(grotmond(KLEI),56,y+1,None,(3,2)); k.dicht[y+1,57]=False; k.grot=(57,y+1)
    for x,y in ((55,44),(30,20),(4,5),(57,6)): k.zetob(item(),x,y,None,(1,1))
    k.zetob(bordje(),3,39,None,(1,1)); k.zetob(bordje(),60,9,None,(1,1)); k.zetob(apacheta(),7,27,'rond',(2,1)); k.zetob(apacheta(),47,14,'rond',(2,1)); k.zetob(chullpa(),20,23,'gebouw',(3,2))
    BM=[tree(1,None,R=QUE),tree(2,None,R=QUE)]; bomen(k,p,((2,35),(6,33),(15,34),(17,45),(9,47),(22,47),(31,36),(33,46),(44,38),(49,46),(60,44),(61,38),(3,29),(28,46),(41,47),(51,38),(4,46),(19,32),(33,34)),BM)
    DN=[den(1)]; bomen(k,p,((3,20),(6,17),(17,22),(27,18),(34,21),(48,28),(55,29),(60,27),(49,23),(61,22),(24,22),(35,17),(2,15)),DN)
    bomen(k,p,((1,4),(7,3),(9,6),(16,3),(24,3),(31,3),(38,5),(47,7),(53,7),(61,6),(17,10),(24,11),(31,11),(39,10),(48,15),(55,15),(61,14),(41,3),(50,3),(57,3),(1,8),(36,13) if 0 else (20,10)),DN)
    gro=[kei(KLEI,0,32,32),kei(KLEI,1,32,32)]
    for i,x,y in ((0,5,43),(1,29,38),(0,42,45),(1,55,39),(0,14,20),(1,41,21)): leeg(k,p)[y-1:y+1,x:x+2].all() and k.zetob(gro[i],x,y,'rond',(2,1))
    gr=vlek(W,H,14,42.5,5,2,11,.3)|vlek(W,H,5,37,3.5,1.6,12)|vlek(W,H,30,44.5,5,1.8,13,.3)|vlek(W,H,48,39.5,4,2,14,.3)|vlek(W,H,59,41,3,3,15,.3)|vlek(W,H,33,38.5,2.6,1.2,16)
    hg=vlek(W,H,4,26.5,3.5,1.6,17)|vlek(W,H,26,21.5,3.5,1.6,18)|vlek(W,H,50,27.5,4,1.8,19,.3)|vlek(W,H,15,21,2.6,1.4,20)|vlek(W,H,33,26.4,2.6,1.2,24)
    sg=vlek(W,H,27,9.6,4,1.4,21)|vlek(W,H,52,13.8,4,1.4,22,.3)|vlek(W,H,16,5.2,3,1.4,23)|vlek(W,H,40,7.5,2.6,1.4,25)
    grasveld(k,gr|(hg&~sn),p,pol(ICHU)); grasveld(k,sg|(hg&sn),p,pol(SGR),2)
    op=onder(W,H,hoog); strooi(k,p,[kei(BROTS),kei(BROTS,1)],.05,3,op); strooi(k,p,[kei(KLEI),kei(KLEI,1),bush(1)],.05,5,~op)
    k.extra=[(0,40),(63,10),k.grot,(55,45),(30,21),(4,6),(57,7)]; return k
if __name__=='__main__': k=bouw(); toon4(k,'bergroute',(10,33),k.extra,'proto5')
