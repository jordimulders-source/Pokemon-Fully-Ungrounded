#!/usr/bin/env python3
"""Gemini-beelden van 31 dec (avond): op ware grootte naar r4/, frames los, gifs en vel. Niets hertekend."""
import os
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from raster import lees
H=os.path.dirname(os.path.abspath(__file__))+'/';U=H+'r4/';os.makedirs(U,exist_ok=True);G=H+'../../../../graphics/pokemon/'
#    naam: (soort, aantal frames, vaste roostermaat)
L={'hydreigon_finale':('hydreigon',2,None),'palpaca_knuffel':('palpaca',1,None),'gumfish_knuffel':('gumfish',1,None),'picapau_ow_r3':('picapau',3,None),'kunturay_ow_r3':('kunturay',3,None),'picapau_roffelt':('picapau',2,None),'hexpress_trein':('hexpress',1,None),'wagogogon_wagon':('wagogogon',1,None),'altaria_vliegt':('altaria_regional',3,None),'swablu_vliegt':('swablu_regional',3,None),'singulord_verte':('singulord',1,None),'blasphlamous_voor_r2':('blasphlamous',1,8),'mamallpa_beeldje_r2':('mamallpa',1,None)}
def front(n):
    i=Image.open(G+n+'/anim_front.png');i=i.crop((0,0,64,64));i.putpalette([int(v) for r in open(G+n+'/normal.pal').read().split('\n')[3:19] for v in r.split()]);m=Image.frombytes('L',i.size,i.tobytes()).point(lambda v:255 if v else 0);i=i.convert('RGBA');i.putalpha(m);return i
def frames(n):
    s,k,p=L[n];g,m=lees(H+f'r4_bron/{n}.png',pitch=p,grijs='_ow_' in n);w=g.width/k
    F=[g.crop((round(i*w),0,round((i+1)*w),g.height)) for i in range(k)]
    if '_ow_' in n: return [f.crop(f.getbbox()) for f in F]
    B=[f.getbbox() for f in F];b=(min(x[0] for x in B),min(x[1] for x in B),max(x[2] for x in B),max(x[3] for x in B));return [f.crop(b) for f in F]
if __name__=='__main__':
    R=[];F0=ImageFont.load_default(22)
    for n in L:
        F=frames(n);w=max(f.width for f in F);h=max(f.height for f in F);W=Image.new('RGBA',(w*len(F),h))
        for i,f in enumerate(F): W.paste(f,(i*w+(w-f.width)//2,h-f.height))
        W.save(U+n+'.png');print(n,[f.size for f in F],len(W.getcolors(9999)));R.append((n,W,front(L[n][0])))
    y=0;V=Image.new('RGB',(1500,6000),'white');D=ImageDraw.Draw(V);x=0;hm=0;Z=4
    for n,W,f in R:
        b=(W.width+72)*Z+20
        if x+b>1500: x=0;y+=hm+40;hm=0
        D.text((x+5,y+4),f'{n.replace("_"," ")}  {W.width}x{W.height}',fill='black',font=F0);V.paste((190,215,170),(x+4,y+32,x+b-6,y+36+max(66,W.height+2)*Z))
        for g,dx in((f,0),(W,70*Z)): g=g.resize((g.width*Z,g.height*Z),0);V.paste(g,(x+8+dx,y+34),g)
        x+=b;hm=max(hm,max(66,W.height+2)*Z)
    V.crop((0,0,1500,y+hm+40)).save(H+'vel_r4.png')
