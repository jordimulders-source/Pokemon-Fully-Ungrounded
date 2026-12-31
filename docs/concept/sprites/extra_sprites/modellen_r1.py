#!/usr/bin/env python3
"""Modellen ronde 1 (31 dec): vel front | model, en het knuffelvoorbeeld voor ronde 2. Modellen staan in modellen/r1/."""
import os
from PIL import Image,ImageDraw,ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../../../..');U='docs/concept/sprites/extra_sprites/';F=ImageFont.load_default(24)
W=Image.new('RGB',(4*620,4*350),'white');D=ImageDraw.Draw(W)
for i,f in enumerate(sorted(os.listdir(U+'modellen/r1'))):
    n=f[:-4];X,Y=i%4*620,i//4*350;z=Image.open(f'graphics/pokemon/{n}/anim_front.png').crop((0,0,64,64));z.info={};m=Image.frombytes('L',z.size,z.tobytes()).point(lambda v:255 if v else 0)
    W.paste(z.convert('RGB').resize((280,280),0),(X+5,Y+34),m.resize((280,280),0));g=Image.open(U+'modellen/r1/'+f).convert('RGB');g.thumbnail((310,310));W.paste(g,(X+295,Y+34));D.text((X+5,Y+2),n.title(),fill='black',font=F)
W.save(U+'modellen/vel_r1.png',optimize=True)
L=['pikachu','torchic','lotad','togepi','marill','skitty'];K=Image.new('RGB',(6*180+20,200),'white')
for i,n in enumerate(L):
    z=Image.open(f'graphics/object_events/pics/dolls/{n}_doll.png');print(n,z.size,z.mode);z=z.crop((0,0,16,16));m=Image.frombytes('L',z.size,z.tobytes()).point(lambda v:255 if v else 0)
    x=20+i*180;K.paste((226,226,226),(x,20,x+160,180));K.paste(z.convert('RGB').resize((160,160),0),(x,20),m.resize((160,160),0))
K.save(U+'ronde3/knuffels_voorbeeld.png')
