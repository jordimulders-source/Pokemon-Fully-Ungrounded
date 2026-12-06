# Close-up 12x van de kop (sprite x 14-49, y 8-31) naast hetzelfde stuk model in spriteruimte (met raster).
import numpy as np, sys, os
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from basis import *
A=np.asarray(Image.open(os.path.join(D,'../../model/model.png')).convert('RGB'))
PAL=np.array(np.load(os.path.join(D,'../r3/palet.npy')),'uint8')
Z=12; X0,Y0,W,H=14,8,36,23
def model():
    can=np.full((H*Z,W*Z,3),255,'uint8')
    for j in range(H*Z):
        for i in range(W*Z):
            px,py=s2m(X0+(i+.5)/Z-.5,Y0+(j+.5)/Z-.5); can[j,i]=A[int(py),int(px)]
    return can
def sprite(I):
    rgb=PAL[I]; rgb[I==0]=255; c=rgb[Y0:Y0+H,X0:X0+W].repeat(Z,0).repeat(Z,1); return c.copy()
def raster(c):
    c=c.astype(float)
    c[:,::Z]*=0.85; c[::Z,:]*=0.85; return c.astype('uint8')
vars_=sys.argv[1:] or ['A']
delen=[raster(sprite(np.load(os.path.join(D,'sprite_%s_idx.npy'%v)))) for v in vars_]+[raster(sprite(np.load(os.path.join(D,'../r4/sprite_A_idx.npy')))),raster(model())]
gap=np.full((H*Z,12,3),255,'uint8'); rij=[]
for d in delen: rij+= [d,gap]
Image.fromarray(np.hstack(rij[:-1])).save(os.path.join(D,'kop_12x.png'))
