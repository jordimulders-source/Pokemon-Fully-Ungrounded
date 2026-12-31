#!/usr/bin/env python3
"""Ronde 9: vijf modellen op echte pixels en op ware grootte naast de speler; plus de vier kleine sprites van ronde 8 op de kaart. Gebruik: lees_r9.py [Diepejungle_heel.png]"""
import sys; sys.dont_write_bytecode=True
from PIL import Image,ImageDraw
import raster
from vel_r6 import sp
P={'dragonite_beeld':(8,0),'hydreigon_beeld_r2':(8.26,0),'mosaguar_beeld_r2':(18,0),'cosmodome_station_r2':(7.42,0),'cuyby_knuffel_r2':(42.667,1)}; B={}
for n,(p,g) in P.items(): i,_=raster.lees(f'r9_bron/{n}.jpg',pitch=p,grijs=bool(g)); i=i.crop(i.getbbox()); i.save(f'r9/{n}.png'); B[n]=i; print(n,i.size)
K=3; V=Image.new('RGB',(480*K,128*K),(150,170,140)); d=ImageDraw.Draw(V); x=3
for n in ('dragonite_beeld','hydreigon_beeld_r2','mosaguar_beeld_r2','cosmodome_station_r2','cuyby_knuffel_r2'):
    i=B[n]; V.paste(i.resize((i.width*K,i.height*K),0),(x*K,(122-i.height)*K),i.resize((i.width*K,i.height*K),0)); x+=i.width+3
    if n in('mosaguar_beeld_r2',): s=sp.convert('RGBA').resize((sp.width*K,sp.height*K),0)
V=V.crop((0,0,x*K,V.height)); W=Image.new('RGB',(V.width+18*K,V.height),(150,170,140)); W.paste(V,(18*K,0)); s=sp.convert('RGBA').resize((sp.width*K,sp.height*K),0); W.paste(s,(2*K,(122-sp.height)*K),s); W.save('r9/vel.png')
if len(sys.argv)>1:
    X,Y,w,h=276,340,190,196; L=Image.open(sys.argv[1]).convert('RGB').crop((X,Y,X+w,Y+h)); R=lambda n:Image.open(f'r8/{n}.png'); q=ImageDraw.Draw(L,'RGBA')
    z=lambda i,a,b:L.paste(i,(a,b),i); sh=lambda a,b,c:q.ellipse((a-c//2,b-3,a+c//2,b+2),fill=(20,50,30,110))
    b=R('batango_hangt_r4'); z(b,302-X-7,404-Y); s=R('slakoth_hangt_r3_k'); lx,rx,ly=364-X,430-X,433-Y; sx=(lx+rx)//2-14
    for j in range(1,4): q.line((lx,ly+j,rx,ly+j),s.getpixel((0,j)))
    z(s,sx,ly); m=R('smeargle_schildert_r3_k'); sh(372-X,505-Y,22); z(m,361-X,481-Y); sh(336-X,519-Y,14); z(sp.convert('RGBA'),329-X,520-Y-sp.height); f=R('flamigo_vliegt_r3_k'); sh(410-X,388-Y,24); z(f,390-X,346-Y)
    L.resize((w*4,h*4),0).save('r8/op_kaart.png')
