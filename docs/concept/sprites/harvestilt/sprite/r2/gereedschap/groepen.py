# Materiaalgroep per modellabel, afgeleid uit de RGB (zodat een nieuwe clustering geen handwerk vraagt).
# L lijn (bijna zwart / donkerste bruin), K antraciet (verre poot onder, mond), R rood, D bordeaux (verre poten),
# C crème (kaak, knieën, oogwit, oogring), B aarde (bruin).
import numpy as np
def groep(c):
    r,g,b=[int(v) for v in c]; lum=.299*r+.587*g+.114*b; mx,mn=max(c),min(c)
    if lum<40 and not (r>2.5*g and r>60): return 'L'
    if mx-mn<14 and lum<80: return 'K'
    if r>1.6*g and r>=110: return 'R'
    if r>1.6*g: return 'D'
    if lum>=115: return 'C'
    return 'B'
def groepen(pal): return {k:groep(c) for k,c in enumerate(pal)}
if __name__=='__main__':
    pal=np.load('natief_pal.npy')
    for k,c in enumerate(pal): print(k,tuple(int(v) for v in c),groep(c))
