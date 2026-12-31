#!/usr/bin/env python3
"""Derde lading van 31 dec: Gemini-beelden naar echte pixels (r7/) en op ware grootte naast de speler en de gewone overworld."""
import os,sys; sys.dont_write_bytecode=True
from PIL import Image,ImageDraw
import raster
from vel_r6 import key,ow,sp
N=('batango_hangt_r3','slakoth_hangt_r2','smeargle_schildert_r2','flamigo_hoog_r2','flamigo_laag_r2')
def maak():
    for n in N: g,m=raster.lees(f'r7_bron/{n}.jpg',pitch=24.53 if 'slakoth' in n else None); g=g.crop(g.getbbox()); g.save(f'r7/{n}.png'); print(n,'rooster',m,'maat',g.size)
def vel(uit,suf=''):
    K=6; L=[('speler',sp)]
    for n,s in zip(N,('batango','slakoth','smeargle','flamigo',None)):
        p=f'r7/{n}{suf}.png'; L.append((n.split('_')[0],Image.open(p if os.path.exists(p) else f'r7/{n}.png')))
        if s and os.path.exists(f'../../../../graphics/pokemon/{s}/overworld.png'): L.append(('in game',ow(s)))
    V=Image.new('RGB',(sum(max(i.width,20)+8 for _,i in L)*K,50*K),(150,170,140)); d=ImageDraw.Draw(V); x=4
    for t,i in L: q=i.convert('RGBA').resize((i.width*K,i.height*K),0); V.paste(q,(x*K,40*K-q.height),q); d.text((x*K,41*K),f'{t}\n{i.width}x{i.height}',fill='black',font_size=14); x+=max(i.width,20)+8
    V.save(uit)
if __name__=='__main__': maak(); vel('r7/vel_ware_grootte.png','_c')
