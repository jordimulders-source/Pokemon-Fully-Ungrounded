# Close-up 12x: r3 | eind | model van een zone (spritecoordinaten x0,y0,x1,y1).
import sys, numpy as np; from PIL import Image, ImageDraw
x0,y0,x1,y1=map(int,sys.argv[1:5]); src=sys.argv[5]; out=sys.argv[6]; k=int(sys.argv[7]) if len(sys.argv)>7 else 12; BG=(235,235,225)
pal=Image.open('../r5/langpootmug.png').getpalette()
def spr(a,p):
    im=Image.fromarray(a.astype('uint8'),'P'); im.putpalette(p); r=np.array(im.convert('RGB')); r[a==0]=BG
    return Image.fromarray(r).crop((x0,y0,x1,y1)).resize(((x1-x0)*k,(y1-y0)*k),Image.NEAREST)
r3=Image.open('../r3/langpootmug.png'); A3=spr(np.array(r3),r3.getpalette())
E=np.load(src) if src.endswith('.npy') else np.array(Image.open(src)); AE=spr(E,pal)
m=np.asarray(Image.open('../../model/model.png').convert('RGB'))
fg=np.abs(m.astype(int)-255).sum(2)>=30; ys,xs=np.where(fg); Y0,Y1,X0,X1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
sx=(X1-X0)/44; sy=(Y1-Y0)/48
M=Image.fromarray(m).crop((int(X0+(x0-10)*sx),int(Y0+(y0-7)*sy),int(X0+(x1-10)*sx),int(Y0+(y1-7)*sy))).resize(A3.size,Image.LANCZOS)
W=Image.new('RGB',(A3.width*3+40,A3.height+20),'white'); d=ImageDraw.Draw(W)
for i,(im,t) in enumerate(((A3,'r3'),(AE,'eind'),(M,'model (zelfde box)'))):
    W.paste(im,(i*(A3.width+20),18)); d.text((i*(A3.width+20)+2,3),t,fill=0)
    dd=ImageDraw.Draw(W)
    for x in range(x0,x1+1): dd.line([(i*(A3.width+20)+(x-x0)*k,18),(i*(A3.width+20)+(x-x0)*k,18+A3.height)],fill=(200,200,200) if x%5 else (255,120,120))
    for y in range(y0,y1+1): dd.line([(i*(A3.width+20),18+(y-y0)*k),(i*(A3.width+20)+A3.width,18+(y-y0)*k)],fill=(200,200,200) if y%5 else (255,120,120))
W.save(out); print(W.size)
