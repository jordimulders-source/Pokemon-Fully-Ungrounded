# vel.png: A | B | C | r3 | model (8x, zelfde schaal: model via de afbeelding naar spriteruimte), daaronder 1x en 2x.
import numpy as np, sys, os
from PIL import Image, ImageDraw
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from basis import *
A=np.asarray(Image.open(os.path.join(D,'../../model/model.png')).convert('RGB'))
PAL=np.array(np.load(os.path.join(D,'../r3/palet.npy')),'uint8')
def rgb(I): c=PAL[I].copy(); c[I==0]=255; return c
Z=8
mod=np.full((64*Z,64*Z,3),255,'uint8')
for j in range(64*Z):
    for i in range(64*Z):
        px,py=s2m((i+.5)/Z-.5,(j+.5)/Z-.5); px,py=int(px),int(py)
        if 0<=px<1024 and 0<=py<1024: mod[j,i]=A[py,px]
namen=['A','B','C','r3']
Is=[np.load(os.path.join(D,'sprite_%s_idx.npy'%v)) for v in 'ABC']+[np.load(os.path.join(D,'r3_idx.npy'))]
delen=[rgb(I).repeat(Z,0).repeat(Z,1) for I in Is]+[mod]
W=5*512+4*16; v=Image.new('RGB',(W,512+40+150),(255,255,255)); d=ImageDraw.Draw(v)
for k,p in enumerate(delen):
    v.paste(Image.fromarray(p),(k*528,30)); d.text((k*528+4,8),(namen+['model'])[k],fill=(0,0,0))
for k,I in enumerate(Is):
    for b,bg in enumerate([(232,232,224),(40,40,56)]):
        t=np.array(rgb(I)); t[I==0]=bg; im=Image.fromarray(t)
        x=k*528+b*260; v.paste(Image.new('RGB',(250,140),bg),(x,550)); v.paste(im,(x+6,588)); v.paste(im.resize((128,128),Image.NEAREST),(x+100,556))
v.save(os.path.join(D,'vel.png'))
