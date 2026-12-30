# Bouwt het fase 2-model: r6 met de linker (verre) vleugel vervangen door de gespiegelde,
# verkleinde rechtervleugel (achter kop en lijf). Gebruik: python3 vleugel.py schaal dx dy uit.png
import sys, numpy as np
from PIL import Image
D='docs/concept/sprites/stellet_lijn/fase2_supernova/'
im=np.asarray(Image.open(D+'gemini/r6.png').convert('RGB')).astype(int)
H,W,_=im.shape; yy,xx=np.mgrid[:H,:W]
fg0=im.sum(2)<720
# gaten (oogglans) horen bij het figuur: achtergrond = wit dat vanaf de rand bereikbaar is
_m=Image.fromarray(np.where(fg0,0,255).astype(np.uint8)); from PIL import ImageDraw
ImageDraw.floodfill(_m,(0,0),128); fg=np.asarray(_m)!=128
cx,cy,r=455,530,178
inbol=(xx-cx)**2+(yy-cy)**2<(r+4)**2
# rechtervleugel (+ scherven)
rw=fg&(xx>=540)&(yy<=455)&~inbol
# oude linkervleugel weg
lw=fg&((xx<215)|((yy>385)&(yy<480)&(xx<300)&~inbol))
s,tx,ty=float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); kx=float(sys.argv[5]) if len(sys.argv)>5 else 1.0  # kx = horizontale verkorting
ys,xs=np.where(rw); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
basis=rw&((xx-cx)**2+(yy-cy)**2<(r+25)**2)
by_,bx_=np.where(basis); bx,by=bx_.mean(),by_.mean()
bcx=((x1-x0-1)-(bx-x0))*s*kx; bcy=(by-y0)*s
crop=np.zeros((y1-y0,x1-x0,4),np.uint8); crop[...,:3]=im[y0:y1,x0:x1]; crop[...,3]=rw[y0:y1,x0:x1]*255
w=Image.fromarray(crop).transpose(Image.FLIP_LEFT_RIGHT)
w=w.resize((round(w.width*s*kx),round(w.height*s)),Image.NEAREST)
out=Image.new('RGBA',(W,H),(255,255,255,255))
# basis rechts-onder van de gespiegelde vleugel ligt tegen de nek/bol
px=round(tx-bcx); py=round(ty-bcy)
out.alpha_composite(w,(px,py))
top=np.zeros((H,W,4),np.uint8); top[...,:3]=im; top[...,3]=(fg&~lw)*255
out.alpha_composite(Image.fromarray(top))
out.convert('RGB').save(sys.argv[4])
