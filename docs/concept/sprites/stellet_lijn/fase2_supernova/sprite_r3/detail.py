# hulpje: r2 | r3 | model voor een uitsnede (x0 y0 x1 y1) op K x. python3 detail.py naam x0 y0 x1 y1
import sys, numpy as np; from PIL import Image; from geo import s2m
n,x0,y0,x1,y1=sys.argv[1],*map(int,sys.argv[2:6]); K=16; W,H=x1-x0+1,y1-y0+1
def rgb(f):
    p=Image.open(f); a=np.array(p); c=np.array(p.convert('RGB')); c[a==0]=255; return Image.fromarray(c[y0:y1+1,x0:x1+1]).resize((W*K,H*K),Image.NEAREST)
m=Image.open('../model/model.png').convert('RGB'); a0,b0=s2m(y0,x0); a1,b1=s2m(y1+1,x1+1)
mm=m.crop((int(round(b0)),int(round(a0)),int(round(b1)),int(round(a1)))).resize((W*K,H*K),Image.LANCZOS)
o=Image.new('RGB',(3*W*K+20,H*K),'white'); o.paste(rgb('../sprite_r2/sprite_r2.png'),(0,0)); o.paste(rgb('sprite_r3.png'),(W*K+10,0)); o.paste(mm,(2*W*K+20,0)); o.save('zoom/detail_%s.png'%n)
