"""Overzichtsvel route 1 (28 nov): per soort front 2x | origineel icoon 4x | ons frame 1 en 2 4x; onderaan alles op 1x en 3x."""
import sys; sys.path.insert(0,'/home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites/icoon_proefrit'); import route1 as R
from PIL import Image, ImageDraw
S='docs/concept/sprites/'
L=[('Oddish (reg.)','oddish',4,S+'oddish_regional/af/oddish_regional.png',S+'oddish_regional/icoon/af/icon.png',0),
   ('Staryu (reg.)','staryu',2,S+'staryu_regional/staryu/af/staryu_regional.png',S+'staryu_regional/staryu/icoon/af/icon.png',5),
   ('Starmie (reg.)','starmie',2,S+'staryu_regional/starmie/af/starmie_regional.png',S+'staryu_regional/starmie/icoon/af/icon.png',5),
   ('Grimer (reg.)','grimer',2,S+'grimer_hoenn/af/grimer_hoenn.png',S+'grimer_hoenn/icoon/af/icon.png',5),
   ('Muk (reg.)','muk',2,S+'muk_hoenn/af/muk_hoenn.png',S+'muk_hoenn/icoon/af/icon.png',5),
   ('Abra (reg.)','abra',2,S+'abra_regional/af/abra_regional.png',S+'abra_regional/icoon/af/icon.png',2),
   ('Mr. Mime bokser','mr_mime',0,S+'mrmime_regional/bokser/af/bokser.png',S+'mrmime_regional/bokser/icoon/af/icon.png',0),
   ('Silicobra Uyuni','silicobra',1,S+'silicobra_uyuni/af/silicobra_uyuni.png',S+'silicobra_uyuni/icoon/af/icon.png',3)]
def ic(path,pk):
    im=Image.open(R.RT+path).copy(); return R.rgba(im,R.pal(pk))
RH=140; W=Image.new('RGB',(130+128+20+128+20+128+10+128+20,len(L)*RH+130+20+100),R.BG); d=ImageDraw.Draw(W)
for i,(naam,orig,op,front,icon,pk) in enumerate(L):
    y=i*RH+6; d.text((4,y+60),naam,fill=(0,0,0))
    f=R.front_rgba(front).resize((128,128),Image.NEAREST); W.paste(f,(130,y),f)
    o=ic('graphics/pokemon/%s/icon.png'%orig,op).crop((0,0,32,32)).resize((128,128),Image.NEAREST); W.paste(o,(278,y),o)
    n=ic(icon,pk)
    for k in range(2):
        c=n.crop((0,32*k,32,32*k+32)).resize((128,128),Image.NEAREST); W.paste(c,(426+k*138,y),c)
y0=len(L)*RH+10
for i,(naam,orig,op,front,icon,pk) in enumerate(L):
    n=ic(icon,pk).crop((0,0,32,32))
    W.paste(n,(10+i*36,y0),n)
    b=n.resize((96,96),Image.NEAREST); W.paste(b,(10+(i%6)*100,y0+40+(i//6)*100),b)
W.save(R.RT+S+'icoon_proefrit/batch_route1.png'); print(W.size)
