import sys; from PIL import Image, ImageDraw
S,ox,oy=map(float,sys.argv[1:4]); y0,y1,x0,x1=map(int,sys.argv[4:8]); out=sys.argv[8]
m=Image.open('../../model/model.png').convert('RGB')
f=20
c=m.crop((int(ox+x0*S),int(oy+y0*S),int(ox+x1*S),int(oy+y1*S))).resize(((x1-x0)*f,(y1-y0)*f),Image.LANCZOS)
C=Image.new('RGB',(c.width+30,c.height+30),(255,255,255)); C.paste(c,(30,30)); d=ImageDraw.Draw(C)
for i,x in enumerate(range(x0,x1)):
  d.text((30+i*f+3,10),str(x%100),fill=(0,0,0)); d.line([(30+i*f,30),(30+i*f,30+c.height)],fill=(255,150,150) if x%5==0 else (190,190,190))
for j,y in enumerate(range(y0,y1)):
  d.text((2,30+j*f+5),str(y),fill=(0,0,0)); d.line([(30,30+j*f),(30+c.width,30+j*f)],fill=(255,150,150) if y%5==0 else (190,190,190))
C.save(out)
