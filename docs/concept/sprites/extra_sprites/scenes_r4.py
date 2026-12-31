#!/usr/bin/env python3
"""Proefbeelden op echte schermen (240x160) uit de game: voorwerpen naast de speler."""
from PIL import Image,ImageDraw,ImageFont
from overnemen_r4 import H,U
bg=Image.open(H+'r4_game/midnight_line.png').convert('RGB');sp=bg.crop((112,66,128,88));Z=6;L=[('speler',None),('Mamallpa r2',U+'mamallpa_beeldje_r2.png'),('Gumfish',U+'gumfish_knuffel.png'),('Palpaca',U+'palpaca_knuffel.png')]
W=Image.new('RGB',(150*Z,64*Z),(136,136,160));D=ImageDraw.Draw(W);f0=ImageFont.load_default(20);x=6
for n,p in L:
    g=sp if p is None else Image.open(p).convert('RGBA');g=g.crop(g.getbbox()) if p else g
    q=g.resize((g.width*Z,g.height*Z),0);W.paste(q,(x*Z,54*Z-q.height),q if p else None);D.text((x*Z,56*Z),n,fill='black',font=f0);x+=g.width+14
W.save(H+'r4_game/voorwerpen_ware_grootte.png')
