# Vel r2: r2 op 8x | r1 op 8x | model (figuur op de breedte van r2, onderkant gelijk); onderaan r2 1x en 2x op licht en donker.
import numpy as np; from PIL import Image
def laad(p):
    im=Image.open(p); I=np.array(im); pal=np.array(im.getpalette()[:48]).reshape(16,3).astype('uint8')
    a=np.zeros((64,64,4),'uint8'); a[...,:3]=pal[I]; a[...,3]=(I>0)*255; return Image.fromarray(a),I
r2,I=laad('sprite.png'); r1,_=laad('../r1/sprite.png')
ys,xs=np.where(I>0); fw=(xs.max()-xs.min()+1)*8
m=Image.open('../../model/model.png').convert('RGB').crop((35,117,999,922))
m=m.resize((fw,int(round(fw*m.size[1]/m.size[0]))),Image.LANCZOS)
v=Image.new('RGB',(3*512+32,512+16+150),(255,255,255))
v.paste(r2.resize((512,512),Image.NEAREST),(0,0),r2.resize((512,512),Image.NEAREST))
v.paste(r1.resize((512,512),Image.NEAREST),(528,0),r1.resize((512,512),Image.NEAREST))
v.paste(m,(1056+xs.min()*8,(ys.max()+1)*8-m.size[1]))
for i,bg in enumerate([(232,232,224),(40,40,56)]):
    t=Image.new('RGB',(220,140),bg); t.paste(r2,(8,38),r2); t.paste(r2.resize((128,128),Image.NEAREST),(84,6),r2.resize((128,128),Image.NEAREST)); v.paste(t,(i*236,528))
v.save('vel.png')
