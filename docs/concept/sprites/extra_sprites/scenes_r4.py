#!/usr/bin/env python3
"""Proefbeelden op echte schermen (240x160) uit de game: trein in de Midnight Line, en voorwerpen naast de speler."""
from PIL import Image,ImageDraw,ImageFont
from overnemen_r4 import H,U
bg=Image.open(H+'r4_game/midnight_line.png').convert('RGB');h=Image.open(U+'hexpress_trein.png').crop;hx=Image.open(U+'hexpress_trein.png').convert('RGBA');w=Image.open(U+'wagogogon_wagon.png').convert('RGBA')
F=[]
for t in range(0,440,4):
    f=bg.copy();x=250-t;d=(0,0,-1,-1)[t//4%4]
    f.paste(hx,(x,128-hx.height+0),hx)
    for k in range(2): q=(d,-1-d)[k%2];f.paste(w,(x+hx.width-14+k*(w.width-2),128-w.height+q),w)
    F.append(f.resize((720,480),0))
F[0].save(H+'r4_game/trein.gif',save_all=True,append_images=F[1:],duration=50,loop=0,optimize=True);F[48].save(H+'r4_game/trein_stil.png')
sp=bg.crop((112,66,128,88));Z=6;L=[('speler',None),('Mamallpa r2',U+'mamallpa_beeldje_r2.png'),('Gumfish',U+'gumfish_knuffel.png'),('Palpaca',U+'palpaca_knuffel.png')]
W=Image.new('RGB',(150*Z,64*Z),(136,136,160));D=ImageDraw.Draw(W);f0=ImageFont.load_default(20);x=6
for n,p in L:
    g=sp if p is None else Image.open(p).convert('RGBA');g=g.crop(g.getbbox()) if p else g
    q=g.resize((g.width*Z,g.height*Z),0);W.paste(q,(x*Z,54*Z-q.height),q if p else None);D.text((x*Z,56*Z),n,fill='black',font=f0);x+=g.width+14
W.save(H+'r4_game/voorwerpen_ware_grootte.png')
