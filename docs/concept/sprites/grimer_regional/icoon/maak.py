"""Party-icoon regionale Grimer (drol op het hoofd), route 1: graphics/pokemon/grimer/icon.png (pal2) omkleuren naar pal5
+ drolletje als onderdeel uit onze front (exacte 2x-reductie met regels) op de kop. python3 maak.py ronde"""
import sys; sys.path.insert(0,'/home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites/icoon_proefrit'); import route1 as R
from PIL import Image
from collections import Counter
r=sys.argv[1] if len(sys.argv)>1 else 'r1'
D='/home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites/grimer_regional/icoon/'
def kleur(x,y,v):
    # front: 8 (146,98,54) en 7 (178,128,78) -> 6 (8 ligt even ver van 6 als van 14: warm blijft warm);
    # schaduwlagen 9/a -> 14; oogwit 3, oogschaduw 5 -> 2 (front (172,180,189)); mondbinnenkant 2 -> 2
    if r=='r1': return {12:6,11:14,14:14,3:3,5:2,2:2,15:15}[v]
    # r2a: b (de grote middentoon van het origineel) ook 6: met b->14 werd het onderlijf grijs, de front is daar bruin (8/7 = 707 px tegen 240 px 9/a)
    # r2b: c -> 7 (lichte bovenkant), b -> 6
    if r=='r3x': return {12:6,11:14,14:15,3:3,5:2,2:2,15:15}[v]   # proef: c 6 / b 14 / e 15 (donkerder, maar grijs onderlijf)
    if r=='r2b' or r>='r3': return {12:7,11:6,14:14,3:3,5:2,2:2,15:15}[v]   # r3 (Jordi: "ze missen schaduw"): c 7 / b 6 / e 14 in dezelfde volgorde
    return {12:6,11:6,14:14,3:3,5:2,2:2,15:15}[v]
# --- drol: front rijen 6-16, kolommen 24-33, exacte 2x-reductie (offset kolom 1): omlijning (b) wint bij >=2 van 4, anders meerderheid
fr=Image.open(R.RT+'docs/concept/sprites/grimer_regional/af/grimer_regional.png')
A=[[fr.getpixel((x,y)) for x in range(24,34)] for y in range(6,17)]
red=[]
for y in range(0,11,2):
    rij=[]
    for x in range(-1,10,2):
        cel=[A[j][i] if 0<=j<11 and 0<=i<10 else 0 for j in (y,y+1) for i in (x,x+1)]
        if sum(v==11 for v in cel)>=2: rij.append(11)
        elif cel.count(0)>=3: rij.append(0)
        else: rij.append(Counter(v for v in cel if v).most_common(1)[0][0])
    red.append(rij)
FK={11:15,6:7,7:6,8:6,9:14,10:14}   # front -> pal5: licht 6->7, 7/8->6, 9->14, a (88,54,26)->14 (dichtst is 15 = omlijning; als vulling 14)
def drol(dy):
    d={}
    for j,rij in enumerate(red):
        for i,v in enumerate(rij):
            if v: d[(13+i,7+j+dy)]=FK[v]        # kolom 0 -> x13, onderste rij -> y12 (bovenste kopomlijning)
    d[(13,12+dy)]=15; d[(18,12+dy)]=15          # kopomlijning links/rechts van de drolvoet blijft
    return d
print('drol 2x:'); [print(' '+''.join('.' if v==0 else '%x'%v for v in rij)) for rij in red]
f1=drol(0); f2=drol(1)                          # frame 2: kop staat 1 px lager
R.bouw('graphics/pokemon/grimer/icon.png','docs/concept/sprites/grimer_regional/af/grimer_regional.png',5,kleur,D+r,f1_extra=f1,f2_extra=f2,orig_pal=2)
