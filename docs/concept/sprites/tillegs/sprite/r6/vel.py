# vel r6: r6 | r3 | eindversie op 8x; 1x en 2x op licht en donker.
import numpy as np; from PIL import Image, ImageDraw
L=(240,240,236); D=(40,40,56)
def rgba(path):
    im=Image.open(path); a=np.array(im); p=np.array(im.getpalette()[:768]).reshape(-1,3)
    out=np.zeros((64,64,4),'uint8'); out[...,:3]=p[a]; out[...,3]=np.where(a==0,0,255); return Image.fromarray(out)
def op(im,s,bg):
    b=Image.new('RGBA',im.size,bg+(255,)); b.alpha_composite(im); return b.convert('RGB').resize((im.width*s,im.height*s),Image.NEAREST)
crop=(4,4,60,58)
P=[('r6 (8x)','langpootmug.png'),('r3 (8x)','../r3/langpootmug.png'),('eindversie (8x)','../eindkeuring/langpootmug.png')]
ims=[op(rgba(p).crop(crop),8,L) for t,p in P]
W=Image.new('RGB',(ims[0].width*3+40,ims[0].height+190),(255,255,255)); d=ImageDraw.Draw(W); x=0
for im,(t,p) in zip(ims,P): W.paste(im,(x,16)); d.text((x+2,2),t,fill=0); x+=im.width+20
y=ims[0].height+30; x=0; r6=rgba('langpootmug.png')
for bg in (L,D):
    for s in (1,2): W.paste(op(r6,s,bg),(x,y)); x+=64*s+12
    x+=20
W.save('vel.png'); print(W.size)
