"""Dorpen aankleden (ronde 2 van de keuring, 30 dec): elk ding heeft een reden om daar te staan. Kramen en banken staan aan het plein met hun voorkant naar de weg,
tonnen en kratten staan tegen een huis, de was hangt en het bessentuintje ligt vlak bij een huis. Nooit los in het veld, nooit een doorgang dicht.
Tekeningen: de goedgekeurde stijl van La Caltura (spullen.py, spullen9.py; kramen, bank, was en parasol in de kijkhoek van Emerald uit spullen10.py en parasol.py)."""
from sielo import *
import spullen,spullen9 as s9,spullen10 as s10
from parasol import terras2
from spullen9 import KA
_m={}
def _o(n,f):
    if n not in _m: _m[n]=f()
    return _m[n]
# naam: (tekening, breedte, diepte, hoogte in cellen)
DING=dict(
 bes=(lambda:s10.kraam10(ROOD,'bes'),3,2,4),drank=(lambda:s10.kraam10(BLW,'drank'),3,2,4),deken=(lambda:s10.kraam10(OKER,'deken',48,'punt'),3,2,4),steen=(lambda:s10.kraam10(TURK,'steen'),3,2,4),
 parasol=(lambda:terras2('kruk',ROOD),3,2,3),parasolb=(lambda:terras2('kruk',BLW),3,2,3),bank=(s10.zitbank,2,1,2),was=(s10.was,5,1,3),tuin=(s9.bessentuin,5,4,4),
 vaten=(spullen.vaten,2,1,3),kratten=(s10.kratten10,2,1,2),bak=(s10.bak10,2,1,2),bakr=(lambda:s10.bak10(s10.B3),2,1,2),pot=(spullen.bloempot,1,1,1),kar=(s10.kar10,3,2,3))
# per landschap: aan het plein, tegen een huis, bij een huis
THEMA=dict(strand=(('bes','drank','parasol','bank','parasolb'),('vaten','kratten','pot'),('was','was')),groen=(('bes','bank','drank','bank'),('kratten','pot','vaten','bak'),('tuin','was','tuin')),
 woestijn=(('deken','bes','steen'),('vaten','kratten','pot'),('was','kar')),nevel=(('bes','bank','deken'),('kratten','vaten','pot'),('tuin','was','kar')),jungle=(('bes','bank'),('vaten','kratten'),('tuin','was')),
 puna=(('deken','bank','bes'),('kratten','vaten','pot'),('was','kar')),stad=(('bes','parasol','bank','drank','bank','parasolb'),('bak','bakr','pot','vaten'),('was',)),
 lava=(('bank',),('vaten','kratten'),('was',)),sober=((),('vaten',),('was',)),krap=(('bes','bank'),('kratten','vaten'),('was','was')),herfst=(('bes','bank','bank'),('kratten','pot','vaten'),('tuin','was','tuin')),sneeuw=(('deken','bank'),('vaten','kratten'),()))
def aankleden(k,thema,pad,start,midden,huizen,verb=None,max_=99):
    """huizen: [(deur_x, onderste rij, linkerkant, breedte)]; midden: het punt waar de kramen omheen staan"""
    plein,tegen,bij=THEMA[thema]; H,W=k.H,k.W; verb=pad|(verb if verb is not None else False); klaar=[]; basis=set(k.bereik(start))
    moet=[c for c in [(a,b+1) for a,b in k.deuren]+list(getattr(k,'houd',[])) if c in basis]
    def zet(n,x,y,rug=True):
        f,w,d,h=DING[n]; v=leeg(k,verb); hh=min(h,d+1 if rug else h)
        if x<1 or x+w>=W or y-h<1 or y+1>=H or not v[y-hh+1:y+1,x:x+w].all() or k.wand[y-h+1:y+1,x:x+w].any(): return False
        oud=k.dicht.copy(); k.dicht[y-d+1:y+1,x:x+w]=True; z=set(k.bereik(start))
        weg_=len(basis)-len(z)
        if any(c not in z for c in moet) or weg_>w*d+sum(DING[q][1]*DING[q][2] for q,_,_ in klaar)+3: k.dicht=oud; return False
        k.dicht=oud; k.zetob(_o(n,f),x,y,'gebouw' if h>2 and not n.startswith('parasol') else 'rond',(w,d)); klaar.append((n,x,y)); return True
    def ver(x,y,n,r): return all(abs(x-a)+abs(y-b)>(r if m!=n else r*2) for m,a,b in klaar)
    mx,my=midden; T=0
    for n in plein:                                             # voorkant aan de weg, dicht bij het midden
        w=DING[n][1]; c=sorted((abs(x+w/2-mx)+1.4*abs(y-my),x,y) for y in range(4,H-2) for x in range(2,W-w-1) if pad[y+1,x:x+w].all() and abs(x-mx)+abs(y-my)<17)
        for _,x,y in c:
            if ver(x,y,n,5) and not (k.bezet[y-DING[n][3]+1:y+1,x-1]|k.bezet[y-DING[n][3]+1:y+1,x+w]).any() and zet(n,x,y): break      # ruimte ernaast: niet tussen twee gevels geperst
    i=0
    for a,Y,X,w in huizen:                                      # tegen de zijkant van het huis, om en om links en rechts
        for kant in ((1,-1) if i%2 else (-1,1)):
            n=tegen[i%len(tegen)]; b=DING[n][1]
            if zet(n,X+w if kant>0 else X-b,Y) or zet(n,X+w+1 if kant>0 else X-b-1,Y): break
        i+=1
    for j,n in enumerate(bij):
        w,h=DING[n][1],DING[n][3]; c=sorted((min(abs(x+w/2-a)+1.3*abs(y-Y) for a,Y,_,_ in huizen),x,y) for y in range(5,H-3) for x in range(2,W-w-1)) if huizen else []
        for q,x,y in c:
            if q>11: break
            if ver(x,y,n,6) and zet(n,x,y,False): break
    return klaar
