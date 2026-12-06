# Vel r3: r3 | r2 | model (8x, onderkant gelijk), onderaan r3 1x en 2x op licht en donker.
import numpy as np; from PIL import Image
def laad(p):
    im=Image.open(p); I=np.array(im); pal=np.array(im.getpalette()[:48]).reshape(16,3).astype('uint8')
    a=np.zeros((64,64,4),'uint8'); a[...,:3]=pal[I]; a[...,3]=(I>0)*255; return Image.fromarray(a),I
r3,I=laad('sprite.png'); r2,_=laad('../r2/sprite.png')
ys,xs=np.where(I>0); fw=(xs.max()-xs.min()+1)*8
m=Image.open('../../model/model.png').convert('RGB').crop((35,117,999,922))
m=m.resize((fw,int(round(fw*m.size[1]/m.size[0]))),Image.LANCZOS)
v=Image.new('RGB',(3*512+32,512+16+150),(255,255,255))
for i,im in enumerate((r3,r2)):
    b=im.resize((512,512),Image.NEAREST); v.paste(b,(i*528,0),b)
v.paste(m,(1056+xs.min()*8,(ys.max()+1)*8-m.size[1]))
for i,bg in enumerate([(232,232,224),(40,40,56)]):
    t=Image.new('RGB',(220,140),bg); t.paste(r3,(8,38),r3); b=r3.resize((128,128),Image.NEAREST); t.paste(b,(84,6),b); v.paste(t,(i*236,528))
v.save('vel.png')
