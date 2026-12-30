# B: linker voelspriet (r3-groep W) in de tinten van de rechter spriet/kop; vorm gelijk.
# W2 -> H1 (basis), W1 -> H0 (alleen waar het model het lichtst is), W3 -> H3 (selout/aders), H2 als sikkel naast de
# zwarte schaduwrand rechts; zwart blijft zwart.
import numpy as np
from onder import H0,H1,H2,H3,W1,W2,ZW,PAL
A=np.load('stapD.npy'); G=np.load('../r3/groepen.npy'); W3=2
M={W2:H1,W1:H0,W3:H3,7:H1}
for y,x in zip(*np.where(G=='W')):
    if A[y,x] in M: A[y,x]=M[A[y,x]]
for y,x in zip(*np.where(G=='W')):
    if A[y,x] in (H0,H1) and (A[y,x+1]==ZW or A[y+1,x]==ZW): A[y,x]=H2
np.save('stapE.npy',A)
print('A-gat:',A[34,25],A[35,25],' echt gat (36,38),(37,38):',A[36,38],A[37,38])
