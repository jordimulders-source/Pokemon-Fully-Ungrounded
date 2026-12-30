# Vigiloot: party-icoon route 2 (batch A, 28 nov)

- Status: **af**; eigen cijfer 6. Front: `docs/concept/sprites/vigiloot/af/vigiloot.png`.
- Werkwijze: `icoon_proefrit/route2.py` met `config.json` (hier; `af/config.json` = de definitieve). Script niet aangepast, geen eigen extra stap.
- Palet 2 (`.iconPalIndex = 2`); factor 0.42; fase [0.5, 0.5].
- Kleur (frontindex → icoonindex, kleurtoon/ladder licht-midden-schaduw): {'1': 15, '2': 15, '3': 2, '4': 14, '5': 1, '6': 1, '7': 2, '8': 7, '9': 2, '10': 3, '11': 14, '12': 6, '13': 6, '14': 10, '15': 10}.
- Ogen/stempels 1-op-1 [fy,fx,h,w]: [[11, 13, 2, 1], [11, 20, 2, 3]].
- Pixelfixes: geen (alleen de automatische stappen van route2: los weg, spikkel, omlijning dicht).
- Rondes: r1 auto → r2 eigen ladder.
- Opmerking: Lijf warm grijs 1/2 met 14, buidel bruin 6/7, masker 15 met twee ogen uit de front (1×2 en 2×3), ringstaart zichtbaar.
- Check (af/check.txt): 13 OK; NEE: NEE  omlijning boven donkerder dan onder | boven 72, onder 71; NEE  niet hoekig: rechte randstukken <= 0.27 (in-game mediaan 0.12) | 0.29; NEE  rond: trapjes >= 46 per 100 rand (in-game mediaan 55) | 44.8; NEE  frame 2: 10-50% anders (kleine handeling) | 0.01. Reden NEE: frame 2 is per opdracht alleen schuiven; hoekig/rond/omlijning boven komen uit de schrapreductie zelf (niets bijgetekend).

## Front als model (16 dec, §0 nr. 24)
- Ronde f1: front `docs/concept/sprites/vigiloot/af/vigiloot.png` via maak_varianten, pal2, gezichtsvakken zie `f1.json`.
- f2 (keurder): lijf 162,142,116 → 2, 130,110,90 → 1 (f1: lijf bruin en zak grijs, omgewisseld).
- Jordi: "Vigiloot 2e van links grijs" → af (f2, fase oy0 ox1).
