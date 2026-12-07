# Gedeelde afbeelding model <-> sprite (zelfde uniforme schaal als r3).
import numpy as np, os
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s,sy,ex0,ex1,ey0,ey1,x0,y0,yoff,BOOST=np.load(os.path.join(D,'afbeelding.npy')); x0,y0,yoff=int(x0),int(y0),int(yoff)
def n2s(xn,yn): return ((xn-1)/2-x0)*s, ((yn-1)/2-y0)*sy+yoff
def s2n(X,Y): return 2*(X/s+x0)+1, 2*((Y-yoff)/sy+y0)+1
def n2m(xn,yn): return 4.1+(xn+0.5)*5.12, 4.1+(yn+0.5)*5.12
def m2n(px,py): return (px-4.1)/5.12-0.5, (py-4.1)/5.12-0.5
def s2m(X,Y): return n2m(*s2n(X,Y))
def m2s(px,py): return n2s(*m2n(px,py))
