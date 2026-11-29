# hulpje r3: model met spriteraster erover naast de sprite, per zone. python3 zoom.py naam x0 y0 x1 y1 [sprite.png]
import sys, numpy as np; from PIL import Image, ImageDraw; from geo import s2m
naam,x0,y0,x1,y1=sys.argv[1],*map(int,sys.argv[2:6]); spr=sys.argv[6] if len(sys.argv)>6 else '../sprite_r2/sprite_r2.png'
K=32; W,H=x1-x0+1,y1-y0+1
m=Image.open('../model/model.png').convert('RGB')
a0,b0=s2m(y0,x0); a1,b1=s2m(y1+1,x1+1)
mc=m.crop((int(round(b0)),int(round(a0)),int(round(b1)),int(round(a1)))).resize((W*K,H*K),Image.LANCZOS)
p=Image.open(spr); a=np.array(p); s=np.array(p.convert('RGB')); s[a==0]=[235,235,235]
sc=Image.fromarray(s[y0:y1+1,x0:x1+1]).resize((W*K,H*K),Image.NEAREST)
out=Image.new('RGB',(2*W*K+10,H*K+14),'white'); out.paste(mc,(0,14)); out.paste(sc,(W*K+10,14))
d=ImageDraw.Draw(out)
for ox in (0,W*K+10):
    for i in range(W+1): d.line([(ox+i*K,14),(ox+i*K,14+H*K)],fill=(0,200,0))
    for j in range(H+1): d.line([(ox,14+j*K),(ox+W*K,14+j*K)],fill=(0,200,0))
    for i in range(W): d.text((ox+i*K+2,1),str(x0+i),fill=(0,0,255))
    for j in range(H): d.text((ox+2,14+j*K+2),str(y0+j),fill=(0,0,255))
out.save('zoom/%s.png'%naam)
g=np.load('../sprite_r2/modelgem.npy'); L=(g*[.299,.587,.114]).sum(2)
print('   '+' '.join('%4d'%x for x in range(x0,x1+1)))
for y in range(y0,y1+1): print('%2d '%y+' '.join('%2s%2s'%('%x'%a[y,x] if a[y,x] else '.', '%3d'%L[y,x] if L[y,x]!=236 or a[y,x] else '  ') if False else '%x:%3d'%(a[y,x],L[y,x]) for x in range(x0,x1+1)))
