"""Vel ronde 4: Nieves en Cosmo af; alle versies van Joaninha en Amara (model, a zonder gezichtswerk, b, c); alles klein naast Emerald."""
from PIL import Image, ImageDraw, ImageFont
G='docs/concept/sprites/gymleaders/'; T='graphics/trainers/front_pics/'; BG=(232,240,232)
def g(p,s,b=(0,0,64,64)):
    i=Image.open(p).crop(b); c=i.getpalette(); c[:3]=BG; i.putpalette(c); return i.convert('RGB').resize(((b[2]-b[0])*s,(b[3]-b[1])*s),0)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18); W=Image.new('RGB',(1640,2010),BG); d=ImageDraw.Draw(W); M=lambda n,r:Image.open(G+f'{n}/{r}/gemini_front.jpg').convert('RGB').resize((384,384),0)
def rij(y,L):
    for k,(t,im) in enumerate(L): d.text((20+k*406,y),t,font=F,fill=(0,0,0)); W.paste(im,(20+k*406,y+26))
rij(8,[('Nieves: ronde 2',g(G+'nieves/r2/front.png',6)),('Nieves: ronde 3',g(G+'nieves/r3/front.png',6)),('Nieves AF',g(G+'nieves/af/nieves.png',6)),('Cosmo AF',g(G+'cosmo/af/cosmo.png',6))])
for y,n,b in((430,'joaninha',(17,6,42,28)),(1090,'amara',(20,2,45,24))):
    rij(y,[(n.capitalize()+': model',M(n,'r3'))]+[(f'{n.capitalize()} {v.upper()}',g(G+f'{n}/r4/front_{v}.png',6)) for v in 'abc'])
    W.paste(Image.open(G+n+'/r3/gemini_front.jpg').convert('RGB').crop([v*16 for v in b]).resize((250,220)),(20,y+416))
    for k,v in enumerate('abc'): W.paste(g(G+f'{n}/r4/front_{v}.png',10,b),(20+(k+1)*406,y+416))
for k,p in enumerate([G+'nieves/af/nieves.png',G+'ignacio/af/ignacio.png',G+'amara/r4/front_c.png',G+'joaninha/r4/front_c.png',G+'cosmo/af/cosmo.png']+[T+n+'.png' for n in('leader_winona','elite_four_drake','battle_girl','leader_flannery','ninja_boy')]): W.paste(g(p,2),(20+k*160,1800))
d.text((20,1770),'Op gelijke grootte; rechts vijf echte Emerald-trainers',font=F,fill=(0,0,0)); W.save(G+'vel_r4.png')
