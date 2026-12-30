"""Badges ronde 5: de Plague Badge beter. Gebruik: python3 badges.py (schrijft vel.png)"""
import os
from PIL import Image, ImageDraw, ImageFont
import importlib.util
H=os.path.dirname(os.path.abspath(__file__))
sp=importlib.util.spec_from_file_location('r1',os.path.join(H,'../r1/badges.py')); r1=importlib.util.module_from_spec(sp); sp.loader.exec_module(r1)
C=r1.C
N=[('A: van opzij','Plague Badge','''
.......KKKKK....
......KpPPPpK...
......KpPPppK...
......KGGGggK...
..KKKKKKKKKKKKK.
.KpPPPPPPPPppppK
..KKKKKKKKKKKKK.
....KLLKKKLMpK..
...KWLKGWGKMpK..
..KWLLKGGgKMpK..
.KWLLLLKKKMMppK.
KWLLLLLLMMMKppK.
KLLMMMMMKKKpppK.
KLMKKKKK..KppppK
KMK.......KppppK
.K.........KKKK.'''),
('B: van voren','Plague Badge','''
.....KKKKKK.....
....KpPPPPpK....
....KGGGGggK....
KKKKKKKKKKKKKKKK
KpPPPPPPPPPPpppK
.KKKKKKKKKKKKKK.
..KWLLLLLLLLMK..
..KLKKKLLKKKMK..
..KLKWGKKWGKMK..
..KLKGgKKGgKMK..
..KLLKKLMKKMMK..
...KLLWLMMMDK...
....KLWLMMDK....
.....KWLMDK.....
......KLMK......
.......KK.......'''),
('Eerste versie','ronde 4','''
.....KKKKKKK....
....KpPPPPpppK..
...KLLLLLPPpppK.
..KWLLLLLLPpppK.
..KLLKKKLLMPppK.
..KLKGWGKLMPppK.
..KLKGGgKLMPppK.
..KLLKKKLLMPppK.
.KLLLLLLLMMPppK.
KWLLLLLLLMMPpppK
KLLLLMMKMMPPpppK
KLLMMKK.KMPPppK.
KLMKK...KPPPppK.
KMK.....KpppppK.
.K.......KKKKK..
................''')]
SH=('Shaker Badge','Salvador','''
.....KKKKKK.....
....KLWLLMMK....
...KWLKLLKMMK...
...KLLLKLLMDK...
...KMMMMMDDDK...
...KKKKKKKKKK...
...KWCCCCCCMK...
..KWCCCCCCCCMK..
..KWCCCWCCCCMK..
..KWWCWWWCCWMK..
..KWWWWWWWWLMK..
..KWWWWWWWLLMK..
..KWWWWWWLLLMK..
..KLWWWWLLLMMK..
...KKKKKKKKKK...
................''')
def teken(g):
    im=Image.new('RGBA',(16,16)); rows=g.strip('\n').split('\n'); assert len(rows)==16,len(rows)
    for y,r in enumerate(rows):
        assert len(r)==16,(y,r)
        for x,c in enumerate(r):
            if c!='.': im.putpixel((x,y),C[c]+(255,))
    return im
if __name__=='__main__':
    F=r1.F; T={n:teken(g) for n,l,g in r1.B+N+[SH]}
    V=Image.new('RGB',(1130,815),(236,236,228)); D=ImageDraw.Draw(V)
    for i,(n,l,g) in enumerate(N):
        x,y=20+(i%3)*370,20+(i//3)*365
        D.rounded_rectangle((x,y,x+350,y+345),14,fill=(250,250,246)); im=T[n].resize((224,224),0); V.paste(im,(x+63,y+20),im)
        D.text((x+175,y+270),n,font=F(23),fill=(30,30,30),anchor='mm'); D.text((x+175,y+305),l,font=F(17),fill=(120,120,120),anchor='mm')
    D.text((20,400),'In de rij met de zeven goedgekeurde badges, 3x',font=F(19),fill=(60,60,60))
    vast=['Cone Badge','Fuse Badge','Gong Badge','','Spot Badge','Stew Badge','Orbit Badge']
    for k in range(3):
        y=435+k*122; D.rounded_rectangle((20,y,1110,y+110),8,fill=(28,42,74))
        for i,n in enumerate(['Shaker Badge']+[v or N[k][0] for v in vast]):
            im=T[n].resize((64,64),0); V.paste(im,(60+i*132,y+23),im)
    V.save(os.path.join(H,'vel.png'))
