import sys; from PIL import Image, ImageDraw
src,x0,y0,x1,y1,out=sys.argv[1],*map(int,sys.argv[2:6]),sys.argv[6]
f=20
im=Image.open(src).convert('RGBA'); bg=Image.new('RGBA',im.size,(235,235,225,255)); bg.alpha_composite(im)
c=bg.crop((x0,y0,x1,y1)).resize(((x1-x0)*f,(y1-y0)*f),Image.NEAREST)
W,H=c.size; C=Image.new('RGB',(W+30,H+30),(255,255,255)); C.paste(c,(30,30)); d=ImageDraw.Draw(C)
for i,x in enumerate(range(x0,x1)):
  d.text((30+i*f+3,10),str(x%100),fill=(0,0,0))
  d.line([(30+i*f,30),(30+i*f,30+H)],fill=(160,160,160))
for j,y in enumerate(range(y0,y1)):
  d.text((2,30+j*f+5),str(y),fill=(0,0,0)); d.line([(30,30+j*f),(30+W,30+j*f)],fill=(160,160,160))
C.save(out)
