# Nabije vleugel: oude korte aderstreepjes (W3 binnenin) weg -> buurvlak (W1/W2); drie lange aders uit het model
# (vel vl_m: model op 30x met spriteraster), uitwaaierend vanaf de vleugelvoet.
import numpy as np
from onder import W1,W2,ZW
A=np.load('stapC.npy'); G=np.load('../r3/groepen.npy'); W3=2
def rand(y,x): return any(A[y+dy,x+dx] in (0,ZW) for dy in(-1,0,1) for dx in(-1,0,1))
V=[(y,x) for y,x in zip(*np.where(G=='V')) if y<=27]
for it in range(3):
    for y,x in V:
        if A[y,x]==W3 and not rand(y,x):
            nb=[A[y+dy,x+dx] for dy in(-1,0,1) for dx in(-1,0,1) if A[y+dy,x+dx] in (W1,W2)]
            if nb: A[y,x]=max(set(nb),key=nb.count)
def lijn(x0,y0,x1,y1):
    n=max(abs(x1-x0),abs(y1-y0))
    return [(round(y0+(y1-y0)*t/n),round(x0+(x1-x0)*t/n)) for t in range(n+1)]
ADERS=[(28,21,37,13),(28,23,44,22),(29,26,41,25)]
for a in ADERS:
    for y,x in lijn(*a):
        if G[y,x]=='V' and A[y,x] in (W1,W2): A[y,x]=W3
np.save('stapD.npy',A)
