# Moonkey: party-icoon route 2 (batch A, 28 nov)

- Status: **af**; eigen cijfer 6. Front: `docs/concept/sprites/nachtaap_evo/af/nachtaap_evo.png`.
- Werkwijze: `icoon_proefrit/route2.py` met `config.json` (hier; `af/config.json` = de definitieve). Script niet aangepast, geen eigen extra stap.
- Palet 2 (`.iconPalIndex = 2`); factor 0.45; fase [0.5, 0.5].
- Kleur (frontindex → icoonindex, kleurtoon/ladder licht-midden-schaduw): {'1': 15, '2': 15, '3': 14, '4': 4, '5': 11, '6': 11, '7': 12, '8': 3, '9': 15, '10': 10, '11': 10, '12': 7, '13': 7, '14': 14, '15': 5}.
- Ogen/stempels 1-op-1 [fy,fx,h,w]: [[46, 7, 2, 2], [46, 16, 2, 2]].
- Pixelfixes: geen (alleen de automatische stappen van route2: los weg, spikkel, omlijning dicht).
- Rondes: r1 auto → r2 ogen 3×4 (te grote rode blokken) → r3 ogen 2×2 (2× geprobeerd: ogen verdwenen, niet gekozen).
- Opmerking: Lijf 4 met 11/5 streep, 14 schaduw; wit masker met rode ogen. Spiraalstaart wordt een haak.
- Check (af/check.txt): 14 OK; NEE: NEE  niet hoekig: rechte randstukken <= 0.27 (in-game mediaan 0.12) | 0.42; NEE  rond: trapjes >= 46 per 100 rand (in-game mediaan 55) | 33.3; NEE  frame 2: 10-50% anders (kleine handeling) | 0.05. Reden NEE: frame 2 is per opdracht alleen schuiven; hoekig/rond/omlijning boven komen uit de schrapreductie zelf (niets bijgetekend).

## Front als model (16 dec, §0 nr. 24)
- Ronde f1: front `docs/concept/sprites/nachtaap_evo/af/nachtaap_evo.png` via maak_varianten, pal2, gezichtsvakken zie `f1.json`.
- Jordi: "Moonkey meest rechtse" → af (f1, fase oy1 ox1).
