"""Party-icoon regionale Muk (drol op het hoofd), route 1: graphics/pokemon/muk/icon.png (pal2) omkleuren naar pal5
+ drolletje als onderdeel uit onze front (rijen/kolommen schrappen, factor ~1/3 gelijk in x en y) op de kop. python3 maak.py ronde"""
import sys; sys.path.insert(0,'/home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites/icoon_proefrit'); import route1 as R
from PIL import Image
r=sys.argv[1] if len(sys.argv)>1 else 'r1a'
D='/home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites/muk_regional/icoon/'
def kleur(x,y,v):
    # c (licht, kop/arm) -> 6; b (middentoon) -> 14 (a: front 9 (116,74,38) ligt het dichtst bij 14) of 6 (b);
    # e -> 14; oogwit 3; oogschaduw 5 -> 2; 4 (blauw accent) -> 14; mond 1/2 -> 1/2
    b=14 if r.endswith('a') else 6
    if r=='r3x': return {12:6,11:14,14:15,4:15,3:3,5:2,2:2,1:1,15:15}[v]   # proef: c 6 / b 14 / e 15
    if r>='r3': return {12:7,11:6,14:14,4:14,3:3,5:2,2:2,1:1,15:15}[v]   # r3: c 7 / b 6 / e+4 14
    return {12:6,11:b,14:14,4:14,3:3,5:2,2:2,1:1,15:15}[v]
fr=Image.open(R.RT+'docs/concept/sprites/muk_regional/af/muk_regional.png')
A=[[fr.getpixel((x,y)) for x in range(13,31)] for y in range(10,22)]
ROWS=[1,3,5,6,9,10] if r<'r2' else [1,3,4,6,8,10]; COLS=[0,3,6,9,12,15]   # elke 3e kolom (factor 1/3 in x en y); r2: rijen 4 en 8 (met de lichte bovenkant van elke laag, zoals de front)
red=[[A[y][x] for x in COLS] for y in ROWS]
FK={11:15,6:7,7:6,8:6,9:14,10:14}
def drol(dy):
    d={}
    for j,rij in enumerate(red):
        for i,v in enumerate(rij):
            if v: d[(8+i,8+j+dy)]=FK[v]            # kolom 0 -> x8, onderste rij -> y13 (bovenste kopomlijning)
    # omlijning sluiten waar het schrappen een gat liet (log in NOTITIES)
    fix=[(12,9),(9,10),(13,10)] if r<'r2' else [(12,9),(9,10),(9,11),(13,11),(8,12),(13,12)]
    for p in fix: d[(p[0],p[1]+dy)]=15
    return d
print('drol geschrapt:'); [print(' '+''.join('.' if v==0 else '%x'%v for v in rij)) for rij in red]
R.bouw('graphics/pokemon/muk/icon.png','docs/concept/sprites/muk_regional/af/muk_regional.png',5,kleur,D+r,f1_extra=drol(0),f2_extra=drol(1),orig_pal=2)
