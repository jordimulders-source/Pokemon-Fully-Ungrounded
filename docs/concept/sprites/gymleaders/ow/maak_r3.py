"""Prompts ronde 3 voor Nieves (haar was leeggelopen door inkorten) en Salvador (schaduw klopt niet). Nieuw: vakken van 16x21 cellen in plaats van 16x32, zodat te lang tekenen niet kan.
Uit de map gymleaders: python3 ow/maak_r3.py -> ow/r3_mal_*.png, ow/{nieves,salvador}_r3.txt, ow/taak_*_r3.json"""
import json, sys, time, numpy as np
from PIL import Image, ImageDraw
P='../../../../graphics/object_events/pics/people/'
def vel(bron,uit,s=32):
    """drie vakken van 512x672 op een vel van 1792x768 (21:9); rij 10 tot en met 30 van het frame"""
    i=Image.open(bron); a=np.array(i)[10:31,:48]; q=np.array((i.getpalette()+[0]*48)[:48]).reshape(-1,3); q[0]=255; r=q[a].astype('uint8'); assert not np.array(i)[:10,:48].any()
    W=Image.new('RGB',(1792,768),'white'); d=ImageDraw.Draw(W)
    for k in range(3): x=64+k*576; W.paste(Image.fromarray(r[:,k*16:k*16+16]).resize((16*s,21*s),0),(x,48)); d.rectangle((x-4,44,x+16*s+3,48+21*s+3),outline=(200,200,200),width=3)
    W.save(uit)
vel(P+'elite_four/glacia.png','ow/r3_mal_nieves.png'); vel('ow/r2/salvador.png','ow/r3_vorm_salvador.png'); vel(P+'black_belt.png','ow/r3_mal_salvador.png')
RASTER="Every pixel is a clear square as large as in image 2: each box is a grid of exactly 16 by 21 squares, never half squares, no finer pixels. At most 15 flat colors, no gradients, no anti-aliasing. White background, no shadow on the ground, no text. Keep the wide canvas and the three grey boxes exactly as in image 2."
OGEN="Each eye is only a vertical dark line, 1 pixel wide and 2 pixels high, at the same place as in image 2: no white, no eyelashes, no mouth."
N=f"""Two images are attached. IMAGE 1 shows my own character: her battle sprite from the front. IMAGE 2 shows one official overworld sprite from Pokémon Emerald: three views of one person (front, back, left side), each in its own grey box of exactly 16×21 pixels, enlarged 32 times.

Redraw IMAGE 2 so that it shows the character from IMAGE 1. Keep the layout of image 2 exactly: the same three grey boxes, the same pixel size, the same three views, feet at the same height, eyes, body, arms and legs in the same place and the same size. Standing still, arms down: ignore the pose of image 1 and leave out the Poké Ball.

HAIR, the most important part: a big, full, round swirl of soft ice cream. It is as wide as the whole hair in image 2, including the locks at the sides, and it puffs out round on both sides of the head. Two or three thick bands wind around it, each band with a light upper side and a darker lower side, so the hair looks heavy and full of volume. It ends in one short soft tip that curls over to one side at the very top. The top of the tip touches the top row of the box. The face sits low, exactly at the height of the face in image 2; the hair fills everything above it. One thick lock hangs along the cheek. Back view: the same big round swirl, covering the neck. Side view: the same big round swirl, just as deep from front to back as the hair in image 2. Colors: ice blue, white on the upper side of each band, soft pink accents, darker blue underneath.

BODY: exactly the 8 pixel rows of the body in image 2, with the same patches of light and shadow.
1. SKIN: warm brown face, with the same light and dark patches as the face in image 2.
2. DRESS: white and ice blue with short puffed sleeves, a narrow orange-brown band at the waist, a wide skirt with a soft pink bottom edge. The skirt is as wide as the skirt in image 2, also in the side view.
3. GLOVES AND BOOTS: long ice blue gloves, ice blue boots, with exactly the outline of the arms, hands and feet in image 2. In the side view one arm hangs in front of the body as in image 2, with a darker line between the arm and the dress.

GRAPHICS: exactly those of image 2. {OGEN} Leave out every detail of image 1 that is not listed here. Copy the colors from image 1. A dark outline around the whole figure. {RASTER}

AVOID: flat, thin or squashed hair, a tall narrow hat shape, a pointed cone, a long body, long legs, anything crossing the edge of a box, any clothes, hair or colors of the person in image 2, an ice cream cone, a crown.
"""
S=f"""Two images are attached. IMAGE 1 shows my own overworld sprite: three views of one man (front, back, left side), each in its own grey box of exactly 16×21 pixels, enlarged 32 times. IMAGE 2 shows one official overworld sprite from Pokémon Emerald in exactly the same layout.

The design and the shape of IMAGE 1 are finished. Only the light and shadow are wrong: large parts are one flat color. Redraw IMAGE 1 with the light and shadow of IMAGE 2.

KEEP from image 1: the outline of the figure, the place of the eyes and eyebrows, the big quiff, the broad muscular body, the clothes and their colors, the three boxes and the pixel size. Do not make him taller, shorter, thinner or wider.

CHANGE only the shading, in the way of image 2: the light comes from above.
1. FACE: 3 shades of brown skin. Directly under the hair one row of darker skin. The middle of the face, across the nose and cheeks, is lighter. The sides and the jaw are darker.
2. HAIR: 3 shades. A dark slate blue shine on top of the quiff and on the curve at the back of the head, very dark grey in the middle, black only for the outline and the underside of the quiff.
3. ARMS: light brown on the upper side of the shoulder and upper arm, darker brown on the underside and next to the body.
4. VEST: white on the chest and the upper back, light blue-grey toward the sides and just above the sash, a darker blue-grey line where the arms meet the body.
5. SASH: turquoise, lighter in the middle, darker at both ends.
6. TROUSERS: white on the front of each leg, blue-grey between the legs and at the bottom.
7. GLOVES AND BOOTS: bright orange on the upper side, darker orange underneath.

GRAPHICS: exactly those of image 2. {OGEN.replace('image 2','image 1')} {RASTER}

AVOID: large flat areas in one color, loose single pixels, a headband, a salt block, any clothes, hair or colors of the person in image 2, anything crossing the edge of a box.
"""
for n,t in (('nieves',N),('salvador',S)): open(f'ow/{n}_r3.txt','w').write(t)
if len(sys.argv)>1:                                            # ids van de bijlagen: nieves-mal salvador-vorm salvador-mal
    a,b,c=sys.argv[1:4]
    for n,naam,bij,w,t in (('nieves','Nieves, overworld (ronde 3)',['a:584aa1faca5bee7ac1822c2520a1dabe','a:'+a],'Nieves als poppetje in haar gym. Haar kapsel was leeggelopen door het inkorten; nu vol en rond, in vakken waar ze niet te lang kan worden.',N),('salvador','Salvador, overworld: schaduw (ronde 3)',['a:'+b,'a:'+c],'Salvador als poppetje in zijn gym. Vorm blijft, alleen licht en schaduw opnieuw.',S)):
        json.dump(dict(naam=naam,groep='Trainers',sj='eigen',bij=bij,waarom=w,prompt=t,results=[],at=int(time.time()*1000)),open(f'ow/taak_{n}_r3.json','w'),ensure_ascii=False)
