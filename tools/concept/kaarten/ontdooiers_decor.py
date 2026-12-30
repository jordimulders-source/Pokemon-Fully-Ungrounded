"""IJspegels voor gymzaal De Ontdooiers (ontdooiers.py). Alles wat staat is een volume: zie ontdooiers_volume.py."""
from gyms import *
IJ=hx('ffffff','d8f4ff','a8dcf4','78b8e4','304c88')
def ijspegels(w,seed=0):
    """rij ijspegels aan de bovenbalk van een wand"""
    c=C(w,9); r=random.Random(seed); x=0
    while x<w-1:
        n=r.choice((3,5,8,4,6))
        for j in range(n): c.p(x,j,IJ[0] if j<n-2 else IJ[1]); j<n-2 and c.p(x+1,j,IJ[2])
        x+=r.choice((3,4,4,5))
    return c
