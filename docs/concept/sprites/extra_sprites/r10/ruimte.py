#!/usr/bin/env python3
"""Werkplaats ronde 3: de lege ruimte op echte maat (240x112) met dichte deuren over de HELE opening, als bijlage. Vanuit extra_sprites: python3 r10/ruimte.py"""
import sys,os; sys.dont_write_bytecode=True
from PIL import Image,ImageDraw,ImageFont
G='../../../../graphics/pokemon/'
s=Image.open('r10_bron/stoet.jpg').convert('RGB'); z=Image.open('r10_bron/zaal_r2.jpg').convert('RGB'); print(s.size,z.size)
R=s.resize((240,112),Image.BOX); d=z.crop((722,100,1125,428))            # de twee deuren van ronde 2
x0,x1,y0,y1=52,188,17,72; w=(x1-x0)//2
q=d.resize((w,y1-y0),Image.BOX); R.paste(q,(x0,y0)); R.paste(q,(x0+w,y0))
R=R.quantize(120,method=2,dither=0).convert("RGB"); R.save('r10/ruimte.png'); R.resize((1200,560),0).save('r10/bijlage_ruimte.png')
P=[('ledinaut',(4,24,50,86)),('caterpie',(28,56,58,88)),('yanma',(52,2,92,26)),('combee',(146,2,184,26)),('whirlipede',(188,48,224,84)),('kricketot',(218,30,239,54)),('paras',(204,84,239,104)),('snom',(188,24,214,44))]
F=ImageFont.load_default(size=36); v=R.resize((1200,560),0); D=ImageDraw.Draw(v)
for n,(s_,b) in enumerate(P,1):
    b=[c*5 for c in b]; D.rectangle(b,fill='white',outline='red',width=5); D.text(((b[0]+b[2])/2,(b[1]+b[3])/2),str(n),fill='red',font=F,anchor='mm')
v.save('r10/bijlage_plekken.png')
S=Image.new('RGB',(1340,800),'white'); D=ImageDraw.Draw(S)
for n,(s_,b) in enumerate(P):
    p=G+s_+'/anim_front.png'; p=p if os.path.exists(p) else G+s_+'/front.png'
    i=Image.open(p).convert('RGBA').crop((0,0,64,64)); g=i.getpixel((0,0)); i.putdata([(0,0,0,0) if c==g else c for c in i.get_flattened_data()]); i=i.crop(i.getbbox()); i=i.resize((i.width*5,i.height*5),0)
    x,y=10+n%4*332,10+n//4*400; D.text((x,y),f'{n+1} {s_.capitalize()}',fill='black',font=F); S.paste(i,(x,y+370-i.height),i)
S.save('r10/bijlage_acht.png')
# voorbeeld van het materiaal: de beelden van ronde 1 waren wel echte bouwsels
m=Image.open('r10_bron/zaal.jpg').convert('RGB').crop((0,55,385,310)); m.resize((1155,765),0).save('r10/bijlage_beelden.png')
