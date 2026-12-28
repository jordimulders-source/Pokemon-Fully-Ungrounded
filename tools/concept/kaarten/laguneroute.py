"""Laguneroute: van de Zoutvlakte (oostrand) omhoog naar de Rode lagune (bovenrand, zelfde tegelset, dus naadloos). python3 tools/concept/kaarten/laguneroute.py"""
from lagune import *
import lagune as _L
W,H=58,46; G=_L.G; PP=_L.PP
def bouw():
    k=Kaart(W,H,'Laguneroute'); k.kleingolf=True; k.ramps=[G,PP,RODE]; k.gras(np.ones((k.ph,k.pw),bool),G,5,6)
    mid=lijn(W,[(0,22),(7,22),(14,19),(22,17),(30,18),(37,21),(45,23),(51,21),(57,21)],((9,11),(33,35),(47,49)) if 0 else ((17,19),(40,42)))
    zout=vlek(W,H,46,37,12,6,4,.3)|vlek(W,H,27,39,8,3.4,6,.3)|vlek(W,H,12,33,5,3,8,.3)|vlek(W,H,33,28.5,3.4,1.8,9,.3); zout&=~onder(W,H,mid+1); zout[33:41,52:]=True; zout[:33,52:]=zout[41:,52:]=False; zm=rond(zout); k.gras(zm,PP,4,8); k.zet(zm&edge(zm,1),G[2]); k.zet(zm&edge(zm,3)&~edge(zm,1),PP[0])
    p=weg(W,H,[(28,0),(28,6),(22,9),(18,12),(18,16)],[(28,6),(34,10),(41,13),(41,20)],[(18,22),(18,27),(24,31),(32,33),(40,36),(49,36),(57,36)],[(41,25),(41,30),(40,36)],[(18,12),(9,13),(6,9)],[(18,27),(9,29),(7,36),(12,41),(22,41)]); door(p,(18,18),(41,21))
    k.pad(p,hx('fff0d8','f8dcb8','d8b088','a88068','604848'),G,'aarde'); pm=rond(p)
    meer=vlek(W,H,4,40,3,2.2,3,.25)|vlek(W,H,50,13,4,2.6,5,.25); meer&=~p; wm=rond(meer); rnd=wm.copy()
    for d in (2,4): rnd|=sh(wm,d,0)|sh(wm,-d,0)|sh(wm,0,d)|sh(wm,0,-d)|sh(wm,d-1,d-1)|sh(wm,1-d,d-1)|sh(wm,d-1,1-d)|sh(wm,1-d,1-d)
    k.zet(rnd,PP[1]); k.zet(edge(rnd,1),G[2]); k.water(wm,RODE,True,4); k.dicht|=meer; k._vrij=pm|wm; k.houd=[(4,8),(54,29),(24,40),(54,8),(28,12)]
    klifset(k,[onder(W,H,mid)],VULK,ROTS,G,pm)
    for x,y in ((18,18),(41,21)): trapop(k,x,y,VULK)
    for x,y in ((4,8),(54,29),(24,42),(54,8)): k.zetob(item(),x,y,None,(1,1))
    k.zetob(bordje(),55,35,None,(1,1)); k.zetob(bordje(),31,5,None,(1,1)); k.zetob(rotsboom(),29,28 if 0 else 14,'rond',(4,1)); k.zetob(apacheta(),44,18,'rond',(2,1))
    gro=[kei(VULK,0,32,32),kei(VULK,1,32,32)]
    for i,x,y in ((0,2,17),(1,12,16),(0,24,13),(1,37,7),(0,47,8),(1,55,18),(0,2,28),(0,29,24),(1,36,28),(0,53,25),(0,31,43),(1,45,43),(0,54,42),(1,36,40),(0,12,8),(1,20,5),): leeg(k,p|meer)[y-1:y+1,x:x+2].all() and k.zetob(gro[i],x,y,'rond',(2,1))
    gr=vlek(W,H,24,27.5,3.4,1.6,3)|vlek(W,H,47,31.8,4,1.8,5,.3)|vlek(W,H,4,32.5,3,2.4,6,.3)|vlek(W,H,35,15,3.4,2,7,.3)|vlek(W,H,12,10,3.4,1.6,8)|vlek(W,H,40,8,4,1.6,10,.3)|vlek(W,H,19,36.5,4,1.8,11,.3)|vlek(W,H,7,17,3.4,1.6,13)
    ew=p|meer|sh(meer,1,0)|sh(meer,-1,0); ew[:3]=True; z2=zout.copy(); z2[1:]|=zout[:-1]; z2[:-1]|=zout[1:]; z2[:,1:]|=zout[:,:-1]; z2[:,:-1]|=zout[:,1:]; grasveld(k,gr,ew|z2,pol(_L.GG_)); strooi(k,ew,[kei(VULK),kei(VULK,1)],.016,8)
    k.extra=[(28,0),(57,36),(4,9),(54,30),(24,43),(54,9)]; return k
if __name__=='__main__': k=bouw(); toon4(k,'laguneroute',(30,33),k.extra,'proto5')
