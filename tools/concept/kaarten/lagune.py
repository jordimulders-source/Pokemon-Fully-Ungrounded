"""Rode lagune: rood meer met witte zoutbanken, Flamigo's en een geiserveld. python3 tools/concept/kaarten/lagune.py"""
from sielo import *
W,H=58,48; G=hx('f8e0c0','e8c8a0','c8a078','987058','583840'); PP=hx('fff8f0','f0e8e0','d8c8c8','b0a0a8','706070'); GG_=hx('f8f0a0','d8c860','a89048','706038','403828')
def bouw():
    k=Kaart(W,H,'Rode lagune'); k.kleingolf=True; k.ramps=[G,PP,RODE,LIP]; k.gras(np.ones((k.ph,k.pw),bool),G,5,6)
    for q in (('hiker',3,26),('picnicker',24,24),('cameraman',15,12) if 0 else ('gentleman',14,11),('fisherman',38,41),('brendan/walking',11,25)): k.mensen(*q)
    berg=lijn(W,[(0,9),(7,10),(13,7),(21,6),(28,8),(36,8),(43,6),(50,9),(57,10)],((32,34),)); 
    gl=lijn(W,[(0,-4),(34,-4),(36,9),(41,16),(46,18),(51,17),(57,17)],((47,48),)); ger=onder(W,H,np.maximum(gl,berg)); gl=np.maximum(gl,berg)      # geiserterras rechtsboven
    meer=vlek(W,H,27,27,16,10.5,21,.2)|vlek(W,H,39,33,9,6,5,.2)
    bank=weg(W,H,[(9,24),(14,24),(18,23),(23,23),(27,26),(28,29),(33,31),(38,31),(43,32),(46,33),(50,33)],b=2)|vlek(W,H,22,22,4.2,2.2,3,.35)|vlek(W,H,37,31,3.6,2.4,8,.35)|vlek(W,H,28.5,27.5,2.4,2.2,5,.3)|vlek(W,H,13,24.5,2.4,2,11,.3)      # doorwaadbare zoutbank, dwars door het meer
    eil=vlek(W,H,22,31.5,3.4,2.2,2,.4)|vlek(W,H,33,22,3.2,2.2,6,.4)|vlek(W,H,41,36,2.8,1.8,19,.35)
    q=meer.copy()
    for _ in range(2): q[1:-1,1:-1]&=q[:-2,1:-1]&q[2:,1:-1]&q[1:-1,:-2]&q[1:-1,2:]
    eil=schoon(eil&q)                                             # eilanden blijven los van de oever
    nat=meer&~bank&~eil
    wm=rond(meer); rnd=wm.copy()
    for d in (2,4,6): rnd|=sh(wm,d,0)|sh(wm,-d,0)|sh(wm,0,d)|sh(wm,0,-d)|sh(wm,d-1,d-1)|sh(wm,1-d,d-1)|sh(wm,d-1,1-d)|sh(wm,1-d,1-d)
    k.zet(rnd,PP[1]); k.zet(edge(rnd,1),G[2]); k.zet(edge(rnd,3)&~edge(rnd,1),PP[2]); nm=rond(nat); k.water(nm,RODE,True,4); k.dicht|=nat
    bm=wm&~nm; k.zet(bm,PP[1]); k.zet(bm&edge(bm,2)&sh(nm,1,0),PP[0]); k.zet(bm&edge(bm,1),PP[0])
    p=weg(W,H,[(0,24),(5,24),(13,24)],[(7,24),(7,15),(12,11),(20,10),(33,11)],[(33,11),(33,8)],[(50,33),(53,32)],[(47,22),(49,27),(52,31)],[(7,24),(6,31),(8,39),(16,42),(28,42),(39,43),(48,41),(53,36),(53,32)],[(28,42),(28,47)]); door(p,(47,19)); p&=~meer
    k.pad(p,G[:1]*0 or hx('fff0d8','f8dcb8','d8b088','a88068','604848'),G,'aarde'); pm=rond(p); k._vrij=pm|wm
    klifset(k,[ger,onder(W,H,berg)],VULK,ROTS,G,pm); trapop(k,47,18,VULK)
    y=next(q for q in range(2,20) if k.dicht[q,33]); k.zetob(grotmond(VULK),32,y+1,None,(3,2)); k.dicht[y+1,33]=False; GR=(33,y+1)
    # geiserveld
    for x,y in ((43,14),(47,12),(52,14),(55,12)) : k.zetob(geiser(x),x,y,None,(2,1))
    for x,y in ((45,16),(50,11),(49,14),(54,15),(41,11)): leeg(k,p)[y-1:y+1,x:x+2].all() and k.zetob(modderpoel(),x,y,None,(2,1))
    k.zetob(rotsboom(),11,19,'rond',(4,1)); k.dicht[19,11]=k.dicht[19,14]=False
    k.zetob(steenhuis(ROOD),1,21,'gebouw',(5,3),deur=3); k.zetob(bordje(),6,27,None,(1,1)); k.zetob(apacheta(),25,45,'rond',(2,1)); k.zetob(apacheta(),35,46,'rond',(2,1))
    for i,(x,y) in enumerate(((13,27),(15,28),(14,31),(19,31),(20,32),(21,28),(23,31),(25,32),(32,22),(33,23),(34,22),(33,26),(35,27),(34,24),(40,28),(42,37),(43,34),(38,34),(29,34),(31,35),(20,18),(24,17),(16,20))):
        if (nat[y,x] or eil[y,x]) and not k.bezet[y,x]: k.mensen('pokemon/flamigo',x,y,(2,3,0,3,2,1)[i%6]); k.dicht[y,x]=True
    k.zetob(item(),41,14 if 0 else 11,None,(1,1)) if leeg(k,p)[11,41] else None; k.zetob(item(),23,21,None,(1,1)); k.zetob(item(),56,15 if 0 else 14,None,(1,1))
    gr=vlek(W,H,14,37.5,4.5,2,3,.3)|vlek(W,H,33,45.5,4.5,1.6,5,.3)|vlek(W,H,46,37.5,3,1.8,6,.3)|vlek(W,H,24,12.5,5,1.4,7,.2)|vlek(W,H,2.5,34,2.6,4,8,.3)|vlek(W,H,54,25,2.6,3,9,.3)|vlek(W,H,41,24,2.2,2,10)|vlek(W,H,14,45,4,1.4,12)
    gro=[kei(VULK,0,32,32),kei(VULK,1,32,32)]
    for i,x,y in ((0,2,40),(1,10,43),(0,20,39) if 0 else (0,20,45),(1,43,45),(0,51,44),(1,55,37),(0,9,13),(1,24,15),(0,52,22),(1,43,25),(0,0,29),(1,55,28),(0,39,40)): leeg(k,p|meer)[y-1:y+1,x:x+2].all() and k.zetob(gro[i],x,y,'rond',(2,1))
    for x,y in ((3,4),(11,3),(18,2),(26,3),(37,4),(45,2),(52,4)): k.zetob(gro[x%2],x,y,'rond',(2,1))
    grasveld(k,gr,p|meer|sh(meer,1,0)|sh(meer,-1,0),pol(GG_)); strooi(k,p|meer|bank,[kei(VULK),kei(VULK,1)],.015,8)
    k.extra=[(0,24),(53,32),(28,47),GR,(47,17),(36,31),(24,22),(28,42),(54,15) if 0 else (47,17)]; return k
if __name__=='__main__': k=bouw(); toon4(k,'rode_lagune',(11,25),k.extra)
