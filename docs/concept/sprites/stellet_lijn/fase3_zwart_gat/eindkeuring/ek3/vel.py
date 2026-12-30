# vel.png: kop 12x (ek3 | ek2b | model, zelfde maat via de kopfit); scherven 8x (ek3 | ek2b | model per scherf);
# hele sprite 8x (ek3 | model); onderaan 1x/2x licht en donker
import numpy as np; from PIL import Image, ImageDraw; from scipy import ndimage
LICHT=(240,240,236); DONKER=(40,40,56)
def rgba(p): return Image.open(p).convert('RGBA')
def op(im,bg,f):
    b=Image.new('RGBA',im.size,bg+(255,)); b.alpha_composite(im); return b.resize((im.width*f,im.height*f),Image.NEAREST)
e3=rgba('ek3.png'); e2=rgba('../ek2b.png'); m=Image.open('../../model/model.png').convert('RGB')
W=1700; H=3000; vel=Image.new('RGB',(W,H),(255,255,255)); d=ImageDraw.Draw(vel)
y=4; d.text((4,y),'kop 12x: ek3 | ek2b | model (zelfde maat)',fill=(0,0,0)); y+=14
# kop: sprite y13-30, x8-32
box=(8,13,32,30)
for i,im in enumerate([e3,e2]):
    vel.paste(op(im.crop(box),LICHT,12),(4+i*300,y))
s0,ox,oy,k=10.3,235,259,1.1; s=s0/k
OOG=[(22,19),(23,18),(23,19),(24,17),(24,18),(24,19)]
ey,ex=np.mean([p[0] for p in OOG])+.5, np.mean([p[1] for p in OOG])+.5
mey,mex=oy+(ey-16)*s0, ox+(ex-10)*s0
def mxy(yy,xx): return mex+(xx-0.2-ex)*s, mey+(yy+0.2-ey)*s
x0,y0=mxy(box[1],box[0]); x1,y1=mxy(box[3],box[2])
vel.paste(m.crop((int(x0),int(y0),int(x1),int(y1))).resize((24*12,17*12)),(4+600,y))
y+=17*12+14
# scherven
e2a=np.array(Image.open('../ek2b.png')); lab,n=ndimage.label(e2a>0,structure=np.ones((3,3)))
fg=np.asarray(m).min(2)<225; labm,nm=ndimage.label(fg,structure=np.ones((3,3))); big=[i for i in range(1,nm+1) if (labm==i).sum()>200]
SH=np.load('scherf_lab.npy')
d.text((4,y),'scherven 8x: ek3 | ek2b | model (per scherf)',fill=(0,0,0)); y+=14
xx=4; rowh=0
for i in range(1,n+1):
    if i==lab[40,30]: continue
    ys,xs=np.where((lab==i)|(SH==i)); b=(xs.min()-1,ys.min()-1,xs.max()+2,ys.max()+2)
    w,h=(b[2]-b[0])*8,(b[3]-b[1])*8
    ysm,xsm=np.where(labm==big[i-1]); mb=(xsm.min()-8,ysm.min()-8,xsm.max()+8,ysm.max()+8)
    mw=int((mb[2]-mb[0])*h/(mb[3]-mb[1]))
    tot=w*2+mw+30
    if xx+tot>W: xx=4; y+=rowh+20; rowh=0
    d.text((xx,y),str(i),fill=(200,0,0))
    vel.paste(op(e3.crop(b),LICHT,8),(xx,y+12)); vel.paste(op(e2.crop(b),LICHT,8),(xx+w+6,y+12))
    vel.paste(m.crop(mb).resize((mw,h)),(xx+2*w+12,y+12))
    xx+=tot+10; rowh=max(rowh,h+12)
y+=rowh+24
d.text((4,y),'hele sprite 8x: ek3 | model',fill=(0,0,0)); y+=14
vel.paste(op(e3,LICHT,8),(4,y)); vel.paste(m.resize((512,512)),(530,y)); y+=520
d.text((4,y),'1x/2x licht en donker',fill=(0,0,0)); y+=14
xx=4
for bg in (LICHT,DONKER):
    for f in (1,2):
        vel.paste(op(e3,bg,f),(xx,y)); xx+=64*f+10
y+=140
vel.crop((0,0,W,y)).save('vel.png')
