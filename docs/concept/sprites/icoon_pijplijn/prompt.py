"""Maakt per soort de Gemini-opdracht voor route G: <soortmap>/icoon/gemini/PROMPT.md + front_8x.png (enige bijlage).
python3 docs/concept/sprites/icoon_pijplijn/prompt.py <frontpad relatief aan docs/concept/sprites> <houding> ["kenmerk; kenmerk; ..."]
houding: zelfde (front staat al in driekwart: zelfde houding, chibi), slank (slanke vorm: zelfde houding en verhoudingen, uitdrukkelijk geen balletje; na test 2++, 29 nov), draai (front kijkt recht: naar driekwart draaien, chibi), rond (silhouet blijft rond, alleen het gezicht draait; Cuyby-les),
         voorwerp (recht laten, alleen compacter). Kenmerken = de onmisbare kenmerken uit de fiche, in het Engels.
Modelhoogte = 2 × de doelhoogte van het icoon, zodat de exacte 2×-reductie direct de goede maat geeft."""
import sys as _s
if __name__ == '__main__' and '--toch' not in _s.argv: _s.exit('VERVALLEN (16 dec): gebruik de methodiek in docs/lessen/ICOON_WERKWIJZE.md (§2, §4, §8).')
import os,sys,numpy as np
from PIL import Image
SP=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/..')+'/'
front,houding=sys.argv[1],sys.argv[2]; kenm=[k.strip() for k in (sys.argv[3] if len(sys.argv)>3 else '').split(';') if k.strip()]
im=Image.open(SP+front).convert('RGBA').crop((0,0,64,64)); al=np.array(im)[...,3]>0; ys=np.nonzero(al)[0]; fh=ys.max()-ys.min()+1
doel=int(round(np.interp(fh,[25,35,45,54,61,64],[15,18,21,22,24,25]))); mh=2*doel
soort=front.split('/af/')[0] if '/af/' in front else os.path.dirname(front)
G=SP+soort+'/icoon/gemini/'; os.makedirs(G,exist_ok=True)
w=Image.new('RGBA',(64*8,64*8),(255,255,255,255)); w.alpha_composite(im.resize((512,512),0)); w.convert('RGB').save(G+'front_8x.png')

if houding=='hoek':   # route H: zelfde pose, camera hoger (van bovenaf), op frontmaat (§0 nr. 28, test P 29 nov)
    txt=f"""# Gemini-opdracht route H (kijkhoek van bovenaf, op frontmaat) — gegenereerd door `icoon_pijplijn/prompt.py`
Front {fh} px hoog. Bron: test P, Jordi: "de hele hoek is veel meer van bovenop". Gemini kan op frontmaat het aanzicht draaien (ruggen, Cuyby-driekwart), maar negeert verhoudingen (§ GEMINI.md); een hogere camera verkort nek en poten vanzelf.
Nieuw gesprek, één bijlage: `front_8x.png`. Resultaat opslaan als `r1_hoek.png` in deze map.

> This is a Pokémon battle sprite of my creature. Draw the same creature again in the same pose, but seen from a higher camera angle: the camera looks down on it from above at about 45 degrees, the way Pokémon are shown in their small party menu icons, so you see more of its back and the top of its head, and its legs and neck look shorter in perspective. Three-quarter view facing left. Keep exactly the same design and colors{(': '+'; '.join(kenm)) if kenm else ''}. It does not lie down or curl up. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.
>
> Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), about {fh} pixels tall on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.

## Uitkomsten
"""
    naam='PROMPT_hoek.md'
    if not os.path.exists(G+naam): open(G+naam,'w').write(txt)
    print(G+naam, fh, doel); sys.exit()

if houding=='verhouding':   # route V: zelfde pose, icoonverhoudingen op frontmaat (paradoxvel, 29 nov); 4e argument = welke lange delen korter
    wijz=sys.argv[4] if len(sys.argv)>4 else ''
    txt=f"""# Gemini-opdracht route V (zelfde pose, icoonverhoudingen op frontmaat) — gegenereerd door `icoon_pijplijn/prompt.py`
Front {fh} px hoog. Bron: paradoxvel (`pose_front_vs_icoon_paradox.png`): 16 van de 20 iconen houden de pose en veranderen alleen de verhoudingen (kop groter, lange delen korter). Getallen uit `rug_icoon_studie/per_bouw/REGELS_PER_BOUW.md` (kop ×1,25 breed, ×1,45 hoog; poten/onderlijf ×0,65–0,88).
Nieuw gesprek, één bijlage: `front_8x.png`. Resultaat opslaan als `r1_verh.png` in deze map.

> This is a Pokémon battle sprite of my creature. Draw the same creature again in exactly the same pose and from the same angle, but with the proportions of a small menu icon: the head about one and a half times as big, {wijz} Limbs stay as thick as now or a bit thicker, never thinner. Keep everything else the same: the same pose, three-quarter view facing left, the same design and colors{(': '+'; '.join(kenm)) if kenm else ''}. Do not make it round or ball-shaped, it does not lie down or curl up. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.
>
> Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), about {fh} pixels tall on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.

## Uitkomsten
"""
    naam='PROMPT_verh.md'
    if not os.path.exists(G+naam): open(G+naam,'w').write(txt)
    print(G+naam, fh, doel); sys.exit()

if houding=='compact':   # route P: Gemini verandert alleen het uitstekende deel van de pose, op frontgrootte (Jordi, 29 nov)
    wijz=sys.argv[4] if len(sys.argv)>4 else ''   # 4e argument: de ene poseverandering, per soort door Claude
    txt=f"""# Gemini-opdracht route P (compacte pose op frontgrootte) — gegenereerd door `icoon_pijplijn/prompt.py`
Front {fh} px hoog. Doel: dezelfde soort in een eenvoudiger, compacte pose zoals Gen 7–9-iconen dat doen (Braviary, Hawlucha, Talonflame: vleugels dicht), op frontmaat; daarna het G+-recept voor massieve vormen. Controle: vulgraad van het model ≥ 0,55.
Nieuw gesprek, één bijlage: `front_8x.png`. Resultaat opslaan als `r1_compact.png` in deze map.

> This is a Pokémon battle sprite of my creature. Draw the same creature again with one small change to its pose, so it reads better as a small menu icon: {wijz} Keep everything else exactly as in my image: the same standing pose, three-quarter view facing left, the same body shape, head and proportions. It does not lie down and does not curl up.{(' Keep exactly the same design and colors: '+'; '.join(kenm)+'.') if kenm else ' Keep exactly the same design and colors.'} The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.
>
> Same size and same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), about {fh} pixels tall on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.

## Uitkomsten
"""
    naam='PROMPT_compact.md'
    if not os.path.exists(G+naam): open(G+naam,'w').write(txt)
    print(G+naam, fh, doel); sys.exit()

if houding=='icoon32':   # route G32: Gemini tekent direct het icoon op 32 px (viscacha r1, 18 nov); geen verkleining
    txt=f"""# Gemini-opdracht route G32 (icoon direct op 32 px) — gegenereerd door `icoon_pijplijn/prompt.py`
Front {fh} px hoog → figuur ±{doel} px in 32×32. Basis: viscacha-prompt r1 van 18 nov (`viscacha/icoon/PROMPT_ICOON.md`), met driekwart (§0 nr. 19).
Nieuw gesprek, één bijlage: `front_8x.png` (geen voorbeeldicoon: dat liep er bij r2 in door). Resultaat opslaan als `r1_32.png` in deze map.

> This is a Pokémon battle sprite of my creature. Draw its party menu icon, the tiny 32×32 pixel icon that Pokémon Ruby/Sapphire/Emerald show in the party screen and the PC boxes.
>
> How Game Freak makes these icons: not a shrunken copy of the battle sprite, but a simple chibi version. The head is big (the largest part), the body short and compact, the pose simple, in three-quarter view facing left. Only the most recognizable features stay, drawn big and clear; small details are left out. Thick dark outline, about 8 colors, flat colors with one shade, no dithering.
>
> Keep my creature recognizable: same colors{(', '+', '.join(kenm)) if kenm else ''}. Do not add anything new.
>
> The whole creature fits in about {doel}×{doel} pixels inside a 32×32 canvas, feet near the bottom. Show it enlarged so every pixel is clearly visible as a square. Plain white background, no ground, no shadow, no effects, no text.

## Uitkomsten
"""
    naam='PROMPT_32.md'
    if not os.path.exists(G+naam): open(G+naam,'w').write(txt)
    print(G+naam, fh, doel); sys.exit()
POSE={'zelfde':"Draw the same creature again as a small, cute party-icon figure in the same pose and from the same angle as in my image, but chubbier and more compact: a big head (about half of its height), a short body and short limbs, like the Pokémon menu icons of similar creatures. Everything is rounded; no long straight edges.",
 'slank':"Draw the same creature again as a small party-icon figure in the same pose and from the same angle as in my image. Keep its slender build exactly: every thin or long part of my creature stays as long and slender as in my image, only simplified for a tiny icon. Do NOT make it chubby, round or ball-shaped and do not tuck anything in. The head may be a little bigger. Clean, smooth outline.",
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
