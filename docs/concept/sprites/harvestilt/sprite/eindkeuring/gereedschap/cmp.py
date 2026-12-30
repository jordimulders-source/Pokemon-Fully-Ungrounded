import sys
from PIL import Image
paths=sys.argv[1:-1]; out=sys.argv[-1]
ims=[]
for p in paths:
    im=Image.open(p).convert('RGBA') if not p.endswith('.npy') else None
    im=Image.open(p); im=im.convert('RGBA')
    c=im.crop((0,26,64,64)); W=Image.new('RGBA',c.size,(255,255,255,255)); W.alpha_composite(c)
    ims.append(W.resize((64*9,38*9),Image.NEAREST))
V=Image.new('RGB',(64*9*len(ims)+10*(len(ims)-1),38*9),(90,90,90))
for i,im in enumerate(ims): V.paste(im,(i*(64*9+10),0))
V.save(out)
