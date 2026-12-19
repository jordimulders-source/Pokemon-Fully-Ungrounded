# Picaraio-rug: alleen de voelsprieten van de front spiegelen en op het Gemini-resultaat (nat2) plakken (Jordi 19 dec).
# gebruik: sprieten_plakken.py X0 DY uit.png
import sys
from PIL import Image
W='docs/concept/sprites/graphics_proef/rug_werk/picaraio/'
fr=Image.open('docs/concept/sprites/picapau_evo/af/picaraio.png').convert('RGBA')
r=Image.open(W+'nat2.png').convert('RGBA')
pal=sorted({p[:3] for p in fr.get_flattened_data() if p[3]>128})
def near(c): return min(pal,key=lambda q:sum((a-b)**2 for a,b in zip(c,q)))
out=Image.new('RGBA',(64,64),(0,0,0,0))
for y in range(63):
  for x in range(63):
    p=r.getpixel((x,y))
    if p[3]<128 or min(p[:3])>235: continue
    out.putpixel((x,y+1),near(p[:3])+(255,))
ink=(24,20,16)
def opq(x,y): return 0<=x<64 and 0<=y<64 and fr.getpixel((x,y))[3]>128
def isink(x,y): return opq(x,y) and fr.getpixel((x,y))[:3]==ink
# spriet = zwarte pixel boven de kop zonder gekleurde buur
mask=[(x,y) for y in range(0,11) for x in range(17,48) if isink(x,y)
      and not any(opq(x+dx,y+dy) and not isink(x+dx,y+dy) for dx,dy in((1,0),(-1,0),(0,1),(0,-1)))]
X0=int(sys.argv[1]); DY=int(sys.argv[2])
for x,y in mask:
  X,Y=X0-x,y+DY
  if 0<=X<64 and 0<=Y<64: out.putpixel((X,Y),ink+(255,))
out.save(sys.argv[3])
print(len(mask),'spriet-pixels')
