# hulpje: uitsnede x0,y0,x1,y1 van een sprite-png op 16x naast dezelfde uitsnede van het model
import numpy as np, sys; from PIL import Image
S=sys.argv[1]; P=sys.argv[2]; x0,y0,x1,y1=map(int,sys.argv[3].split(','))
im=Image.open(P); a=np.array(im); pal=np.array(im.getpalette()[:768]).reshape(-1,3); r=pal[a].astype('uint8'); r[a==0]=255
m=Image.open('../model/model.png').convert('RGB'); ar=np.asarray(m); my,mx=np.where(ar.min(2)<225)
ys,xs=np.where(a>0); sx=(xs.max()-xs.min()+1)/(mx.max()-mx.min()+1); sy=(ys.max()-ys.min()+1)/(my.max()-my.min()+1)
f=lambda x,y:(mx.min()+(x-xs.min())/sx,my.min()+(y-ys.min())/sy)
p0=f(x0,y0); p1=f(x1,y1); Z=16
mc=m.crop((int(p0[0]),int(p0[1]),int(p1[0]),int(p1[1]))).resize(((x1-x0)*Z,(y1-y0)*Z),Image.LANCZOS)
sc=Image.fromarray(r).crop((x0,y0,x1,y1)).resize(((x1-x0)*Z,(y1-y0)*Z),Image.NEAREST)
W=Image.new('RGB',(sc.width*2+8,sc.height),(190,190,190)); W.paste(sc,(0,0)); W.paste(mc,(sc.width+8,0)); W.save(S)
