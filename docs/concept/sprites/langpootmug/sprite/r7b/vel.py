# vel r7b: r7 | r6 | model (spritebox) op 8x; close-up 12x verre vleugel r7 | r6 | model; 1x/2x licht en donker.
import numpy as np; from PIL import Image, ImageDraw
L=(240,240,236); D=(40,40,56)
def rgba(path):
    im=Image.open(path); a=np.array(im); p=np.array(im.getpalette()[:768]).reshape(-1,3)
    out=np.zeros((64,64,4),'uint8'); out[...,:3]=p[a]; out[...,3]=np.where(a==0,0,255); return Image.fromarray(out)
def op(im,s,bg):
    b=Image.new('RGBA',im.size,bg+(255,)); b.alpha_composite(im); return b.convert('RGB').resize((im.width*s,im.height*s),Image.NEAREST)
crop=(4,4,60,58); r7=rgba('langpootmug.png'); r6=rgba('../r6/langpootmug.png')
mod=Image.open('../../model/model.png').convert('RGB').crop((428,65,1010,704))
def model(s,box):
    big=Image.new('RGB',(64*s,64*s),L); big.paste(mod.resize((44*s,48*s),Image.LANCZOS),(10*s,7*s))
    return big.crop(tuple(v*s for v in box))
A=op(r7.crop(crop),8,L); B=op(r6.crop(crop),8,L); M=model(8,crop)
cb=(8,5,21,24); C=[op(r7.crop(cb),12,L),op(r6.crop(cb),12,L),model(12,cb)]
W=Image.new('RGB',(A.width*3+40,A.height+C[0].height+220),(255,255,255)); d=ImageDraw.Draw(W); x=0
for im,t in ((A,'r7b (8x)'),(B,'r6 (8x)'),(M,'model op de spritebox (8x)')): W.paste(im,(x,16)); d.text((x+2,2),t,fill=0); x+=im.width+20
y=A.height+36; x=0
for im,t in zip(C,('verre vleugel r7b (12x)','r6','model')): W.paste(im,(x,y+14)); d.text((x+2,y),t,fill=0); x+=im.width+20
for bg in (L,D):
    for s in (1,2): W.paste(op(r7,s,bg),(x,y+14)); x+=64*s+12
    x+=10
W.save('vel.png'); print(W.size)
