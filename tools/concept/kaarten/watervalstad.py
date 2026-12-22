"""Eén plattegrond (Watervalstad), twee stijlen: emerald() met Emerald-tegels, eigen() in de eigen Sielo-stijl."""
import numpy as np
W,H=46,50
def _c(tab): 
    o=[]
    for n,v in tab: o+=[v]*n
    return o[:W]
B3=_c(((6,19),(5,16),(5,13),(14,10),(8,12),(8,15)))
B2=_c(((5,31),(5,28),(5,24),(16,20),(4,23),(4,27),(7,30)))
B1=_c(((4,44),(5,41),(5,36),(18,31),(4,35),(4,39),(6,47)))
def lev(b): return np.array([[y<=b[x] for x in range(W)] for y in range(H)])
M=[lev(B1),lev(B2),lev(B3)]          # incl. wand van 2 hoog
def rects(*rs):
    m=np.zeros((H,W),bool)
    for x0,y0,x1,y1 in rs: m[y0:y1+1,x0:x1+1]=True
    return m
def wallcells():
    w=np.zeros((H,W),bool)
    for b in (B1,B2,B3):
        for x in range(W):
            for y in (b[x]-1,b[x]):
                if y<H: w[y,x]=True
    return w
WALL=wallcells()
WATER=rects((21,0,24,8),(19,11,26,18),(20,13,25,18),(17,21,28,29),(14,32,31,36),(12,37,31,49))
FALL=rects((21,9,24,10),(20,19,25,20),(18,30,27,31))
STAIRS=[(12,12),(7,27),(5,40),(36,26),(36,38)]
BRIDGES=[(17,14,28),(15,25,30)]
PATH=rects((12,5,13,11),(3,5,13,6),(12,14,16,15),(14,14,15,18),(8,19,14,20),(10,19,11,24),(6,23,11,24),(5,25,8,26),(0,26,4,27),
 (7,29,8,38),(0,37,8,38),(7,29,13,30),(14,25,15,29),(5,38,6,39),(5,42,6,49),(5,48,11,49),
 (29,14,30,18),(29,18,37,19),(36,18,37,25),(36,21,45,22),(36,28,37,37),(29,25,30,29),(29,29,37,30),(36,36,45,37),(40,36,41,45),(36,40,37,49),(32,45,37,46),(40,43,45,44),(0,48,6,49),(7,47,11,49))&~WALL&~WATER
# soort, x, onderste rij, breedte
HUIZEN=[('gym',3,4,6),('a',0,25,5),('b',5,22,4),('c',10,18,4),('d',31,17,5),('a',40,20,5),('pc',2,36,5),('b',10,28,4),('d',31,28,4),('mart',38,35,5),('c',42,42,4),('a',0,47,5),('d',7,46,4),('b',32,44,4)]
EILAND=(19,40,24,44)
def zijwand():
    m=np.zeros((H,W),bool)
    for k in M:
        for x in range(W):
            for y in range(H):
                if k[y,x] and any(0<=x+d<W and y+e<H and not k[y+e,x+d] for d in (-2,-1,1,2) for e in (0,1,2,3)): m[y,x]=True
    return m
def bezet():
    m=PATH|WATER|WALL|FALL|zijwand()
    for _,x,y,w in HUIZEN: m[y-4:y+1,x:x+w]=True
    for x,y in STAIRS: m[max(0,y-1):y+3,x:x+2]=True
    for a,y,b in BRIDGES: m[y:y+2,a-1:b+2]=True
    return m

def niveau(x,y): return sum(bool(k[y,x]) for k in M)
def controle():
    """alle deuren bereikbaar over loopbare cellen, niveauwissel alleen via trap?"""
    trap={(x+i,y+j) for x,y in STAIRS for i in (0,1) for j in (0,1)}; brug={(x,y+j) for a,y,b in BRIDGES for x in range(a,b+1) for j in (0,1)}
    dicht=(WALL|WATER|FALL).copy()
    for _,x,y,w in HUIZEN: dicht[y-3:y+1,x:x+w]=True
    ok=lambda p:0<=p[0]<W and 0<=p[1]<H and (p in trap or p in brug or not dicht[p[1],p[0]])
    st=[(5,48)]; zien=set(st)
    while st:
        x,y=st.pop()
        for q in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if q in zien or not ok(q): continue
            if not ({(x,y),q}&trap) and niveau(x,y)!=niveau(*q): continue
            if q in trap and (x,y) not in trap and q[1]==y: continue   # trap niet van opzij
            zien.add(q); st.append(q)
    return {(k,x,y):any((x+i,y+1) in zien for i in range(w)) for k,x,y,w in HUIZEN}
if __name__=='__main__': print(controle())
