# Model met spriteraster (zelfde mapping als r4/model1x.py: spritebox x10-53, y7-54) voor een uitsnede.
import sys, numpy as np; from PIL import Image, ImageDraw
a=np.asarray(Image.open('../../model/model.png').convert('RGB'))
fg=np.abs(a.astype(int)-255).sum(2)>=30; ys,xs=np.where(fg); Y0,Y1,X0,X1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
sx=(X1-X0)/44; sy=(Y1-Y0)/48
def box(x,y): return X0+(x-10)*sx, Y0+(y-7)*sy
x0,y0,x1,y1,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
px0,py0=box(x0,y0); px1,py1=box(x1,y1)
im=Image.fromarray(a).crop((int(px0),int(py0),int(px1),int(py1))); k=4
im=im.resize((im.width*k,im.height*k),Image.NEAREST); d=ImageDraw.Draw(im)
for x in range(x0,x1+1):
    X=(box(x,0)[0]-px0)*k; d.line([(X,0),(X,im.height)],fill=(0,160,255) if x%5 else (255,0,0))
    d.text((X+2,2),str(x),fill=(0,0,255))
for y in range(y0,y1+1):
    Y=(box(0,y)[1]-py0)*k; d.line([(0,Y),(im.width,Y)],fill=(0,160,255) if y%5 else (255,0,0))
    d.text((2,Y+2),str(y),fill=(0,0,255))
im.save(out); print(im.size)
