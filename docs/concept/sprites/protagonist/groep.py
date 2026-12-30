"""Groepsfoto van de negen protagonisten (frontsprites op ware grootte, 5x vergroot). Gebruik: python3 docs/concept/sprites/protagonist/groep.py"""
import os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); G=os.path.join(H,'../../../../graphics/protagonist/')
B=Image.open(os.path.join(H,'../../gevechtsachtergronden/r5/A_avond.png')).convert('RGB')
W,HH=288,172; V=Image.new('RGB',(W,HH)); k=B.crop((0,0,240,112))
for x in range(W):   # zijkanten en grond doortrekken door te spiegelen
    q=x-24; q=-q-1 if q<0 else (479-q if q>239 else q)
    for y in range(HH): V.putpixel((x,y),k.getpixel((q,y if y<112 else 111-(y-112)%40)))
def los(n):
    i=Image.open(G+n+'/front.png'); m=Image.new('L',i.size); m.putdata([255 if v else 0 for v in i.get_flattened_data()]); r=i.convert('RGBA'); r.putalpha(m); return r.crop(m.getbbox())
def zet(n,cx,voet):
    f=los(n); x=cx-f.width//2
    for yy in range(-2,3):          # schaduw op de grond
        b=int(15*(1-(yy/3)**2)**.5)
        for xx in range(-b,b+1):
            q=(cx+xx,voet+yy-1)
            if 0<=q[0]<W and q[1]<HH: V.putpixel(q,tuple(c*7//10 for c in V.getpixel(q)))
    V.paste(f,(x,voet-f.height),f)
for n,x in(('juninho',38),('carlos',90),('xzoyc',144),('donna',198),('ophelie',250)): zet(n,x,108)
for n,x in(('mads',52),('eduardo',116),('selena',172),('kylie',232)): zet(n,x,164)
V.resize((W*5,HH*5),0).save(os.path.join(H,'groep.png'))
