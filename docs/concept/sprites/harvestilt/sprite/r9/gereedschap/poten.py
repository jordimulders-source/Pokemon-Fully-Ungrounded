# r9/poten_12x.png: onderpoten (rij 33-63) r9 | r8 | model op 12x, zelfde afbeelding model->sprite
import numpy as np, sys, os
from PIL import Image, ImageDraw
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from basis import *
A=np.asarray(Image.open(os.path.join(D,'../../model/model.png')).convert('RGB'))
PAL=np.array(np.load(os.path.join(D,'../r3/palet.npy')),'uint8')
def rgb(I): c=PAL[I].copy(); c[I==0]=255; return c
Z=12; Y0=33; H=64-Y0
mod=np.full((H*Z,64*Z,3),255,'uint8')
for j in range(H*Z):
    for i in range(64*Z):
        px,py=s2m((i+.5)/Z-.5,Y0+(j+.5)/Z-.5); px,py=int(px),int(py)
        if 0<=px<1024 and 0<=py<1024: mod[j,i]=A[py,px]
def up(I): return rgb(I[Y0:]).repeat(Z,0).repeat(Z,1)
v=Image.new('RGB',(64*Z,3*(H*Z+20)),(255,255,255)); d=ImageDraw.Draw(v)
for k,(n,p) in enumerate((('r9',up(np.load(os.path.join(D,'sprite_idx.npy')))),('r8',up(np.load(os.path.join(D,'r8_idx.npy')))),('model',mod))):
    v.paste(Image.fromarray(p),(0,k*(H*Z+20)+18)); d.text((4,k*(H*Z+20)+3),n+' (rij %d-63, 12x)'%Y0,fill=(0,0,0))
v.save(os.path.join(D,'poten_12x.png'))
