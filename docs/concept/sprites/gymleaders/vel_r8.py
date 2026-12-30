"""Alle rondes van Siouxsie naast elkaar, Salvador r5, en de hele groep op gelijke grootte."""
from PIL import Image, ImageDraw, ImageFont
G='docs/concept/sprites/gymleaders/'; T='graphics/trainers/front_pics/'; BG=(232,240,232)
def g(p,s,b=(0,0,64,64)):
    i=Image.open(p).crop(b); c=i.getpalette(); c[:3]=BG; i.putpalette(c); return i.convert('RGB').resize(((b[2]-b[0])*s,(b[3]-b[1])*s),0)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18); W=Image.new('RGB',(1640,2010),BG); d=ImageDraw.Draw(W)
V=[('Ronde 1','r1',(18,0,56,34)),('Ronde 1, bijgewerkt','r1b',(18,0,56,34)),('Ronde 2','r2',(14,0,52,34)),('Ronde 3','r3',(16,2,54,36)),('Ronde 4','r4',(14,2,52,36)),('Ronde 5','r5',(13,1,51,35))]
for k,(t,r,b) in enumerate(V):
    x=20+k%3*540; y=8+k//3*400; d.text((x,y),t,font=F,fill=(0,0,0)); p=G+f'siouxsie/{r}/front.png'; W.paste(g(p,5),(x-30,y+30)); W.paste(g(p,6,b),(x+282,y+70))
y=820; d.text((20,y),'Salvador: model ronde 5',font=F,fill=(0,0,0)); W.paste(Image.open(G+'salvador/r5/gemini_front.jpg').convert('RGB').resize((512,512)),(20,y+30))
d.text((560,y),'Salvador: sprite',font=F,fill=(0,0,0)); W.paste(g(G+'salvador/af/salvador.png',8),(560,y+30)); d.text((1110,y),'van dichtbij',font=F,fill=(0,0,0)); W.paste(g(G+'salvador/af/salvador.png',18,(18,1,46,29)),(1110,y+30))
d.text((20,1390),'De gymleaders op volgorde, met Siouxsie ronde 1',font=F,fill=(0,0,0)); d.text((20,1690),'Echte Emerald-trainers',font=F,fill=(0,0,0))
for k,p in enumerate(['salvador/af/salvador','nieves/af/nieves','ignacio/af/ignacio','amara/af/amara','siouxsie/r1b/front','joaninha/af/joaninha','ray/r4/front','cosmo/af/cosmo']): W.paste(g(G+p+'.png',3),(10+k*202,1425))
for k,n in enumerate(['sailor','leader_winona','leader_flannery','elite_four_drake','elite_four_phoebe','battle_girl','leader_wattson','ninja_boy']): W.paste(g(T+n+'.png',3),(10+k*202,1725))
W.save(G+'vel_r8.png')
