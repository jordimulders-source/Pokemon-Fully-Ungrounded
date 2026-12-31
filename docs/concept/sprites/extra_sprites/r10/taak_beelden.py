#!/usr/bin/env python3
"""Werkplaats: één beeld per taak, op wit, in de stijl van de goedgekeurde praalwagens; Claude zet ze zelf in r10/ruimte.png. python3 r10/taak_beelden.py [<id ledinaut> <id whirlipede> <id combee>]"""
import sys,os,json,time; sys.dont_write_bytecode=True
from PIL import Image
G='../../../../graphics/pokemon/'; W='2e627ef2d8b2627888c33bc3fcae65a3'   # Ledyba + Lanymph
T=[('ledinaut','Ledinaut',(48,64),'It stands straight up on both feet on a low square wooden stand, four arms with white gloves held close to its body, wings folded behind its back. It does not fly.','a flying or jumping pose, wheels, a deck'),
   ('whirlipede','Whirlipede',(40,40),'It stands on the ground like a big wheel, seen from the side: a round purple shell with one yellow eye in the middle. A small wooden block at the left and one at the right keep it from rolling.','spoked wheels, a deck, a stand'),
   ('combee','Combee',(44,44),'It hangs still on two straight ropes that go up to the top edge of the picture. The three yellow faces, two small wings.','wheels, a deck, a stand, a roof')]
for n,(s,N,(w,h),pose,weg) in enumerate(T):
    p=G+s+'/anim_front.png'; p=p if os.path.exists(p) else G+s+'/front.png'
    i=Image.open(p).convert('RGBA').crop((0,0,64,64)); g=i.getpixel((0,0)); i.putdata([(0,0,0,0) if c==g else c for c in i.get_flattened_data()]); i=i.crop(i.getbbox())
    v=Image.new('RGB',(800,800),'white'); i=i.resize((i.width*11,i.height*11),0); v.paste(i,((800-i.width)//2,(800-i.height)//2),i); v.save(f'r10/bijlage_beeld_{s}.png')
    pr=f'''Image 1 shows the Pokémon {N}. Image 2 shows two carnival floats, built of paper and wood.

Draw a big paper statue of {N}, made by the same builders as the floats of image 2: the same big pixels, the same simple shapes, the same dark outline.

{pose}

Use image 1 only for the shapes and the colors of {N}, not for the pose. Keep it simple: big clear shapes, few details.

SIZE: only {w} pixels wide and {h} pixels tall. Each pixel is as big as in image 2.

AVOID: small pixels, {weg}, other Pokémon, people, text.

GRAPHICS: pixel art like a Game Boy Advance Pokémon game. Flat colors, at most 15, no gradients. Plain white background, no shadow.'''
    if len(sys.argv)>3: json.dump(dict(naam=f'Bug-gym, beeld voor de werkplaats: {N}',groep='Modellen',sj='eigen',stand='voorstel',prompt=pr,bij=['a:'+sys.argv[n+1],'a:'+W],results=[],at=int(time.time()*1000)-n*1000,waarom='Jordi: "vragen we teveel?" Ja. Nu één beeld per keer, net als bij de praalwagens; ik zet ze zelf in de ruimte.'),open(f'r10/taak_md-bug-beeld-{s}.json','w'),ensure_ascii=False,indent=1)
