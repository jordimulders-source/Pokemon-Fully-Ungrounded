"""Knipt de spelbeelden van het binnenlopen (60/s) tot wat vóór en na het sfeerbeeld komt (30/s)."""
import numpy as np
def knip(p):
    F=np.load(p); h=F.reshape(len(F),-1).mean(1); z=int(np.argmax(h<5)); a=z-1
    while h[a]<h[z-60]*.97: a-=1                    # laatste beeld vóór het donker worden
    n=len(F); return [f for f in F[max(0,a-75):a+1:2]],[f for f in F[n-70:n:2]]
