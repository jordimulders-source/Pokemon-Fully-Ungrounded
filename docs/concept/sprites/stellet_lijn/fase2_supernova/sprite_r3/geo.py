# geometrie: model <-> sprite (zelfde cellen als verklein.py 0 0). Import: from geo import m2s, s2m, S
import numpy as np
G=np.load('mgrp.npy'); M=G!='.'; ys,xs=np.where(M); X0,X1,Y0,Y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
S=(X1-X0)/54.0; NH=int(np.ceil((Y1-Y0)/S)); OX=X0; OY=Y1-NH*S; SX0,SY0=5,62-NH+1
def m2s(my,mx): return SY0+(my-OY)/S, SX0+(mx-OX)/S          # continu; pixel (j,i) heeft midden j+.5,i+.5
def s2m(sy,sx): return OY+(sy-SY0)*S, OX+(sx-SX0)*S
BOL=(553.4,503.6,182.5)   # middelpunt (y,x) en straal (midden van de zwarte lijn) in modelpx, cirkelfit op de linker-/onderrand
