# Vel r3: boven r3 | r2 | model (8x, onderkant gelijk); onder: omtrekcheck (het model met dezelfde uniforme afbeelding
# naar spriteruimte gezet, 8x, met de r3-lijfomtrek als rode lijn) en r3 1x/2x op licht en donker.
import numpy as np; from PIL import Image, ImageDraw
def laad(p):
    im=Image.open(p); I=np.array(im); pal=np.array(im.getpalette()[:48]).reshape(16,3).astype('uint8')
    a=np.zeros((64,64,4),'uint8'); a[...,:3]=pal[I]; a[...,3]=(I>0)*255; return Image.fromarray(a),I
r3,I=laad('sprite.png'); r2,_=laad('../r2/sprite.png')
ys,xs=np.where(I>0); fw=(xs.max()-xs.min()+1)*8
M=Image.open('../../model/model.png').convert('RGB')
m=M.crop((35,117,999,922)); m=m.resize((fw,int(round(fw*m.size[1]/m.size[0]))),Image.LANCZOS)
v=Image.new('RGB',(3*512+32,2*512+16+8),(255,255,255))
for i,im in enumerate((r3,r2)):
    b=im.resize((512,512),Image.NEAREST); v.paste(b,(i*528,0),b)
v.paste(m,(1056+xs.min()*8,(ys.max()+1)*8-m.size[1]))
# omtrekcheck: modelpixel per 8x-subpixel via de inverse afbeelding (alleen weergave)
s,sy,ex0,ex1,ey0,ey1,x0,y0,yoff,BOOST=np.load('afbeelding.npy')
A=np.asarray(M); can=np.full((512,512,3),255,'uint8')
for Y in range(512):
    for X in range(512):
        xs_,ys_=(X+0.5)/8-0.5,(Y+0.5)/8-0.5
        xn=2*(xs_/s+x0)+1; yn=2*((ys_-yoff)/sy+y0)+1
        px,py=int(round(4.1+(xn+0.5)*5.12)),int(round(4.1+(yn+0.5)*5.12))
        if 0<=px<1024 and 0<=py<1024: can[Y,X]=A[py,px]
c=Image.fromarray(can); dr=ImageDraw.Draw(c)
Mk=np.load('lijfmask.npy')
for y in range(64):
    for x in range(64):
        if not Mk[y,x]: continue
        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
            if not(0<=x+dx<64 and 0<=y+dy<64) or not Mk[y+dy,x+dx]:
                if dx==1: dr.line([(x*8+7,y*8),(x*8+7,y*8+7)],fill=(255,0,0),width=2)
                if dx==-1: dr.line([(x*8,y*8),(x*8,y*8+7)],fill=(255,0,0),width=2)
                if dy==1: dr.line([(x*8,y*8+7),(x*8+7,y*8+7)],fill=(255,0,0),width=2)
                if dy==-1: dr.line([(x*8,y*8),(x*8+7,y*8)],fill=(255,0,0),width=2)
v.paste(c,(0,528))
for i,bg in enumerate([(232,232,224),(40,40,56)]):
    t=Image.new('RGB',(220,140),bg); t.paste(r3,(8,38),r3); b=r3.resize((128,128),Image.NEAREST); t.paste(b,(84,6),b); v.paste(t,(528+i*236,528))
v.save('vel.png')
