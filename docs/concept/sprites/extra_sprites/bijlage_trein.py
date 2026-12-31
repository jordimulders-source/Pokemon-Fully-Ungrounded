#!/usr/bin/env python3
"""Bijlagen voor de trein (Jordi, 31 dec: "wagogogon wel erachter kunnen, maar niet met hout, het moet schroot zijn")."""
from PIL import Image,ImageDraw,ImageFont
from overnemen_r4 import H,U,front
F=ImageFont.load_default(24)
def snij(g): g=g.convert('RGBA');return g.crop(g.getbbox())
def vel(uit,L,z=8):
    B=[max(g.width*z,len(t)*13) for t,g in L];W=Image.new('RGB',(sum(b+40 for b in B)+20,max(g.height for _,g in L)*z+70),'white');D=ImageDraw.Draw(W);x=20
    for (t,g),b in zip(L,B): q=g.resize((g.width*z,g.height*z),0);W.paste(q,(x,W.height-20-q.height),q);D.text((x,8),t,fill='black',font=F);x+=b+40
    W.save(H+'ronde4/'+uit,optimize=True)
hx=snij(Image.open(U+'hexpress_trein.png'))
vel('hexpress_trein.png',[('A: THE DESIGN',snij(front('hexpress'))),('B: SIDE VIEW SO FAR',hx)])
vel('wagogogon_wagon.png',[('A: THE DESIGN',snij(front('wagogogon'))),('B: SCRAP METAL',snij(front('scrapstack'))),('C: THE LOCOMOTIVE',hx)],7)
