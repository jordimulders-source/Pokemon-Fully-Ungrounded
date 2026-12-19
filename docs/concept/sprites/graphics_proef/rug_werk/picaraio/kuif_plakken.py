# Picaraio-rug: kuif van de front spiegelen en op het Gemini-resultaat (nat2) plakken (Jordi 19 dec).
import sys
from PIL import Image
W='docs/concept/sprites/graphics_proef/rug_werk/picaraio/'
fr=Image.open('docs/concept/sprites/'+'picapau_evo/af/picaraio.png').convert('RGBA')
r=Image.open(W+'nat2.png').convert('RGBA')
# rug naar frontpalet
pal=sorted({p[:3] for p in fr.get_flattened_data() if p[3]>128})
def near(c): return min(pal,key=lambda q:sum((a-b)**2 for a,b in zip(c,q)))
out=Image.new('RGBA',(64,64),(0,0,0,0))
for y in range(63):
  for x in range(63):
    p=r.getpixel((x,y))
    if p[3]<128 or min(p[:3])>235: continue
    out.putpixel((x,y+1),near(p[:3])+(255,))
X0=int(sys.argv[1]); DY=int(sys.argv[2]); CUT=int(sys.argv[3])
# oude kuif weg: alles boven de kop tussen x 32..44
for y in range(0,CUT):
  for x in range(31,46): out.putpixel((x,y),(0,0,0,0))
crest={(104,48,24),(150,72,38),(24,20,16)}
for y in range(0,int(sys.argv[5]) if len(sys.argv)>5 else 15):
  for x in range(8,16):
    p=fr.getpixel((x,y))
    if p[3]>128 and p[:3] in crest:
      out.putpixel((X0-x,y+DY),p)
out.save(sys.argv[4])
# naad: kop-omlijning direct onder de kuif wordt kuifkleur (zoals op de front loopt de kuif zonder lijn over in de kop)
out=Image.open(sys.argv[4]).convert('RGBA')
ink=(24,20,16); C=(150,72,38)
ys=[y+DY for y in range(0,int(sys.argv[5]) if len(sys.argv)>5 else 15)]
for x in range(30,50):
  col=[y for y in ys if out.getpixel((x,y))[3] and out.getpixel((x,y))[:3]!=ink]
  if not col: continue
  yb=max(col)+1
  while yb<63 and out.getpixel((x,yb))[:3]==ink and out.getpixel((x,yb))[3]:
    below=out.getpixel((x,yb+1))
    if below[3] and below[:3]!=ink: out.putpixel((x,yb),C+(255,))
    yb+=1
out.save(sys.argv[4])
