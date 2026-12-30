# vel.png: ek1 | r4b | model op 8x; kop 12x (ek1 | r4b | model op dezelfde maat, lokale fit); 1x/2x licht en donker; maatstaf Dundragoon + Awki
import numpy as np; from PIL import Image, ImageDraw
def rgba(p):
    im=Image.open(p); a=np.array(im)[:64,:64]; pal=np.array(im.getpalette()[:768]).reshape(-1,3)
    r=np.zeros(a.shape+(4,),'uint8'); r[...,:3]=pal[a]; r[...,3]=(a!=0)*255; return Image.fromarray(r)
def op(im,bg,s):
    b=Image.new('RGBA',im.size,bg); b.alpha_composite(im); return b.convert('RGB').resize((im.width*s,im.height*s),Image.NEAREST)
LICHT=(240,240,236,255); DONK=(40,40,56,255)
S='../../../'
F=[('ek1','ek1.png'),('r4b','../sprite_r4/sprite_r4b.png')]
a=np.array(Image.open('../sprite_r4/sprite_r4b.png')); ys,xs=np.where(a>0)
m=Image.open('../model/model.png').convert('RGB'); ar=np.asarray(m); my,mx=np.where(ar.min(2)<225)
mc=m.crop((mx.min(),my.min(),mx.max()+1,my.max()+1)).resize(((xs.max()-xs.min()+1)*8,(ys.max()-ys.min()+1)*8),Image.LANCZOS)
M=Image.new('RGB',(512,512),(255,255,255)); M.paste(mc,(xs.min()*8,ys.min()*8))
# kop 12x
s,ox,oy=10.3,235,259; X0,X1,Y0,Y1=8,32,13,31; Z=12
mk=m.crop(tuple(int(round(v)) for v in (ox-(10-X0)*s,oy-(16-Y0)*s,ox-(10-X0)*s+(X1-X0)*s,oy-(16-Y0)*s+(Y1-Y0)*s))).resize(((X1-X0)*Z,(Y1-Y0)*Z),Image.LANCZOS)
kop=[op(rgba(p).crop((X0,Y0,X1,Y1)),(255,255,255,255),Z) for _,p in F]+[mk]
maat=[('Dundragoon (maatstaf)',S+'dundragoon/af/dundragoon.png'),('Princadee/awki (maatstaf)',S+'princadee/af/princadee.png')]
W=Image.new('RGB',(3*520+2*360,18+512+30+kop[0].height+30+150),(255,255,255)); d=ImageDraw.Draw(W)
for i,(t,p) in enumerate([(n+' (8x)',op(rgba(p),LICHT,8)) for n,p in F]+[('model (zelfde maat)',M)]):
    W.paste(p,(i*520,18)); d.text((i*520+2,3),t,fill=(0,0,0))
for i,(t,p) in enumerate(maat):
    x=3*520+i*360; W.paste(op(rgba(p),LICHT,5),(x,18)); d.text((x+2,3),t,fill=(0,0,0))
y=18+512+30; d.text((2,y-14),'kop 12x: ek1 | r4b | model (zelfde maat, lokale fit)',fill=(0,0,0))
for i,k in enumerate(kop): W.paste(k,(i*(k.width+10),y))
y+=kop[0].height+30; x=0
for n,p in F+maat:
    d.text((x+2,y-14),n.split(' ')[0]+' 1x/2x licht en donker',fill=(0,0,0))
    for bg in (LICHT,DONK):
        for s_ in (1,2): W.paste(op(rgba(p),bg,s_),(x,y)); x+=64*s_+8
    x+=30
W.save('vel.png'); print('vel.png',W.size)
op(rgba('ek1.png'),(0,0,0,0),8) if False else rgba('ek1.png').resize((512,512),Image.NEAREST).save('ek1_8x.png')
