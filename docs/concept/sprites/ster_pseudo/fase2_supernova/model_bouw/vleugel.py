# Bouwt het fase 2-model: r6 met de linker (verre) vleugel vervangen door de gespiegelde,
# verkleinde rechtervleugel (achter kop en lijf). Gebruik: python3 vleugel.py schaal dx dy uit.png
import sys, numpy as np
from PIL import Image
D='docs/concept/sprites/ster_pseudo/fase2_supernova/'
im=np.asarray(Image.open(D+'gemini/r6.png').convert('RGB')).astype(int)
H,W,_=im.shape; yy,xx=np.mgrid[:H,:W]
fg=im.sum(2)<720
cx,cy,r=455,530,178
inbol=(xx-cx)**2+(yy-cy)**2<(r+4)**2
# rechtervleugel (+ scherven)
rw=fg&(xx>=540)&(yy<=455)&~inbol
# oude linkervleugel weg
lw=fg&((xx<215)|((yy>385)&(yy<480)&(xx<300)&~inbol))
s,dx,dy=float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
ys,xs=np.where(rw); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
crop=np.zeros((y1-y0,x1-x0,4),np.uint8); crop[...,:3]=im[y0:y1,x0:x1]; crop[...,3]=rw[y0:y1,x0:x1]*255
w=Image.fromarray(crop).transpose(Image.FLIP_LEFT_RIGHT)
w=w.resize((round(w.width*s),round(w.height*s)),Image.NEAREST)
out=Image.new('RGBA',(W,H),(255,255,255,255))
# basis rechts-onder van de gespiegelde vleugel ligt tegen de nek/bol
px=W-x1 + dx; py=y0+dy
out.alpha_composite(w,(px,py))
top=np.zeros((H,W,4),np.uint8); top[...,:3]=im; top[...,3]=(fg&~lw)*255
out.alpha_composite(Image.fromarray(top))
out.convert('RGB').save(sys.argv[4])
