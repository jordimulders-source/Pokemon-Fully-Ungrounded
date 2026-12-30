"""Overzichtsvel route 1 (28 nov): per soort front 2x | origineel icoon 4x | voor (af_oud) frame 1+2 4x | na (af, schaduwronde) frame 1+2 4x;
onderaan alle na-iconen op 1x en 3x."""
OUDPAL={'oddish':0}
import sys; sys.path.insert(0,'/home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites/icoon_proefrit'); import route1 as R
from PIL import Image, ImageDraw
S='docs/concept/sprites/'
L=[('Oddish (reg.)','oddish',4,S+'oddish_regional/af/oddish_regional.png',S+'oddish_regional/icoon/af/icon.png',3),
   ('Staryu (reg.)','staryu',2,S+'staryu_regional/staryu/af/staryu_regional.png',S+'staryu_regional/staryu/icoon/af/icon.png',5),
   ('Starmie (reg.)','starmie',2,S+'staryu_regional/starmie/af/starmie_regional.png',S+'staryu_regional/starmie/icoon/af/icon.png',5),
   ('Grimer (reg.)','grimer',2,S+'grimer_regional/af/grimer_regional.png',S+'grimer_regional/icoon/af/icon.png',5),
   ('Muk (reg.)','muk',2,S+'muk_regional/af/muk_regional.png',S+'muk_regional/icoon/af/icon.png',5),
   ('Abra (reg.)','abra',2,S+'abra_regional/af/abra_regional.png',S+'abra_regional/icoon/af/icon.png',2),
   ('Mr. Mime bokser','mr_mime',0,S+'mr_mime_regional/bokser/af/mr_mime_regional.png',S+'mr_mime_regional/bokser/icoon/af/icon.png',0),
   ('Silicobra Uyuni','silicobra',1,S+'silicobra_regional/af/silicobra_regional.png',S+'silicobra_regional/icoon/af/icon.png',3)]
def ic(path,pk):
    im=Image.open(R.RT+path).copy(); return R.rgba(im,R.pal(pk))
RH=140; W=Image.new('RGB',(130+148*6+10,len(L)*RH+30+130+20+100),R.BG); d=ImageDraw.Draw(W)
for t,x in [('front',130),('origineel',278),('voor f1',426),('voor f2',574),('na f1',722),('na f2',870)]: d.text((x+40,4),t,fill=(0,0,0))
for i,(naam,orig,op,front,icon,pk) in enumerate(L):
    y=i*RH+24; d.text((4,y+60),naam,fill=(0,0,0))
    f=R.front_rgba(front).resize((128,128),Image.NEAREST); W.paste(f,(130,y),f)
    o=ic('graphics/pokemon/%s/icon.png'%orig,op).crop((0,0,32,32)).resize((128,128),Image.NEAREST); W.paste(o,(278,y),o)
    for kol,(pad,pp) in enumerate([(icon.replace('/af/','/af_oud/'),OUDPAL.get(orig,pk)),(icon,pk)]):
        n=ic(pad,pp)
        for k in range(2):
            c=n.crop((0,32*k,32,32*k+32)).resize((128,128),Image.NEAREST); W.paste(c,(426+kol*296+k*148,y),c)
y0=len(L)*RH+34
for i,(naam,orig,op,front,icon,pk) in enumerate(L):
    n=ic(icon,pk).crop((0,0,32,32))
    W.paste(n,(10+i*36,y0),n)
    b=n.resize((96,96),Image.NEAREST); W.paste(b,(10+(i%6)*100,y0+40+(i//6)*100),b)
W.save(R.RT+S+'icoon_proefrit/batch_route1.png'); print(W.size)
