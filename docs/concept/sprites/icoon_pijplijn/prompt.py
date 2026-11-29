"""Maakt per soort de Gemini-opdracht voor route G: <soortmap>/icoon/gemini/PROMPT.md + front_8x.png (enige bijlage).
python3 docs/concept/sprites/icoon_pijplijn/prompt.py <frontpad relatief aan docs/concept/sprites> <houding> ["kenmerk; kenmerk; ..."]
houding: zelfde (front staat al in driekwart: zelfde houding, chibi), slank (slanke vorm: zelfde houding en verhoudingen, uitdrukkelijk geen balletje; na test 2++, 29 nov), draai (front kijkt recht: naar driekwart draaien, chibi), rond (silhouet blijft rond, alleen het gezicht draait; Cuyby-les),
         voorwerp (recht laten, alleen compacter). Kenmerken = de onmisbare kenmerken uit de fiche, in het Engels.
Modelhoogte = 2 × de doelhoogte van het icoon, zodat de exacte 2×-reductie direct de goede maat geeft."""
import os,sys,numpy as np
from PIL import Image
SP=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/..')+'/'
front,houding=sys.argv[1],sys.argv[2]; kenm=[k.strip() for k in (sys.argv[3] if len(sys.argv)>3 else '').split(';') if k.strip()]
im=Image.open(SP+front).convert('RGBA').crop((0,0,64,64)); al=np.array(im)[...,3]>0; ys=np.nonzero(al)[0]; fh=ys.max()-ys.min()+1
doel=int(round(np.interp(fh,[25,35,45,54,61,64],[15,18,21,22,24,25]))); mh=2*doel
soort=front.split('/af/')[0] if '/af/' in front else os.path.dirname(front)
G=SP+soort+'/icoon/gemini/'; os.makedirs(G,exist_ok=True)
w=Image.new('RGBA',(64*8,64*8),(255,255,255,255)); w.alpha_composite(im.resize((512,512),0)); w.convert('RGB').save(G+'front_8x.png')
POSE={'zelfde':"Draw the same creature again as a small, cute party-icon figure in the same pose and from the same angle as in my image, but chubbier and more compact: a big head (about half of its height), a short body and short limbs, like the Pokémon menu icons of similar creatures. Everything is rounded; no long straight edges.",
 'slank':"Draw the same creature again as a small party-icon figure in the same pose and from the same angle as in my image. Keep its slender build exactly: every thin or long part (limbs, tail, wings, ears, crest, whatever my creature has) stays as long and slender as in my image, only simplified for a tiny icon. Do NOT make it chubby, round or ball-shaped and do not tuck anything in. The head may be a little bigger. Clean, smooth outline.",
 'draai':"Draw the same creature again as a small, cute party-icon figure: three-quarter view facing left (its left side closer to the viewer, the far side turning away, the far ear or limb partly behind the body), with a big head (about half of its height), a short body and short limbs, like the Pokémon menu icons of similar creatures. Everything is rounded and chubby; no long straight edges.",
 'rond':"Draw the same creature again as a small party-icon figure, slightly turned toward the left the way round Pokémon like Jigglypuff and Marill are shown: the outline stays exactly as round as in my image, only the face turns a little to the left. Nothing sticks out at the sides and it does not become taller, wider or more square.",
 'voorwerp':"Draw the same creature again as a small party-icon figure. It may stay facing the viewer, like the menu icons of Baltoy, Claydol and Solrock; make it a little more compact and rounded, with no long straight edges."}[houding]
keep="Keep exactly the same design and colors"+(": "+"; ".join(kenm) if kenm else "")+". The eyes must be clearly visible, with the same eye style as in my image (pupil and shine)."
txt=f"""# Gemini-opdracht icoonmodel (route G) — gegenereerd door `icoon_pijplijn/prompt.py`
Front {fh} px hoog → icoon {doel} px → model {mh} px. Houding: {houding}.
Nieuw gesprek, één bijlage: `front_8x.png` (geen voorbeelden, geen andere soorten noemen). Resultaat opslaan als `r1.png` (r2, r3 … bij een nieuwe poging) in deze map.

> This is a Pokémon battle sprite of my creature. {POSE} {keep} Do not add anything new and do not redesign it.
>
> Gen 3 pixel art with a dark outline and simple shading (light from the upper left), about {mh} pixels tall on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.

## Uitkomsten
"""
naam='PROMPT.md' if houding!='slank' else 'PROMPT_slank.md'
if not os.path.exists(G+naam): open(G+naam,'w').write(txt)
print(G+naam, fh, doel, mh)
