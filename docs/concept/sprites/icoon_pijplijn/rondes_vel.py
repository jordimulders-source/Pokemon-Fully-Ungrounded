"""Rondesvel per soort voor Jordi (ICOON_WERKWIJZE §0 nr. 27): alle varianten_8x.png onder elkaar.
python3 rondes_vel.py <uit.png> <icoonmap>:f1,f2,... [...]  (vanuit docs/concept/sprites)"""
import sys; from PIL import Image, ImageDraw
# stapel.py uit.png soortpad:r1,r2 ...
out=sys.argv[1]; ims=[]
for a in sys.argv[2:]:
    pad,rs=a.split(':')
    for r in rs.split(','):
        im=Image.open(f'{pad}/{r}/varianten_8x.png').convert('RGB'); ims.append((f'{pad} {r}',im))
W=max(i.width for _,i in ims); H=sum(i.height+16 for _,i in ims)
V=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(V); y=0
for t,i in ims: d.text((4,y+2),t,fill=(200,0,0)); V.paste(i,(0,y+14)); y+=i.height+16
V.save(out)
