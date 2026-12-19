"""Picaraio-rug: kop van de front gespiegeld op de Gemini-rug (Jordi 19 dec: "de hoofdvorm te spiegelen ... en die erop te plakken")."""
import sys
from PIL import Image
D='docs/concept/sprites/graphics_proef/rug_werk/picaraio/'
fr=Image.open('docs/concept/sprites/picapau_evo/af/picaraio.png').convert('RGBA')
rug=Image.open(D+'picaraio_nat.png').convert('RGBA')
dx,dy=int(sys.argv[1]),int(sys.argv[2])   # verschuiving van de gespiegelde kop
# kopmasker op de front (x 9..27, y 1..19), zonder het staartkoord bovenop
kop=[]
for y in range(1,20):
    for x in range(9,28):
        p=fr.getpixel((x,y))
        if p[3]==0: continue
        if y<6 and x>=17: continue          # koord
        if y==6 and x>=21: continue          # koord
        kop.append((x,y,p))
# oude kop + kuif weg
W=rug.copy()
for y in range(6,27):
    for x in range(31,50):
        W.putpixel((x,y),(0,0,0,0))
for x,y,p in kop:
    nx,ny=63-x+dx,y+dy
    if 0<=nx<64 and 0<=ny<64: W.putpixel((nx,ny),p)
W.save(D+f'kop_{dx}_{dy}.png')
W.resize((640,640),Image.NEAREST).save(D+f'kop_{dx}_{dy}_10x.png')
