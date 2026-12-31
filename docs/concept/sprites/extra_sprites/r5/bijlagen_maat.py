#!/usr/bin/env python3
"""Bijlagen die Gemini laten zien wat groot en klein is (Jordi, 31 dec: "beschrijf aan gemini wat groot en klein is"): A = ontwerp, B = de speler en een leeg vak op dezelfde pixelmaat, met een echte sprite uit de game als voorbeeld van hoeveel detail erin past."""
from PIL import Image,ImageDraw
G='../../../../graphics/'
def key(im):
    im=im.convert('RGBA'); k=im.getpixel((0,0)); im.putdata([(0,0,0,0) if p==k else p for p in im.get_flattened_data()]); return im.crop(im.getbbox())
sp=key(Image.open(G+'protagonist/mads/walk.png').crop((0,0,16,32))); sn=key(Image.open(G+'pokemon/snorlax/overworld.png').crop((0,0,32,32)))
front=lambda s:key(Image.open(G+f'pokemon/{s}/anim_front.png').crop((0,0,64,64)))
hx=Image.open('r5/hexpress_trein_r2.png').crop((0,14,86,71)); hx=hx.crop(hx.getbbox())
def blad(naam,ont,w,h,Z,vb=None,hang=False):
    a=[o.resize((o.width*Z2,o.height*Z2),0) for o,Z2 in ont]; aw=sum(i.width for i in a)+40*len(a); n=[sp]+([vb] if vb else [])
    bw=(sum(i.width+8 for i in n)+w+10)*Z; H=max(max(i.height for i in a),(h+4)*Z)+110; V=Image.new('RGB',(aw+bw+120,H),'white'); d=ImageDraw.Draw(V); grond=H-30
    d.text((30,8),'A: design',fill='black',font_size=40); x=30
    for i in a: V.paste(i,(x,grond-i.height),i); x+=i.width+40
    x+=30; d.line((x-30,0,x-30,H),fill=(160,160,160),width=4); d.text((x,8),'B: size',fill='black',font_size=40)
    for i in n: q=i.resize((i.width*Z,i.height*Z),0); V.paste(q,(x,grond-q.height),q); x+=q.width+8*Z
    d.rectangle((x,grond-h*Z,x+w*Z,grond),outline=(220,0,0),width=5); V.save(f'r5/{naam}.png'); print(naam,V.size,'speler',sp.size)
blad('bijlage_hexpress_r3',[(front('hexpress'),6),(hx,6)],128,80,7)
blad('bijlage_skinguin_r2',[(front('skinguin'),6)],28,22,14,sn)
blad('bijlage_batango_r2',[(front('batango'),6)],14,27,14,sn)
blad('bijlage_bibuilder_r2',[(front('bibuilder'),6)],46,30,14,sn)
