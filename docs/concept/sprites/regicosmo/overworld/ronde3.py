"""Ronde 3 (Jordi, 31 dec: "geef hem specifiekere instructies hoe hij zich kan spiegelen aan die regi's"): schets op schaal als derde bijlage + prompt per lichaamsdeel."""
import os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/'
PROMPT='''Three images are attached.
IMAGE 1: the battle sprites (front and back) of my own Pokémon, a golem whose body is made of seven loose planets and rocks. Use it for the colors and for what each part is.
IMAGE 2: the official overworld sprites of Regirock (top row), Regice (middle row) and Registeel (bottom row), in boxes of exactly 32×32 pixels, every pixel enlarged 12 times: front, back, left side.
IMAGE 3: my rough layout of the new sprite on that same 32×32 grid, enlarged 12 times. It shows the exact size and place of every part.

Redraw IMAGE 3 as a finished sprite, so that it looks like the fourth Regi in IMAGE 2. Keep the size and the place of the parts from image 3; make the shapes and the shading as good as in image 2.

HOW EACH PART MIRRORS THE REGIS:
- BODY = the red planet. It is the torso, like the round body of Registeel: 15 pixels wide and 15 pixels tall, not larger. Head and torso are one shape, no neck.
- SHOULDERS = the ice planet (left) and the ringed planet (right). They sit where the shoulder balls of Registeel sit: beside the upper half of the body, 6 to 8 pixels wide.
- HANDS = the brown rock (left) and the grey moon (right). They hang directly below the shoulders, where the hands of Registeel and Regice hang: beside the lower half of the body, 6 pixels wide.
- FEET = the dark blue rock (left) and the sand-colored rock (right). They are short and stand below the body, as far apart as the feet of Registeel, 6 pixels wide.
- Between all parts there is a gap of only 1 or 2 pixels, so that from a distance you see ONE golem, not a planet with moons around it.
- DOTS = 7 dots on the body like the dots of Regirock: each dot is 1 single pixel, the upper ones light, the lower ones one shade darker. From top to bottom: 2, 1, 2, 2. None on the back, 4 at the left edge in the side view.
- OUTLINE = every part has a dark outline of 1 pixel, black at the bottom and right, like image 2.
- SHADING = light from the upper left, 2 or 3 flat shades per part in large areas, exactly as simple as image 2.

THE THREE BOXES:
1. LEFT BOX, front: ice planet and brown rock on the left, ringed planet and moon on the right.
2. MIDDLE BOX, back: left and right are swapped, no dots.
3. RIGHT BOX, facing left: the red planet with the ringed planet and the moon in front of it, like the arm of Registeel in its side view; both feet below, next to each other.

PIXEL SIZE, the most important rule: each box is a grid of 32×32 squares, not more. One square in your drawing is as large as one square in images 2 and 3. The whole creature is 31 squares wide and about 23 squares tall.

DESIGN (keep it): red-orange planet with a lighter upper left part and one dark brown band across the middle; the ringed planet is an orange ball with one tilted grey ring; pale blue ice planet.

AVOID: smaller pixels than in image 2, a body larger than in image 3, a gap wider than 2 pixels, more than six small bodies, craters everywhere, dots of 2×2 pixels, a face, arms, legs, the bodies or colors of the golems in image 2.

GRAPHICS: pixel art, at most 15 flat colors, no gradients, no anti-aliasing. Three grey boxes on a white background, no ground, no shadow, no text.'''
if __name__=='__main__':
    i=Image.open(H+'r2/overworld.png');W=Image.new('RGB',(3*384+4*16,384+32),'white')
    for k in range(3):
        c=i.crop((k*32,0,k*32+32,32));g=Image.new('RGB',(32,32),(220,220,220));g.paste(c.convert('RGB'),(0,0),Image.frombytes('L',c.size,bytes(255 if v else 0 for v in c.tobytes())));W.paste(g.resize((384,384),0),(16+k*400,16))
    W.save(H+'schets_r3.png')
    import json;print(json.dumps(PROMPT))
