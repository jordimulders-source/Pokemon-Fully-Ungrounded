# Picapau: party-icoon route 2 (batch A, 28 nov)

- Status: **af**; eigen cijfer 6. Front: `docs/concept/sprites/picapau/af/picapau.png`.
- Werkwijze: `icoon_proefrit/route2.py` met `config.json` (hier; `af/config.json` = de definitieve). Script niet aangepast, geen eigen extra stap.
- Palet 5 (`.iconPalIndex = 5`); factor 0.46; fase [0.9, 0.1].
- Kleur (frontindex → icoonindex, kleurtoon/ladder licht-midden-schaduw): {'1': 15, '2': 9, '3': 9, '4': 8, '5': 10, '6': 10, '7': 13, '8': 13, '9': 14, '10': 1, '11': 14, '12': 6, '13': 14, '14': 3, '15': 3}.
- Ogen/stempels 1-op-1 [fy,fx,h,w]: [[27, 25, 2, 2]].
- Pixelfixes: geen (alleen de automatische stappen van route2: los weg, spikkel, omlijning dicht).
- Rondes: r1 auto → r2 pal5 → r3 fase [0,5;0,7] / r3b fase [0,9;0,1] (twee kuifpieken met geel, gekozen).
- Opmerking: Geel 9/8, rode wang 10, vleugel bruin 6 met crème vlekken, staart oranje. Smal (14 px) zoals de front.
- Check (af/check.txt): 12 OK; NEE: NEE  breedte 16-27 | 14; NEE  omlijning boven donkerder dan onder | boven 71, onder 71; NEE  niet hoekig: rechte randstukken <= 0.27 (in-game mediaan 0.12) | 0.31; NEE  kleurvlakken 10-42 (in-game mediaan 20, Gen 9 25) | 7; NEE  frame 2: 10-50% anders (kleine handeling) | 0.06. Reden NEE: frame 2 is per opdracht alleen schuiven; hoekig/rond/omlijning boven komen uit de schrapreductie zelf (niets bijgetekend).

## 17 dec (gesprek 3): front als model (§0 nr. 28, 32–33), stap 1
- Route: front `picapau/af/picapau.png`.
- Onmisbaar (SPEC/front): gele specht-kop met twee zwartgepunte kuifpunten, grijze snavel, rode wangvlek, bruine vleugel met crème vlekken, stijve bruine staart.
- Gezichtstabel: oog zwart met witte glans, vak [24,27,29,32] `glans`. Rode wang: geen vak (gewone reductie). Snavel: geen vak.
- Valt weg: de meeste crème vlekjes op de vleugel.
- Palet: f1 pal0 (geel 5/4, vleugel bruin 7/6/14 zoals Pidgey), f2 pal3 (geel 11/10/12 in drie tonen, vleugel tan 9/14, wang 8).
- Keurder (17 dec): f1 en f2 alle fasen kandidaat (f2 bleek, vleugel kaki). Geen reparatie.
- 17 dec: **af** = f1 fase oy0 ox1 (Jordi: "picapau 3e van linksboven"), in `icoon/af/`.
