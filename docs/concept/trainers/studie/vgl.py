from PIL import Image,ImageDraw;import os,sys
fs=sys.argv[2:]
def rgb(path,pal=None,box=None):
  im=Image.open(path)
  if box: im=im.crop(box)
  if pal and os.path.exists(pal): im.putpalette([int(v) for l in open(pal).read().split('\n')[3:19] for v in l.split()])
  m=Image.new('L',im.size,0);p=im.load();mp=m.load()
  for y in range(im.size[1]):
    for x in range(im.size[0]): mp[x,y]=255 if p[x,y] else 0
  b=Image.new('RGB',im.size,(235,235,240));b.paste(im.convert('RGB'),mask=m);return b
cw=192+3*96+30;ch=212;cols=2
sh=Image.new('RGB',(cols*cw,((len(fs)+1)//2)*ch),(255,255,255));d=ImageDraw.Draw(sh)
for i,f in enumerate(fs):
  x0=(i%cols)*cw;y0=(i//cols)*ch
  sh.paste(rgb(f'trainers/front_pics/{f}.png',f'trainers/palettes/{f}.pal').resize((192,192),Image.NEAREST),(x0,y0+16))
  for k in range(3):
    sh.paste(rgb(f'object_events/pics/people/{f}.png',box=(16*k,0,16*k+16,32)).resize((96,192),Image.NEAREST),(x0+196+k*96,y0+16))
  d.text((x0,y0+2),f,fill=0)
sh.save(sys.argv[1])
