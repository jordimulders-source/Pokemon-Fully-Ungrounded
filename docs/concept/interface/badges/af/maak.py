"""Zet de acht goedgekeurde badges op één rij van 128x16 (16 kleuren) voor graphics/trainer_card/badges.png.
Gebruik: python3 docs/concept/interface/badges/af/maak.py"""
import os, importlib.util
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))
def laad(r):
    sp=importlib.util.spec_from_file_location(r,os.path.join(H,'..',r,'badges.py')); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
r1,r5=laad('r1'),laad('r5')
G={n:g for n,l,g in r1.B}; G['Shaker Badge']=r5.SH[2]; G['Plague Badge']=r5.N[0][2]
VOLGORDE=['Shaker','Cone','Fuse','Gong','Plague','Spot','Stew','Orbit']
order=list(r1.C); im=Image.new('P',(128,16)); im.putpalette([v for k in order for v in r1.C[k]])
for i,n in enumerate(VOLGORDE):
    for y,r in enumerate(G[n+' Badge'].strip('\n').split('\n')):
        for x,c in enumerate(r): im.putpixel((i*16+x,y),order.index(c))
for p in(os.path.join(H,'badges.png'),os.path.join(H,'../../../../../graphics/trainer_card/badges.png')): im.save(p,bits=4)
