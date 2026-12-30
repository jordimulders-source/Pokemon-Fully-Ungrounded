# vel.png: r2 | r1 | model (zelfde maat) op 8x; onder: r2 op 1x/2x licht en donker.
import numpy as np; from PIL import Image, ImageDraw
def rgba(p):
    im=Image.open(p); a=np.array(im); pal=np.array(im.getpalette()[:768]).reshape(-1,3)
    r=np.zeros(a.shape+(4,),'uint8'); r[...,:3]=pal[a]; r[...,3]=(a!=0)*255; return Image.fromarray(r)
def op(im,bg,s):
    b=Image.new('RGBA',im.size,bg); b.alpha_composite(im); return b.convert('RGB').resize((im.width*s,im.height*s),Image.NEAREST)
LICHT=(240,240,236,255); DONK=(40,40,56,255)
r2=rgba('sprite_r2.png'); r1=rgba('../sprite_r1/sprite_r1.png'); a=np.array(Image.open('sprite_r2.png')); ys,xs=np.where(a>0)
m=Image.open('../model/model.png').convert('RGB'); ar=np.asarray(m); my,mx=np.where(ar.min(2)<225)
mc=m.crop((mx.min(),my.min(),mx.max()+1,my.max()+1)).resize(((xs.max()-xs.min()+1)*8,(ys.max()-ys.min()+1)*8),Image.LANCZOS)
M=Image.new('RGB',(512,512),(255,255,255)); M.paste(mc,(xs.min()*8,ys.min()*8))
W=Image.new('RGB',(3*520,512+30+160),(255,255,255)); d=ImageDraw.Draw(W)
for i,(t,p) in enumerate((('r2 (8x)',op(r2,LICHT,8)),('r1 (8x)',op(r1,LICHT,8)),('model (zelfde maat)',M))):
    W.paste(p,(i*520,18)); d.text((i*520+2,3),t,fill=(0,0,0))
x=0; y=560; d.text((2,y-14),'r2 1x en 2x op licht en donker',fill=(0,0,0))
for bg in (LICHT,DONK):
    for s in (1,2): W.paste(op(r2,bg,s),(x,y)); x+=64*s+10
W.save('vel.png'); print('vel.png',W.size)
