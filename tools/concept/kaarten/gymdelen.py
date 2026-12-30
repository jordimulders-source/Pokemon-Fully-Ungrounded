"""Vaste onderdelen die in elke gymzaal precies hetzelfde zijn: zuil, podium en uitgangsmat (Jordi, 30 dec: "de zuilen zijn telkens anders getekend").
Per gym verschilt alleen de typekleur E (bandje, veld, schild) en het teken F. Teken ze nooit opnieuw in een zaal; een wijziging hier geldt voor alle gyms.
Plaats: podium 80x40 op 5 cellen, midden op de leader; zuilen 3 cellen links en rechts van het midden, op de tweede rij van het podium."""
from gyms import *
def zuil(E):
    """stenen koker met bandje in de typekleur en een Poké Ball erop: dezelfde bouw als de zuilen buiten in gympoort()"""
    S=STEEN; c=C(16,34); c.naam='zuil'; c.r(2,14,13,32,S[4]); c.r(3,15,12,31,S[1]); c.r(3,15,4,31,S[0]); c.r(10,15,12,31,S[2]); c.r(1,12,14,17,S[4]); c.r(2,13,13,16,S[0]); c.r(1,29,14,33,S[4]); c.r(2,30,13,32,S[1]); c.r(3,22,12,24,E[2]); c.r(3,22,12,22,E[1]); kogel(c,8,12,6); return c
def podium(E,F,veld=2,r=10):
    """stenen plaat met voorrand, geweven banden en het schild van de gym; veld = tint van E of een eigen kleur"""
    S=STEEN; c=C(80,40); c.r(0,0,79,39,S[4]); c.r(1,1,78,33,S[1]); c.r(1,1,78,2,S[0]); c.r(1,1,1,33,S[0]); c.r(78,3,78,33,S[2]); c.r(1,34,78,38,S[2]); c.r(1,34,78,34,S[0])
    c.r(3,4,76,31,ROOD[4]); c.r(4,5,75,30,veld if isinstance(veld,tuple) else E[veld]); weave(c,4,6,72,ROOD); weave(c,4,26,72,ROOD); gymschild(c,40,18,E,F,r); return c
def mat():
    c=C(16,16)
    for j,k in enumerate([ROOD[4],GOUD[1],GOUD[1],ROOD[3]]+[ROOD[1]]*7+[ROOD[3],GOUD[1],GOUD[1],ROOD[3],ROOD[4]]): c.r(0,j,15,j,k)
    for i in (3,11): [c.p(i+a,7+b,WIT) for a,b in ((0,-2),(-1,-1),(0,-1),(1,-1),(-2,0),(-1,0),(0,0),(1,0),(2,0),(-1,1),(0,1),(1,1),(0,2))]
    c.r(0,0,0,15,ROOD[4]); c.r(15,0,15,15,ROOD[4]); return c
