# Afbeelding natief (r,c) -> sprite (y,x) voor de gekozen reductie (2x-fase oy=1, ox=0; geschrapte rijen/kolommen).
import numpy as np
OY,OX=1,0
ROWS=[3, 6, 28, 38, 41, 44, 50]; COLS=[16, 19, 22, 25, 28, 45]
_o=np.load('half_10.npy'); _ys,_xs=np.where(_o>=0); Y0,X0=_ys.min(),_xs.min()
H=_ys.max()-Y0+1-len(ROWS); W=_xs.max()-X0+1-len(COLS); TOP=64-H; LEFT=(64-W)//2
def _m(v,weg):
    return v-sum(1 for w in weg if w<v)-(0)  # een geschrapte rij valt samen met de rij erboven/links (v-1 na verschuiving)
def n2s(r,c):
    j=(r+OY)//2-Y0; i=(c+OX)//2-X0
    return TOP+_m(j,ROWS)-(1 if j in ROWS else 0)*0, LEFT+_m(i,COLS)
def s2n(y,x):
    # sprite -> lijst van natieve cellen (2x2-blok)
    j=y-TOP; i=x-LEFT
    for w in sorted(ROWS):
        if w<=j: j+=1
    for w in sorted(COLS):
        if w<=i: i+=1
    j+=Y0; i+=X0
    return [(2*j-OY+a,2*i-OX+b) for a in (0,1) for b in (0,1)]
