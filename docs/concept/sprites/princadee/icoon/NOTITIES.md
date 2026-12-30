# Princadee: party-icoon route 2 (batch A, 28 nov)

- Status: **af**; eigen cijfer 7. Front: `docs/concept/sprites/princadee/af/princadee.png`.
- Werkwijze: `icoon_proefrit/route2.py` met `config.json` (hier; `af/config.json` = de definitieve). Script niet aangepast, geen eigen extra stap.
- Palet 5 (`.iconPalIndex = 5`); factor 0.43; fase [0.5, 0.5].
- Kleur (frontindex → icoonindex, kleurtoon/ladder licht-midden-schaduw): {'1': 15, '2': 15, '3': 14, '4': 6, '5': 14, '6': 10, '7': 13, '8': 6, '9': 7, '10': 9, '11': 3, '12': 2, '13': 10, '14': 12, '15': 11}.
- Ogen/stempels 1-op-1 [fy,fx,h,w]: [[18, 30, 2, 2]].
- Pixelfixes: geen (alleen de automatische stappen van route2: los weg, spikkel, omlijning dicht).
- Rondes: r1 auto (pal0) → r2 pal5.
- Opmerking: Kuif rood/oranje/geel, borst tan/bruin, rug 14. Paarse kuifpunt valt weg (1-2 px).
- Check (af/check.txt): 15 OK; NEE: NEE  niet hoekig: rechte randstukken <= 0.27 (in-game mediaan 0.12) | 0.30; NEE  frame 2: 10-50% anders (kleine handeling) | 0.01. Reden NEE: frame 2 is per opdracht alleen schuiven; hoekig/rond/omlijning boven komen uit de schrapreductie zelf (niets bijgetekend).
