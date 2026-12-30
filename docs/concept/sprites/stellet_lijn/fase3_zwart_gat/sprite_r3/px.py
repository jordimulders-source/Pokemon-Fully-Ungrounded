# Meetgereedschap (px.py-methode): per spritepixel het eigen 2x2-blok van het natieve model (via de r1-keten: 2x-reductie
# fase 00 + geschrapte rijen/kolommen). Geeft per pixel: aandeel per kleurgroep (Z,A,N,O,W) en gemiddelde helderheid per groep.
import numpy as np
R1='../sprite_r1/'
G=np.load(R1+'groep.npy'); N=np.load(R1+'natief_v.npy'); PAL=np.load(R1+'natief_pal.npy'); LUM=PAL@np.array([.299,.587,.114])
o=np.load(R1+'halfg_00.npy'); ys,xs=np.where(o!='.'); Y0,X0=ys.min(),xs.min(); H=ys.max()-Y0+1; W=xs.max()-X0+1
txt=open(R1+'schrap_00.txt').read().split('\n')
rows=eval(txt[1].split(' ',1)[1]); cols=eval(txt[2].split(' ',1)[1])
kr=[r for r in range(H) if r not in rows]; kc=[c for c in range(W) if c not in cols]
y0=63-len(kr); x0=(64-len(kc))//2
def blok(y,x):
    """natieve (Y,X) linksboven van het 2x2-blok van spritepixel (y,x), of None"""
    r=y-y0; c=x-x0
    if not(0<=r<len(kr) and 0<=c<len(kc)): return None
    return 2*(Y0+kr[r]),2*(X0+kc[c])
def meet(y,x,rand=0):
    b=blok(y,x)
    if b is None: return {}
    Y,X=b; g=G[Y-rand:Y+2+rand,X-rand:X+2+rand]; n=N[Y-rand:Y+2+rand,X-rand:X+2+rand]
    tot=g.size; out={}
    for k in 'ZANOW.':
        m=g==k
        if m.any(): out[k]=(m.sum()/tot, float(LUM[n[m]].mean()) if k!='.' else 0)
    return out
if __name__=='__main__':
    import sys
    y,x=int(sys.argv[1]),int(sys.argv[2]); print(blok(y,x),meet(y,x))
