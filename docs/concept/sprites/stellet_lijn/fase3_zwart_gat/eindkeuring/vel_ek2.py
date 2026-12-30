# vel_ek2.png: kop 12x (ek2a | ek2b | ek1 | model, zelfde maat via de kopfit); hele sprite 8x (ek2a | ek2b | ek1 | model); 1x/2x licht en donker
import numpy as np; from PIL import Image, ImageDraw
def rgba(p):
    im=Image.open(p); a=np.array(im)[:64,:64]; pal=np.array(im.getpalette()[:768]).reshape(-1,3)
    r=np.zeros(a.shape+(4,),'uint8'); r[...,:3]=pal[a]; r[...,3]=(a!=0)*255; return Image.fromarray(r)
def op(im,bg,s):
    b=Image.new('RGBA',im.size,bg); b.alpha_composite(im); return b.convert('RGB').resize((im.width*s,im.height*s),Image.NEAREST)
LICHT=(240,240,236,255); DONK=(40,40,56,255); WIT=(255,255,255,255)
F=[('ek2a (kop modelmaat)','ek2a.png'),('ek2b (kop 110 %)','ek2b.png'),('ek1','ek1.png')]
m=Image.open('../model/model.png').convert('RGB')
s,ox,oy=10.3,235,259; X0,X1,Y0,Y1=8,32,12,31; Z=12
mk=m.crop(tuple(int(round(v)) for v in (ox-(10-X0)*s,oy-(16-Y0)*s,ox-(10-X0)*s+(X1-X0)*s,oy-(16-Y0)*s+(Y1-Y0)*s))).resize(((X1-X0)*Z,(Y1-Y0)*Z),Image.LANCZOS)
kop=[op(rgba(p).crop((X0,Y0,X1,Y1)),WIT,Z) for _,p in F]+[mk]
a=np.array(Image.open('ek1.png')); ys,xs=np.where(a>0); ar=np.asarray(m); my,mx=np.where(ar.min(2)<225)
mc=m.crop((mx.min(),my.min(),mx.max()+1,my.max()+1)).resize(((xs.max()-xs.min()+1)*8,(ys.max()-ys.min()+1)*8),Image.LANCZOS)
M=Image.new('RGB',(512,512),(255,255,255)); M.paste(mc,(xs.min()*8,ys.min()*8))
W=Image.new("RGB",(max(4*(kop[0].width+10),4*520),18+kop[0].height+30+512+30+150),(255,255,255)); d=ImageDraw.Draw(W)
d.text((2,3),'kop 12x: ek2a | ek2b | ek1 | model (zelfde maat)',fill=(0,0,0))
for i,k in enumerate(kop): W.paste(k,(i*(k.width+10),18))
y=18+kop[0].height+30
for i,(t,p) in enumerate([(n+' 8x',op(rgba(p),LICHT,8)) for n,p in F]+[('model',M)]):
    W.paste(p,(i*520,y)); d.text((i*520+2,y-14),t,fill=(0,0,0))
y+=512+30; x=0
for n,p in F:
    d.text((x+2,y-14),n.split(' ')[0]+' 1x/2x licht en donker',fill=(0,0,0))
    for bg in (LICHT,DONK):
        for s_ in (1,2): W.paste(op(rgba(p),bg,s_),(x,y)); x+=64*s_+8
    x+=30
W.save('vel_ek2.png'); print(W.size)
for n in ('ek2a','ek2b'): rgba(n+'.png').resize((512,512),Image.NEAREST).save(n+'_8x.png')
