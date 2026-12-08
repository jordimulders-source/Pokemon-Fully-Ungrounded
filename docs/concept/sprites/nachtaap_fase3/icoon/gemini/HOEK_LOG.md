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

### Uitkomst ronde 1
Hoogte/breedte (figuur): front 0,95; h_r1a 0,93; h_r1b 1,42; h_r1c 1,35. Kop als deel van de breedte: front ±21 %, r1a ±27 %, r1b ±45 %, r1c ±47 % (Ambipom/Aipom ±40–50 %).
In alle drie lukt de hoek zelf: kruin met de maan, rug met de V-strepen, gezicht naar de kijker, staart het hoogst.

| | K1 kop | K2 rug | K3 ledematen | K4 spiraal | K5 healerhand | K6 h/b | K0 |
|---|---|---|---|---|---|---|---|
| r1a pose gelijk | ja (maar klein, 27 %) | ja | nee: geheven arm en achterbeen gestrekt ver buiten het lijf | ja | ja | ja 0,93 | ja |
| r1b been ingetrokken | ja (45 %) | ja | ja; geheven arm is weg | ja | ja; gloed als ronde schijf | nee 1,42 (diagonaal: staart hoog, hand laag) | ja |
| r1c alles dicht | ja (47 %) | ja | ja | ja | half: hand klein, deels achter de kop | nee 1,35 | half: leest meer als een kruipend dier, armen weg |

Conclusie ronde 1: de beschrijving werkt bij de aap meteen (anders dan bij Sunperor, die rechtop staat): het lijf lag al. Eén uitstekend deel dicht (r1b) geeft de icoonverhouding van de kop; alles dicht (r1c) verliest te veel. Open bij r1b: figuur staat diagonaal (hoger dan breed, apen-iconen liggen 0,79–0,89) en de grijpende arm is weg.

## Ronde 2 (verder op r1b)
2a = r1b letterlijk opnieuw; 2b = r1b + lijf vlak achter de kop, staart rechts net boven de rug (breder dan hoog); 2c = r1b + de geheven arm blijft, gebogen dicht bij het lijf.

### h_r2a (r1b opnieuw)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its head, with the white crescent moon on it; we see its whole back from neck to tail, with the white stripes on it; its belly is only a thin strip along the bottom; its head sits at the front end of its body, hardly higher than its back, with no neck showing; its spiral tail is higher in the picture than its head; its arms and legs look shorter in perspective. One pose change: the leg that points straight up in my image is now bent at the knee and pulled in close to its body. Nothing else about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the spiral tail, the open hand with the light blue glow under its head, palm towards the viewer, and the pink muzzle, which stays visible. It floats in the air; it does not curl up into a ball. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

### h_r2b (r1b + lijf vlak, staart rechts)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its head, with the white crescent moon on it; we see its whole back from neck to tail, with the white stripes on it; its belly is only a thin strip along the bottom; its head sits at the front end of its body, hardly higher than its back, with no neck showing; its body lies flat and level behind its head, so it is wider than tall, and its spiral tail curls up at the far right end, just above its back; its arms and legs look shorter in perspective. One pose change: the leg that points straight up in my image is now bent at the knee and pulled in close to its body. Nothing else about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the spiral tail, the open hand with the light blue glow under its head, palm towards the viewer, and the pink muzzle, which stays visible. It floats in the air; it does not curl up into a ball. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

### h_r2c (r1b + geheven arm gebogen erbij)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its head, with the white crescent moon on it; we see its whole back from neck to tail, with the white stripes on it; its belly is only a thin strip along the bottom; its head sits at the front end of its body, hardly higher than its back, with no neck showing; its spiral tail is higher in the picture than its head; its arms and legs look shorter in perspective. One pose change: the leg that points straight up in my image is now bent at the knee and pulled in close to its body. Its raised arm stays, but is bent at the elbow and held close to its body, with the hand still gripping. Nothing else about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the spiral tail, the open hand with the light blue glow under its head, palm towards the viewer, and the pink muzzle, which stays visible. It floats in the air; it does not curl up into a ball. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

Jordi (tijdens ronde 3): "ja, ik wil er uiteindelijk wel naartoe dat ik niet 9 keer per design gemini prompts hoef te copy pasten he, dat is puur voor de test nu". Doel voor het rapport: één sjabloon per bouw dat zonder rondes werkt (1 prompt, hooguit 2–3 pogingen).

### Uitkomst ronde 2
Hoogte/breedte: r2a 0,73; r2b 0,78; r2c ±1,4 (Aipom 0,79, Infernape 0,89). Kop als deel van de breedte: r2a ±25 %, r2b ±26 % (front ±21 %, apen-iconen ±40–50 %). Vel: `h_vel_r2.png` (front, r1b, r2a, r2b, Aipom/Infernape/Ambipom-icoon).

| | K1 kop | K2 rug | K3 ledematen | K4 spiraal | K5 healerhand | K6 h/b | K0 |
|---|---|---|---|---|---|---|---|
| r2a (r1b opnieuw) | ja | ja | half: twee gebogen ledematen steken als vinnen boven de rug uit | ja | ja (groot) | ja 0,73 | ja, maar de "vinnen" lezen vreemd |
| r2b (lijf vlak, staart rechts) | ja | ja | ja: één been onder het lijf, healerarm kort; geheven arm weg | ja | ja | ja 0,78 | ja |
| r2c (geheven arm gebogen) | half: recht van boven, kop onderaan | ja | ja | ja | nee: hand bijna weg | nee | nee: bovenaanzicht als een kleedje, geen driekwart naar links |

Conclusie ronde 2:
- **Niet herhaalbaar, maar wel bruikbaar:** dezelfde prompt als r1b gaf nu een vlak liggende aap (r2a) in plaats van een diagonale.
- **r2b haalt de checklist** en lijkt het meest op de opbouw van Aipom/Infernape (kop links, lijf vlak, staart rechtsboven). Stopregel gehaald: voorgelegd aan Jordi.
- De arm gebogen houden (r2c) kantelt de hele camera naar recht van boven: één poseverandering meer is al te veel.
- Kop ±26 % van de breedte, kleiner dan bij de apen-iconen (40–50 %): dat is een verhouding, die Gemini negeert (GEMINI.md); hoort bij het icoonrecept (kop ×1,25), niet bij de hoek.

## Uitkomst
Jordi: "wat betreft curiqui, ja 2b is herkenbaar, maar heeft maar 2 poten in beeld ipv 4 en is ietwat liggend, ik weet niet of dat overeenkomt met andere iconen. Nu is het wel zo dat Curiqui een hele unieke pose heeft, bijna geen enkele pokemon heeft dat verder, dus dat is niet zo'n ramp".
Nagekeken op de vergelijkingsiconen (`h_ref.png`): liggend komt overeen (Aipom 0,79 en Infernape 0,89 liggen ook, terwijl ze in de front staan; Curiqui r2b 0,78). Ledematen: Infernape toont ze alle vier (kort en gebogen), Aipom twee voetjes + de staarthand, Ambipom geen armen (alleen de staarthanden). Twee ledematen komt dus voor, maar vier is gebruikelijker bij een aap.
**Model voor het icoon: `h_r2b.png`** (hoek geslaagd; 2 rondes, 6 prompts). Bij het icoon bouwen: de kop wordt groter (recept), de ledematen niet bijtekenen (§0 nr. 1).
