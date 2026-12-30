# Handjes r2: per spritepixel het 2x2-blok van het natieve model (via kaart.s2n) opnieuw beslissen met regels die de
# lussen en gaten van het model houden: >=2 achtergrondcellen -> gat (achtergrond); >=2 lijncellen (#,0,3) -> lijn;
# anders meest voorkomende bruintint van het blok (gelijk: lichtste, licht linksboven). Alleen in de handjeszone.
import numpy as np
from kaart import s2n
from palet import L2I
N=np.load('natief.npy')
LIJN={8,0,23}
def beslis(y,x):   # y in geschoven spritecoordinaten
    cel=[N[r,c] if 0<=r<N.shape[0] and 0<=c<N.shape[1] else -1 for r,c in s2n(y+9,x)]
    nb=sum(v<0 for v in cel); nl=sum(v in LIJN for v in cel)
    if nb>=2: return 0
    if nl>=2: return 1
    rest=[v for v in cel if v>=0 and v not in LIJN]
    idx=[L2I[v] for v in rest]
    from palet import PAL
    return max(set(idx),key=lambda i:(idx.count(i),sum(PAL[i])))
