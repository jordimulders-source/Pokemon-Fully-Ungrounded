"""Alle rondes van de gymleaders op één vel: model van de laatste ronde en de sprites van elke ronde; onderaan ronde 3 (en Ignacio af) op gelijke grootte naast Emerald."""
from PIL import Image, ImageDraw, ImageFont
G='docs/concept/sprites/gymleaders/'; T='graphics/trainers/front_pics/'; BG=(232,240,232); S=320
def g(p,s):
    i=Image.open(p).crop((0,0,64,64)); c=i.getpalette(); c[:3]=BG; i.putpalette(c); return i.convert('RGB').resize((64*s,64*s),0)
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s); L=['salvador','nieves','amara','siouxsie','joaninha','ray','cosmo']
W=Image.new('RGB',(4*(S+12)+12,len(L)*(S+38)+330),BG); d=ImageDraw.Draw(W)
for r,n in enumerate(L):
    y=r*(S+38)+34; d.text((14,y-30),n.capitalize(),font=F(22),fill=(0,0,0))
    W.paste(Image.open(G+n+'/r3/gemini_front.jpg').convert('RGB').resize((S,S),0),(12,y)); d.text((190,y-24),'model ronde 3',font=F(14),fill=(90,90,90))
    for k in (3,2,1): x=(4-k)*(S+12)+12; W.paste(g(G+f'{n}/r{k}/front.png',5),(x,y)); d.text((x+6,y-24),f'sprite ronde {k}',font=F(16),fill=(0,0,0) if k==3 else (120,120,120))
y=len(L)*(S+38)+34; d.text((14,y-30),'Ronde 3 met Ignacio, onderaan echte Emerald-trainers',font=F(18),fill=(0,0,0))
for k,p in enumerate([G+'salvador/r3/front.png',G+'nieves/r3/front.png',G+'ignacio/af/ignacio.png']+[G+n+'/r3/front.png' for n in L[2:]]): W.paste(g(p,2),(20+k*164,y))
for k,n in enumerate(['leader_flannery','leader_winona','leader_brawly','elite_four_drake','leader_norman','pokemon_ranger_f','leader_wattson','ninja_boy']): W.paste(g(T+n+'.png',2),(20+k*164,y+145))
W.save(G+'vel_r3.png')
