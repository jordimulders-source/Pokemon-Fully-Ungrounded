# Llamauler: party-icoon route 2 (batch A, 28 nov)

- Status: **af**; eigen cijfer 6. Front: `docs/concept/sprites/llamauler_lijn/fase2/af/llamauler.png`.
- Werkwijze: `icoon_proefrit/route2.py` met `config.json` (hier; `af/config.json` = de definitieve). Script niet aangepast, geen eigen extra stap.
- Palet 5 (`.iconPalIndex = 5`); factor 0.43; fase [0.5, 0.5].
- Kleur (frontindex → icoonindex, kleurtoon/ladder licht-midden-schaduw): {'1': 15, '2': 15, '3': 14, '4': 6, '5': 6, '6': 7, '7': 3, '9': 10, '10': 10, '11': 13, '12': 9, '13': 4, '14': 11}.
- Ogen/stempels 1-op-1 [fy,fx,h,w]: [[14, 20, 2, 3]].
- Pixelfixes: geen (alleen de automatische stappen van route2: los weg, spikkel, omlijning dicht).
- Rondes: r1 auto → r2 eigen ladder → r3 factor 0,43 → r4 pal5 (zadel rood 10 + oranje 13 licht, minder grijs).
- Opmerking: Lijf tan 7 / bruin 6 / 14. Kop is smal (één schrapfactor); oog 2×3 uit de front.
- Check (af/check.txt): 13 OK; NEE: NEE  omlijning boven donkerder dan onder | boven 71, onder 69; NEE  niet hoekig: rechte randstukken <= 0.27 (in-game mediaan 0.12) | 0.54; NEE  rond: trapjes >= 46 per 100 rand (in-game mediaan 55) | 33.0; NEE  frame 2: 10-50% anders (kleine handeling) | 0.03. Reden NEE: frame 2 is per opdracht alleen schuiven; hoekig/rond/omlijning boven komen uit de schrapreductie zelf (niets bijgetekend).
