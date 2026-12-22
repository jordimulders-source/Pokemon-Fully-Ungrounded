"""Ronde 3: bijlagen met vakken (front 64x64, rug 2x2 vakken, overworld 3 vakken) en prompts. Uit de repo-root."""
import numpy as np
from PIL import Image, ImageDraw
D='docs/concept/sprites/protagonist/r3/'
def blad(p,vak,kol,s,naam):
    im=Image.open(p); a=np.array(im); m=a>0; rgb=np.array(im.convert('RGB')); rgb[~m]=255; w,h=vak; n=len(kol); c,r=(2,2) if n==4 else (n,1); g=2
    W=Image.new('RGB',((c*(w+g)+g)*s,(r*(h+g)+g)*s),'white'); d=ImageDraw.Draw(W)
    for i,(x0,y0) in enumerate(kol):
        x=(g+i%c*(w+g))*s; y=(g+i//c*(h+g))*s; W.paste(Image.fromarray(rgb[y0:y0+h,x0:x0+w]).resize((w*s,h*s),0),(x,y)); d.rectangle((x-4,y-4,x+w*s+3,y+h*s+3),outline=(200,200,200),width=3)
    W.save(D+naam+'.png'); print(naam,W.size)
for e,n in(('brendan','man'),('may','vrouw')):
    blad(f'graphics/trainers/front_pics/{e}.png',(64,64),[(0,0)],16,'bijlage_front_'+n)
    blad(f'graphics/trainers/back_pics/{e}.png',(64,64),[(0,64*i) for i in range(4)],10,'bijlage_rug_'+n)
    blad(f'graphics/object_events/pics/people/{e}/walking.png',(16,32),[(16*i,0) for i in range(3)],24,'bijlage_ow_'+n)
F='''The attached image shows an official player character sprite from Pokémon Emerald (Game Boy Advance) in a grey box of exactly 64×64 pixels, enlarged 16 times. Use it ONLY for the GRAPHICS: figure size, pixel size, body proportions, face, outline, shading. Do not copy anything about that person's hair or clothes.

Draw a NEW playable hero in the same kind of box: the same 64×64 grid, the same pixel size, feet at the same height, the same figure height (about 55 pixels). Three-quarter front view, relaxed but lively standing pose, one hand holding a Poké Ball at chest height.

THE HERO: {wie}
1. HAIR: {haar}
2. TOP: {top}
3. BOTTOM: {onder}
4. SHOES AND BAG: {rest}
{extra}
STYLE: playful, slightly exaggerated Pokémon fashion that a traveller could really wear: one big eye-catching shape, the rest simple. A main character, not a gym leader: no costume, no props, no logos. Bright, clear colors like the attachment.

GRAPHICS: face with eyes, eyebrow and mouth as clear as in the attachment. At most 15 flat colors, 2 to 3 clearly different shades per material, dark outline, no gradients, no anti-aliasing. Every pixel is a clear square as large as in the attachment. White background, no ground, no shadow, no text.

AVOID: a bigger or taller figure, finer pixels, a child or teenager, small patterns, anything that resembles an existing game or anime character.'''
ZELF='an adult {} of about thirty from a big modern city who has just quit an office job and is travelling for the first time.'
P=[('M1','man','De Kraag',ZELF.format('man')+' White, light skin, blue eyes, tall and lanky, a slightly overconfident grin.','thick blond hair, short at the sides, blown up and back into one big wave.','a short cobalt blue jacket with a gigantic upturned yellow collar that reaches past his ears, sleeves pushed up, plain white shirt underneath.','wide yellow knee-length shorts over tight navy leggings.','white high-top sneakers with thick blue soles; a small navy sling bag on his back.'),
('M2','man','De Tuinbroek',ZELF.format('man')+' Black, Afro-South American, dark brown skin, brown eyes, broad and strong, a warm smile.','long black dreadlocks tied up high on top of the head, falling out to all sides like a fountain.','a purple long-sleeved shirt with one broad white stripe across the chest.','very baggy bright orange dungarees with one shoulder strap hanging loose and thick rolled-up cuffs at the ankles.','purple sneakers with white soles; a round orange backpack.'),
('M3','man','De Sjerp',ZELF.format('man')+' Mestizo, warm medium-brown skin, dark brown eyes, short and compact, thin moustache, one raised eyebrow.','glossy black, chin-length, the upper half tied in a small knot, loose strands beside the face.','a short teal track jacket, zipped to the chin, with one wide white diagonal band.','white trousers that are narrow at the knee and very wide at the bottom, with a long coral red scarf knotted around the waist whose two ends swing out behind him.','coral red sneakers; a flat teal backpack.'),
('M4','man','De Jaspanden',ZELF.format('man')+' White, light skin, green eyes, slim, a little stubble and a sleepy half smile.','a big messy mop of brown curls that almost covers one eye.','a long open leaf green coat without a collar, split at the back into two broad pointed tails that swing outward, over a thick cream turtleneck sweater.','loose rust red trousers that end above the ankle, cream socks visible.','brown low boots; a cream roll-top backpack.'),
('V1','vrouw','De Ballonmouw',ZELF.format('woman')+' White, light skin, blue eyes, athletic, a determined grin.','golden blond, one very thick long braid that swings out to one side, short fringe.','a very short hot pink jacket with enormous round balloon sleeves, tight at the wrists, over a long white shirt that hangs out in two points.','tight navy trousers with one broad pink stripe down the side.','chunky white ankle boots with pink soles; a small navy backpack.'),
('V2','vrouw','De Jumpsuit',ZELF.format('woman')+' Black, Afro-South American, dark brown skin, brown eyes, tall, a big open laugh.','black, two large round afro puffs high on the head.','a sunny yellow sleeveless jumpsuit with a wide pointed collar.','the same yellow jumpsuit, with extremely wide legs like two bells; a sky blue sweater tied around the hips by its sleeves.','sky blue platform sneakers; a sky blue bag across the back.'),
('V3','vrouw','De Scheve Jas',ZELF.format('woman')+' Mestiza, warm medium-brown skin, dark brown eyes, medium height, a cool sideways look.','jet black, perfectly straight, down to the waist, with a blunt fringe.','a bright red coat with a big hood hanging down, cut diagonally: on one side it ends at the waist, on the other side it reaches the knee in one sharp point.','wide white shorts over black tights.','black sneakers with thick red soles; a white box-shaped backpack.'),
('V4','vrouw','De Trui',ZELF.format('woman')+' White, light skin with freckles, green eyes, short and sturdy, a curious expression with raised eyebrows.','chestnut brown, a short wavy bob that stands out wide on both sides, tucked behind one ear.','a gigantic lilac knitted sweater that slides off one shoulder over a mint green top, sleeves so long that they bunch up at the wrists.','a short mint green pleated skirt over dark purple leggings.','big brown hiking boots with mint green laces; a mint green backpack.')]
def prompt(p):
    extra='' if len(p)<9 else p[8]
    return F.format(wie=p[3],haar=p[4],top=p[5],onder=p[6],rest=p[7],extra=extra)
AL=('A','man','De Bezoeker',None)
alien=F.replace('THE HERO: {wie}\n1. HAIR: {haar}\n2. TOP: {top}\n3. BOTTOM: {onder}\n4. SHOES AND BAG: {rest}\n{extra}','''THE HERO: a small alien who is convinced that nobody notices he is not human. He pretends to be an ordinary office worker on holiday. Friendly, polite, slightly nervous.
1. HEAD: large, smooth and round like a ball, pale lilac skin, no hair, no ears, no nose, on a very thin neck. Two enormous perfectly round dark eyes with one white highlight each, wide apart, and a tiny straight polite mouth.
2. TOP: a mustard yellow office suit jacket that is far too big: shoulders much wider than his body, sleeves that hang past his hands. White shirt, a turquoise tie worn on his back instead of his chest, so in front you only see the loop around the neck. A small white visitor badge without text.
3. BOTTOM: mustard yellow suit trousers, far too long, bunched up over the shoes.
4. HANDS AND SHOES: one lilac hand with three round fingertips pokes out of a sleeve and holds the Poké Ball; brown shoes, worn on the wrong feet.
''').replace('that a traveller could really wear: one big eye-catching shape, the rest simple','with one joke: a suit that does not fit').replace(' a child or teenager,',' a grey alien with almond-shaped eyes, antennae, a space suit,')
RUG='''The newly attached image shows the official back sprites of a player character from Pokémon Emerald in four grey boxes of exactly 64×64 pixels, enlarged 10 times: one person seen diagonally from behind, in four frames of throwing a Poké Ball.

Redraw this image so that it shows the hero you just designed. Keep the layout exactly: the same four boxes, the same pixel size, the same four poses, the same size and position of head, body and arms in every box, cut off at the bottom of the box in the same way. Replace only the hair, the skin, the clothes and the bag. It is the same person in all four boxes, with exactly the same colors as in your front sprite.

GRAPHICS: exactly those of the attachment. At most 15 flat colors, dark outline, no gradients, no anti-aliasing, every pixel a clear square. White background, no shadow, no text.

AVOID: a full body with legs, a smaller figure, different poses, anything crossing the edge of a box, copying the hair or clothes of the person in the attachment.'''
OW='''The newly attached image shows the official overworld sprite of a player character from Pokémon Emerald: three views of one person, each in its own grey box of exactly 16×32 pixels, enlarged 24 times.

Redraw this image so that it shows the hero you just designed. Keep the layout exactly: the same three boxes of 16×32 pixels, the same pixel size, the same three views (front, back, left side), feet at the same height, head, eyes, body, arms and legs in the same place and the same size. Replace only the hair, the skin, the clothes and the colors. The empty space above the head stays empty: the figure is about 21 pixels tall, hair included, and no wider than the box. Standing still, hands empty.

Simplify: every item of clothing is only a few pixels. Keep only the hair shape, the one big eye-catching shape of the outfit and the main colors. At most 15 flat colors, the same colors as your front sprite, no gradients, no anti-aliasing, every pixel a clear square. White background, no shadow, no text.

AVOID: a taller or bigger figure, longer legs, finer pixels, anything crossing the edge of a box, copying the hair or clothes of the person in the attachment.'''
o='# Gemini-prompts protagonisten, ronde 3 (22 dec)\nPer personage een nieuw gesprek: front, dan (als de front goed is) rug en overworld in hetzelfde gesprek. Bijlagen: `r3/bijlage_front_man|vrouw.png`, `bijlage_rug_*`, `bijlage_ow_*`. De Bezoeker gebruikt `man`. Gemaakt door `r3/maak.py`.\n'
for p in P: o+=f'\n## {p[0]} {p[2]}\n```\n{prompt(p)}\n```\n'
o+=f'\n## Alien: De Bezoeker\n```\n{alien}\n```\n\n## Rug (voor allemaal)\n```\n{RUG}\n```\n\n## Overworld (voor allemaal)\n```\n{OW}\n```\n'
open(D+'PROMPTS.md','w').write(o)
