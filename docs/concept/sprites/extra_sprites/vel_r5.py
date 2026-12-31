#!/usr/bin/env python3
"""Vellen van de tien beelden van 31 dec (ochtend): Wagogogon sprite/Gemini/bewerking, en alles op ware grootte naast de speler."""
from PIL import Image,ImageDraw
G='../../../../graphics/'
def key(im):
    im=im.convert('RGBA'); k=im.getpixel((0,0)); im.putdata([(0,0,0,0) if p==k else p for p in im.get_flattened_data()]); return im
V=Image.new('RGB',(1536,416),(150,150,165)); d=ImageDraw.Draw(V)
for i,(t,im) in enumerate((('Sprite',key(Image.open(G+'pokemon/wagogogon/anim_front.png').crop((0,0,64,64)))),('Gemini ronde 2',Image.open('r5/wagogogon_wagon_r2.png').crop((0,0,128,96))),('Nu: recht van opzij, wielen van gas',Image.open('r5/wagogogon_wagon_r2_d.png').crop((0,0,128,96))))):
    q=im.resize((im.width*4,im.height*4),0); V.paste(q,(i*512+(512-q.width)//2,30+384-q.height),q); d.text((i*512+8,6),t,fill='black',font_size=20)
V.save('r5/vel_wagogogon.png')
L=[('speler',key(Image.open(G+'protagonist/mads/walk.png').crop((0,0,16,32))))]
def eerste(n,hb=1,v=1,b=0):
    im=Image.open(f'r5/{n}.png').convert('RGBA'); w=im.width//hb; im=im.crop((w*b,0,w*b+w,im.height//v)); return im.crop(im.getbbox())
for t,a in (('Hexpress',('hexpress_trein_r2',2,2)),('Wagogogon',('wagogogon_wagon_r2_d',4)),('Swablu',('swablu_vliegt_r2',3)),('Singulord',('singulord_verte_r2',)),('Regiaqua',('regiaqua_kolk_c',2,1,1)),('Skinguin',('skinguin_skiet',2)),('Bibuilder',('bibuilder_bouwt',2)),('Batango',('batango_hangt',2)),('Bootoo',('bootoo_tak_c',2)),('Cuychu',('cuychu_hooiberg',2,1,1))): L.append((t,eerste(*a)))
K=3; V=Image.new('RGB',(480*K,205*K),(150,170,140)); d=ImageDraw.Draw(V)
for r,R in enumerate((L[:6],L[:1]+L[6:])):
    x=6
    for t,im in R:
        q=im.resize((im.width*K,im.height*K),0); y=(r*100+92)*K; V.paste(q,(x*K,y-q.height),q); d.text((x*K,y+4),t,fill='black',font_size=18); x+=max(im.width,30)+8
V.save('r5/vel_ware_grootte.png')
