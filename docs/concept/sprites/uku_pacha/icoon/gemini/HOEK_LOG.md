# Test H3: blinde proef sjabloon v2 (Yakuray), log

Opdracht: zie `impala_lijn/kudu/icoon/gemini/HOEK_LOG.md` (test H3).
Bijlage: alleen `front_8x.png` (`uku_pacha/af/uku_pacha.png` op 8×, wit), nieuw Gemini-gesprek per poging. Resultaten: `h3_a.png`, `h3_b.png`, `h3_c.png`. Referentievel `h_ref.png` (Arbok, Zweilous, Seviper).

## Bouw en blok
Bouw: **opgerichte slang** (koppen op een hoge nek boven kronkels). Blok: **RECHTOP**, aangepast: de zin over schouders/rug en "only its feet show" vervallen (geen schouders, geen poten); in de plaats: de bovenkant van de kronkels. Arbok-icoon: kop zakt op de kronkels, nek bijna weg; Zweilous: twee koppen naast elkaar bovenaan.
Poseverandering (één deel): **de gevorkte nek** buigt omlaag zodat beide koppen vlak boven de kronkels zitten (zoals Arbok). Twee koppen gaan daarbij mee, maar het is één deel (de nek).

## Normen (nagemeten, 1× `icon.png` tegen de front)
| | front h/b | icoon h/b |
|---|---|---|
| Arbok | 1,05 | 1,15 |
| Zweilous | 0,96 | 0,85 |
| Seviper | 1,02 | 0,87 |
| **Yakuray** | **0,97** | ? |

## Checklist (elk resultaat, naast `h_ref.png`)
| # | Punt | Haalt het als |
|---|---|---|
| K0 | Herkenbaar Yakuray | anaconda met twee koppen, diepblauw/grijs (geen grijze brei), niets nieuws |
| K1 | Twee gezichten | beide koppen naar de kijker, elk een eigen blik (links open bek, rechts dichte bek), gele ogen met pupil |
| K2 | Kruin | bovenkant van de koppen te zien |
| K3 | Nek korter | koppen vlak boven de kronkels; de vork in de nek nog herkenbaar |
| K4 | Vleugels | twee kleine vleugels waar de nek splitst |
| K5 | Geeststaart | geestachtig achterlijf rechts achter de kronkels |
| K6 | Verhouding | h/b 0,85–1,15 (slang-iconen) |

## Prompt (sjabloon v2, blok RECHTOP aangepast, één poseverandering)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the tops of its two heads; we see the top of its coils and part of its back on the far side; its heads sit just above its coils, with only a short forked neck showing. One pose change: its forked neck, which rises high in my image, is now bent down, so both heads sit just above its coils. Nothing else about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the two small wings where the neck splits, the ghostly tail rising behind its coils on the right, and the two different faces (the left head with its open mouth, the right head with its closed mouth), which stay visible. It rises up from its coils; it does not lie flat. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

## Uitkomst
Eén poging (`h3_a.png`). Gemeten: h/b 0,95. Koppen laag op de kronkels (Arbok), kruinen te zien, links open bek / rechts dicht, beide ogen geel met pupil, geeststaart rechts. Claude noemde nog: vleugeltjes als kleine stompjes, vork in de nek grotendeels weg.
Jordi: "yakuray is wel netjes he, geen kritiekpunten"
**Uitkomst: lukt in één prompt.**
