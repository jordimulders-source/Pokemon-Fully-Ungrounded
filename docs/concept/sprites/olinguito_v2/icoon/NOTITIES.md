# Bandolingo: party-icoon route 2 (batch A, 28 nov)

- Status: **af**; eigen cijfer 6. Front: `docs/concept/sprites/olinguito_v2/af/bandolingo.png`.
- Werkwijze: `icoon_proefrit/route2.py` met `config.json` (hier; `af/config.json` = de definitieve). Script niet aangepast, geen eigen extra stap.
- Palet 2 (`.iconPalIndex = 2`); factor 0.43; fase [0.5, 0.5].
- Kleur (frontindex → icoonindex, kleurtoon/ladder licht-midden-schaduw): {'1': 15, '2': 15, '3': 14, '4': 6, '5': 6, '6': 6, '7': 7, '8': 14, '9': 15, '10': 10, '11': 14, '12': 3, '13': 2, '14': 7, '15': 6}.
- Ogen/stempels 1-op-1 [fy,fx,h,w]: [[35, 22, 2, 3]].
- Pixelfixes: geen (alleen de automatische stappen van route2: los weg, spikkel, omlijning dicht).
- Rondes: r1 auto (alles grijs) → r2 bruin 1 stap lichter (te tan) → r3 grijs (te donker) → r4 midden: 4,5,6→6, 7→7, 3→14.
- Opmerking: Masker 15 met rood oog 2×3 (pupil 14). Klauwen crème vallen weg op deze schaal.
- Check (af/check.txt): 13 OK; NEE: NEE  niet hoekig: rechte randstukken <= 0.27 (in-game mediaan 0.12) | 0.44; NEE  rond: trapjes >= 46 per 100 rand (in-game mediaan 55) | 34.1; NEE  kleurvlakken 10-42 (in-game mediaan 20, Gen 9 25) | 8; NEE  frame 2: 10-50% anders (kleine handeling) | 0.01. Reden NEE: frame 2 is per opdracht alleen schuiven; hoekig/rond/omlijning boven komen uit de schrapreductie zelf (niets bijgetekend).

## Front als model (16 dec, §0 nr. 24)
- Ronde f1: front `docs/concept/sprites/olinguito_v2/af/bandolingo.png` via maak_varianten, pal2, gezichtsvakken zie `f1.json`.
- f2: lijf 107,84,66/106,70,48 → 6 en poten 142,79,88 → 7 (f1: lijf grijs, rode vlekjes op de poten). f3: 158,111,71 → 7 (f2 te effen, §0 nr. 18).
- Jordi: "Bandolingo linksboven" → af (f1, fase oy0 ox0).
