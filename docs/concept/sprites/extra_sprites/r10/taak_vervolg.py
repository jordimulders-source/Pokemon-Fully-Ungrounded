#!/usr/bin/env python3
"""Vervolg op taak_beelden.py. Les (Jordi, 31 dec): "als je niet specifiek prompt dan neemt gemini dus de sprite over": beschrijf houding, kijkrichting en elk lichaamsdeel. python3 r10/taak_vervolg.py [<id kricketot>]"""
import sys,json,time
from PIL import Image
i=Image.open('../../../../graphics/pokemon/kricketot/anim_front.png').convert('RGBA').crop((0,0,64,64)); g=i.getpixel((0,0)); i.putdata([(0,0,0,0) if c==g else c for c in i.get_flattened_data()]); i=i.crop(i.getbbox()); i=i.resize((i.width*14,i.height*14),0)
v=Image.new('RGB',(800,800),'white'); v.paste(i,((800-i.width)//2,(800-i.height)//2),i); v.save('r10/bijlage_beeld_kricketot.png')
W='2e627ef2d8b2627888c33bc3fcae65a3'
K='''Draw a big paper statue of {N}, made by the same builders as the floats of image 2: the same big pixels, the same simple shapes, the same dark outline.

Image 1 shows only the shapes and the colors. Do NOT copy its pose or its outline: draw a new figure, like this:
{pose}

SIZE: only {w} pixels wide and {h} pixels tall. Each pixel is as big as in image 2.

AVOID: small pixels, the pose of image 1, {weg}, other Pokémon, people, text.

GRAPHICS: pixel art like a Game Boy Advance Pokémon game. Big clear shapes, flat colors, at most 15, no gradients. Plain white background, no shadow.'''
T={'md-bug-beeld-whirlipede-r2':('Bug-gym, beeld voor de werkplaats: Whirlipede ronde 2','Je zei het goed: bij Whirlipede beschreef ik de houding te vaag, dus Gemini nam de sprite over. Nu staat elk onderdeel erin.',['621c236158c410291a7596e57ff85274',W],'Image 1 shows the Pokémon Whirlipede. Image 2 shows two carnival floats, built of paper and wood.\n\n'+K.format(N='Whirlipede',w=42,h=40,weg='a turned or tilted body, spoked wheels, a deck, a stand',pose='''- We look straight at the flat side of the wheel. The body is a perfect circle, 32 pixels wide, left and right the same.
- The outer ring is purple, divided into eight equal plates by thin dark lines, like the slices of a cake. Every second plate has one pink ring.
- In the exact middle is a round dark grey disc, 14 pixels wide, with one round yellow eye in its center.
- Eight short purple spikes stick out of the rim, one per plate, all the same size.
- Two short striped feelers on top, one to the left and one to the right, like a V.
- It stands on the ground between two wooden wedges, one at the left and one at the right.''')),
'md-bug-beeld-kricketot':('Bug-gym, beeld voor de werkplaats: Kricketot','Voor op de werkbank rechts, waar je in een gevecht goed zicht op hebt. Elk onderdeel beschreven.',[None,W],'Image 1 shows the Pokémon Kricketot. Image 2 shows two carnival floats, built of paper and wood.\n\n'+K.format(N='Kricketot',w=24,h=32,weg='a tilted body, a dancing pose, wheels, a deck',pose='''- It stands straight up and looks straight at us, left and right the same.
- A round dark red head with two small dark eyes and a round brown nose. Two dark grey feelers with a thick round curl at the end, one to the left and one to the right.
- A thick cream collar that goes around the whole head like a hood, 3 pixels thick.
- A dark red body shaped like an egg, with a cream belly.
- Two short arms with round grey hands against the belly, two small grey feet next to each other.
- It stands on a thin round wooden plate.''')),
'md-bug-ruimte':('Bug-gym, de lege werkplaats netjes maken','Als ik de ruimte verklein, breken de dunne lijntjes. Gemini maakt hem hier netjes op de echte maat, zonder Pokémon. Die zet ik er zelf in.',['9323b070d9856d1b39e52156c97664bb','d29582fea7fe31177893f45f5441c3b2'],'''Image 1 is a rough battle background: an empty wooden workshop with closed doors. It has the RIGHT SIZE and the RIGHT PLACES, but a computer made it smaller, so it is blurry.
Image 2 shows the same workshop in high detail, so you can see what all the things are. Use it only for that.

Clean up image 1, so that it becomes sharp and simple.

KEEP FROM IMAGE 1: every place and size, the four closed doors with blue windows, the two yellow platforms, the beams, the floor, the colors, the camera.

LESS DETAIL. The picture is only 240 pixels wide and 112 pixels tall, with the same big square pixels as image 1. Never use smaller pixels.
- Planks: only the long lines between the planks, no wood grain, no nails.
- Left wall: one row of bunting, one workbench with one paint pot, one barrel.
- Right wall: one row of bunting, one lantern, one shelf that is empty, one workbench that is empty.
- Each door: a frame, one window of 2 by 4 panes, three long planks.
- Leave out all other small things.

AVOID: Pokémon, floats, the street of image 2, open doors, people, text, blur, dots, small pixels.

GRAPHICS: pixel art like the battle backgrounds of a Game Boy Advance Pokémon game. Flat colors in large shapes, thin dark lines, at most 40 colors, no gradients, no dithering. Fill the whole picture, no border.''')}
if len(sys.argv)>1:
    for n,(k,(naam,w,b,p)) in enumerate(T.items()): json.dump(dict(naam=naam,groep='Modellen',sj='eigen',stand='voorstel',prompt=p,waarom=w,bij=['a:'+(x or sys.argv[1]) for x in b],results=[],at=int(time.time()*1000)-n*1000),open(f'r10/taak_{k}.json','w'),ensure_ascii=False,indent=1)
