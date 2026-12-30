# hulpje: 1x/2x/3x op licht en donker + model klein. Gebruik: python3 klein.py in.png uit.png
import sys, numpy as np; from PIL import Image
im=Image.open(sys.argv[1]).convert('RGBA'); a=np.array(Image.open(sys.argv[1])); d=np.array(im); d[a==0,3]=0; im=Image.fromarray(d)
m=Image.open('../model/model.png').convert('RGB').resize((192,192),Image.LANCZOS)
W=Image.new('RGB',(64*6+192*2+60,200),(255,255,255)); x=0
for bg in ((240,240,236),(40,40,56)):
    for s in (1,2):
        b=Image.new('RGBA',(64,64),bg+(255,)); b.alpha_composite(im); W.paste(b.convert('RGB').resize((64*s,64*s),Image.NEAREST),(x,0)); x+=64*s+10
b=Image.new('RGBA',(64,64),(240,240,236,255)); b.alpha_composite(im); W.paste(b.convert('RGB').resize((192,192),Image.NEAREST),(x,0)); x+=202
W.paste(m,(x,0)); W.save(sys.argv[2])
