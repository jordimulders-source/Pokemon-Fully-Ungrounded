# model met spriteraster naast de sprite. python3 zoom.py uit.png x0 y0 x1 y1 [sprite.png ...]
import sys, numpy as np; from PIL import Image, ImageDraw
S=(968-112)/54.0; OX=112; OY=856-45*S; SX0,SY0=5,18
def s2m(sy,sx): return OY+(sy-SY0)*S, OX+(sx-SX0)*S
uit=sys.argv[1]; x0,y0,x1,y1=map(int,sys.argv[2:6]); sprs=sys.argv[6:] or ['../sprite_r3/sprite_r3.png']
K=24; W,H=x1-x0+1,y1-y0+1
m=Image.open('../model/model.png').convert('RGB')
a0,b0=s2m(y0,x0); a1,b1=s2m(y1+1,x1+1)
panes=[m.crop((int(round(b0)),int(round(a0)),int(round(b1)),int(round(a1)))).resize((W*K,H*K),Image.LANCZOS)]
for spr in sprs:
    p=Image.open(spr); a=np.array(p); s=np.array(p.convert('RGB')); s[a==0]=[235,235,235]
    panes.append(Image.fromarray(s[y0:y1+1,x0:x1+1]).resize((W*K,H*K),Image.NEAREST))
out=Image.new('RGB',(len(panes)*(W*K+10),H*K+14),'white')
d=ImageDraw.Draw(out)
for n,pn in enumerate(panes):
    ox=n*(W*K+10); out.paste(pn,(ox,14))
    for i in range(W+1): d.line([(ox+i*K,14),(ox+i*K,14+H*K)],fill=(0,200,0))
    for j in range(H+1): d.line([(ox,14+j*K),(ox+W*K,14+j*K)],fill=(0,200,0))
    for i in range(W): d.text((ox+i*K+2,1),str(x0+i)[-2:],fill=(0,0,255))
    for j in range(H): d.text((ox+2,14+j*K+2),str(y0+j),fill=(0,0,255))
out.save(uit)
