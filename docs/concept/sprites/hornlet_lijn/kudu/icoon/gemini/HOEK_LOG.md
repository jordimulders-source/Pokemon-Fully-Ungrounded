# Test H3: blinde proef sjabloon v2 (Kudoro), log

Opdracht (Jordi, 29 nov): "Iconen, test H3: blinde proef van sjabloon v2 (icoon_pijplijn/RAPPORT_TEST_H2.md) op Kudoro, Sputnot en Yakuray. Alleen de kijkhoek, nog geen icoon bouwen." · "Per soort één prompt uit sjabloon v2 ... Ik draai elke prompt 2–3 keer. Geen tweede ronde: de uitkomst per soort is \"lukt in één prompt\" of \"lukt niet, omdat ...\"."
Bijlage: alleen `front_8x.png` (`hornlet_lijn/kudu/af/kudoro.png` op 8×, wit), nieuw Gemini-gesprek per poging. Resultaten: `h3_a.png`, `h3_b.png`, `h3_c.png`. Referentievel `h_ref.png` (Sawsbuck, Stantler, Wyrdeer; `icoon_pijplijn/h2_ref.py`).

## Bouw en blok
Bouw: **staande viervoeter** (hert-type, lange poten, grote hoorns). Geen van de twee blokken past: LIGGEND laat het dier liggen (hert-iconen blijven op vier poten staan), RECHTOP zegt "only its feet show" (bij hert-iconen blijven de poten zichtbaar, alleen korter). Ingevuld: een eigen viervoeterblok (rug van boven, kop vóór met de nek erachter, poten korter in perspectief: de Curiqui-zin uit H2).
Poseverandering: **geen.** Er steekt geen deel uit dat dicht kan (geen geheven vleugel/been); het grootste uitsteeksel zijn de hoorns, en die zijn het herkenningsteken. De zin "One pose change" vervalt daarom; "Nothing about the pose changes" blijft.

## Normen (nagemeten op de echte iconen, 1× `icon.png` tegen de front)
| | front h/b | icoon h/b | pootaandeel front | pootaandeel icoon |
|---|---|---|---|---|
| Sawsbuck | 1,35 | 1,04 | 0,31 | 0,21 |
| Stantler | 1,12 | 1,19 | 0,19 | 0,16 |
| Wyrdeer | 1,10 | 1,23 | 0,16 | 0,15 |
| Deerling | 1,57 | 1,22 | 0,18 | 0,09 |
| **Kudoro** | **1,25** | ? | **0,23** | ? |
Pootaandeel = onderste rijen waarvan het langste stuk ≤ 25 % van de breedte is, gedeeld door de hoogte. Op het vel: de rug is van boven te zien, kop vooraan met het gezicht naar de kijker, gewei blijft groot.

## Checklist (elk resultaat, naast `h_ref.png`)
| # | Punt | Haalt het als |
|---|---|---|
| K0 | Herkenbaar Kudoro | goud lijf, witte strepen, metalen spiraalhoorns, manen; niets nieuws; geen balletje/chibi |
| K1 | Kruin en gezicht | we zien de bovenkant van de kop; gezicht naar de kijker; witte V en ogen zichtbaar |
| K2 | Rug van boven | bovenkant van de rug met de witte strepen is een groot vlak; buik alleen als strook |
| K3 | Hoorns | twee open kurkentrekkers, even groot, achter de kop schuin naar rechtsboven |
| K4 | Poten korter | pootaandeel < 0,23 (hert-iconen 0,09–0,21) |
| K5 | Verhouding | h/b 1,0–1,25 (hert-iconen 1,04–1,23) |
| K6 | Houding | staat op vier poten, driekwart naar links, niet liggend en niet in profiel |

## Prompt (sjabloon v2, eigen viervoeterblok, geen poseverandering)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its head, with its two big spiral horns standing up behind it; we see the top of its back from its shoulders to its tail, with the white stripes on it; its belly is only a thin strip along the bottom; its head sits at the front end of its body, a little higher than its back, with its neck hidden behind its head and mane; its legs look shorter in perspective, with its hooves close under its body. Nothing about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the two big metal spiral horns behind its head, the mane over its shoulders and the fringe under its throat, and the white V between its eyes, which stays visible. It stands on four legs; it does not lie down. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

## Uitkomst
Eén poging (`h3_a.png`). Gemeten: h/b 1,14, pootaandeel 0,17 (beide binnen de norm).
| K0 | K1 | K2 | K3 | K4 | K5 | K6 |
|---|---|---|---|---|---|---|
| ja | ja (kruin, witte V) | ja (strepen op de rug) | vereenvoudigd: staven met een knik i.p.v. open spiralen | ja 0,17 | ja 1,14 | ja; kop hangt laag |
Claude keurde K3 eerst af. Jordi: "kudoro vind ik grotendeels non issues, als het design klopt en de hoek goed staat vind ik het prima, de hoorns zien er ook nog prima uit. Het gaat toch niet perfect naar een icoon vertalen. Kijk eens naar hoe Wyrdeer vertaald is, is dat consistent?"
Vergelijking (`h3_vel_wyrdeer.png`: front, echt icoon, Kudoro h3_a): het Wyrdeer-gewei wordt in het icoon ook simpele rechte gele stokjes (lussen en bollen weg, kleur oranje → geel). Vereenvoudigen van een attribuut is consistent met echte iconen.
**Uitkomst: lukt in één prompt.**
