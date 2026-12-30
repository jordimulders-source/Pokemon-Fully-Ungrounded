# Palpaca: party-icoon route 2 (batch A, 28 nov)

- Status: **af**; eigen cijfer 6. Front: `docs/concept/sprites/palpaca/af/palpaca.png`.
- Werkwijze: `icoon_proefrit/route2.py` met `config.json` (hier; `af/config.json` = de definitieve). Script niet aangepast, geen eigen extra stap.
- Palet 0 (`.iconPalIndex = 0`); factor 0.48; fase [0.5, 0.5].
- Kleur (frontindex → icoonindex, kleurtoon/ladder licht-midden-schaduw): {'1': 15, '2': 3, '3': 3, '4': 2, '5': 1, '6': 14, '7': 6, '8': 6, '9': 14, '10': 15, '11': 1, '12': 4, '13': 13, '14': 11, '15': 14}.
- Ogen/stempels 1-op-1 [fy,fx,h,w]: [[26, 24, 2, 2]].
- Pixelfixes: geen (alleen de automatische stappen van route2: los weg, spikkel, omlijning dicht).
- Rondes: r1 auto-palet (pal3, geel) → r2 pal0 met witte/grijze ladder → r3 alles wit (te plat, terug) → r4 = r2-instellingen.
- Opmerking: Wol: wit 3 / grijs 2 / warm grijs 1 / 14 (verre poten). Oog 2×2 met glans. Smal (15 px): alpaca staat smal in de front.
- Check (af/check.txt): 12 OK; NEE: NEE  breedte 16-27 | 15; NEE  omlijning boven donkerder dan onder | boven 75, onder 74; NEE  binnenlijnen/oppervlak 0.09-0.26 (in-game mediaan 0.16) | 0.076; NEE  rond: trapjes >= 46 per 100 rand (in-game mediaan 55) | 40.7; NEE  frame 2: 10-50% anders (kleine handeling) | 0.05. Reden NEE: frame 2 is per opdracht alleen schuiven; hoekig/rond/omlijning boven komen uit de schrapreductie zelf (niets bijgetekend).
