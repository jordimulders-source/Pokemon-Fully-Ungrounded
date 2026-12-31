#!/usr/bin/env python3
"""Tweede lading van 31 dec: alles op ware grootte naast de speler en, waar die er is, de overworld uit de game."""
import os
from PIL import Image,ImageDraw
G='../../../../graphics/'
def key(im):
    im=im.convert('RGBA'); k=im.getpixel((0,0)); im.putdata([(0,0,0,0) if p==k else p for p in im.get_flattened_data()]); return im.crop(im.getbbox())
def st(n,hb=1,b=0,suf=''):
    im=Image.open(f'r6/{n}{suf}.png').convert('RGBA'); w=im.width//hb; im=im.crop((w*b,0,w*b+w,im.height)); return im.crop(im.getbbox())
def ow(s):
    im=Image.open(G+f'pokemon/{s}/overworld.png'); h=im.height; return key(im.crop((0,0,h,h)))
sp=key(Image.open(G+'protagonist/mads/walk.png').crop((0,0,16,32)))
def vel(uit,c):
    B=lambda n:'_c' if c and os.path.exists(f'r6/{n}_c.png') else ''
    R=[[('speler',sp),('Skinguin',st('skinguin_skiet_r2',2 if c else 1,suf=B('skinguin_skiet_r2'))),('Bibuilder',st('bibuilder_bouwt_r2',suf=B('bibuilder_bouwt_r2'))),('Batango',st('batango_hangt_r2',2)),('Capybarrel',st('capybarrel_bad',2)),('Durant',st('durant_blad',2)),('in game',ow('durant'))],
       [('speler',sp),('Flamigo',st('flamigo_vliegt',3)),('in game',ow('flamigo')),('Slakoth',st('slakoth_hangt',2)),('in game',ow('slakoth')),('Smeargle',st('smeargle_schildert',2)),('in game',ow('smeargle')),('Keccles',st('keccles_emoties',4)),('in game',ow('kecleon'))]]
    K=3; V=Image.new('RGB',(520*K,165*K),(150,170,140)); d=ImageDraw.Draw(V)
    for r,L in enumerate(R):
        x=6
        for t,im in L:
            q=im.resize((im.width*K,im.height*K),0); y=(r*82+70)*K; V.paste(q,(x*K,y-q.height),q); d.text((x*K,y+4),t+f' {im.width}x{im.height}',fill='black',font_size=15); x+=max(im.width,34)+8
    V.save(uit)
if __name__=='__main__': vel('r6/vel_ware_grootte.png',True)
