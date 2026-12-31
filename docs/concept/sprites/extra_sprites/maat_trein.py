#!/usr/bin/env python3
"""Maatvergelijking (geen scène): speler, Hexpress, Wagogogon en de trein die al in Station Unknown staat, allemaal op ware grootte."""
from PIL import Image,ImageDraw,ImageFont
from overnemen_r4 import H,U
F=ImageFont.load_default(20);Z=3
k=Image.open(H+'../../gevechtsachtergronden/r6/kaart/Schroothoop.png').convert('RGB')
def snij(p): g=Image.open(p).convert('RGBA');return g.crop(g.getbbox())
L=[('speler',Image.open(H+'r4_game/midnight_line.png').convert('RGB').crop((112,66,128,88))),('Hexpress nu',snij(U+'hexpress_trein.png')),('Wagogogon nu',snij(U+'wagogogon_wagon.png')),('locomotief in Station Unknown',k.crop((192,312,322,396))),('wagon in Station Unknown',k.crop((446,554,562,638)))]
for n,g in L: print(n,g.size)
W=Image.new('RGB',(sum(max(g.width*Z,len(n)*10)+30 for n,g in L)+20,340),(200,168,136));D=ImageDraw.Draw(W);x=20
for n,g in L: q=g.resize((g.width*Z,g.height*Z),0);W.paste(q,(x,290-q.height),q if g.mode=='RGBA' else None);D.text((x,300),n,fill='black',font=F);x+=max(q.width,len(n)*10)+30
W.save(H+'maat_trein.png',optimize=True)
