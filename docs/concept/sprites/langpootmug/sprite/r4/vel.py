# vel r4: r4 | r3 | model (uniform op de spritebox x10-53, y7-54) op 8x; overlay silhouet r4 vs model; 1x/2x licht en donker.
import numpy as np; from PIL import Image, ImageDraw
L=(240,240,236); D=(40,40,56)
def rgba(path):
    im=Image.open(path); a=np.array(im); p=np.array(im.getpalette()[:768]).reshape(-1,3)
    out=np.zeros((64,64,4),'uint8'); out[...,:3]=p[a]; out[...,3]=np.where(a==0,0,255); return Image.fromarray(out)
def op(im,s,bg):
    b=Image.new('RGBA',im.size,bg+(255,)); b.alpha_composite(im); return b.convert('RGB').resize((im.width*s,im.height*s),Image.NEAREST)
crop=(4,4,60,58)
r4=rgba('langpootmug.png'); r3=rgba('../r3/langpootmug.png')
A=op(r4.crop(crop),8,L); B=op(r3.crop(crop),8,L)
m=Image.open('../../model/model.png').convert('RGB').crop((428,65,1010,704)).resize((44*8,48*8),Image.LANCZOS)
M=Image.new('RGB',A.size,L); M.paste(m,((10-4)*8,(7-4)*8))
O=Image.open('overlay_silhouet.png').crop((crop[0]*8,crop[1]*8,crop[2]*8,crop[3]*8))
W=Image.new('RGB',(A.width*4+60,A.height+190),(255,255,255)); d=ImageDraw.Draw(W); x=0
for im,t in ((A,'r4 (8x)'),(B,'r3 (8x)'),(M,'model op de spritebox (8x)'),(O,'silhouet: grijs beide, rood alleen r4, blauw alleen model')):
    W.paste(im,(x,16)); d.text((x+2,2),t,fill=0); x+=im.width+20
y=A.height+30; x=0
for bg in (L,D):
    for s in (1,2): W.paste(op(r4,s,bg),(x,y)); x+=64*s+12
    x+=20
W.save('vel.png'); print(W.size)
