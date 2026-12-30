# vel.png: r4a | r4b | r3 | model op 8x; daaronder de bol 12x: r4a | r4b | r3 | model (gelijkmatig op dezelfde maat);
# onderaan r4a, r4b en r3 op 1x en 2x op licht en donker.
import numpy as np, subprocess, os; from PIL import Image, ImageDraw
def rgba(p):
    im=Image.open(p); a=np.array(im); pal=np.array(im.getpalette()[:768]).reshape(-1,3)
    r=np.zeros(a.shape+(4,),'uint8'); r[...,:3]=pal[a]; r[...,3]=(a!=0)*255; return Image.fromarray(r)
def op(im,bg,s):
    b=Image.new('RGBA',im.size,bg); b.alpha_composite(im); return b.convert('RGB').resize((im.width*s,im.height*s),Image.NEAREST)
LICHT=(240,240,236,255); DONK=(40,40,56,255)
F=[('r4a','sprite_r4a.png'),('r4b','sprite_r4b.png'),('r3','../sprite_r3/sprite_r3.png')]
a=np.array(Image.open('sprite_r4a.png')); ys,xs=np.where(a>0)
m=Image.open('../model/model.png').convert('RGB'); ar=np.asarray(m); my,mx=np.where(ar.min(2)<225)
mc=m.crop((mx.min(),my.min(),mx.max()+1,my.max()+1)).resize(((xs.max()-xs.min()+1)*8,(ys.max()-ys.min()+1)*8),Image.LANCZOS)
M=Image.new('RGB',(512,512),(255,255,255)); M.paste(mc,(xs.min()*8,ys.min()*8))
subprocess.run(['python3','naast.py','_bol.png','12','16,26,42,50']+[p for _,p in F],check=True)
B=Image.open('_bol.png')
W=Image.new('RGB',(4*520,512+30+B.height+30+150),(255,255,255)); d=ImageDraw.Draw(W)
for i,(t,p) in enumerate([(n+' (8x)',op(rgba(p),LICHT,8)) for n,p in F]+[('model (zelfde maat)',M)]):
    W.paste(p,(i*520,18)); d.text((i*520+2,3),t,fill=(0,0,0))
y=560; d.text((2,y-14),'bol 12x: r4a | r4b | r3 | model (gelijkmatig op dezelfde maat)',fill=(0,0,0)); W.paste(B,(0,y))
y+=B.height+30; x=0
for n,p in F:
    d.text((x+2,y-14),n+' 1x/2x licht en donker',fill=(0,0,0))
    for bg in (LICHT,DONK):
        for s in (1,2): W.paste(op(rgba(p),bg,s),(x,y)); x+=64*s+8
    x+=40
W.save('vel.png'); os.remove('_bol.png'); print('vel.png',W.size)
