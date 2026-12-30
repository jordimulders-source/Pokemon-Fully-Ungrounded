"""Vel ronde 6: Joaninha A afgewerkt in drie stappen; bovenkant van Nieves' riem."""
from PIL import Image, ImageDraw, ImageFont
G='docs/concept/sprites/gymleaders/'; T='graphics/trainers/front_pics/'; BG=(232,240,232)
def g(p,s,b=(0,0,64,64)):
    i=Image.open(p).crop(b); c=i.getpalette(); c[:3]=BG; i.putpalette(c); return i.convert('RGB').resize(((b[2]-b[0])*s,(b[3]-b[1])*s),0)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18); W=Image.new('RGB',(1640,1500),BG); d=ImageDraw.Draw(W)
for y,L,b in((8,[('Joaninha A','joaninha/r4/front_a'),('A4: huidtinten','joaninha/r6/front_a4'),('A5: + zachter oogwit','joaninha/r6/front_a5'),('A6: + mond met diepte','joaninha/r6/front_a6')],(17,8,42,30)),
             (756,[('Nieves nu','nieves/r5/front'),('N1: zoom van het lijfje','nieves/r6/front_n1'),('N2: rand aan de riem','nieves/r6/front_n2'),('N3: allebei','nieves/r6/front_n3')],(20,16,45,38))):
    for k,(t,p) in enumerate(L): d.text((20+k*406,y),t,font=F,fill=(0,0,0)); W.paste(g(G+p+'.png',6),(20+k*406,y+26)); W.paste(g(G+p+'.png',14,b),(20+k*406,y+416))
W.save(G+'vel_r6.png')
