"""Vel 30 dec: Joaninha en Nieves af, Ray r4, modellen r4 van Salvador en Siouxsie met hun omzetting, en de vier kapsels van Siouxsie."""
from PIL import Image, ImageDraw, ImageFont
G='docs/concept/sprites/gymleaders/'; BG=(232,240,232)
def g(p,s,b=(0,0,64,64)):
    i=Image.open(p).crop(b); c=i.getpalette(); c[:3]=BG; i.putpalette(c); return i.convert('RGB').resize(((b[2]-b[0])*s,(b[3]-b[1])*s),0)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18); W=Image.new('RGB',(1640,1980),BG); d=ImageDraw.Draw(W)
M=lambda n:Image.open(G+n+'/r4/gemini_front.jpg').convert('RGB').resize((384,384)); S=lambda p:g(G+p+'.png',6)
def rij(y,L):
    for k,(t,im) in enumerate(L): d.text((20+k*406,y),t,font=F,fill=(0,0,0)); W.paste(im,(20+k*406,y+26))
rij(8,[('Joaninha A6',S('joaninha/r6/front_a6')),('A6, zachtere tint',S('joaninha/r7/front_a')),('AF: ook minder vlekken',S('joaninha/af/joaninha')),('Nieves AF (N3)',S('nieves/af/nieves'))])
b=(17,8,42,30)
for k,p in enumerate(['r6/front_a6','r7/front_a','af/joaninha']): W.paste(g(G+f'joaninha/{p}.png',14,b),(20+k*406,424))
W.paste(g(G+'nieves/af/nieves.png',14,(20,16,45,38)),(20+3*406,424))
rij(750,[('Ray: model ronde 4',M('ray')),('Ray: sprite',S('ray/r4/front')),('Salvador: model ronde 4',M('salvador')),('Salvador: sprite',S('salvador/r4/front'))])
rij(1170,[('Siouxsie: model ronde 4',M('siouxsie')),('Siouxsie: sprite',S('siouxsie/r4/front'))])
W.paste(g(G+'ray/r4/front.png',16,(20,2,44,26)),(20+2*406,1196)); d.text((20+2*406,1170),'Ray van dichtbij',font=F,fill=(0,0,0))
rij(1590,[(f'Kapsel ronde {r}',g(G+f'siouxsie/r{r}/front.png',9,c)) for r,c in((1,(18,0,56,36)),(2,(14,0,52,36)),(3,(16,2,54,38)),(4,(14,2,52,38)))])
W.save(G+'vel_r7.png')
