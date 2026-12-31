#!/usr/bin/env python3
"""Vervolgtaken met een concrete maat, één beeld per taak (r5/taken_maat.py werkte bij één beeld wel, bij twee beelden naast elkaar niet). Bijlage B toont de sprite die de soort nu al in de game heeft."""
import sys,json; sys.path.insert(0,'r5')
from PIL import Image,ImageDraw
G='../../../../graphics/'
def key(im):
    im=im.convert('RGBA'); k=im.getpixel((0,0)); im.putdata([(0,0,0,0) if p==k else p for p in im.get_flattened_data()]); return im.crop(im.getbbox())
sp=key(Image.open(G+'protagonist/mads/walk.png').crop((0,0,16,32)))
def ow(s): im=Image.open(G+f'pokemon/{s}/overworld.png'); h=im.height; return key(im.crop((0,0,h,h)))
def front(s):
    import os; p=G+f'pokemon/{s}/anim_front.png'; return key(Image.open(p if os.path.exists(p) else G+f'pokemon/{s}/front.png').crop((0,0,64,64)))
def blad(naam,s,w,h,vb,Z=14):
    a=front(s); a=a.resize((a.width*5,a.height*5),0); H=max(a.height,(max(h,vb.height)+3)*Z)+110; V=Image.new('RGB',(a.width+(sp.width+vb.width+w+34)*Z+90,H),'white'); d=ImageDraw.Draw(V); y=H-30
    d.text((30,8),'A: design',fill='black',font_size=40); V.paste(a,(30,y-a.height),a); x=a.width+70; d.line((x,0,x,H),fill=(160,)*3,width=4); x+=30; d.text((x,8),'B: size',fill='black',font_size=40)
    for i in (sp,vb): q=i.resize((i.width*Z,i.height*Z),0); V.paste(q,(x,y-q.height),q); x+=q.width+8*Z
    d.rectangle((x,y-h*Z,x+w*Z,y),outline=(220,0,0),width=5); V.crop((0,0,x+w*Z+40,H)).save(f'r6/bijlage_{naam}.png')
GR="GRAPHICS: Pixel art in the style of a Game Boy Advance Pokémon game. At most 15 flat colors, taken from A. Every pixel is a clear square on one grid. No gradients, no anti-aliasing. Plain white background, no shadow, no text. Do not draw the kid, the red box or the small Pokémon of B."
def prompt(wie,teken,b,maten,kern,houding,mijd): return f"""The image shows A: {wie}. B shows the size it must get.

Draw ONE picture with ONE small sprite of A: {teken}

This is a TINY sprite for the map of the game, not a battle picture.

HOW SMALL: look at B. The kid is the player of the game: 14 pixels wide and 19 pixels tall. {b} The red box is the space for the new sprite, in exactly the same pixel size as the kid. Count in the pixels of the kid:
{maten}

WHAT SMALL MEANS: an eye is 1 or 2 pixels, an arm is 2 or 3 pixels wide, there are only patches of 2 or 3 shades. Do NOT copy A and shrink it: draw it new with few, big pixels, and keep only what makes it recognizable: {kern}.
Show the result enlarged, with every pixel as a big clear square, just as coarse as the kid in B. If your pixels are finer than those of the kid, the drawing is too big.

THE POSE: {houding}

AVOID: a second picture or a second frame, {mijd}.

{GR}"""
IN="Next to it stands this same Pokémon as it already is in the game."
T={}
blad('batango_r3','batango',14,27,ow('snorlax'))
T['sc-batango-hangt-r3']=('Batango, hangt ronde 3 (klein, één beeld)','Ronde 2 kwam weer even groot terug. Bij Skinguin en Bibuilder lukte klein wel, en dat was steeds één beeld. De open ogen maakt Claude.','bijlage_batango_r3',prompt('my own Pokémon, a bat that hangs upside down, wrapped in its wings','hanging upside down by its feet, asleep.','The blue Pokémon is a real sprite from the same game.',"""- The whole bat is 14 pixels wide and 27 pixels tall: as wide as the kid, and only 8 pixels taller.
- From top to bottom: the feet are 3 pixels tall, the wrapped wings 12 pixels, the face 6 pixels, the two ears that point down 6 pixels.
- The face is 9 pixels wide. Each closed eye is a line of 2 dark pixels.
- The yellow edge of the wing is a line of 1 pixel.""",'the dark wings with the thin yellow edge, crossed over the chest, the white face with the grey mask, the small yellow nose and the two dark ears that point down','straight front view, head down, wings wrapped around the body, eyes closed.','a branch, spread wings, standing upright, Zubat, Noibat'))
blad('slakoth_r2','slakoth',34,24,ow('slakoth'))
T['sc-slakoth-hangt-r2']=('Slakoth, hangt aan een liaan ronde 2 (klein)','Ronde 1 is een mooie tekening, maar vijf keer zo breed als de Slakoth in de game. Eén beeld; de loshangende arm maakt Claude.','bijlage_slakoth_r2',prompt('the Pokémon Slakoth','hanging under a thin horizontal vine, asleep.',IN,"""- Vine and Slakoth together are 34 pixels wide and 24 pixels tall: only 5 pixels taller than the kid.
- The vine is 2 pixels thick and runs along the top, from the left edge to the right edge.
- The body is 20 pixels long and 10 pixels tall. The head is 10 pixels wide, a little smaller than the head of the kid. The pink nose is 2 by 2 pixels. The closed eye is a line of 2 dark pixels in a brown patch.
- The four limbs are 3 pixels wide and 7 pixels long. The claws are 2 light pixels on the vine.""",'the light brown fur, the brown patch around the eye, the pink nose, the two dark stripes on the back and the white claws','seen from the side, head on the left, belly up, all four claws around the vine, the back hangs down in a round curve.','a tree trunk, standing, leaves, a wide smile'))
blad('smeargle_r2','smeargle',24,24,ow('smeargle'))
T['sc-smeargle-schildert-r2']=('Smeargle, schildert ronde 2 (klein)','Ronde 1 had de goede houding, maar was drie keer zo groot als de Smeargle in de game. Eén beeld; de tweede stand maakt Claude.','bijlage_smeargle_r2',prompt('the Pokémon Smeargle','seen from behind, painting on a wall in front of it.',IN,"""- Smeargle is 24 pixels wide with its brush and 24 pixels tall: only 5 pixels taller than the kid.
- The head with the beret shape is 13 pixels wide and 9 pixels tall, as big as the head of the kid. The two brown ears are 3 by 4 pixels.
- The back is 8 pixels wide and 9 pixels tall. The green paw print on it is 3 by 3 pixels. The legs are 2 pixels wide.
- The brush is the end of its tail: 7 pixels long and 4 pixels thick, green at the tip.""",'the light beret-shaped head, the brown ears, the brown collar, the green paw print on the back and the green brush tip','straight from behind, so no face is visible. It stands on two legs. The left arm is raised and holds the end of its tail like a brush, high on the left.','a face, the wall itself, a separate brush, a second tail'))
for s,t,h in (('hoog','wings up','Both wings point straight up.'),('laag','wings down','Both wings point down, below the belly.')):
    if s=='hoog': blad('flamigo_r2','flamigo',38,20,ow('flamigo'))
    T[f'sc-flamigo-vliegt-r2-{s}']=(f'Flamigo, vliegt ronde 2 (klein, vleugels {"omhoog" if s=="hoog" else "omlaag"})','Ronde 1 vliegt mooi, maar was bijna twee keer zo groot als de Flamigo die al in de lagune staan. Twee losse beelden: vleugels omhoog en omlaag.','bijlage_flamigo_r2',prompt('the Pokémon Flamigo',f'flying to the left, {t}.',IN,"""- Flamigo is 38 pixels long from beak to feet, and 20 pixels tall with its wings.
- The head is 6 pixels wide with a dark beak of 3 pixels. The eye is 1 or 2 pixels. The neck is 9 pixels long and 2 pixels thick.
- The body is 11 pixels long and 6 pixels tall. Each wing is 7 pixels wide and 10 pixels long, dark pink at the tip.
- The legs are 12 pixels long and 1 or 2 pixels thick.""",'the pink body, the long thin neck, the dark beak, the yellow eye, the darker pink wing tips and the long pale legs',f'seen exactly from the side, facing left, neck stretched straight forward, legs stretched straight back. {h}','standing, a bent neck, a sky, water'))
A=json.load(open('r6/assets.json')) if len(sys.argv)>1 else {}
for i,(k,(n,w,b,p)) in enumerate(T.items()):
    if A: json.dump(dict(naam=n,groep='Scènes',sj='eigen',waarom=w,prompt=p,bij=['a:'+A[b]],results=[],at=1798710200000+i*1000),open(f'r6/taak_{k}.json','w'),ensure_ascii=False,indent=1)
    print(k,b,len(p))
