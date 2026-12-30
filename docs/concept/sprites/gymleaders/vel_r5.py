"""Vel ronde 5: Nieves met riem, Amara af, Joaninha A met drie soorten ogen; klein naast Emerald."""
from PIL import Image, ImageDraw, ImageFont
G='docs/concept/sprites/gymleaders/'; T='graphics/trainers/front_pics/'; BG=(232,240,232)
def g(p,s,b=(0,0,64,64)):
    i=Image.open(p).crop(b); c=i.getpalette(); c[:3]=BG; i.putpalette(c); return i.convert('RGB').resize(((b[2]-b[0])*s,(b[3]-b[1])*s),0)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18); W=Image.new('RGB',(1640,1420),BG); d=ImageDraw.Draw(W)
def rij(y,L):
    for k,(t,im) in enumerate(L): d.text((20+k*406,y),t,font=F,fill=(0,0,0)); W.paste(im,(20+k*406,y+26))
rij(8,[('Joaninha A, vorige',g(G+'joaninha/r4/front_a.png',6))]+[(f'Joaninha A{k}',g(G+f'joaninha/r5/front_a{k}.png',6)) for k in(1,2,3)])
for k,p in enumerate(['r4/front_a']+[f'r5/front_a{k}' for k in(1,2,3)]): W.paste(g(G+f'joaninha/{p}.png',14,(17,8,42,30)),(20+k*406,424))
rij(756,[('Nieves, vorige riem',g(G+'nieves/r4/front.png',6)),('Nieves, nieuwe riem',g(G+'nieves/af/nieves.png',6)),('riem van dichtbij',g(G+'nieves/af/nieves.png',14,(19,18,46,42))),('Amara AF',g(G+'amara/af/amara.png',6))])
d.text((20,1175),'Op gelijke grootte; rechts vier echte Emerald-trainers',font=F,fill=(0,0,0))
for k,p in enumerate([G+'nieves/af/nieves.png',G+'ignacio/af/ignacio.png',G+'amara/af/amara.png',G+'joaninha/r5/front_a2.png',G+'cosmo/af/cosmo.png']+[T+n+'.png' for n in('leader_winona','elite_four_drake','battle_girl','leader_flannery')]): W.paste(g(p,3),(k*180,1210))
W.save(G+'vel_r5.png')
