#!/usr/bin/env python3
"""Ronde 2 van 'Overworld eerst': met een echte overworld uit de game als tweede bijlage (31 dec).
Gebruik: ronde2.py <map>  -> <map>/mal-<soort>.png en <map>/ronde2.json. Bijlage 1 blijft front + rug uit maak.py."""
import sys,json
from PIL import Image,ImageDraw
UIT=sys.argv[1]
def mal(n,uit):
    p=f'graphics/pokemon/{n}/overworld'; i=Image.open(p+'.png'); h=i.height
    i.putpalette([int(v) for r in open(p+'_normal.pal').read().split('\n')[3:19] for v in r.split()])
    W=Image.new('RGB',(3*h*12+80,h*12+40),'white'); d=ImageDraw.Draw(W)
    for k,f in enumerate((0,2,4)):                                          # voor, achter, opzij; stilstaand
        c=i.crop((f*h,0,f*h+h,h)); a=c.point(lambda v:255 if v else 0).convert('L') if 0 else Image.eval(Image.frombytes('L',c.size,c.tobytes()),lambda v:255 if v else 0)
        x=20+k*(h*12+20); W.paste((226,226,226),(x,20,x+h*12,20+h*12)); W.paste(c.convert('RGB').resize((h*12,h*12),0),(x,20),a.resize((h*12,h*12),0))
    W.save(uit,optimize=True)
def prompt(vb,wat,vak,hoog,voor,achter,opzij,ontwerp,avoid): return f'''Two images are attached. IMAGE 1 shows the battle sprites (front and back) of my own Pokémon: {wat}. IMAGE 2 shows an official overworld sprite of another Pokémon, {vb}: three views in three grey boxes. From left to right: walking toward us (front), walking away from us (back), walking to the left (side).

Draw the overworld sprite of the creature from IMAGE 1, in the three directions of IMAGE 2. Image 2 is only the example for how a creature is TURNED in each box, for the simple pixel style and for the camera slightly above. The design and the colors come only from image 1.

IMPORTANT: in image 1 the creature stands diagonally. Do not copy that pose. Turn the creature itself, so that the three boxes show three clearly different drawings:
1. LEFT BOX, front: {voor}
2. MIDDLE BOX, back: {achter}
3. RIGHT BOX, side: {opzij}

DESIGN (keep it): {ontwerp}. Copy the colors from image 1.

SIZE: each box is a grid of {vak}×{vak} pixels, the creature is about {hoog} pixels tall, all three the same height and standing on the same line, nothing crosses the edge of a box. Few details: every part is a clear shape of a few pixels.

AVOID: {avoid}, the same drawing twice, a mirrored copy of image 1, a diagonal view.

GRAPHICS: pixel art, black outline, flat colors with 2 or 3 shades, at most 15 colors, no gradients, no anti-aliasing. Show it enlarged so every pixel is a clear square. Three grey boxes on a white background, no ground, no shadow, no text.'''
L=[
('Scrapstack','varoom',prompt('a small engine on wheels','a pile of old scrap metal that has come to life',32,22,
 'the round opening of the pipe points straight at us, a dark circle with two small light eyes in it, in the middle on top of the pile. The wooden wheel leans against the pile on the right; we see it from its edge, so it is a narrow upright strip.',
 'we see the closed back of the pipe, without an opening and without eyes, on top of the pile. The wheel is a narrow upright strip on the left.',
 'the pipe points to the left, its opening is a narrow dark oval on the far left with one light eye. The wheel lies against the side of the pile and is a full round circle with spokes, on the right.',
 'a low, wide pile of overlapping pieces of brown and grey scrap metal lying flat on the ground, one short thick brown pipe rising out of it like a neck, one large wooden wheel with spokes leaning against it','a cannon, a cart, a vehicle, a second wheel, wheels under the pile, legs, the engine or exhaust pipes of image 2')),
('Mamallpa','jynx',prompt('a figure in a wide dress','a calm mountain spirit, a mountain with a face',64,44,
 'the mountain is symmetrical left and right, the stone face is exactly in the middle and looks straight at us, the two green ridge arms rest against the body, one on each side, at the same height.',
 'no face: only the white snow cap from behind, below it the colored layers of earth, symmetrical, the two arms just visible at the sides.',
 'a true profile: the stone face is at the left edge of the snow cap, we see only one eye, the nose points to the left. Exactly one arm, lying along the body and pointing to the left. The front of the mountain is steep, the back slopes down to the right.',
 'a mountain shape as wide as a mantle down to the ground, in layers from top to bottom: white snow cap like a hood, red-brown, pink-brown, ochre yellow, green at the foot; a grey-brown stone face; green ends on the arms','a human woman, a dress, hair, legs, feet, a raised or waving arm, a smile, the face or the hair of image 2')),
('Yakuray','serperior',prompt('a snake','a huge snake with two heads',64,52,
 'both heads look straight at us, next to each other at almost the same height, each with two yellow eyes; the two necks form a V that joins in the middle, with the pale belly toward us; the small wings left and right, the coiled body below, symmetrical.',
 'both heads from behind, no eyes and no mouths, the necks form the same V, dark scales, no pale belly; the small wings left and right, the coiled body below.',
 'both heads in true profile looking to the left, one a little higher and behind the other, one eye each; the pale belly on the left edge, one wing, the coil below, the misty tail on the right.',
 'dark blue-grey scales, a pale icy belly, yellow eyes, two small dark blue bat wings where the necks join, a thick coiled body, the end of the tail fades into pale icy-blue mist','one head, three heads, one head looking to the side, big wings, legs, a cobra hood, leaves or the collar of image 2')),
]
if __name__=='__main__':
    for n,m,_ in L: mal(m,f'{UIT}/mal-{n.lower()}.png')
    json.dump([dict(id=f'ow-{n.lower()}-r2',soort=n,naam=f'{n}, overworld ronde 2',mal=m,prompt=p) for n,m,p in L],open(UIT+'/ronde2.json','w'),ensure_ascii=False,indent=1)
