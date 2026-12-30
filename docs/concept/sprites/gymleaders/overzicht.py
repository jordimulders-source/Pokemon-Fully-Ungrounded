"""Overzicht: elke gymleader met ace, level, gymtype en badge. Gebruik: python3 docs/concept/sprites/gymleaders/overzicht.py"""
import os
from PIL import Image, ImageDraw, ImageFont
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,'../../../..')
L=[('Salvador','Salterra','ground','silicobra_regional','Silicobra',18,'Shaker'),
('Nieves','Helado Heights','ice','gnometrotter_ice','Gnometrotter',24,'Cone'),
('Ignacio','San Picante','fire','blasphlamous','Blasphlamous',30,'Fuse'),
('Amara','Las Ruincas','dragon','altaria_regional','Altaria',36,'Gong'),
('Siouxsie','Malos Aires','poison','buzzquito','Buzzquito',47,'Plague'),
('Joaninha','Rio de Saudade','bug','ledinaut','Ledinaut',54,'Spot'),
('Ray','Switi Moksi City','grass','pitarex','Pitarex',63,'Stew'),
('Cosmo','Astrazonas','cosmic','cosmodome','Cosmodome',75,'Orbit')]
KL=dict(ground=(196,150,84),ice=(120,200,216),fire=(232,112,64),dragon=(104,96,216),poison=(160,88,184),bug=(150,176,48),grass=(96,176,88),cosmic=(52,56,120))
def doorzichtig(im):
    if im.mode=='P':
        m=Image.new('L',im.size); m.putdata([255 if v else 0 for v in im.tobytes()]); im=im.convert('RGBA'); im.putalpha(m); return im
    im=im.convert('RGBA')
    if im.getpixel((0,0))[3]:
        bg=im.getpixel((0,0)); px=im.load()
        for y in range(im.height):
            for x in range(im.width):
                if px[x,y]==bg: px[x,y]=(0,0,0,0)
    return im
O=lambda p:doorzichtig(Image.open(os.path.join(R,p)))
F=lambda s,b=True:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
badges=Image.open(os.path.join(R,'docs/concept/interface/badges/af/badges.png'))
W,B=760,400; V=Image.new('RGB',(W*2+20,B*4+20),(24,30,48)); D=ImageDraw.Draw(V)
def zet(im,s,cx,onder):
    b=im.getbbox(); im=im.crop(b).resize(((b[2]-b[0])*s,(b[3]-b[1])*s),0); V.paste(im,(cx-im.width//2,onder-im.height),im)
for i,(n,stad,t,map_,ace,lv,bd) in enumerate(L):
    x,y=10+(i%2)*W,10+(i//2)*B; k=KL[t]; licht=tuple((c+3*250)//4 for c in k)
    D.rounded_rectangle((x+8,y+8,x+W-8,y+B-8),16,fill=licht); D.rounded_rectangle((x+8,y+8,x+W-8,y+76),16,fill=k); D.rectangle((x+8,y+58,x+W-8,y+76),fill=k)
    D.text((x+30,y+42),f'{i+1}  {n}',font=F(30),fill='white',anchor='lm'); D.text((x+W-170,y+42),stad,font=F(19),fill='white',anchor='rm')
    ti=O(f'graphics/types/{t}.png').crop((0,0,32,16)).resize((128,64),0); V.paste(ti,(x+W-152,y+10),ti)
    voet=y+322
    zet(O(f'docs/concept/sprites/gymleaders/{n.lower()}/af/{n.lower()}.png'),3,x+130,voet)
    zet(O(f'graphics/pokemon/{map_}/anim_front.png').crop((0,0,64,64)),3,x+365,voet)
    zet(doorzichtig(badges.crop((i*16,0,i*16+16,16))),8,x+628,y+262)
    D.text((x+130,y+356),n,font=F(23),fill=(30,30,40),anchor='mm')
    D.text((x+365,y+346),ace,font=F(23),fill=(30,30,40),anchor='mm'); D.text((x+365,y+373),f'Lv. {lv}',font=F(19),fill=(80,80,95),anchor='mm')
    D.text((x+628,y+300),bd+' Badge',font=F(21),fill=(30,30,40),anchor='mm')
V.save(os.path.join(H,'overzicht.png'))
