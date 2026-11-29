# Pupoodle: party-icoon route 2 (batch A, 28 nov)

- Status: **overgeslagen**; eigen cijfer 4. Front: `docs/concept/sprites/poedellarve/af/poedellarve.png`.
- Werkwijze: `icoon_proefrit/route2.py` met `config.json` (hier; `af/config.json` = de definitieve). Script niet aangepast, geen eigen extra stap.
- Palet 2 (`.iconPalIndex = 2`); factor 0.6; fase [0.1, 0.9]; rijwissel {'15': 14}.
- Kleur (frontindex → icoonindex, kleurtoon/ladder licht-midden-schaduw): {'1': 15, '2': 15, '3': 14, '4': 1, '5': 2, '6': 2, '7': 2, '8': 2, '10': 3, '13': 2}.
- Ogen/stempels 1-op-1 [fy,fx,h,w]: [[45, 20, 3, 3], [45, 14, 1, 1]].
- Pixelfixes: geen (alleen de automatische stappen van route2: los weg, spikkel, omlijning dicht).
- Rondes: r1 auto → r2 pal0 → r3 pal2 + fase voor de oren → r4 rijwissel → r5 gezicht grijs → r6 2× (slechter).
- Opmerking: OVERGESLAGEN: het gezicht (twee ogen, neus, pootjes, allemaal donkere lijnen in 13×8 px) smelt bij schrappen samen tot een donkere "2"-vorm; oren en segmenten lukken wel. Latere aanpak: gezicht als eigen onderdeel.
