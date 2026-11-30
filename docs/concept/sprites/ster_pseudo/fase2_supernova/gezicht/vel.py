# vel: per variant kop 16x naast model met spriteraster; hele sprite 8x/2x/1x naast ek1. python3 vel.py
import numpy as np; from PIL import Image, ImageDraw
S=856/54; OX=112; OY=856-45*S
def m2(x,y): return OX+(x-5)*S, OY+(y-18)*S
x0,y0,x1,y1=12,22,29,37; W,H=x1-x0+1,y1-y0+1; K=16
M=Image.open('../model/model.png').convert('RGB')
a,b=m2(x0,y0); c,d=m2(x1+1,y1+1)
mod=M.crop((int(round(a)),int(round(b)),int(round(c)),int(round(d)))).resize((W*K,H*K),Image.LANCZOS)
def rgb(f,bg=(235,235,235)):
    p=Image.open(f); A=np.array(p); R=np.array(p.convert('RGB')); R[A==0]=bg; return Image.fromarray(R)
def raster(img,dr,ox,oy):
    for i in range(W+1): dr.line([(ox+i*K,oy),(ox+i*K,oy+H*K)],fill=(0,200,0))
    for j in range(H+1): dr.line([(ox,oy+j*K),(ox+W*K,oy+j*K)],fill=(0,200,0))
    for i in range(0,W,2): dr.text((ox+i*K+2,oy-12),str(x0+i),fill=(0,0,255))
    for j in range(0,H,2): dr.text((ox-16,oy+j*K+2),str(y0+j),fill=(0,0,255))
names=['ek1','g1','g2']; files={'ek1':'../eindkeuring/ek1.png','g1':'g1.png','g2':'g2.png'}
PW=W*K; rowh=H*K+40
out=Image.new('RGB',(max(20+3*(PW+30)+20,20+3*522+300), 20+len(names)*rowh+560),'white'); dr=ImageDraw.Draw(out)
for r,n in enumerate(names):
    oy=30+r*rowh
    dr.text((20,oy-28),n+(' (basis)' if n=='ek1' else ''),fill=(0,0,0))
    out.paste(mod,(20,oy)); raster(None,dr,20,oy)
    kop=rgb(files[n]).crop((x0,y0,x1+1,y1+1)).resize((PW,H*K),Image.NEAREST)
    out.paste(kop,(20+PW+30,oy)); raster(None,dr,20+PW+30,oy)
    kop2=kop.copy(); out.paste(kop2,(20+2*(PW+30),oy))   # zonder raster
oy=30+len(names)*rowh
ox=20
for n in names:
    im=rgb(files[n]); dr.text((ox,oy-14),n,fill=(0,0,0))
    out.paste(im.resize((512,512),Image.NEAREST),(ox,oy)); ox+=522
for n in names:
    im=rgb(files[n],(255,255,255)); out.paste(im.resize((128,128),Image.NEAREST),(ox,oy)); out.paste(im,(ox+140,oy)); oy+=140
out.save('vel.png'); print(out.size)
