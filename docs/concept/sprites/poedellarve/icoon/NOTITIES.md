# Pupoodle: party-icoon route 2 (batch A, 28 nov)

- Status: **overgeslagen**; eigen cijfer 4. Front: `docs/concept/sprites/poedellarve/af/poedellarve.png`.
- Werkwijze: `icoon_proefrit/route2.py` met `config.json` (hier; `af/config.json` = de definitieve). Script niet aangepast, geen eigen extra stap.
- Palet 2 (`.iconPalIndex = 2`); factor 0.6; fase [0.1, 0.9]; rijwissel {'15': 14}.
- Kleur (frontindex → icoonindex, kleurtoon/ladder licht-midden-schaduw): {'1': 15, '2': 15, '3': 14, '4': 1, '5': 2, '6': 2, '7': 2, '8': 2, '10': 3, '13': 2}.
- Ogen/stempels 1-op-1 [fy,fx,h,w]: [[45, 20, 3, 3], [45, 14, 1, 1]].
- Pixelfixes: geen (alleen de automatische stappen van route2: los weg, spikkel, omlijning dicht).
- Rondes: r1 auto → r2 pal0 → r3 pal2 + fase voor de oren → r4 rijwissel → r5 gezicht grijs → r6 2× (slechter).
- Opmerking: OVERGESLAGEN: het gezicht (twee ogen, neus, pootjes, allemaal donkere lijnen in 13×8 px) smelt bij schrappen samen tot een donkere "2"-vorm; oren en segmenten lukken wel. Latere aanpak: gezicht als eigen onderdeel.

## 17 dec: front als model (§0 nr. 33–34), stap 1
- Route: front `poedellarve/af/poedellarve.png` (wachtrij: kijkhoek liggend; front eerst). Route2-poging hierboven vervallen.
- Onmisbaar (SPEC): poedelkop met twee krullende sprieten (oren), grote donkere ogen, zwart neusje; witte pluizige larve met telescopische segmenten en pluisbolletjes op de rug.
- Gezichtstabel: nabij oog [19,45,23,49] (zwarte ring met grijs/wit erin): m1 `glans`, m2 `pupil` (pupilkleur 16,8,8), m3 `gf`; ver oog [14,45,15,48] `donker`; neus [15,48,17,49] `donker`; mond/glimlach [15,49,19,51] `donker` (laatste).
- Palet pal2 grijsladder: wit 3 (246/226), 2 (218–182), 1 (146), 14 (104), lijn 15.
- m1 `glans` gaf een grijze ring om het oog (§0 nr. 9) → m2 `pupil` (zelfde ring) → m3 `gf` (1 pupil + licht ernaast, §0 nr. 30). Ver oog valt in elke fase tegen de omtrek (WEG).
- Keurder (17 dec): geen kandidaat; beste m1 f10 (5,5; = m2 f10). Ver oog, neus en mond liggen in het model tegen de kopomtrek (x13–18) en smelten bij halveren in elke fase met de omtrek; geen toegestane reparatie lost dat op. Naar Jordi met die opmerking.
- 17 dec: **af** = m3 f10 (Jordi (17 dec, op rondes_bootoo_lanymph_17dec.png): "Bootoo 2e bovenste rij, lanymph eerste onderste rij, pupoodle m3 f10, purrpillar links".), in `icoon/af/`.
