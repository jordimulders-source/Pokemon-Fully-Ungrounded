"""Sneeuwbergen: het dorp met de Ice-gym onder de gletsjer. python3 tools/concept/kaarten/sneeuwdorp.py"""
from sielo import *
W,H=52,54; G=SN
def bouw():
    k=Kaart(W,H,'Sneeuwbergen'); k.ramps=[SN,SPAD,IJSW]; t=np.ones((k.ph,k.pw),bool); k.gras(t,[SN[0],SN[1],SN[2],SN[3],SN[4]],4,8)
    for q in (('expert_m',28,22),('little_boy',23,47),('hiker',40,23),('girl_1',25,35),('old_woman',32,41),('brendan/walking',25,47)): k.mensen(*q)
    A=lijn(W,[(0,14),(6,15),(12,12),(18,10),(33,10),(39,12),(45,14),(51,13)],((4,6),(25,26),(41,42))); A[40:44]=A[41]
    B=lijn(W,[(0,30),(7,31),(14,28),(20,26),(31,26),(38,28),(45,30),(51,29)],((13,14),(35,36)))
    p=weg(W,H,[(0,43),(8,43),(16,42),(25,43),(34,42),(42,41),(44,38)],[(25,43),(25,53)],[(13,30),(14,36),(16,42)],[(35,30),(34,35),(34,42)],[(13,28),(13,24),(20,22),(30,22),(36,24),(35,28)],[(25,21),(25,19)],[(36,24),(43,22),(42,18),(41,15)],[(43,22),(51,22)],[(13,24),(6,22),(5,16)],[(43,38),(47,37)],[(43,22),(47,21)],[(25,49),(19,49),(3,49)],[(25,49),(31,49),(42,48)]); door(p,(13,28),(35,28),(41,13))
    p|=vlek(W,H,25,42,6,2.6,4,.1); k.pad(p,SPAD,G,'keienvol'); pm=rond(p)
    meer=vlek(W,H,25,35,6.5,3.8,12,.2); wm=rond(meer); k.zet((sh(wm,3,0)|sh(wm,-3,0)|sh(wm,0,3)|sh(wm,0,-3)|sh(wm,2,2)|sh(wm,-2,-2)|sh(wm,2,-2)|sh(wm,-2,2))&~wm,SN[0]); k.zet((sh(wm,4,0)|sh(wm,0,4)|sh(wm,0,-4))&~(sh(wm,3,0)|sh(wm,0,3)|sh(wm,0,-3)|wm),SN[2])
    tx=np.full((32,32),1); yy,xx=np.mgrid[0:32,0:32]; tx[((xx+2*yy)%32<3)&(yy%16<12)]=0; tx[((xx+2*yy)%32==5)&(yy%16<12)]=0; k.textuur(wm,tx,IJSW); k.zet(wm&~sh(wm,4,0),IJSW[3]); k.zet(wm&~sh(wm,6,0)&sh(wm,4,0),IJSW[2]); k.zet(wm&edge(wm,1)&~(wm&~sh(wm,4,0)),IJSW[2])
    k._vrij=pm|wm
    klifset(k,[onder(W,H,B),onder(W,H,A)],BROTS,ROTS,G,pm)
    for x,y in ((13,28),(35,28),(41,13)): trapop(k,x,y,BROTS)
    # gletsjertong met grot
    y=next(q for q in range(2,20) if k.dicht[q,6]); k.zetob(grotmond(IJS),4,y+1,None,(3,2)); k.dicht[y+1,5]=False; GR=(5,y+1)
    import gyms; k.zetob(gyms.gym('g_ijs'),21,20,'gebouw',(8,5),deur=25); k.zetob(afwerk(sneeuw()),16,41,'gebouw',(7,4),dy=0,deur=19) if 0 else k.zetob(afwerk(sneeuw()),5,41,'gebouw',(7,4),deur=8)
    import zout; k.zetob(zout.sielo_embleem(chalet(BLW,True),.1,.9,8),36,40,'gebouw',(5,3),deur=38)
    for L,x,y in ((TURK,1,48),(OKER,17,48),(ROOD,29,48),(BLW,44,50) if 0 else (TURK,40,47),(ROOD,38,22) if 0 else (OKER,45,20),(BLW,7,22),(ROOD,45,36)): k.zetob(chalet(L),x,y,'gebouw',(5,3),deur=x+2)
    import dorp; k.houd=[(42,11),(45,10),(25,34),(5,GR[1]+1)]
    dorp.aankleden(k,'sneeuw',p,(25,53),(25,42),[(3,48,1,5),(19,48,17,5),(31,48,29,5),(42,47,40,5),(47,20,45,5),(9,22,7,5),(47,36,45,5)],meer)      # ronde 2 (30 dec)
    BM=[den(1),den(1)]; d=den(1)
    def bos(pts):
        for x,y in pts:
            v=leeg(k,p|meer)
            if x+1<W and y<H and v[max(1,y-1):y+1,x:x+2].all(): k.zetob(d,x,y,'rond',(2,1))
    bos([(0,47),(8,48),(11,51),(9,53),(14,47),(14,53),(34,47),(36,53),(38,45),(47,45),(49,48),(47,53),(49,42),(0,36),(2,34),(1,40),(17,33),(18,30),(33,33) if 0 else (31,31),(39,34),(41,32),(48,33),(50,31),(1,27),(3,29),(8,28),(17,24) if 0 else (17,18),(15,20),(33,17),(35,19),(31,20),(47,25),(49,27),(44,26),(50,23),(0,19),(12,18),(37,16),(9,34),(11,37) if 0 else (18,38)])
    top=np.zeros((H,W),bool); yy,xx=np.mgrid[0:H,0:W]; top[:]=(yy<=(A-3)[None])&((xx<10)|(xx>46)|((xx>14)&(xx<38))|(yy<4)); bosrand(k,top&leeg(k,p),[d])
    for x,y in ((17,45) if 0 else (30,38),(20,33),(38,17) if 0 else (3,20),(44,12),(39,11) if 0 else (12,16)): leeg(k,p|meer)[y-1:y+1,x:x+2].all() and k.zetob(ijspegel(),x,y,'rond',(2,1))
    k.zetob(sneeuwpop(),22,45,'rond',(1,1)); k.zetob(item(),45,9,None,(1,1)); k.zetob(bordje(),27,45,None,(1,1)); k.zetob(bordje(),23,23,None,(1,1))
    gr=vlek(W,H,29,48,0.1,.1,1)
    strooi(k,p|meer|rd(meer),[kei(BROTS),kei(BROTS,1),bush(1),bush(1)] if 0 else [kei(BROTS),kei(BROTS,1)],.045,4)
    k.extra=[(0,43),(25,53),GR,(42,11),(45,10),(25,34)]; return k
def rd(m): o=m.copy(); o[1:]|=m[:-1]; o[:-1]|=m[1:]; o[:,1:]|=m[:,:-1]; o[:,:-1]|=m[:,1:]; return o
if __name__=='__main__': k=bouw(); toon4(k,'sneeuwbergen',(25,47),k.extra)
