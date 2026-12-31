"""Overworld van Battle Girl: de originele Kanto-sprite (Crush Girl; Hoenn had er geen) in de kleuren van front B1. Alleen het palet.
Repo-root: python3 docs/concept/sprites/trainers_sielo/battle_girl/overworld.py"""
from PIL import Image
D='docs/concept/sprites/trainers_sielo/battle_girl/'
o=Image.open('graphics/object_events/pics/people/crush_girl.png'); i=o.copy(); p=i.getpalette()
K={1:(238,189,139),2:(230,172,123),3:(197,131,82),4:(82,41,32),5:(148,90,65),6:(90,49,41),7:(41,24,32),8:(24,172,164),9:(16,106,115),10:(8,65,74)}
for j,c in K.items(): p[j*3:j*3+3]=c
i.putpalette(p); i.save(D+'af/battle_girl_overworld.png')
f=Image.open(D+'af/battle_girl.png')
def rgba(i):
    p=i.getpalette(); u=Image.new('RGBA',i.size); u.putdata([(0,0,0,0) if v==0 else tuple(p[v*3:v*3+3])+(255,) for v in i.get_flattened_data()]); return u
v=Image.new('RGB',(384+4*136+30,600),(222,240,214)); a=rgba(f).resize((384,384),0); v.paste(a,(0,100),a)
for r,s in enumerate((o,i)):
    for n in range(4):
        a=rgba(s.crop((n*16,0,n*16+16,32))).resize((128,256),0); v.paste(a,(410+n*136,10+r*290),a)
v.save(D+'af/vel.png')
