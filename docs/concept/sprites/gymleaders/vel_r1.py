"""Vel: per gymleader het Gemini-model en de GBA-sprite, met een Emerald-leader ernaast ter vergelijking."""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
R=sys.argv[1] if len(sys.argv)>1 else 'r1'; G='docs/concept/sprites/gymleaders/'; T='graphics/trainers/front_pics/'; BG=(232,240,232)
def g(p):
    i=Image.open(p).crop((0,0,64,64)); c=i.getpalette(); c[:3]=BG; i.putpalette(c); return i.convert('RGB')
L=['salvador','nieves','ignacio','amara','siouxsie','joaninha','ray','cosmo']; F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
W=Image.new('RGB',(1640,2090),BG); d=ImageDraw.Draw(W)
for k,n in enumerate(L):
    x,y=(k%2)*820+10,(k//2)*430+40; d.text((x,y-34),n.capitalize(),font=F(26),fill=(0,0,0)); d.text((x+200,y-28),'model',font=F(16),fill=(90,90,90)); d.text((x+590,y-28),'sprite',font=F(16),fill=(90,90,90))
    W.paste(Image.open(G+f'{n}/{R}/gemini_front.jpg').convert('RGB').resize((384,384),0),(x,y)); W.paste(g(G+f'{n}/{R}/front.png').resize((384,384),0),(x+400,y))
y=1770; d.text((10,y-34),'Alles op gelijke grootte, onderaan echte Emerald-trainers',font=F(20),fill=(0,0,0))
for k,n in enumerate(L): W.paste(g(G+f'{n}/{R}/front.png').resize((128,128),0),(20+k*200,y))
for k,n in enumerate(['leader_flannery','leader_winona','leader_brawly','elite_four_drake','leader_norman','pokemon_ranger_f','pike_queen_lucy','school_kid_m']): W.paste(g(T+n+'.png').resize((128,128),0),(20+k*200,y+150))
W.save(G+f'vel_{R}.png')
