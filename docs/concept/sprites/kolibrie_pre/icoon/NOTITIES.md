# Hummlet: party-icoon route 2 (batch A, 28 nov)

- Status: **af**; eigen cijfer 7. Front: `docs/concept/sprites/kolibrie_pre/af/kolibrie_pre.png`.
- Werkwijze: `icoon_proefrit/route2.py` met `config.json` (hier; `af/config.json` = de definitieve). Script niet aangepast, geen eigen extra stap.
- Palet 2 (`.iconPalIndex = 2`); factor 0.55; fase [0.5, 0.5].
- Kleur (frontindex → icoonindex, kleurtoon/ladder licht-midden-schaduw): {'1': 15, '2': 14, '3': 4, '4': 11, '5': 12, '6': 3, '7': 3, '8': 4, '9': 6, '10': 15, '11': 4, '12': 9, '13': 8, '14': 15, '15': 14}.
- Ogen/stempels 1-op-1 [fy,fx,h,w]: [[30, 31, 2, 2], [26, 14, 1, 1], [26, 16, 2, 1], [27, 18, 2, 1], [28, 20, 2, 1], [29, 22, 2, 1]].
- Pixelfixes: geen (alleen de automatische stappen van route2: los weg, spikkel, omlijning dicht).
- Rondes: r1 auto → r2 pal2 (snavel weg) → r3 2× (snavel nog weg) → r4 snavel als 1-op-1 stempels uit de front (via "ogen", na het opschonen).
- Opmerking: Lange snavel = onmisbaar: 6 frontstukjes op hun berekende plek (zie ogen-lijst), anders haalt "los weg" de diagonaal weg. Buik wit, rug 11/4/12.
- Check (af/check.txt): 14 OK; NEE: NEE  omlijning boven donkerder dan onder | boven 75, onder 68; NEE  rond: trapjes >= 46 per 100 rand (in-game mediaan 55) | 43.3; NEE  frame 2: 10-50% anders (kleine handeling) | 0.03. Reden NEE: frame 2 is per opdracht alleen schuiven; hoekig/rond/omlijning boven komen uit de schrapreductie zelf (niets bijgetekend).

- 17 dec (gesprek 2, front als model): rondes f* gemaakt met kleurtabel.py + maak_varianten.py; vel `icoon_pijplijn/rondes_*_17dec.png`; wacht op Jordi.

## 17 dec: front als model (§0 nr. 28–30), stap 1
- Route: front `kolibrie_pre/af/kolibrie_pre.png`.
- Onmisbaar (SPEC): bolletje-kuiken, lange dunne dichte snavel, lila rug/vleugel, witte gespikkelde buik, oranje pootjes.
- Gezichtstabel: oog donker met witte glans en blauwe ring, vak [31,29,35,33] `pupil`.
- Valt weg: de spikkels op de buik (1 px) grotendeels.
- Rondes: f1 (ruwe tabel), f2 (nagelopen: lila 12/11/4/14).
- 17 dec: af = f2 oy0 ox0 (Jordi: "Hummlet en Soulibri linksonder").
