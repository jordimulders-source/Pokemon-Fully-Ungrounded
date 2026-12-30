# Vel: links het model (figuur op dezelfde breedte als de sprite op 8x, onderkant gelijk), midden de sprite op 8x,
# rechts de sprite 1x en 2x op licht en donker.
import numpy as np; from PIL import Image
I=np.load('sprite_idx.npy'); PAL=np.array(Image.open('sprite.png').getpalette()[:48]).reshape(16,3).astype('uint8')
def rgba(s):
    a=np.zeros((64,64,4),'uint8'); a[...,:3]=PAL[I]; a[...,3]=(I>0)*255
    return Image.fromarray(a).resize((64*s,64*s),Image.NEAREST)
ys,xs=np.where(I>0); fw=(xs.max()-xs.min()+1)*8; fh=(ys.max()-ys.min()+1)*8
m=Image.open('../../model/model.png').convert('RGB').crop((35,117,999,922))
m=m.resize((fw,int(round(fw*m.size[1]/m.size[0]))),Image.LANCZOS)
W=512+16+512+16+200; v=Image.new('RGB',(W,560),(255,255,255))
v.paste(m,(xs.min()*8,8+(ys.max()+1)*8-m.size[1]))
v.paste(rgba(8),(528,8),rgba(8))
for i,bg in enumerate([(232,232,224),(40,40,56)]):
    t=Image.new('RGB',(200,200),bg); t.paste(rgba(1),(4,4),rgba(1)); t.paste(rgba(2),(72,60),rgba(2)); v.paste(t,(1056,8+i*210))
v.save('vel.png')
