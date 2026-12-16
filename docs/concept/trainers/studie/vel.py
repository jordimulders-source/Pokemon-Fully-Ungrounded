from PIL import Image,ImageDraw;import sys,os
fs=sys.argv[2:];sc=int(os.environ.get('SC',3));cols=int(os.environ.get('COLS',8));cw=64*sc+8;ch=64*sc+20
sh=Image.new('RGB',(cols*cw,((len(fs)+cols-1)//cols)*ch),(255,255,255));d=ImageDraw.Draw(sh)
for i,f in enumerate(fs):
  im=Image.open(f+'.png');pal=f'../palettes/{f}.pal'
  if os.path.exists(pal):
    v=[int(x) for l in open(pal).read().split('\n')[3:19] for x in l.split()];im.putpalette(v)
  m=Image.new('L',im.size,0);px=im.load();mp=m.load()
  for y in range(64):
    for x in range(64): mp[x,y]=255 if px[x,y] else 0
  base=Image.new('RGB',im.size,(235,235,240));base.paste(im.convert('RGB'),mask=m)
  sh.paste(base.resize((64*sc,64*sc),Image.NEAREST),((i%cols)*cw+4,(i//cols)*ch+16));d.text(((i%cols)*cw+4,(i//cols)*ch+2),f,fill=0)
sh.save(sys.argv[1])
