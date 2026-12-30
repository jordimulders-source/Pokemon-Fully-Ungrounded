"""Overworldprompts gymleaders, ronde 1. Opzet = protagonist/ow/PROMPTS_R2.md: een originele Emerald-sprite omkleden.
Uit de map gymleaders: python3 ow/maak.py -> ow/bijlage_<naam>.png, ow/mal_<naam>.png, ow/<naam>.txt, ow/vel_bijlagen.png"""
import numpy as np
from PIL import Image, ImageDraw
P='../../../../graphics/object_events/pics/people/'
# naam: (mal, voornaamwoorden, wat bovenaan telt, onderdelen, extra in GRAPHICS, extra in AVOID)
L=dict(
salvador=('black_belt','his',('hair','Hair'),[
 'HAIR: short black hair, shaved short at the sides, with one big quiff that sweeps up and forward on top (front view: leaning to the viewer\'s left; side view: pointing forward past the forehead). No headband.',
 'SKIN: warm brown face, bare muscular brown arms.',
 'VEST: white and sleeveless with an open collar, a turquoise sash around the waist.',
 'GLOVES AND BOOTS: bright orange gloves, white trousers, bright orange boots.'],'','a salt block or anything else in his hands, a headband'),
nieves=('elite_four/glacia','her',('hair','Hair'),[
 'HAIR: ice blue with white and soft pink highlights, swirled up into one soft pointed swirl on top of the head like sorbet ice cream, with one lock along the cheek (back view: the same swirl, short in the neck).',
 'SKIN: warm brown face.',
 'DRESS: white and ice blue with short puffed sleeves, a narrow orange-brown band at the waist, a wide skirt with a soft pink bottom edge.',
 'GLOVES AND BOOTS: long ice blue gloves, ice blue boots.'],'','an ice cream cone, a crown'),
ignacio=('gym_leaders/brawly','his',('hair','Hair'),[
 'HAIR: a very big wild mane like fire: red at the outside, orange in the middle, yellow streaks. It stands up on top and falls down over the back (back view: it covers the back down to the waist; side view: it streams out behind him). At most as wide as the box.',
 'SKIN: light tanned face and hands, beige cloth wraps around the lower arms.',
 'COAT: a black coat hanging loose over both shoulders like a cape, with an orange glowing bottom edge, open in the front over a dark red shirt.',
 'LEGS: black trousers, black shoes.'],'','real flames, a crouching pose'),
amara=('gym_leaders/juan','her',('hair','Hair'),[
 'HAIR: silver grey, short and combed back, with one thin braid in the neck. No beard, no moustache. She is a strong old woman.',
 'SKIN: deep brown face and hands.',
 'ARMOR: golden breastplate with broad golden shoulder plates, golden bracers.',
 'SKIRT AND BOOTS: a straight dark red tunic to the knees with a golden bottom edge, dark grey boots.',
 'HAMMER: a dark grey hammer carried on her back (back view: the handle runs diagonally across the back and the big hammer head is beside one shoulder; front view: only the hammer head shows above the shoulder on the viewer\'s left; side view: it sticks out a little behind her). It stays inside the box.'],'','a suit, a weapon in her hands'),
siouxsie=('hex_maniac','her',('hair','Hair'),[
 'HAIR: long, black, with a straight fringe and one purple and one green streak at each side of the face (back view: long black hair down to the waist with a few purple and green streaks).',
 'SKIN: very pale face and hands, a black band around the neck, pale bare shoulders.',
 'DRESS: a black corset with loose black sleeves, a short layered black skirt with a purple edge.',
 'LEGS: high black boots with purple soles.'],'The black hair and the black dress stay apart: at least 3 shades in the hair (black, dark grey-blue, a lighter shine).','one flat black shape'),
joaninha=('girl_3','her',('hair','Hair'),[
 'HAIR: dark brown braids tied up high at the back of the head into one bunch that falls to one side, with two yellow bands (back view: the bunch hangs down over the back of the head; side view: it sticks out behind the head).',
 'GOGGLES: green goggles worn on the forehead, 2 pixels high, above the eyes, not over the eyes.',
 'SKIN: deep brown face, hands and knees.',
 'JACKET: a long bright yellow jacket, open over a dark green top and dark green shorts (back view: a plain yellow back with green lining at the bottom).',
 'BOOTS: brown boots.'],'','a net, insects, a pointing pose'),
ray=('camper','his',('cap','Cap'),[
 'CAP: a plain black cap with a short brim at the front (back view: the plain back of the cap; side view: the brim points forward), short black hair just visible under it.',
 'SKIN: warm brown face and hands, clean shaven.',
 'SHIRT: a black shirt with long sleeves.',
 'APRON: a cream apron over the chest down to the knees, with one green and one red spot in the pocket (vegetables). Back view: black shirt with only two thin cream apron strings that cross.',
 'LEGS: blue jeans, brown shoes.'],'','a chef\'s hat, a scarf, bare legs'),
cosmo=('psychic_m','his',('hair','Hair'),[
 'HAIR: dark purple and messy, with one thin curl that sticks up on top.',
 'GLASSES: big round glasses: each lens is a pale blue spot of 3 by 3 pixels with the dark eye in it, with one dark pixel between the lenses.',
 'SUIT: a puffy astronaut suit: purple on the chest, white collar, white sleeves, one pink ball on each shoulder, a black belt.',
 'LEGS: puffy white trousers, purple boots.',
 'HELMET: a small round dark helmet with a white and pink edge, held under one arm against the hip (front view: on the viewer\'s right; back view: on the viewer\'s left; side view: visible at the hip).'],'','a helmet on the head, the letter M'))
def vlak(im,s):
    k=np.array(im); a=np.array(im.convert('RGBA')); a[k==0]=(255,255,255,255); a=Image.fromarray(a); W=Image.new('RGB',(a.width*s+96,a.height*s+96),'white'); a=a.resize((a.width*s,a.height*s),0); W.paste(a,(48,48),a); return W
V=Image.new('RGB',(4*520,2*300),'white')
for n,(naam,(mal,zijn,(wat,Wat),delen,extra,niet)) in enumerate(L.items()):
    f=Image.open(f'{naam}/af/{naam}.png'); B=vlak(f,12); B.save(f'ow/bijlage_{naam}.png')
    i=Image.open(P+mal+'.png'); a=np.array(i)[:32,:48]; q=np.array((i.getpalette()+[0]*48)[:48]).reshape(-1,3); q[0]=255; r=q[a].astype('uint8')
    W=Image.new('RGB',(1344,864),'white'); d=ImageDraw.Draw(W)
    for k in range(3): x=48+k*432; W.paste(Image.fromarray(r[:,k*16:k*16+16]).resize((384,768),0),(x,48)); d.rectangle((x-4,44,x+387,819),outline=(200,200,200),width=3)
    W.save(f'ow/mal_{naam}.png')
    rij=np.nonzero(a[:,:16].any(1))[0]; H=int(rij[-1]-rij[0]+1); kop=H-8; print(naam,mal,'hoog',H)
    V.paste(B.resize((200,200)),(n%4*520,n//4*300+40)); V.paste(W.resize((311,200)),(n%4*520+205,n//4*300+40)); ImageDraw.Draw(V).text((n%4*520+8,n//4*300+12),f'{naam} op {mal}',fill=(0,0,0))
    t=f"""Two images are attached. IMAGE 1 shows my own character: {zijn} battle sprite from the front. IMAGE 2 shows one official overworld sprite from Pokémon Emerald: three views of one person, each in its own grey box of exactly 16×32 pixels, enlarged 24 times.

Redraw IMAGE 2 so that it shows the character from IMAGE 1. Keep the layout of image 2 exactly: the same three grey boxes of 16×32 pixels, the same pixel size, the same three views (front, back, left side), feet at the same height, head, eyes, body, arms and legs in the same place and the same size. Replace only the head, the hair, the skin, the clothes and the colors. Standing still, arms down, as in image 2: ignore the pose of image 1 and leave out the Poké Ball.

SIZE, the most important rule: the figure is exactly {H} pixels tall, like the person in image 2. {Wat} and head together: the top {kop} pixel rows. Everything below the chin (body, legs and shoes together): only 8 pixel rows, short and compact. The body is much shorter than the head. The {wat} takes the same place as the hat and hair in image 2; it does not go on top of it. Nothing is wider than the box.

FEET: exactly the outline of the feet and lower legs in image 2. In the front and back view the shoes are not wider than the legs directly above them: no single pixel sticking out on the outer side of a shoe.

PERSPECTIVE AND SHADING: seen slightly from above, like image 2. Every material keeps the light and dark shades of image 2, in the colors of image 1: {wat}, skin, clothes and shoes each have at least 2 shades. The dark line under the {wat} stays.

REPLACE:
"""+'\n'.join(f'{k}. {x}' for k,x in enumerate(delen,1))+f"""

GRAPHICS: exactly those of image 2. Each eye is only a vertical dark line, 1 pixel wide and 2 pixels high, at the same place as in image 2: no white, no eyebrows, no eyelashes, no mouth.{' '+extra if extra else ''} Every item of clothing is only a few pixels, so simplify: leave out every detail of image 1 that is not listed here. Copy the colors from image 1, at most 15 flat colors, no gradients, no anti-aliasing, a black outline. Every pixel is a clear square as large as in image 2: each box is a grid of only 16 by 32 squares, never half squares. White background, no shadow, no text.

AVOID: a figure taller than in image 2, a long body, long legs, finer pixels, anything crossing the edge of a box, any clothes, hat, hair or colors of the person in image 2, {niet}.
"""
    open(f'ow/{naam}.txt','w').write(t)
V.save('ow/vel_bijlagen.png')
