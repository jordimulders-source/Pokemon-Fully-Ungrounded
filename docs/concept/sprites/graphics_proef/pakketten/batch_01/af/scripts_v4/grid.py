import sys; from PIL import Image, ImageDraw
f,o,y0,y1,x0,x1=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:7])
im=Image.open(f).convert('RGB').crop((x0,y0,x1,y1)); Z=16
im=im.resize((im.width*Z,im.height*Z),0); d=ImageDraw.Draw(im)
for y in range(y1-y0):
  d.line([(0,y*Z),(im.width,y*Z)],fill=(200,200,200)); d.text((1,y*Z+2),str(y+y0),fill=(255,0,0))
for x in range(x1-x0):
  d.line([(x*Z,0),(x*Z,im.height)],fill=(200,200,200)); d.text((x*Z+2,im.height-12 if x%2 else 2),str(x+x0),fill=(0,0,255))
im.save(o)
