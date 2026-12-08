# hulpje: geindexeerde png -> 8x (of Z) naast het model op dezelfde maat. Gebruik: python3 zie.py in.png uit.png [Z]
import sys, numpy as np; from PIL import Image
Z=int(sys.argv[3]) if len(sys.argv)>3 else 8
im=Image.open(sys.argv[1]); a=np.array(im); pal=np.array(im.getpalette()[:768]).reshape(-1,3)
r=pal[a].astype('uint8'); r[a==0]=(236,236,232)
ys,xs=np.where(a>0); r=r[ys.min()-1:ys.max()+2,xs.min()-1:xs.max()+2]
p=Image.fromarray(r).resize((r.shape[1]*Z,r.shape[0]*Z),Image.NEAREST)
m=Image.open('../model/model.png').convert('RGB'); b=np.asarray(m); my,mx=np.where(b.min(2)<225)
mc=m.crop((mx.min(),my.min(),mx.max()+1,my.max()+1)).resize(((xs.max()-xs.min()+1)*Z,(ys.max()-ys.min()+1)*Z),Image.LANCZOS)
W=Image.new('RGB',(p.width*2+10,p.height),(236,236,232)); W.paste(p,(0,0)); W.paste(mc,(p.width+10+Z,Z)); W.save(sys.argv[2])
