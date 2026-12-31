#!/usr/bin/env python3
"""Mosaguar in steen uit zijn eigen front, bijlagen voor ronde 2 (Mosaguar, Swablu, Singulord) en het vel met wat er open staat."""
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from overnemen_r4 import H,U,G,front
import os
os.makedirs(H+'ronde4',exist_ok=True);F=ImageFont.load_default(24)
m=Image.open(U+'mamallpa_beeldje_r2.png').convert('RGBA');a=np.array(m)                      # witte sneeuwkap hoorde bij het beeld, niet bij de achtergrond
for y in range(3):
    r=np.where(a[y,:,3]>0)[0]
    if len(r)>1:
        for x in range(r[0],r[-1]): 
            if not a[y,x,3]: a[y,x]=(248,250,252,255)
Image.fromarray(a).save(U+'mamallpa_beeldje_r2.png')
g=front('mosaguar');a=np.array(g);op=a[...,3]>0;C=np.unique(a[op][:,:3],axis=0);lum=C@[.3,.59,.11];o=np.argsort(lum)
S=np.array([(58,50,44),(86,76,66),(112,102,90),(134,124,110),(156,146,130),(176,167,150),(194,186,168),(212,205,188),(228,222,206),(240,236,224)])
t=np.interp(lum,(lum.min(),lum.max()),(0,9)).round().astype(int);print([(tuple(int(v) for v in c),int(k)) for c,k in zip(C[o],t[o])])
b=a.copy()
for c,k in zip(C,t): b[(a[...,:3]==c).all(-1)&op,:3]=S[k]
st=Image.fromarray(b);st.save(U+'mosaguar_steen_uit_front.png')
def plak(W,g,x,y,z): g=g.resize((g.width*z,g.height*z),0);W.paste(g,(x,y),g)
hk=g.crop((8,g.getbbox()[1],34,g.getbbox()[1]+26))
W=Image.new('RGB',(1700,600),'white');D=ImageDraw.Draw(W);plak(W,g,0,40,8);plak(W,hk,560,60,18);plak(W,st,1130,40,8)
for x,s in((10,'THE CREATURE'),(560,'ITS HEAD, ENLARGED'),(1140,'THE SAME IN STONE COLORS')): D.text((x,8),s,fill='black',font=F)
W.save(H+'ronde4/mosaguar.png',optimize=True)
sw=front('swablu_regional');W=Image.new('RGB',(1500,620),'white');D=ImageDraw.Draw(W);plak(W,sw,0,40,9);v=Image.open(U+'swablu_vliegt.png').convert('RGBA');plak(W,v,600,200,7);D.text((10,8),'IMAGE A: THE DESIGN',fill='black',font=F);D.text((600,8),'IMAGE B: THE THREE FRAMES SO FAR',fill='black',font=F);W.save(H+'ronde4/swablu.png',optimize=True)
W=Image.new('RGB',(1500,1010),(150,205,125));D=ImageDraw.Draw(W)
plak(W,front('blasphlamous'),0,40,6);plak(W,Image.open(U+'blasphlamous_voor_r2.png').convert('RGBA'),400,40,4);plak(W,Image.open(U+'blasphlamous_kleuren_front.png').convert('RGBA'),920,40,4)
for x,s in((10,'Front'),(400,'Blasphlamous ronde 2'),(920,'Zelfde, kleuren van de front')): D.text((x,8),s,fill='black',font=F)
plak(W,g,0,560,6);plak(W,st,400,560,6);r=Image.open(H+'modellen/r1/mosaguar.png').convert('RGB');r.thumbnail((400,420));W.paste(r,(920,570))
for x,s in((10,'Front'),(400,'Mosaguar, front in steen (afgekeurd)'),(920,'Ronde 1 van Gemini')): D.text((x,525),s,fill='black',font=F)
W.save(H+'vel_twijfel.png')
