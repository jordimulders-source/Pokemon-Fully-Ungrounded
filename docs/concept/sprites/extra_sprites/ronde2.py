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
]
# Regi's: Jordi, 31 dec: "regi's vind ik niet goed, die moeten op de andere regi sprites lijken". Ronde 1 vroeg een vak van 64; de echte zijn 32 (29 breed, 24 hoog).
def regi(wat,voor,achter,opzij,ontwerp,avoid): return f'''Two images are attached. IMAGE 1 shows the battle sprites (front and back) of my own Pokémon: {wat}. IMAGE 2 shows the official overworld sprites of Regirock (top row), Regice (middle row) and Registeel (bottom row): each row has three grey boxes of exactly 32×32 pixels, enlarged 12 times: front, back, left side.

Draw one new row for the creature from IMAGE 1, so that it looks like the fourth member of the family in IMAGE 2: the same size, the same compact chibi golem build, the same thick simple shapes, the same shading, the same three directions. The design and the colors come from image 1.

SIZE, the most important rule: each box is a grid of only 32×32 pixels, with pixels exactly as large as in image 2. In the front and back view the whole creature, arms included, is 29 pixels wide and 24 pixels tall; in the side view about 18 pixels wide and 24 pixels tall. It stands as low in the box as the golems in image 2.

SIMPLIFY like image 2: image 1 has far more detail than fits. The body is one big round mass, every other part is one clear shape of a few pixels, each color has 2 or 3 shades in large areas, a thick black outline around everything.

1. LEFT BOX, front: {voor}
2. MIDDLE BOX, back: {achter}
3. RIGHT BOX, side, facing left: {opzij}

DOTS: exactly 7 glowing dots like the golems in image 2, each dot is 1 single pixel, only on the front of the body. In the side view only 2 or 3 of them are visible near the left edge. No dots on the back.

DESIGN (keep it): {ontwerp}. Copy the colors from image 1.

AVOID: {avoid}, small pixels, fine lines, texture, a creature larger than the golems in image 2, the bodies or colors of the golems in image 2, eyes, a mouth.

GRAPHICS: pixel art, at most 15 flat colors, no gradients, no anti-aliasing, every pixel a clear square on one grid. Three grey boxes on a white background, no ground, no shadow, no text.'''
REGI=[
('Regiaqua',regi('a golem made of a whirlpool',
 'the wide whirlpool body in the middle, as heavy as the body of Regice, symmetrical; the dots on its chest; one big water hand floating on each side, as thick as the arms of Regirock, with a gap of 1 pixel to the body.',
 'the same outline without dots, a few broad curved bands of water across the back.',
 'the body from the side, one big water hand floating in front of the middle of the body.',
 'a short, wide funnel of dark blue-green water, broad and round at the top with an open dark rim, ending in a short blunt tip at the bottom; 2 or 3 broad lighter bands around it; two loose water hands with three thick fingers; bright cyan dots','legs, feet, a long thin funnel, many thin swirl lines, foam, drops, hands attached to the body')),
('Regicosmo',regi('a golem made of loose planets',
 'the big red planet in the middle as the body; around it six small loose heavenly bodies in the places of a golem: shoulders, hands and feet, with a gap of 1 pixel, exactly where they are in the front sprite of image 1.',
 'the same arrangement seen from behind, so left and right are swapped, no dots.',
 'the red planet in the middle, one shoulder and one hand in front of it, the two feet below it next to each other; nothing floats above the planet.',
 'one big red-orange planet with a lighter upper half and one broad dark brown band; pale ice planet and orange ringed planet as shoulders, dark brown rock and grey moon as hands, dark blue rock and sand-colored rock as feet; each small one is about 6 pixels wide with 2 shades; pale cyan dots','more than six small bodies, two ringed planets, stars, a planet above the head, craters everywhere, the parts touching each other')),
]
# Jordi, 31 dec: "laten we gewoon opnieuw doen". Zelfde aanpak als de Regi's: twee echte overworlds, zelfde maat (echte legendaries in een vak van 64 zijn 34-40 hoog).
def familie(wat,boven,onder,vak,maat,rol,voor,achter,opzij,ontwerp,avoid): return f'''Two images are attached. IMAGE 1 shows the battle sprites (front and back) of my own Pokémon: {wat}. IMAGE 2 shows the official overworld sprites of {boven} (top row) and {onder} (bottom row): each row has three grey boxes of exactly {vak}×{vak} pixels: front, back, left side.

Draw one new row for the creature from IMAGE 1, so that it looks like it comes from the same game as IMAGE 2: the same pixel size, the same thick simple shapes, the same compact build, the same shading, the same three directions. {rol} The design and the colors come from image 1.

SIZE, the most important rule: each box is a grid of only {vak}×{vak} pixels, with pixels exactly as large as in image 2. {maat} Do not fill the box.

SIMPLIFY like image 2: image 1 has far more detail than fits. Every part is one clear shape of a few pixels, each color has 2 or 3 shades in large areas, a thick black outline around everything.

Do not copy the diagonal pose of image 1: the three boxes are three different drawings.
1. LEFT BOX, front: {voor}
2. MIDDLE BOX, back: {achter}
3. RIGHT BOX, side, facing left: {opzij}

DESIGN (keep it): {ontwerp}. Copy the colors from image 1.

AVOID: {avoid}, small pixels, fine lines, texture, a creature larger than the Pokémon in image 2, the bodies or colors of the Pokémon in image 2.

GRAPHICS: pixel art, at most 15 flat colors, no gradients, no anti-aliasing, every pixel a clear square on one grid. Three grey boxes on a white background, no ground, no shadow, no text.'''
FAM=[
('Pumakay',('arceus','dialga'),familie('a legendary puma','Arceus','Dialga',64,'The creature is about 36 pixels tall, headdress and tails included, like Dialga.','It stands on four legs like both of them.',
 'the head large and in the middle, both purple eyes visible, the headdress straight above it; the golden mantle left and right of the head like a collar; two short front legs, the hind legs only just visible behind them; one vine tail curls up on each side.',
 'the back of the headdress on top, the golden mantle covers the back, two hind legs, the two vine tails start in the middle and curl up left and right. No face.',
 'a true profile: head with the bone mask on the left, one eye, the headdress pointing up and back, the mantle over the back, four sturdy legs, the two vine tails curling up on the right.',
 'a green big cat with a few purple stripes on the legs, a cream bone mask over the face, a tall cream headdress in 3 simple blocks, a golden mantle with one dark fold line, two green vine tails','long thin legs, horns, wings, the wheel of Arceus, flames, a lion mane')),
('Kunturay',('ho_oh','lugia'),familie('a legendary condor','Ho-Oh','Lugia',64,'With the wings spread the creature is about 38 pixels tall and 46 pixels wide, like Ho-Oh.','It holds its wings spread like both of them.',
 'the head in the middle above the white neck ring, both eyes and the hooked beak visible; the wings spread left and right, symmetrical; two short red feet below.',
 'the back of the red head, the white neck ring, the golden back, both wings symmetrical, the tail as one fan at the bottom. No face.',
 'a true profile looking left: red head with the hooked beak, white neck ring, one wing raised over the back, the tail fan on the right, the feet below.',
 'a golden-yellow body, a bare dark red head, a thick white neck ring, golden wings with one white band and dark red then black tips, a golden tail with black ends; each wing ends in only 4 or 5 broad feathers','many thin feathers, long legs, a crest, flames, an eagle')),
('Yakuray',('zygarde','giratina'),familie('a legendary snake with two heads','Zygarde','Giratina',64,'The creature is about 38 pixels tall and at most 44 pixels wide, like Giratina.','It rises up from a coil like Zygarde.',
 'both heads look straight at us, next to each other at the same height, each with two yellow eyes; the two necks form a V, the pale belly toward us; one small wing on each side, the coil below, symmetrical.',
 'both heads from behind without eyes, the necks form the same V in dark scales, one small wing on each side, the coil below. No pale belly.',
 'both heads in true profile looking left, the second one a little higher and behind the first, one eye each; the pale belly on the left edge, one small wing, the coil below, the short misty tail on the right.',
 'dark blue-grey scales, a pale icy belly, yellow eyes, two small dark blue bat wings where the necks join, one thick coil, a short tail end of pale icy-blue mist in 2 shades','one head, three heads, one head looking to the side, big wings, legs, a cobra hood, a ring of spikes')),
('Mamallpa',('groudon','snorunt'),familie('a calm mountain spirit, a mountain with a face','Groudon','Snorunt',64,'The creature is about 38 pixels tall, as large as Groudon.','Take the size and the weight from Groudon, and the way a cone-shaped body with a face in its hood turns from Snorunt.',
 'the mountain is symmetrical, the stone face exactly in the middle of the snow cap, looking straight at us; one short green ridge arm on each side, resting against the body at the same height.',
 'no face: the white snow cap from behind, below it the colored layers of earth, the two arms just visible at the sides, symmetrical.',
 'a true profile: the face at the left edge of the snow cap, only one eye, the nose pointing left; one arm along the body; the front is steep, the back slopes down to the right.',
 'a cone as wide as a mantle down to the ground, in broad layers from top to bottom: white snow cap like a hood, red-brown, pink-brown, ochre yellow, green at the foot; a grey-brown stone face; green ends on the arms','a human woman, a dress, hair, legs, feet, a raised or waving arm, a smile, claws')),
('Picapau',('pikipek','torchic'),familie('a small woodpecker','Pikipek','Torchic',32,'The creature is about 20 pixels tall, crest included, like Pikipek.','It stands on the ground with closed wings; the head is almost half of the creature.',
 'the head round and in the middle, two eyes, a red round cheek on each side, the grey beak in the middle; on top TWO black crest points next to each other, exactly equally large, pointing straight up, symmetrical; a small brown wing on each side.',
 'the yellow back of the head with the same two crest points, the two brown wings, the red-brown tail in the middle. No face.',
 'a true profile looking left: grey beak, one eye, one red cheek, the two crest points one behind the other, a brown wing with 3 light spots, the red-brown tail sloping down to the right.',
 'a yellow head and body, two black crest points, round black eyes, round red cheeks, a short grey beak, brown wings with a few light spots, a red-brown tail','open wings, a long thin beak, a third crest point, crest points of different sizes, small details')),
]
def malfam(ns,vak,uit):
    I=[]
    for n in ns:
        mal(n,uit); i=Image.open(uit).copy()
        if vak==64 and i.height==32*12+40:                                  # kleine sprite op dezelfde pixelmaat in een vak van 64
            j=Image.new('RGB',(3*64*12+80,64*12+40),'white')
            for k in range(3): j.paste((226,226,226),(20+k*788,20,20+k*788+768,788)); j.paste(i.crop((20+k*404,20,404+k*404,404)),(20+k*788+192,404))
            i=j
        I.append(i)
    W=Image.new('RGB',(I[0].width,sum(i.height-20 for i in I)+20),'white')
    for k,i in enumerate(I): W.paste(i,(0,k*(i.height-20)))
    if vak==64: W=W.resize((W.width*2//3,W.height*2//3),0)
    W.save(uit,optimize=True)
def malregi(uit):
    I=[]
    for n in('regirock','regice','registeel'): mal(n,uit); I.append(Image.open(uit).copy())
    W=Image.new('RGB',(I[0].width,sum(i.height-20 for i in I)+20),'white')
    for k,i in enumerate(I): W.paste(i,(0,k*(i.height-20)))
    W.save(uit,optimize=True)
if __name__=='__main__':
    malregi(f'{UIT}/mal-regi.png')
    for n,m,_ in FAM: malfam(m,32 if n=='Picapau' else 64,f'{UIT}/mal-{n.lower()}.png')
    for n,m,_ in L: mal(m,f'{UIT}/mal-{n.lower()}.png')
    json.dump([dict(id=f'ow-{n.lower()}-r2',soort=n,naam=f'{n}, overworld ronde 2',mal=m,prompt=p) for n,m,p in L+[(n,'regi',p) for n,p in REGI]+FAM],open(UIT+'/ronde2.json','w'),ensure_ascii=False,indent=1)
