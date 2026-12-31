#!/usr/bin/env python3
"""Ronde 3 Picapau en Kunturay (Jordi, 31 dec: "ze moeten allebei opnieuw"): bijlagen maken in ronde3/. Gemini krijgt nu de kop groot apart, en voorbeelden met net zo'n kop."""
import os
from PIL import Image,ImageDraw,ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../../../..');U='docs/concept/sprites/extra_sprites/ronde3/';F=ImageFont.load_default(26)
def pal(p): return [int(v) for r in open(p).read().split('\n')[3:19] for v in r.split()]
def ow(names,uit,Z=12):
    B=[];
    for n in names:
        i=Image.open(f'graphics/pokemon/{n}/overworld.png');i.putpalette(pal(f'graphics/pokemon/{n}/overworld_normal.pal'));B.append(i)
    W=Image.new('RGB',(max(3*(i.height*Z+20)+20 for i in B),sum(i.height*Z+20 for i in B)+20),'white');y=20
    for i in B:
        h=i.height
        for k,f in enumerate((0,2,4)):
            c=i.crop((f*h,0,f*h+h,h));a=Image.frombytes('L',c.size,c.tobytes()).point(lambda v:255 if v else 0);x=20+k*(h*Z+20)
            W.paste((226,226,226),(x,y,x+h*Z,y+h*Z));W.paste(c.convert('RGB').resize((h*Z,h*Z),0),(x,y),a.resize((h*Z,h*Z),0))
        y+=h*Z+20
    W.save(U+uit,optimize=True)
def front(n,vak,uit):
    i=Image.open(f'graphics/pokemon/{n}/anim_front.png').crop((0,0,64,64));i.putpalette(pal(f'graphics/pokemon/{n}/normal.pal'));a=Image.frombytes('L',i.size,i.tobytes()).point(lambda v:255 if v else 0)
    W=Image.new('RGB',(1300,690),'white');W.paste(i.convert('RGB').resize((640,640),0),(0,40),a.resize((640,640),0))
    z=min(600//(vak[2]-vak[0]),600//(vak[3]-vak[1]));c=i.crop(vak);m=a.crop(vak);s=(c.width*z,c.height*z);W.paste(c.convert('RGB').resize(s,0),(670,50),m.resize(s,0))
    D=ImageDraw.Draw(W);D.text((10,5),'WHOLE CREATURE',fill='black',font=F);D.text((670,5),'ITS HEAD, ENLARGED',fill='black',font=F);W.save(U+uit,optimize=True)
ow(('mandibuzz','braviary','ho_oh'),'kunturay_voorbeeld.png');ow(('pikipek','torchic'),'picapau_voorbeeld.png')
front('kunturay',(15,13,32,34),'kunturay_front.png');front('picapau',(14,12,41,37),'picapau_front.png')
