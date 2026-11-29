# Test H2: kijkhoek van bovenaf (Curiqui), log

Opdracht (Jordi, 29 nov): "Iconen, test H2: kan Gemini ook Sunperor en Curiqui in de icoonhoek zetten? Alleen de kijkhoek; het icoon bouwen pas als ik daarom vraag." Werkwijze = test H (`awki/icoon/gemini/HOEK_LOG.md`, sjabloon h_r2b), niet aangepast.
Bijlage bij elke prompt: alleen `front_8x.png` (front `nachtaap_fase3/af/nachtaap_fase3.png` op 8×), elk in een nieuw Gemini-gesprek. Resultaten: `h_r<ronde><letter>.png`. Referentievel: `h_ref.png` (front 4×, icoon 8×, 1×-strook; `icoon_pijplijn/h2_ref.py`).

## Stap 1: vergelijkingspunt (apen met lange ledematen)
Ambipom, Infernape, Aipom. Hoogte/breedte front → icoon: Ambipom 1,12 → 0,86; Infernape 1,09 → 0,89; Aipom 1,75 → 0,79; Curiqui front 0,95 (al liggend/zwevend).
- **Kop:** groot en vóór (links), ±40–50 % van de breedte; we kijken op de kruin (Ambipom/Aipom: bovenkant van de kop met de haarpluk; oren opzij). Het gezicht kijkt naar de kijker.
- **Lijf:** horizontaal achter de kop (Aipom en Infernape gaan liggen, ook al staan ze in de front); de rug is te zien, de buik nauwelijks.
- **Ledematen:** sterk verkort en gebogen, dicht bij het lijf (Infernape: armen en benen als korte hoekjes; Aipom: pootjes onder het lijf). Geen gestrekte ledematen ver buiten het lijf; Ambipom houdt alleen de staarthanden opzij.
- **Staart/attribuut:** blijft en ligt achter het lijf, rechts en hoog (Aipom-staarthand rechts, Infernape-vlam bovenop). Handen die het kenmerk zijn blijven groot (Ambipom).
- **Verhouding:** breder dan hoog (0,79–0,89).

## Checklist (elk Gemini-resultaat, naast `h_ref.png`)
| # | Punt | Haalt het als |
|---|---|---|
| K1 | Kop vóór, groot, gezicht naar de kijker | Kop links vooraan, minstens zo groot t.o.v. het lijf als in de front; cyaan ogen in het donkere masker, roze snuit en witte maan op de kop zichtbaar |
| K2 | Rug zichtbaar | Lijf horizontaal achter de kop; de rug met de witte V-strepen is het grootste vlak; geen nek |
| K3 | Ledematen verkort | Armen en benen gebogen en dicht bij het lijf; geen arm of been dat ver buiten het lijf uitsteekt |
| K4 | Spiraalstaart | Volle spiraal, achter het lijf, rechts en hoog |
| K5 | Healerhand | Open hand met lichtblauwe gloed, palm naar de kijker, onder/voor de kop |
| K6 | Verhouding | Breder dan hoog (h/b ≤ 0,95) |
| K0 | Herkenbaar Curiqui | Kleuren en tekening zoals de front; niets nieuws; geen balletje/chibi |

## Ronde 1
Opbouw: 1a = sjabloon h_r2b vertaald (kruin met maan, hele rug met strepen, staart hoger dan de kop, ledematen korter in perspectief; pose ongewijzigd; gezichtskenmerk = roze snuit; healerhand en spiraal genoemd zodat ze blijven); 1b = 1a + het rechtopstaande been gebogen en ingetrokken (alleen het meest uitstekende deel dicht, zoals de vleugel bij Princadee); 1c = 1a + alle ledematen gebogen en dicht bij het lijf (zoals Infernape/Aipom). Geen "icon"/"chibi", geen andere soort.

### h_r1a (beschrijving, pose ongewijzigd)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its head, with the white crescent moon on it; we see its whole back from neck to tail, with the white stripes on it; its belly is only a thin strip along the bottom; its head sits at the front end of its body, hardly higher than its back, with no neck showing; its spiral tail is higher in the picture than its head; its arms and legs look shorter in perspective. Nothing about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the spiral tail, the open hand with the light blue glow under its head, palm towards the viewer, and the pink muzzle, which stays visible. It floats in the air; it does not curl up into a ball. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

### h_r1b (1a + opgeheven been ingetrokken)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its head, with the white crescent moon on it; we see its whole back from neck to tail, with the white stripes on it; its belly is only a thin strip along the bottom; its head sits at the front end of its body, hardly higher than its back, with no neck showing; its spiral tail is higher in the picture than its head; its arms and legs look shorter in perspective. One pose change: the leg that points straight up in my image is now bent at the knee and pulled in close to its body. Nothing else about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the spiral tail, the open hand with the light blue glow under its head, palm towards the viewer, and the pink muzzle, which stays visible. It floats in the air; it does not curl up into a ball. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

### h_r1c (1a + alle ledematen dicht bij het lijf)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its head, with the white crescent moon on it; we see its whole back from neck to tail, with the white stripes on it; its belly is only a thin strip along the bottom; its head sits at the front end of its body, hardly higher than its back, with no neck showing; its spiral tail is higher in the picture than its head; its arms and legs look shorter in perspective. One pose change: its arms and legs are bent and held close to its body, instead of stretched out; the hand with the light blue glow stays under its head. Nothing else about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the spiral tail, the open hand with the light blue glow under its head, palm towards the viewer, and the pink muzzle, which stays visible. It floats in the air; it does not curl up into a ball. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```
