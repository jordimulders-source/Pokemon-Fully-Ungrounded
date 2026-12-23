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
for e,n in (('aqua_grunt_m','m1'),('champion_blue','m2'),('cooltrainer_m','m3'),('pokemon_breeder_m','m4'),('aqua_grunt_f','v1'),('pike_queen_lucy','v2'),('pokemon_breeder_f','v3')):
    blad(f'graphics/trainers/front_pics/{e}.png',(64,64),[(0,0)],16,'bijlage_pose_'+n)
blad('docs/concept/sprites/nazca_astronaut/sprite_r17/astro_a_L1.png',(64,64),[(0,0)],16,'bijlage_alien')
KOP="""{bijlage} shows an official player character sprite from Pokémon Emerald (Game Boy Advance) in a grey box of exactly 64×64 pixels, enlarged 16 times. Use it ONLY for the GRAPHICS: figure size, pixel size, body proportions, face, outline, shading. Do not copy anything about that person's hair, clothes or pose.

Draw a NEW playable hero in the same kind of box: the same 64×64 grid, the same pixel size, feet at the same height, the same figure height (about 55 pixels), everything inside the box. Three-quarter front view, full body.
"""
STAART="""
GRAPHICS: {gezicht}. At most 15 flat colors, 2 to 3 clearly different shades per material, dark outline, no gradients, no anti-aliasing. Bright, clear colors like the attachment. Every pixel is a clear square as large as in the attachment. Simplify small details so they stay readable at this size. White background, no ground, no shadow, no text, no logos.

AVOID: a bigger or taller figure, finer pixels, {mijd}, anything that resembles an existing game or anime character."""
F=KOP.format(bijlage='The attached image')+"""
THE HERO: {wie}
{punten}
POSE: {pose}

STYLE: Pokémon anime fashion: stylish, confident and a little exaggerated, but clothes a traveller could really wear. A main character, not a gym leader, not a costume.
"""+STAART.format(gezicht='face with eyes, eyebrow and mouth as clear as in the attachment',mijd='a child or teenager, small busy patterns')
# mannen: ideeen van Jordi (22 dec), kleuren van Claude; vrouwen: Claude
P=[('M1','man','Voetbalshirt','an adult man of about thirty, white, light skin, blond hair, blue eyes, a cheerful grin.',
 ['HEAD: an orange baseball cap worn backwards, with a tuft of blond hair sticking out at the front.','TOP: a long light grey sweater with a hood, and over it a football shirt in loud colors: turquoise with broad orange vertical stripes, a made-up design. The hood hangs out over the shirt at the back, the grey sleeves and the grey hem stick out from under it.','BOTTOM: loose black shorts to the knee, bare lower legs, white socks.','SHOES AND BAG: big white sneakers with loose, dangling orange laces; a navy backpack hanging from only one shoulder.'],
 'standing loosely, one hand on the strap of the backpack, the other hand holding a Poké Ball at chest height.'),
('M2','man','Cowboyhoed','an adult mestizo man of about thirty, warm medium-brown skin, dark brown eyes, black hair.',
 ['HEAD: a fashionable cream cowboy hat with a wide curved brim, black hair of medium length down to the jaw.','TOP: an oversized, clearly impractical purple knitted sweater with frayed edges: loose threads hanging from the hem and the sleeves.','BOTTOM: light blue ripped jeans with open tears at the knees.','SHOES AND BAG: simple flip-flops on bare feet; a yellow gym bag hanging from one shoulder.'],
 'very self-assured: chin up, weight on one leg, a confident half smile, one thumb in his pocket, the other hand holding a Poké Ball.'),
('M3','man','Trenchcoat','an adult Black man of about thirty, Afro-South American, dark brown skin, brown eyes, short black hair.',
 ['HEAD: a mustard yellow beanie that sits only halfway on his head, so that a strip of his short black hair is visible at the front.','TOP: an elegant long camel trench coat, open, with a wide collar and a hanging belt, over a white shirt and a wine red sweater vest.','BOTTOM: neat navy trousers, slightly cropped at the ankle.','SHOES AND BAG: clean brown leather shoes; a slim brown business bag carried by its handle in one hand.'],
 'very self-assured: he has just casually tossed a Poké Ball into the air with one hand; the ball floats just above his open palm at shoulder height. The other hand holds the bag. The coat swings a little.'),
('M4','man','Hawaiiblouse','an adult white man of about thirty, light skin, brown hair, green eyes, a big relaxed holiday smile. An over-the-top summer outfit.',
 ['HEAD: a white bucket hat, brown hair sticking out under it.','TOP: a bright coral red Hawaiian shirt with a few large, simple cream flowers and short wide sleeves, with one button too many open, so that a bit of his chest is visible.','BOTTOM: loose sand-colored linen trousers, rolled up at the ankle.','SHOES AND BAG: brown sandals on bare feet; a mint green tote bag hanging from one shoulder.'],
 'leaning back a little, one hand on the tote bag, the other hand holding a Poké Ball up beside his shoulder.'),
('V1','vrouw','Roze pak','an adult white woman of about thirty, light skin, blond hair, blue eyes, a sharp confident smile. Style: modern tailoring.',
 ['HEAD: sleek blond hair in a very high, long ponytail, dark sunglasses pushed up on her head.','TOP: a hot pink suit jacket, oversized, with strong square shoulders and the sleeves pushed up, worn open over a short white top.','BOTTOM: matching hot pink suit trousers, high waist, extremely wide straight legs.','SHOES AND BAG: chunky white sneakers; a small round navy bag on a strap across her body.'],
 'one hand in her trouser pocket, the other hand holding a Poké Ball at chest height, the ponytail swinging.'),
('V2','vrouw','Seventies','an adult Black woman of about thirty, Afro-South American, dark brown skin, brown eyes, a wide open laugh. Style: glamorous seventies.',
 ['HEAD: one very large, perfectly round black afro, big golden hoop earrings.','TOP: a sunny yellow blouse with a large pointed collar and wide trumpet sleeves, knotted at the waist.','BOTTOM: tight high-waisted orange trousers that flare out into huge bells below the knee.','SHOES AND BAG: brown platform shoes; a brown shoulder bag with a long fringe.'],
 'hip to one side, one hand on her hip, the other arm raised with a Poké Ball next to her head.'),
('V3','vrouw','Motorjack','an adult mestiza woman of about thirty, warm medium-brown skin, dark brown eyes, black hair, a cool half smile. Style: rock and motorcycle fashion.',
 ['HEAD: long wavy black hair swept entirely over to one side, the other side of the head shaved very short, a silver earring.','TOP: a short bright red leather motorcycle jacket with one white band across each upper arm and a high collar, open over a black top.','BOTTOM: high-waisted black trousers with a silver belt buckle.','SHOES AND BAG: heavy black boots with thick white soles; a small black backpack.'],
 'legs apart, one hand holding the collar of the jacket, the other hand holding a Poké Ball low beside her hip.'),
('V4','vrouw','Cape en baret','an adult white woman of about thirty, light skin with freckles, wavy chestnut brown hair, green eyes, a curious smile. Style: classic and elegant.',
 ['HEAD: a dark green beret worn at an angle, wavy chestnut brown hair to the shoulders.','TOP: a short, wide emerald green cape coat to the hips with two golden buttons, over a cream turtleneck sweater.','BOTTOM: a short brown pleated skirt over thick cream tights.','SHOES AND BAG: high dark brown lace-up boots to just below the knee; a brown leather satchel on a long strap.'],
 'one foot slightly forward, one hand on the strap of the satchel, the other hand coming out from under the cape with a Poké Ball.')]
def prompt(p): return F.format(wie=p[3],punten='\n'.join(f'{i+1}. {t}' for i,t in enumerate(p[4])),pose=p[5])
alien="""Two images are attached. IMAGE 1 is my own alien creature, inspired by the Nazca drawing of the astronaut. """+KOP.format(bijlage='IMAGE 2')+"""
THE HERO: the alien from IMAGE 1, redesigned as a Pokémon TRAINER. It does not have to be an exact copy, but it must be recognizable at once.
KEEP: the large, round, glossy black head without mouth, nose or ears; the two big round eyes, a white ring with a blue iris and a small white light; the cream-colored skin; the blue-red-blue bands around wrists and ankles; the red chest with a golden woven mask pattern; the blue thighs with a white stepped zigzag. The colored patterns are drawings on the skin of the alien, not clothes.
CHANGE:
1. BODY: the solid proportions and natural pose of the player character in image 2: real shoulders, bent elbows and knees, hands with fingers, feet flat on the ground. The head stays larger than a human head, but the whole figure is still about 55 pixels tall.
2. TRAINER GEAR: a short red woven travel cape over one shoulder with a golden edge, and a small cream shoulder bag. Nothing else.
POSE: one hand raised in a friendly greeting, as in image 1, the other hand holding a Poké Ball at chest height.
"""+STAART.format(gezicht='the eyes as clear and lively as in image 1',mijd='a stiff symmetrical pose, straight tube arms and legs, a space suit, antennae, a human face').replace('the attachment','image 2')
RUG='''The newly attached image shows the official back sprites of a player character from Pokémon Emerald in four grey boxes of exactly 64×64 pixels, enlarged 10 times: one person seen diagonally from behind, in four frames of throwing a Poké Ball.

Redraw this image so that it shows the hero you just designed. Keep the layout exactly: the same four boxes, the same pixel size, the same four poses, the same size and position of head, body and arms in every box, cut off at the bottom of the box in the same way. Replace only the hair, the skin, the clothes and the bag. It is the same person in all four boxes, with exactly the same colors as in your front sprite. A bag on the back or over one shoulder stays visible; a bag carried in the hand is left out.

GRAPHICS: exactly those of the attachment. At most 15 flat colors, dark outline, no gradients, no anti-aliasing, every pixel a clear square. White background, no shadow, no text.

AVOID: a full body with legs, a smaller figure, different poses, anything crossing the edge of a box, copying the hair or clothes of the person in the attachment.'''
OW='''The newly attached image shows the official overworld sprite of a player character from Pokémon Emerald: three views of one person, each in its own grey box of exactly 16×32 pixels, enlarged 24 times.

Redraw this image so that it shows the hero you just designed. Keep the layout exactly: the same three boxes of 16×32 pixels, the same pixel size, the same three views (front, back, left side), feet at the same height, head, eyes, body, arms and legs in the same place and the same size. Replace only the hair, the skin, the clothes and the colors. The empty space above the head stays empty: the figure is about 21 pixels tall, hair included, and no wider than the box. Standing still, hands empty.

Simplify: every item of clothing is only a few pixels. Keep only the hair shape, the one big eye-catching shape of the outfit and the main colors. At most 15 flat colors, the same colors as your front sprite, no gradients, no anti-aliasing, every pixel a clear square. White background, no shadow, no text.

AVOID: a taller or bigger figure, longer legs, finer pixels, anything crossing the edge of a box, copying the hair or clothes of the person in the attachment.'''
o='# Gemini-prompts protagonisten, ronde 3 (22 dec)\nPer personage een nieuw gesprek: front, dan (als de front goed is) rug en overworld in hetzelfde gesprek. Bijlagen: `r3/bijlage_front_man|vrouw.png`, `bijlage_rug_*`, `bijlage_ow_*`. De alien: `bijlage_alien.png` plus `bijlage_front_man.png`, daarna `man`. Gemaakt door `r3/maak.py`.\n'
for p in P: o+=f'\n## {p[0]} {p[2]}\n```\n{prompt(p)}\n```\n'
o+=f'\n## Alien\n```\n{alien}\n```\n\n## Rug (voor allemaal)\n```\n{RUG}\n```\n\n## Overworld (voor allemaal)\n```\n{OW}\n```\n'
open(D+'PROMPTS.md','w').write(o)
