# Cholucha: party-icoon route 2 (batch A, 28 nov)

- Status: **kandidaat**; eigen cijfer 5. Front: `docs/concept/sprites/llamauler_lijn/fase3/af/cholucha.png`.
- Werkwijze: `icoon_proefrit/route2.py` met `config.json` (hier; `af/config.json` = de definitieve). Script niet aangepast, geen eigen extra stap.
- Palet 2 (`.iconPalIndex = 2`); factor 0.43; fase [0.1, 0.3].
- Kleur (frontindex → icoonindex, kleurtoon/ladder licht-midden-schaduw): {'1': 15, '2': 3, '3': 3, '4': 2, '5': 14, '6': 10, '7': 5, '8': 4, '9': 14, '10': 10, '11': 14, '12': 13, '13': 8, '14': 5, '15': 14}.
- Ogen/stempels 1-op-1 [fy,fx,h,w]: [[15, 22, 2, 2]].
- Pixelfixes: geen (alleen de automatische stappen van route2: los weg, spikkel, omlijning dicht).
- Rondes: r1 auto → r2 pal2 → r3 poncho minder magenta → r4 fase [0,1;0,3] zodat oren en de rode hoedband blijven.
- Opmerking: TWIJFEL (≈5): kop met hoed en haar wordt op 0,43 een klein donker blok, snuit leest slecht. Niet in af/; voor een latere aanpak met de kop als eigen onderdeel (grotere kopfactor).
- Check (kandidaat/check.txt): 14 OK; NEE: NEE  niet hoekig: rechte randstukken <= 0.27 (in-game mediaan 0.12) | 0.65; NEE  rond: trapjes >= 46 per 100 rand (in-game mediaan 55) | 23.9; NEE  frame 2: 10-50% anders (kleine handeling) | 0.05. Reden NEE: frame 2 is per opdracht alleen schuiven; hoekig/rond/omlijning boven komen uit de schrapreductie zelf (niets bijgetekend).
