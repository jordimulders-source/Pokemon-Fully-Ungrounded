# r5/vel.png: r5 | r4A | model (8x, model via de afbeelding naar spriteruimte), daaronder r5 1x/2x op licht en donker.
import numpy as np, sys, os
from PIL import Image, ImageDraw
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from basis import *
A=np.asarray(Image.open(os.path.join(D,'../../model/model.png')).convert('RGB'))
PAL=np.array(np.load(os.path.join(D,'../r3/palet.npy')),'uint8')
def rgb(I): c=PAL[I].copy(); c[I==0]=255; return c
Z=8; mod=np.full((512,512,3),255,'uint8')
for j in range(512):
    for i in range(512):
        px,py=s2m((i+.5)/Z-.5,(j+.5)/Z-.5); px,py=int(px),int(py)
        if 0<=px<1024 and 0<=py<1024: mod[j,i]=A[py,px]
I5=np.load(os.path.join(D,'sprite_A_idx.npy')); I4=np.load(os.path.join(D,'../r4/sprite_A_idx.npy'))
v=Image.new('RGB',(3*528,512+30+150),(255,255,255)); d=ImageDraw.Draw(v)
for k,(n,p) in enumerate((('r5',rgb(I5).repeat(Z,0).repeat(Z,1)),('r4 A',rgb(I4).repeat(Z,0).repeat(Z,1)),('model',mod))):
    v.paste(Image.fromarray(p),(k*528,24)); d.text((k*528+4,6),n,fill=(0,0,0))
for b,bg in enumerate([(232,232,224),(40,40,56)]):
    t=rgb(I5); t[I5==0]=bg; im=Image.fromarray(t); x=b*260
    v.paste(Image.new('RGB',(250,140),bg),(x,545)); v.paste(im,(x+6,583)); v.paste(im.resize((128,128),Image.NEAREST),(x+100,551))
v.save(os.path.join(D,'vel.png'))
