# Coathief: party-icoon route 2 (batch A, 28 nov)

- Status: **af**; eigen cijfer 7. Front: `docs/concept/sprites/coathief/af/coathief.png`.
- Werkwijze: `icoon_proefrit/route2.py` met `config.json` (hier; `af/config.json` = de definitieve). Script niet aangepast, geen eigen extra stap.
- Palet 2 (`.iconPalIndex = 2`); factor 0.42; fase [0.5, 0.5]; kolomwissel {'46': 47}.
- Kleur (frontindex → icoonindex, kleurtoon/ladder licht-midden-schaduw): {'1': 15, '2': 15, '3': 14, '4': 1, '5': 14, '6': 6, '7': 6, '8': 7, '9': 7, '10': 3, '11': 10, '12': 6, '13': 14, '14': 7}.
- Ogen/stempels 1-op-1 [fy,fx,h,w]: [[40, 19, 2, 2]].
- Pixelfixes: geen (alleen de automatische stappen van route2: los weg, spikkel, omlijning dicht).
- Rondes: r1 auto → r2 eigen ladder → r3 lijf 6/7 → r4 kolomwissel 46→47 zodat de staartringen terugkomen.
- Opmerking: Kop grijs (1/14), lijf bruin 6 met 7 licht, ringstaart 7/14. Oog 2×2 (wit + rood).
- Check (af/check.txt): 13 OK; NEE: NEE  niet hoekig: rechte randstukken <= 0.27 (in-game mediaan 0.12) | 0.52; NEE  rond: trapjes >= 46 per 100 rand (in-game mediaan 55) | 29.3; NEE  kleurvlakken 10-42 (in-game mediaan 20, Gen 9 25) | 5; NEE  frame 2: 10-50% anders (kleine handeling) | 0.03. Reden NEE: frame 2 is per opdracht alleen schuiven; hoekig/rond/omlijning boven komen uit de schrapreductie zelf (niets bijgetekend).

## Front als model (16 dec, §0 nr. 24)
- Ronde f1: front `docs/concept/sprites/coathief/af/coathief.png` via maak_varianten, pal2, gezichtsvakken zie `f1.json`.
- Jordi: "Coathief ook de rood omlijnde" → af (f1, fase oy0 ox0).
