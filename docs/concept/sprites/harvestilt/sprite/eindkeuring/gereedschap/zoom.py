import sys
from PIL import Image
x0,y0,x1,y1,z=map(int,sys.argv[1:6]); paths=sys.argv[6:-1]; out=sys.argv[-1]
ims=[]
for p in paths:
    im=Image.open(p).convert('RGBA').crop((x0,y0,x1,y1))
    W=Image.new('RGBA',im.size,(255,255,255,255)); W.alpha_composite(im)
    ims.append(W.resize(((x1-x0)*z,(y1-y0)*z),Image.NEAREST))
w=(x1-x0)*z
V=Image.new('RGB',(w*len(ims)+12*(len(ims)-1),(y1-y0)*z),(90,90,90))
for i,im in enumerate(ims): V.paste(im,(i*(w+12),0))
V.save(out)
