#!/usr/bin/env python3
"""Vervolgtaken Bug-gym na ronde 10 (Jordi, 31 dec): Yanma opnieuw, en de werkplaats completer met meer soorten. Bijlagen r10/bijlage_*.png, taken r10/taak_*.json. Vanuit extra_sprites: python3 r10/taken.py"""
import sys,os,json,time; sys.dont_write_bytecode=True; sys.path.insert(0,'.')
from PIL import Image,ImageDraw,ImageFont
f=ImageFont.load_default(size=40); G='../../../../graphics/pokemon/'
def vrij(p,kant=64):
    im=Image.open(p).convert('RGBA').crop((0,0,kant,kant)); g=im.getpixel((0,0)); im.putdata([(0,0,0,0) if q==g else q for q in im.get_flattened_data()]); return im.crop(im.getbbox())
# 1. het goede voorbeeld: drie goedgekeurde wagens op hetzelfde raster
W=[Image.open(f'r10/wagen_{n}.png') for n in('ledyba','lanymph')]; k=6; v=Image.new('RGB',(max(i.width for i in W)*k+40,sum(i.height*k+40 for i in W)),'white'); y=20
for i in W: q=i.resize((i.width*k,i.height*k),0); v.paste(q,(20,y),q); y+=q.height+40
v.save('r10/bijlage_wagens.png')
# 2. de Pokémon voor de werkplaats
L=('ledinaut','caterpie','combee','whirlipede','kricketot','paras','snom'); F={}
for s in L: p=G+s+'/anim_front.png'; F[s]=vrij(p if os.path.exists(p) else G+s+'/front.png')
k=5; v=Image.new('RGB',(1340,800),'white'); d=ImageDraw.Draw(v); x,y=20,10
for n,s in enumerate(L):
    if n==4: x,y=20,410
    i=F[s]; q=i.resize((i.width*k,i.height*k),0); d.text((x,y),s.capitalize(),fill='black',font=f); v.paste(q,(x,y+50+320-q.height),q); x+=330
v.save('r10/bijlage_pokemon.png')
# 3. indeling 240x112 op 5x: alleen vlakken
v=Image.new('RGB',(240,112),(214,196,170)); d=ImageDraw.Draw(v); d.rectangle((0,66,239,111),fill=(176,140,104)); d.rectangle((44,8,212,66),fill=(120,130,170)); d.ellipse((118,51,234,77),fill=(240,224,150)); d.ellipse((-20,102,130,150),fill=(240,224,150)); d.rectangle((0,18,40,84),fill=(200,110,90)); d.rectangle((216,18,239,70),fill=(110,170,120))
v=v.resize((1200,560),0); d=ImageDraw.Draw(v)
for t,x,y in(('DOORS',540,120),('STATUES',12,230),('SHELF',1085,190),('PLATFORM',780,295),('PLATFORM',130,515)): d.text((x,y),t,fill='black',font=ImageFont.load_default(size=36 if t!='STATUES' and t!='SHELF' else 34))
v.save('r10/bijlage_indeling.png')
SC='Pixel art in the style of a Game Boy Advance Pokémon game (Ruby/Sapphire/Emerald). Flat colors in clean, large shapes with a dark outline on objects. No gradients, no anti-aliasing, no dithering, no noise.'
Y=f'''Image 1 shows the Pokémon Yanma: A is its battle sprite, B is the same Pokémon seen from the side.
Image 2 shows two finished carnival floats for the same parade: Ledyba and Lanymph. They are exactly right. Image 3 is a first try of Yanma as a float: the idea is good, but the pixels are too fine and the view is wrong.

Draw the Yanma float again, so that it drives in the same row as the two floats of image 2: the same big pixels, the same side view, the same simple shapes.

COPY FROM IMAGE 2:
- THE PIXELS: each pixel is as big as in image 2. The whole float is only 100 pixels wide and 56 pixels tall.
- THE DECK: seen exactly from the side, so it is one thin horizontal brown beam, 40 pixels wide and 4 pixels tall. We do NOT see the top of the deck and no planks.
- THE WHEELS: two round wooden wheels with four spokes, 16 pixels wide, on one straight line.
- One strip of small colored bunting under the deck.

THE FLOAT, from left to right:
1. The round head of Yanma, 24 pixels wide: a very big green eye with a dark pupil, red spikes on top, a small red mouth. It looks to the left.
2. The red body is the wagon under the deck, with three thin dark legs folded along the side at the front.
3. The wings stand upright at the far right, BEHIND the end of the deck, like the wing covers of Ledyba in image 2: two clear light blue wings with one orange patch each. No part of a wing is above the deck.
4. A short red tail of three segments sticks out to the right, at most 14 pixels long.

AVOID: small pixels, the top of the deck, a three-quarter view, perspective, wings above the deck, a long tail, three or more wheels, a blue body, a living Pokémon, anyone on the deck, flowers, people, text.

GRAPHICS: {SC} Every pixel is a clear square on one grid. At most 15 colors, taken from images 1 and 2. Plain white background, no ground, no shadow.'''
H=f'''Image 1 is a drawing of a wooden workshop where carnival floats are built; the big door is open and a parade drives past. Image 2 shows seven Bug Pokémon with their names. Image 3 is the layout of the picture I need.

Draw the workshop of image 1 again, now in the DAYTIME, with the big doors CLOSED, and full of papier-mâché Pokémon that are being made. It is a battle background for a Pokémon game: happy, busy and sunny.

KEEP FROM IMAGE 1: the same room: the dark wooden beams and roof, the light walls, the wooden floor, the bunting, the workbenches with paint, the barrels with rolls, the wooden wheels, the warm colors.

CHANGE:
1. THE DOORS: in the back wall is one very wide opening, closed with two big wooden sliding doors on a rail. Through the small windows in the doors we see blue sky. No street, no floats.
2. THE POKÉMON: all seven of image 2 are there, each exactly once, as statues of paper and wood:
- Ledinaut: the biggest, on a wooden stand at the left edge, finished except for one arm that is still bare wood.
- Caterpie: on a lower stand just behind Ledinaut, half painted, the rest still white paper.
- Combee: hangs on two ropes from the roof beam at the top left of the doors.
- Whirlipede: round as a wheel, it leans against the wall between the wooden wheels.
- Kricketot, Paras and Snom: small, next to each other on the shelves at the right edge, with paint pots between them.
Each one must be recognizable by its own shape and colors from image 2. They are statues: they stand still, and none of them is on the floor in the middle.
3. NEATNESS: busy at the left, the right and the top, calm in the middle.

LAYOUT, see image 3 (only the places; do not copy its flat colors or its words): horizontal picture, 240 by 112 pixels. The doors from x 44 to x 212 and from y 8 to y 66. An empty flat oval battle platform on the right, center at x 176, y 64, 116 pixels wide and 26 tall, in front of the doors; the upper edge of a second platform at the bottom left. The statues between x 0 and x 44, the shelves from x 216 to the right edge. Camera slightly above eye level, one vanishing point.

PIXELS: the whole picture is only 240 pixels wide, so every pixel is a big clear square on one grid. If a detail is smaller than one pixel, leave it out. Show it enlarged.

AVOID: living Pokémon, other Pokémon, the same Pokémon twice, open doors, night, fairy tale mood, pastel pink, unicorns, hearts, sparkles, flowers, people, text, menus, things in front of the doors in the middle, small pixels.

GRAPHICS: {SC} At most 50 colors. Fill the whole picture, no border.'''
now=int(time.time()*1000)
for i,(id,n,w,p) in enumerate((('md-bug-wagen-yanma-r2','Bug-gym, praalwagen 3: Yanma ronde 2','Yanma viel uit de toon (Jordi: "buiten Yanma vind ik ze echt fenomenaal goed gelukt"): te fijne pixels, dek van boven gezien, vleugels boven het dek. Nu met twee goede wagens als voorbeeld.',Y),('md-bug-zaal-r2','Bug-gym, de werkplaats ronde 2 (completer)','Jordi: "de workshop, die kan completer, met meer soorten pokemon, ook waarvan we geen stoet maken misschien". Zelfde ruimte als jouw avondbeeld, maar overdag met de deuren dicht. Is deze goed, dan vraag ik dezelfde ruimte met de deuren open en een lege straat; de vijf echte wagens rijden daar los doorheen. Welke zeven Pokémon het zijn, is een voorstel.',H))):
    json.dump(dict(naam=n,groep='Modellen',sj='eigen',stand='voorstel',waarom=w,prompt=p,results=[],at=now-i*1000),open(f'r10/taak_{id}.json','w'),ensure_ascii=False,indent=1)
