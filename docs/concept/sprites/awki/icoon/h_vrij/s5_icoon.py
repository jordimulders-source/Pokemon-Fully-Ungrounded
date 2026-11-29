# Stap 5: basis (0.55, offset 0, rand-omlijning) + gelogde pixelfix, plaatsen in 32x32, frame 2, uitvoer.
import numpy as np, sys
from PIL import Image
from s3_reductie import reduce, PAL
from s4_rand import rand
o=rand(reduce(0.55,0,0))
FIXES=[((10,5),3,15,'zwarte oogrand onder de glans (model natief rij 32, x20-22) ging op in de witte wang; nu leest het oog los van de wang'),
       ((11,1),6,2,'lichtgrijze snavelpunt (model natief y33, x12-13) was weggestemd door bruin; snavel weer herkenbaar')]
for (y,x),old,new,why in FIXES:
  assert o[y,x]==old,(y,x,o[y,x]); o[y,x]=new
H,W=o.shape
def plaats(dy):
  f=np.zeros((32,32),int); x0=(32-W)//2; y0=28-(H-1)+dy; x0=(32-W)//2
  for y in range(H):
    for x in range(W):
      if o[y,x]: f[y0+y,x0+x]=o[y,x]
  return f
ic=np.vstack([plaats(0),plaats(1)])
im=Image.new('P',(32,64)); im.putpalette(sum(PAL,())); im.putdata(ic.flatten().tolist())
im.info['transparency']=0; im.save('icon.png',transparency=0)
im.convert('RGB').resize((256,512),0).save('icon_8x.png')
# vel: eigen icoon tussen echte vogeliconen, 1x en 8x, beide frames
names=['pidgeotto','fletchinder','staravia','tranquill','corvisquire']
R='../../../../../../graphics/pokemon/'
ics=[Image.open(R+n+'/icon.png').convert('RGBA') for n in names[:2]]+[im.convert('RGBA')]+[Image.open(R+n+'/icon.png').convert('RGBA') for n in names[2:]]
bg=(98,156,131)
V=Image.new('RGB',(6*32*8+7*8,64*8+64+3*16),bg)
for i,c in enumerate(ics):
  x=8+i*(32*8+8)
  V.paste(c.resize((256,512),0),(x,8),c.resize((256,512),0))
  V.paste(c,(x+100,512+24),c)
V.save('vel.png')
print('maat',W,'x',H)
