#!/usr/bin/env python3
"""Lading 3 op een echte kaart (Canopia): links het origineel van Gemini, dan een tussenmaat, dan de kleine versie. Gebruik: r7_op_kaart.py <Diepejungle_heel.png uit keurbeelden.py>"""
import sys; sys.dont_write_bytecode=True
from PIL import Image,ImageDraw
from bewerk_r7 import lees,klein,gaten,_verf
from vel_r6 import sp
X,Y,W,H=276,340,190,196; K=3
O={'b':lees('batango_hangt_r3'),'s':gaten(lees('slakoth_hangt_r2',24.53)),'m':gaten(lees('smeargle_schildert_r2'),10),'f':gaten(lees('flamigo_hoog_r2'),2)}
goud={(213,159,61):1.9,(244,201,89):1.9}; T={'b':klein(O['b'],16,accent=goud),'s':klein(O['s'],38),'m':klein(O['m'],28),'f':klein(O['f'],47,accent={(228,190,65):2.2})}
C={k:Image.open(f'r7/{n}_c.png') for k,n in dict(b='batango_hangt_r3',s='slakoth_hangt_r2',m='smeargle_schildert_r2',f='flamigo_hoog_r2').items()}
kaart=Image.open(sys.argv[1]).convert('RGB').crop((X,Y,X+W,Y+H)); V=Image.new('RGB',(3*(W*K+10)-10,H*K+30),(24,24,32)); d=ImageDraw.Draw(V)
def schaduw(im,x,y,w):
    q=ImageDraw.Draw(im,'RGBA'); q.ellipse((x-w//2,y-3,x+w//2,y+2),fill=(20,50,30,110))
for i,(t,D) in enumerate((('A: zoals Gemini hem maakte',O),('B: tussenmaat',T),('C: klein',C))):
    im=kaart.copy(); z=lambda p,x,y:im.paste(p,(x,y),p)
    z(D['b'],302-X-D['b'].width//2,404-Y)                                   # hangt aan de kruin van de eerste boom
    s=D['s']; lx,rx=364-X,430-X; ly=433-Y; q=ImageDraw.Draw(im); sx=(lx+rx)//2-s.width//2; r=[y for y in range(s.height) if s.getpixel((0,y))[3]]; top=ly-r[0]
    for j,y in enumerate(r[:5]): q.line((lx,ly+j,sx,ly+j),s.getpixel((0,y))[:3]); q.line((sx+s.width,ly+j,rx,ly+j),s.getpixel((0,y))[:3])   # de liaan loopt door tot in de bomen
    z(s,sx,top)
    m=D['m']; schaduw(im,372-X,505-Y,m.width//2+4); z(m,372-X-m.width//2,506-Y-m.height); schaduw(im,336-X,519-Y,14); z(sp,336-X-7,520-Y-sp.height)
    f=D['f']; schaduw(im,410-X,388-Y,f.width//2); z(f,410-X-f.width//2,346-Y)
    V.paste(im.resize((W*K,H*K),0),(i*(W*K+10),30)); d.text((i*(W*K+10)+6,6),t,fill='white',font_size=16)
V.save('r7/op_kaart.png')
