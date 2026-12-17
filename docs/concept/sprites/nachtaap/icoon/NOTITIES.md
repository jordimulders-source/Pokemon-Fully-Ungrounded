# Nocticue: party-icoon route 2 (batch A, 28 nov)

- Status: **af**; eigen cijfer 6. Front: `docs/concept/sprites/nachtaap/af/nachtaap.png`.
- Werkwijze: `icoon_proefrit/route2.py` met `config.json` (hier; `af/config.json` = de definitieve). Script niet aangepast, geen eigen extra stap.
- Palet 2 (`.iconPalIndex = 2`); factor 1.1 na exacte 2×; fase [0.5, 0.5].
- Kleur (frontindex → icoonindex, kleurtoon/ladder licht-midden-schaduw): {'1': 15, '2': 14, '3': 4, '4': 11, '5': 12, '6': 7, '7': 3, '8': 3, '9': 13, '10': 13, '11': 12, '12': 3, '13': 6, '14': 15}.
- Ogen/stempels 1-op-1 [fy,fx,h,w]: [[30, 17, 4, 2], [30, 28, 4, 4]].
- Pixelfixes: geen (alleen de automatische stappen van route2: los weg, spikkel, omlijning dicht).
- Rondes: r1 auto → r2 pal2 paarse ladder + ogen → r3b exacte 2× (factor 1,1): krulstaart blijft.
- Opmerking: Lijf 11/4 met 12 licht, gezicht wit/tan, roze ogen 1-op-1 (verre oog 4×2, nabije 4×4).
- Check (af/check.txt): 13 OK; NEE: NEE  omlijning boven donkerder dan onder | boven 73, onder 72; NEE  niet hoekig: rechte randstukken <= 0.27 (in-game mediaan 0.12) | 0.36; NEE  rond: trapjes >= 46 per 100 rand (in-game mediaan 55) | 38.8; NEE  frame 2: 10-50% anders (kleine handeling) | 0.06. Reden NEE: frame 2 is per opdracht alleen schuiven; hoekig/rond/omlijning boven komen uit de schrapreductie zelf (niets bijgetekend).

## Front als model (16 dec, §0 nr. 24)
- Ronde f1: front `docs/concept/sprites/nachtaap/af/nachtaap.png` via maak_varianten, pal2, gezichtsvakken zie `f1.json`.
- f2 (keurder): pupil 76,16,72 → 15 (f1: ogen effen magenta).
- Jordi: "Nocticue 2e van links, maar moet betere binnenlijnen, zoals andere sprites uit andere gens" → f3 (f2 + lijn_min 1), f4 (f2 + lijn_L 35), f5 (beide); vel `icoon_pijplijn/rondes_nocticue_17dec.png`.
- 17 dec: af = f2 fase oy0 ox0 (Jordi: "2e van boven links perfect"); f3–f5 (meer binnenlijnen) niet gekozen.
