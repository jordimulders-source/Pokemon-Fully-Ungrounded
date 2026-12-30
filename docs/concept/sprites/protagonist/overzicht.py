"""Overzicht van de negen protagonisten met hun naam. Gebruik: python3 docs/concept/sprites/protagonist/overzicht.py"""
import os
from PIL import Image, ImageDraw, ImageFont
H=os.path.dirname(os.path.abspath(__file__)); G=os.path.join(H,'../../../../graphics/protagonist/')
N=[('eduardo', 'Eduardo', (196, 72, 72)), ('selena', 'Selena', (86, 132, 186)), ('mads', 'Mads', (238, 120, 60)), ('juninho', 'Juninho', (214, 160, 52)), ('carlos', 'Carlos', (236, 130, 50)), ('kylie', 'Kylie', (236, 110, 160)), ('donna', 'Donna', (140, 72, 166)), ('ophelie', 'Ophélie', (56, 122, 94)), ('xzoyc', 'Xzoyc', (60, 52, 96))]
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',34)
def los(p,vak=None):
    i=Image.open(p); i=i.crop(vak) if vak else i; m=Image.new('L',i.size); m.putdata([255 if v else 0 for v in i.get_flattened_data()]); b=m.getbbox(); r=i.convert('RGBA'); r.putalpha(m); return r.crop(b)
W,B=420,430; V=Image.new('RGB',(W*3+20,B*3+20),(24,30,48)); D=ImageDraw.Draw(V)
for k,(n,naam,c) in enumerate(N):
    x,y=10+k%3*W,10+k//3*B; D.rounded_rectangle((x+8,y+8,x+W-8,y+B-8),16,fill=tuple((a+3*250)//4 for a in c)); D.rounded_rectangle((x+8,y+B-76,x+W-8,y+B-8),16,fill=c); D.rectangle((x+8,y+B-76,x+W-8,y+B-50),fill=c)
    f=los(G+n+'/front.png'); f=f.resize((f.width*5,f.height*5),0); V.paste(f,(x+165-f.width//2,y+342-f.height),f)
    o=los(G+n+'/walk.png',(0,0,16,32)); o=o.resize((o.width*5,o.height*5),0); V.paste(o,(x+352-o.width//2,y+342-o.height),o)
    D.text((x+W//2,y+B-42),naam,font=F,fill='white',anchor='mm')
V.save(os.path.join(H,'overzicht.png'))
