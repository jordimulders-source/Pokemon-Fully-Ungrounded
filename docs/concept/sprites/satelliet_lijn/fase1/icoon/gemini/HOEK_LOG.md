# Test H3: blinde proef sjabloon v2 (Sputnot), log

Opdracht: zie `impala_lijn/kudu/icoon/gemini/HOEK_LOG.md` (test H3).
Bijlage: alleen `front_8x.png` (`satelliet_lijn/fase1/af/satelliet_fase1.png` op 8×, wit), nieuw Gemini-gesprek per poging. Resultaten: `h3_a.png`, `h3_b.png`, `h3_c.png`. Referentievel `h_ref.png` (Magnemite, Beldum, Bronzor).

## Bouw en blok
Bouw: **voorwerp** (bol met oog en vier antennes, zwevend). Geen blok past: er is geen kop, rug, buik of poten. Op het vel kantelen voorwerp-iconen nauwelijks (Magnemite en Bronzor staan zoals in de front, Beldum ligt iets vlakker); uitsteeksels (magneten) blijven. Ingevuld: een eigen voorwerpblok dat alleen iets meer van de bovenkant vraagt en verder alles laat staan.
Poseverandering: **geen.** Het enige uitsteeksel zijn de antennes; die wijzen al naar achteren en zijn het Spoetnik-kenmerk.

## Normen (nagemeten, 1× `icon.png` tegen de front)
| | front h/b | icoon h/b |
|---|---|---|
| Magnemite | 0,73 | 0,65 |
| Beldum | 1,03 | 0,89 |
| Bronzor | 1,19 | 1,23 |
| **Sputnot** | **0,89** | ? |
Verschil front → icoon bij voorwerpen: 0,04–0,14.

## Checklist (elk resultaat, naast `h_ref.png`)
| # | Punt | Haalt het als |
|---|---|---|
| K0 | Herkenbaar Sputnot | wit/paarse bol, Spoetnik-vorm, cyber; niets nieuws |
| K1 | Oog | robotlens zichtbaar op de voorkant van de bol (links), zonder nieuwe glans of pupil-stijl |
| K2 | Iets van boven | meer bovenkant van de bol te zien: de evenaarnaad buigt lager dan in de front |
| K3 | Antennes | vier, even lang, met voetjes op de bol, naar achteren rechts; minstens zo dik als in de front |
| K4 | Verhouding | h/b 0,75–1,03 (front 0,89 ± 0,14) |
| K5 | Houding | driekwart naar links, niet in profiel, niet gekanteld of rollend |

## Prompt (sjabloon v2, eigen voorwerpblok, geen poseverandering)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen a little from above, so that: we see more of the top of its round body, so the seam around the ball curves lower than in my image; its eye stays on the front of the ball; its four antennas still point backwards to the right, as in my image. Nothing about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the four antennas with their small feet where they join the ball, and the eye, which stays visible. It floats in the air; it does not tilt over or roll. The eye stays clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

## Uitkomst
Eén poging (`h3_a.png`). Gemeten: h/b 0,89 (gelijk aan de front). Oog, vier antennes met voetjes en kleuren gebleven; grotere lichte kruin, maar de naad ligt even hoog: geen kijkhoek.
Jordi: "Sputnot is volgens mij helemaal niet veranderd, dus daar is een andere prompt voor nodig."
**Prompt 1: lukt niet, omdat** "seen a little from above" en "the seam curves lower" te zwak zijn: Gemini tekent de front over. Het voorwerpblok moet de bovenkant nadrukkelijk beschrijven (zie `icoon_pijplijn/RAPPORT_TEST_H3.md`).

Claude zette een nieuwe prompt eerst buiten H3; Jordi: "Nee dit is onderdeel van H3, sputnot moeten we ook een methode voor vinden"

## Prompt 2 (voorwerpblok v2: de bovenkant beschreven als het grootste vlak; resultaten `h3_v2_a/b/c.png`)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its round body, so the top of the ball is the biggest part of the picture; the seam around the ball is now a curve low on the ball, below the middle; its eye sits low on the front of the ball, looking left and slightly up at us; its four antennas lie flatter and point backwards away from us, to the upper right. Nothing else about the design changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the four antennas with their small feet where they join the ball, and the eye, which stays visible. It floats in the air; it does not tilt over or roll. The eye stays clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

## Uitkomst prompt 2
Drie pogingen (`h3_v2_a/b/c.png`). Hoek lukt in alle drie: bovenkant van de bol is het grootste vlak, naad laag, oog laag. Antennes niet: a 3 van 4, b 2 van 4, c 4 maar als een kammetje bovenop.
Jordi: "hij heeft moeite met de stokken/poten (geen idee hoe die heten)"
Oorzaak (Claude): de prompt veranderde de antennes ("lie flatter and point backwards ... to the upper right"): een tweede poseverandering, en alle vier dezelfde kant op, terwijl ze in de front als waaier staan (langs de bovenkant, voetje rechtsboven, rechts uit de zijkant, voetje rechtsonder).

## Prompt 3 (hoek van prompt 2 + antennes zoals in de front: aantal, plek, richting; resultaten `h3_v3_a/b/c.png`)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its round body, so the top of the ball is the biggest part of the picture; the seam around the ball is now a curve low on the ball, below the middle; its eye sits low on the front of the ball, looking left and slightly up at us. Nothing about the pose changes. It has exactly four antennas, spread out like a fan, the same as in my image: one runs along the top of the ball and points to the upper right; one comes from the small foot at the upper right of the ball and points to the upper right; one comes from the right side of the ball and points straight to the right; one comes from the small foot at the lower right of the ball and points to the lower right. All four keep the same length and thickness as in my image, with space between them. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the small feet where the antennas join the ball, and the eye, which stays visible. It floats in the air; it does not tilt over or roll. The eye stays clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

## Uitkomst prompt 3
Eén poging (`h3_v3_a.png`). Bol goed (bovenkant groot, naad laag, oog laag), vier antennes met ruimte, maar in de front-waaier: de onderste komt uit een zichtbaar voetje en wijst omlaag, wat niet past bij kijken van boven.
Jordi: "wat vind je? zitten dte poten nu logisch? voor mijn gevoel klopten ze in de vorige ronde wat beter voor de hoek die we willen, plus wat makkelijker om een icoon van te maken, maar het hoofd klopt hier nu wel goed"
Claude eens: de antennes van prompt 2 (alle naar achteren, rechtsboven) horen bij de hoek; die van prompt 3 komen uit de front.

## Prompt 4 (bol van prompt 3 + antennes naar achteren/rechtsboven als open waaier, elk met eigen steilheid; resultaten `h3_v4_a/b/c.png`)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its round body, so the top of the ball is the biggest part of the picture; the seam around the ball is now a curve low on the ball, below the middle; its eye sits low on the front of the ball, looking left and slightly up at us. Because we look from above, its four antennas all point backwards, away from us, to the upper right, spread out like an open fan with clear space between them: the first one runs along the top of the ball and is the steepest; the second comes from the small foot at the upper right of the ball; the third comes from the right side of the ball; the fourth comes from the lower right of the ball and is the flattest, pointing almost straight to the right. It has exactly four antennas, each as long and as thick as in my image; they do not touch each other. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the small feet where the antennas join the ball, and the eye, which stays visible. It floats in the air; it does not tilt over or roll. The eye stays clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

## Uitkomst prompt 4
Eén poging (`h3_v4_a.png`). Antennes opgelost: vier, open waaier met ruimte, allemaal naar achteren/rechtsboven. Oog te laag.
Jordi: "ik twijfel of hier het perspectief nog klopt? misschien het oog nu te ver naar beneden? dat doen magnemite en beldum ook niet. Is er nog een ronde robotachtige pokemon in gen 7-9? vergelijk alle sputnot modellen met magnemite, beldum en een ronde robotachtige pokemon uit gen 7-9"
Vergelijkingsvel `h3_vel_rond.png` (alle modellen + Magnemite, Beldum, Meltan front/icoon). Oog als hoogte in de bol (0 boven, 1 onder): iconen Magnemite ±0,45, Meltan ±0,5, Beldum ±0,6 (afgelezen op `icon.png`); Sputnot front 0,49, prompt 2 0,78–0,88, prompt 3 0,90, prompt 4 0,91 (gemeten, teal-pixels in de bol). Echte ronde iconen houden het oog rond het midden; het zakte door "its eye sits low" + "seam ... below the middle" (de naad loopt door het oog).

## Prompt 5 (antennes van prompt 4, oog net onder het midden (±0,6), naad niet verplaatst; resultaten `h3_v5_a/b/c.png`)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen a little from above, so that: we see more of the top of its round body than in my image; its eye sits on the front of the ball, just a little below the middle, looking left at us; it is not at the bottom of the ball. Because we look from above, its four antennas all point backwards, away from us, to the upper right, spread out like an open fan with clear space between them: the first one runs along the top of the ball and is the steepest; the second comes from the small foot at the upper right of the ball; the third comes from the right side of the ball; the fourth comes from the lower right of the ball and is the flattest, pointing almost straight to the right. It has exactly four antennas, each as long and as thick as in my image; they do not touch each other. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the seam around the ball through the eye, the small feet where the antennas join the ball, and the eye, which stays visible. It floats in the air; it does not tilt over or roll. The eye stays clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

## Uitkomst prompt 5
Eén poging (`h3_v5_a.png`). Oog 0,51 (front 0,49), maar ook de rest is weer de front: antennes in de front-waaier (onderste omlaag), bol niet van boven. Zelfde als prompt 1.
Patroon (Claude): bij deze bol koppelt Gemini de kijkhoek aan het oog: sterk van boven (prompt 2–4) = oog onderaan (0,78–0,91) + antennes naar achteren; zwak van boven (prompt 1, 5) = de front. Echte ronde iconen (Magnemite, Meltan, Beldum) tonen geen kijkhoek van boven: het oog blijft in het midden, alleen de vorm draait/ligt anders (Beldum ligt horizontaal). Wat Jordi in prompt 2 goed vond (antennes naar achteren) is een poseverandering, geen kijkhoek.

## Prompt 6 (geen kijkhoek; één poseverandering: antennes naar achteren als waaier, zoals v4; bol, naad en oog blijven zoals de front; resultaten `h3_v6_a/b/c.png`)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again. One pose change: its four antennas are folded backwards, so they all point to the upper right, spread out like an open fan with clear space between them: the first one runs along the top of the ball and is the steepest; the second comes from the small foot at the upper right of the ball; the third comes from the right side of the ball; the fourth comes from the lower right of the ball and is the flattest, pointing almost straight to the right. It has exactly four antennas, each as long and as thick as in my image; they do not touch each other. Nothing else changes: the ball, the seam and the eye stay exactly where they are in my image. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the small feet where the antennas join the ball, and the eye, which stays visible. It floats in the air; it does not tilt over or roll. The eye stays clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

## Uitkomst prompt 6
Eén poging (`h3_v6_a.png`). Front-waaier met vijf antennes (één erbij), onderste nog omlaag; bol en oog zoals de front. De poseverandering is niet uitgevoerd.
Jordi: "genoeg prompts gedaan nu, laten we evalueren, het wordt niet beter"

## Eindoordeel Sputnot (test H3)
**Gelukt met prompt 2** (Jordi: "sputnot is toch gewoon wel gelukt?"); prompt 1 te zwak, 3–6 niet beter. Gemini geeft bij deze bol twee standen en niets ertussen: de front (prompt 1, 5, 6; oog 0,49–0,51, antennes als in de front) of sterk van boven (prompt 2–4; antennes naar achteren, maar oog onderaan 0,78–0,91, aantal antennes 2–5). Het aantal antennes is niet stabiel (2, 3, 4, 5).
Bruikbare kandidaten voor het icoon: de front zelf (zoals Magnemite/Meltan: geen kijkhoek in het icoon) of `h3_v2_a.png` (hoek van boven, 3 antennes, oog laag). Keuze bij Jordi.

## Kandidaten op icoonmaat (Jordi: "hebben we niks bruikbaars voor sputnot?")
Vel `h3_vel_kandidaten.png`: front, v2_a, v2_b, v3_a, v4_a groot en verkleind tot ±28 px (alleen een kijkhulp met gewone verkleining, geen icoon).
Claude: v2_a leest op icoonmaat het best (bol van boven, oog groot en duidelijk, antennes naar achteren; 3 i.p.v. 4 antennes valt op 28 px nauwelijks op, vereenvoudiging zoals het Wyrdeer-gewei). v4_a: oog verdwijnt bijna op icoonmaat. v3_a: leesbaar, maar onderste antenne omlaag past niet bij de hoek. Voorstel: v2_a als model.

**Vastgelegd (Jordi: "ja, leg v2_a maar vast"): model = `h3_v2_a.png`.**
