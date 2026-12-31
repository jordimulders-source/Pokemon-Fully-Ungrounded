#!/usr/bin/env python3
"""Taken voor ronde 4 (Jordi, 31 dec: "hij wil teveel detail maken waardoor de sprites dus te groot worden"). Geen grote gevechtssprite meer als voorbeeld.
Bijlage 1 = de ruwe versie op maat (_c) op een doek van 32 of 48 vakjes; bijlage 2 = een echte overworld uit de game op hetzelfde doek: zo weinig detail mag erin.
Schrijft r7/bijlage_*.png en r7/taak_*.json."""
import os,sys,json; sys.dont_write_bytecode=True; os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); sys.path.insert(0,'.')
from PIL import Image
from vel_r6 import key
def doek(im,n,naam):
    im=im.crop(im.getbbox()); k=1200//n; c=Image.new('RGB',(n,n),'white'); c.paste(im,((n-im.width)//2,(n-im.height)//2),im); c.resize((n*k,n*k),0).save(f'r7/bijlage_{naam}.png')
def ow(s,i): im=Image.open(f'../../../../graphics/pokemon/{s}/overworld.png'); h=im.height; return key(im.crop((i*h,0,i*h+h,h)))
T=[ # taak, naam, bron, doek, voorbeeld, beeldje, maat, wat, houden, weglaten
 ('batango-hangt-r4','Batango, hangt ronde 4 (weinig detail)','batango_hangt_r3',40,'noibat',0,(14,34),'a sleeping bat that hangs upside down, wrapped in its wings','the dark wrapped wings, ONE thin yellow line along the wing, the white face with a dark mask, two dark ears that point down','folds in the wings, separate fingers or claws, fur, teeth'),
 ('slakoth-hangt-r3','Slakoth, hangt ronde 3 (weinig detail)','slakoth_hangt_r2',32,'slakoth',4,(28,20),'the Pokémon Slakoth hanging upside down from a vine by its four paws','the light brown body, the round head with a dark patch around the eye, the pink nose, two dark stripes on the back, a vine that is a straight bar of 2 squares thick','claws, fur, folds, separate fingers, leaves'),
 ('smeargle-schildert-r3','Smeargle, schildert ronde 3 (weinig detail)','smeargle_schildert_r2',32,'smeargle',2,(22,25),'the Pokémon Smeargle seen from behind, one arm up, painting with the green tip of its tail','the light beret-shaped head, two brown ears, a brown collar of 1 square thick, the green tail tip, one small green spot on the back','the shape of a paw print, fingers, toes, hairs of the brush, folds'),
 ('flamigo-vliegt-r3','Flamigo, vliegt ronde 3 (weinig detail)','flamigo_hoog_r2',48,'flamigo',4,(40,19),'the flamingo Pokémon Flamigo flying to the left, wings up, neck and legs stretched out','the pink body, a straight neck of 2 squares thick, the black beak, one yellow eye square, wings of 3 or 4 broad feathers in two shades of pink, legs that are one straight line','separate small feathers, knees, toes, shine on the feathers')]
if __name__=='__main__':
  for t,naam,bron,n,v,i,(w,h),wat,hou,weg in T:
    doek(Image.open(f'r7/{bron}_c.png'),n,t+'_1'); doek(ow(v,i),n,t+'_2')
    p=f'''Image 1 is a rough draft of a tiny map sprite: {wat}. It has the RIGHT SIZE, but it was shrunk by a computer, so it looks messy.
Image 2 is a finished map sprite from the same game. Look at how SIMPLE it is: a clear dark outline, big flat patches of color, an eye of 1 or 2 squares, almost no detail. Both images use the same big squares.

Clean up image 1, so that it becomes as simple and as readable as image 2.

KEEP THE SIZE. The canvas is {n} by {n} big squares, just like image 1. The drawing stays {w} squares wide and {h} squares tall. Same place, same pose, same direction. Never use smaller squares to fit in more detail: if something does not fit, leave it out.

LESS DETAIL. You only need these things: {hou}.
Leave out: {weg}, texture, and every loose single square.
Each part has 2 shades, at most 3: a base color and a shadow. Use at most 10 colors in total, taken from image 1.

GRAPHICS: pixel art like the small walking sprites of a Game Boy Advance Pokémon game, not like a battle picture. Dark outline of 1 square around the whole figure. Every pixel is one flat big square on the {n} by {n} grid. No gradients, no anti-aliasing. Plain white background, no shadow, no text, no grid lines. Only one figure: do not draw the Pokémon of image 2.'''
    json.dump({'naam':naam,'groep':'Scènes','sj':'eigen','waarom':'Jordi: Gemini tekende te veel detail en werd daardoor te groot. Nu maakt hij de ruwe versie op maat netjes, met een echte overworld als voorbeeld.','prompt':p,'results':[]},open(f'r7/taak_{t}.json','w'),ensure_ascii=False,indent=1)
