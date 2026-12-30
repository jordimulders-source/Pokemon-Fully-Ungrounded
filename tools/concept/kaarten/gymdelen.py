"""Vaste onderdelen die in elke gymzaal precies hetzelfde zijn: zuil, podium en uitgangsmat (Jordi, 30 dec: "de zuilen zijn telkens anders getekend").
Per gym verschilt alleen de typekleur E (bandje, veld, schild) en het teken F. Teken ze nooit opnieuw in een zaal; een wijziging hier geldt voor alle gyms.
Plaats: podium 80x40 op 5 cellen, midden op de leader; zuilen 3 cellen links en rechts van het midden, op de tweede rij van het podium."""
from gyms import *
def _vol():
    import volume,meubels; return volume,meubels
def zuil(E):
    """stenen zuil met voet, kapiteel en een band in de typekleur, een Poké Ball uit de game erop. Een volume uit dezelfde camera als de interieurs (Jordi, 30 dec: "de assets zijn echt spuuglelijk 2d")"""
    v,M=_vol(); D,cil,ring=v.D,v.cil,v.ring; R=[E[0],E[1],E[2],E[3]]
    c=v.beeld(34,70,[D(cil((0,0,0),7,3.4,.8),'steen'),D(cil((0,3,0),4.7,15),'steen'),D(cil((0,8.4,0),5.3,4.6,.5),R),D(cil((0,17.6,0),6.4,2.8,.8),'steen')],16); b=M.spelbal(); X,Y=c.plek(0,20.4,0); h=b.h-3-Y if b.h-3>Y else 0
    o=C(c.w,c.h+h); o.at(c,0,h); o.at(b,X-b.w//2+1,Y+h+3-b.h); o.naam='zuil'; o.bron='volume'; return o
def podium(E,F,veld=2,r=10):
    """verhoging van gehouwen steen: afgeronde rand, een voorkant van losse blokken, en een geweven kleed met franje en het schild van de gym"""
    v,M=_vol(); c=C(80,40); S=v.W['steen']; U=v.UIT; c.r(1,0,78,39,U); c.r(0,1,79,38,U); c.r(1,1,78,30,S[1]); c.r(1,1,78,2,S[0]); c.r(1,1,2,30,S[0]); c.r(77,3,78,30,S[2]); c.r(1,30,78,30,S[0]); c.r(1,31,78,31,U); c.r(1,32,78,38,S[2]); c.r(1,38,78,38,S[3])
    for i,x in enumerate(range(1,79,13)): c.r(x,32,min(78,x+11),32,S[1]); x>1 and c.r(x-1,32,x-1,38,U)
    for x in range(14,79,13): c.r(x-1,1,x-1,2,S[2])
    for x in range(8,72,3): c.r(x,3,x+1,3,S[2]); c.r(x,28,x+1,29,W_ROOM[1])
    c.r(5,4,74,28,U); c.r(6,5,73,27,ROOD[3]); c.r(7,6,72,26,veld if isinstance(veld,tuple) else E[veld]); weave(c,7,6,66,ROOD); weave(c,7,23,66,ROOD); gymschild(c,40,16,E,F,r); return c
W_ROOM=hx('fffcec','f8ecc8')
def mat():
    c=C(16,16)
    for j,k in enumerate([ROOD[4],GOUD[1],GOUD[1],ROOD[3]]+[ROOD[1]]*7+[ROOD[3],GOUD[1],GOUD[1],ROOD[3],ROOD[4]]): c.r(0,j,15,j,k)
    for i in (3,11): [c.p(i+a,7+b,WIT) for a,b in ((0,-2),(-1,-1),(0,-1),(1,-1),(-2,0),(-1,0),(0,0),(1,0),(2,0),(-1,1),(0,1),(1,1),(0,2))]
    c.r(0,0,0,15,ROOD[4]); c.r(15,0,15,15,ROOD[4]); return c
