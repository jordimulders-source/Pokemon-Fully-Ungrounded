# Purrpillar: party-icoon route 2 (batch A, 28 nov)

- Status: **kandidaat**; eigen cijfer 5. Front: `docs/concept/sprites/purrpillar/af/purrpillar.png`.
- Werkwijze: `icoon_proefrit/route2.py` met `config.json` (hier; `af/config.json` = de definitieve). Script niet aangepast, geen eigen extra stap.
- Palet 2 (`.iconPalIndex = 2`); factor 0.5; fase [0.5, 0.5].
- Kleur (frontindex → icoonindex, kleurtoon/ladder licht-midden-schaduw): {'1': 15, '2': 15, '3': 14, '4': 1, '5': 1, '6': 2, '7': 2, '8': 2, '10': 3, '13': 3}.
- Ogen/stempels 1-op-1 [fy,fx,h,w]: [[55, 16, 2, 2], [55, 9, 2, 2]].
- Pixelfixes: geen (alleen de automatische stappen van route2: los weg, spikkel, omlijning dicht).
- Rondes: r1 auto → r2 pal0 (te wit) → r3 pal2 met meer grijze schaduw.
- Opmerking: TWIJFEL (≈5): silhouet en schaduw kloppen, maar de plukjes op de rug (kenmerk) vallen weg en het lijf is grotendeels vlak wit. Niet in af/.
- Check (kandidaat/check.txt): 11 OK; NEE: NEE  kleuren 6-11 | 5; NEE  omlijning boven donkerder dan onder | boven 75, onder 68; NEE  binnenlijnen/oppervlak 0.09-0.26 (in-game mediaan 0.16) | 0.027; NEE  niet hoekig: rechte randstukken <= 0.27 (in-game mediaan 0.12) | 0.44; NEE  rond: trapjes >= 46 per 100 rand (in-game mediaan 55) | 34.4; NEE  frame 2: 10-50% anders (kleine handeling) | 0.02. Reden NEE: frame 2 is per opdracht alleen schuiven; hoekig/rond/omlijning boven komen uit de schrapreductie zelf (niets bijgetekend).

## 17 dec: front als model (§0 nr. 33–34), stap 1
- Route: front `purrpillar/af/purrpillar.png` (wachtrij: kijkhoek liggend; front eerst). Route2-poging hierboven vervallen.
- Onmisbaar (SPEC): harige rups, druppel-/traanvorm met lange haren naar achteren uitlopend in een punt; kam/plukjes op de rug; alleen de ogen zichtbaar, laag vooraan.
- Gezichtstabel: twee kleine ogen (zwarte pupil met wit), vakken [10,54,13,57] en [15,54,18,57] `pupil`. Geen mond.
- Palet pal2 grijsladder: wit 3, licht 2 (224/200), schaduw 1 (172/142, genoeg schaduw §0 nr. 22), 14 (104), lijn 15.
- m1 → m2: pupilkleur 16,8,8 vast + `oog_vrij` [8,53,20,58] zodat de lijn rond de ogen niet wint (§0 nr. 29).
- Keurder (17 dec): m2 is per pixel gelijk aan m1 (oog_vrij zonder effect). Geen kandidaat; beste f01 (5,5). Linkeroogvak mist (9,55); [9,54,13,57] getest met `pupil` en `gf`: oog blijft in de omtrek (ligt 1–2 px van de onderrand). Naar Jordi met die opmerking.
- 17 dec: **af** = m1 f00 (Jordi (17 dec, op rondes_bootoo_lanymph_17dec.png): "Bootoo 2e bovenste rij, lanymph eerste onderste rij, pupoodle m3 f10, purrpillar links".), in `icoon/af/`.
