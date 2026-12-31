"""Battle Girl: palette swap (Jordi, 31 dec: "meer een latina uiterlijk"). Repo-root: python3 docs/concept/sprites/trainers_sielo/battle_girl/kleur_r1.py
Alleen kleuren; pixels blijven, op de grondschaduw na (index 6 -> vrije index 7, zodat die niet met het haar meekleurt).
Haar, handschoenen en schoenen delen index 5, 6 en 8. Outfit (10, 11, 13) onveranderd."""
from PIL import Image, ImageDraw, ImageFont
M='docs/concept/sprites/trainers_sielo/battle_girl/r1/'
o=Image.open('graphics/trainers/front_pics/battle_girl.png')
V={'A':('lichtbruine huid, bruin haar',{1:(246,197,156),2:(222,156,106),3:(172,106,74),4:(90,49,41),5:(148,90,57),6:(98,57,41),8:(49,32,32)}),
'B':('bruine huid, donkerbruin haar',{1:(230,172,123),2:(197,131,82),3:(148,90,57),4:(82,41,32),5:(123,74,57),6:(74,41,41),8:(41,24,32)}),
'C':('bruine huid, zwart haar',{1:(230,172,123),2:(197,131,82),3:(148,90,57),4:(82,41,32),5:(106,98,115),6:(57,49,65),8:(32,24,41)})}
def rgba(i):
    p=i.getpalette(); u=Image.new('RGBA',i.size); u.putdata([(0,0,0,0) if v==0 else tuple(p[v*3:v*3+3])+(255,) for v in i.get_flattened_data()]); return u
S=6; W=64*S+20; f=lambda z:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',z)
vel=Image.new('RGB',(W*2,(64*S+60)*2),(246,242,233)); d=ImageDraw.Draw(vel)
uit=[('Nu',o)]
for n,(t,k) in V.items():
    i=o.copy(); px=i.load()
    for y in range(57,64):
        for x in range(64):
            if px[x,y]==6: px[x,y]=7
    p=i.getpalette(); p[21:24]=[65,65,90]
    for j,c in k.items(): p[j*3:j*3+3]=c
    i.putpalette(p); i.save(M+n.lower()+'.png'); uit.append((n+': '+t,i))
for q,(t,i) in enumerate(uit):
    x=q%2*W+10; y=q//2*(64*S+60)+50; a=rgba(i).resize((64*S,64*S),0)
    d.rectangle((x,y,x+64*S,y+64*S),fill=(222,240,214)); vel.paste(a,(x,y),a); d.text((x,y-34),t,font=f(18),fill=(50,40,35))
vel.save(M+'vel.png')
