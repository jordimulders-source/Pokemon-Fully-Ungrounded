# meting: per spritepixel de mediaan-RGB en -helderheid van het model (binnenste 70% van de cel) en de dichtstbijzijnde paletindex.
# Uit: meet.npz (L = helderheid, C = rgb, N = dichtstbijzijnde index, W = aandeel wit/achtergrond). python3 meet.py [sprite.png]
import sys, numpy as np; from PIL import Image
# geometrie = ../sprite_r3/geo.py (constanten daaruit, zodat mgrp.npy niet nodig is)
S=(968-112)/54.0; OX=112; OY=856-45*S; SX0,SY0=5,18
def s2m(sy,sx): return OY+(sy-SY0)*S, OX+(sx-SX0)*S
spr=sys.argv[1] if len(sys.argv)>1 else '../sprite_r3/sprite_r3.png'
m=np.asarray(Image.open('../model/model.png').convert('RGB')).astype(float)
p=Image.open(spr); pal=np.array(p.getpalette()[:48]).reshape(16,3).astype(float)
L=np.zeros((64,64)); C=np.zeros((64,64,3)); N=np.zeros((64,64),int); W=np.zeros((64,64))
for y in range(64):
  for x in range(64):
    ya,xa=s2m(y+.15,x+.15); yb,xb=s2m(y+.85,x+.85)
    blk=m[int(round(ya)):int(round(yb)),int(round(xa)):int(round(xb))].reshape(-1,3)
    if len(blk)==0: continue
    wit=blk.min(1)>=225; W[y,x]=wit.mean()
    b=blk[~wit] if (~wit).any() else blk
    c=np.median(b,0); C[y,x]=c; L[y,x]=c@[.299,.587,.114]
    N[y,x]=np.argmin(((pal[1:15]-c)**2).sum(1))+1
np.savez('meet.npz',L=L,C=C,N=N,W=W)
