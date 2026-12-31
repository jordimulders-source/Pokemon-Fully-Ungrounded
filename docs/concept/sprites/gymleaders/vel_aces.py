"""Vel: elke gymleader met de voorgestelde ace en twee alternatieven. Gebruik: python3 docs/concept/sprites/gymleaders/vel_aces.py"""
import os
from PIL import Image, ImageDraw, ImageFont
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,'../../../..')
L=[('Salvador','Ground, lv 18',['Silicobra (regional)','Sandygast','Tillegs']),
('Nieves','Ice, lv 24',['Saunowman','Clionice','Frosmoth']),
('Ignacio','Fire, lv 30',['Hitmonlee (regional)','Centiskorch','Impyre']),
('Amara','Dragon, lv 36',['Dundragoon','Altaria (regional)','Gabite']),
('Siouxsie','Poison, lv 47',['Hoatoxin','Gengas','Toxtricity']),
('Joaninha','Bug, lv 54',['Ledinaut','Krickestro','Lanymph']),
('Ray','Grass, lv 63',['Scovillain','Rowmate','Victreebel']),
('Cosmo','Cosmic, lv 75',['Singulord','Cosmodome','Solclipse'])]
def open_rgba(p):
    im=Image.open(p)
    if im.mode=='P':
        a=im.copy(); im=im.convert('RGBA'); px=im.load(); q=a.load()
        for y in range(im.height):
            for x in range(im.width):
                if q[x,y]==0: px[x,y]=(0,0,0,0)
        return im.crop((0,0,64,64))
    im=im.convert('RGBA').crop((0,0,64,64)); bg=im.getpixel((0,0))
    im.putdata([(0,0,0,0) if p==bg else p for p in im.getdata()]); return im
def mon(n):
    d=n.lower().replace(' (','_').replace(')','')
    for f in('anim_front.png','front.png'):
        for b in(d,d+'/amped'):
            p=os.path.join(R,'graphics/pokemon',b,f)
            if os.path.exists(p): return open_rgba(p)
    raise SystemExit('geen sprite: '+n)
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
W,HB=1000,300; V=Image.new('RGB',(W*2,HB*4+20),(236,236,228)); D=ImageDraw.Draw(V)
for i,(n,t,a) in enumerate(L):
    x,y=(i%2)*W,(i//2)*HB+10
    D.rounded_rectangle((x+10,y+5,x+W-10,y+HB-5),12,fill=(250,250,246))
    D.text((x+28,y+14),n,font=F(24),fill=(30,30,30)); D.text((x+28,y+44),t,font=F(17),fill=(110,110,110))
    im=open_rgba(os.path.join(H,n.lower(),'af',n.lower()+'.png')).resize((192,192),0); V.paste(im,(x+28,y+72),im)
    D.rounded_rectangle((x+240,y+18,x+475,y+HB-18),10,fill=(255,236,180))
    m=mon(a[0]).resize((192,192),0); V.paste(m,(x+262,y+30),m); D.text((x+357,y+246),a[0],font=F(17),fill=(30,30,30),anchor='mm')
    for j,k in enumerate(a[1:]):
        m=mon(k).resize((192,192),0); V.paste(m,(x+500+j*240,y+30),m); D.text((x+596+j*240,y+246),k,font=F(17),fill=(110,110,110),anchor='mm')
V.save(os.path.join(H,'vel_aces.png'))
