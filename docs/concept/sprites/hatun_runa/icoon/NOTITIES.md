# Kiskiddo: party-icoon route 2 (batch A, 28 nov)

- Status: **af**; eigen cijfer 6. Front: `docs/concept/sprites/hatun_runa/af/hatun_runa.png`.
- Werkwijze: `icoon_proefrit/route2.py` met `config.json` (hier; `af/config.json` = de definitieve). Script niet aangepast, geen eigen extra stap.
- Palet 5 (`.iconPalIndex = 5`); factor 0.5; fase [0.1, 0.5].
- Kleur (frontindex → icoonindex, kleurtoon/ladder licht-midden-schaduw): {'1': 15, '2': 14, '3': 6, '4': 6, '5': 7, '6': 6, '7': 8, '8': 9, '9': 3, '10': 2, '11': 14, '12': 1, '13': 10, '14': 6, '15': 14}.
- Ogen/stempels 1-op-1 [fy,fx,h,w]: [[47, 18, 1, 2]].
- Pixelfixes: geen (alleen de automatische stappen van route2: los weg, spikkel, omlijning dicht).
- Rondes: r1 auto (pal0, geen bruin) → r2 pal5 → r3 fase [0,1;0,5] (witte kruinstreep + snavel) → r4 verre vleugel bruin i.p.v. zwart.
- Opmerking: Gele buik 9/8, vleugels 6/7/14, kop: witte streep, grijs masker 14 met oog 15.
- Check (af/check.txt): 12 OK; NEE: NEE  omlijning boven donkerder dan onder | boven 70, onder 68; NEE  niet hoekig: rechte randstukken <= 0.27 (in-game mediaan 0.12) | 0.41; NEE  rond: trapjes >= 46 per 100 rand (in-game mediaan 55) | 38.5; NEE  kleurvlakken 10-42 (in-game mediaan 20, Gen 9 25) | 9; NEE  frame 2: 10-50% anders (kleine handeling) | 0.02. Reden NEE: frame 2 is per opdracht alleen schuiven; hoekig/rond/omlijning boven komen uit de schrapreductie zelf (niets bijgetekend).

- 17 dec (gesprek 2, front als model): rondes f* gemaakt met kleurtabel.py + maak_varianten.py; vel `icoon_pijplijn/rondes_*_17dec.png`; wacht op Jordi.
- 17 dec: Jordi over f1/f2: "gewoon weer een effen vlak" → kleurtabel nagelopen (2-3 tonen per deel, §0 nr. 7/22): f3–f5, vel rondes_kiskiddo_17dec_b.png.

## 17 dec: front als model (§0 nr. 28–30), stap 1
- Route: front `hatun_runa/af/hatun_runa.png` (wachtrij zegt kijkhoek: liggend; front eerst, §2).
- Onmisbaar (SPEC): kop met zwarte kruin, brede witte wenkbrauwstreep en zwart masker; snavel wijd open; gele buik; nabije vleugel hoog in de opslag (goud/bruin), verre vleugel links achter de kop; roestbruine staart.
- Gezichtstabel: oog = zwarte vlek in het witte masker, vak [17,46,20,49] `pupil`. Snavel: geen vak (gewone reductie).
- Valt weg: veertekening in de slagpennen wordt 1-px streepjes.
- Rondes: f1 (ruwe tabel), f2 (geel), f3–f5 (nagelopen). Max 5 rondes bereikt → naar keurder, Jordi beslist.
- 17 dec: vastgelopen. Jordi: "de rest is gewoon niet goed", "Kiskiddo heeft nergens een goed oog". Front als model geeft geen leesbaar oog (zwart masker); volgende stap: ander model (kijkhoek), Jordi beslist.
- 17 dec: Jordi: "Laat ze voorlopig liggen".

## 17 dec (gesprek 3): opnieuw met de front, zonder Gemini (§0 nr. 34)
- Jordi: "Nee kiskiddo en harvestilt ga je zonder Gemini doen, dat ging fout doordat de methode niet goed werd toegepast".
- Oorzaak oog: het zwarte masker (50,50,56) viel onder `lijn_L` en werd lijn 15, net als het oog (32,22,22); het oog verdween in het masker. Nu `geen_lijn` 50,50,56 → 14 (deel), oog 15. Oogvak strak om het zwart van het oog zelf: [18,47,20,49] (x 18–19, y 47–48), wit van de wenkbrauwstreep ernaast.
- f7: oog `gf` (§0 nr. 30, Game Freak: 1 pupil + wit aan de kant waar het model wit heeft). f8: oog `pupil` + `oog_vrij` [16,46,22,50]. Kleurtabel verder = f5 (nagelopen). Vel: `icoon_pijplijn/vel_gesprek3_alle_rondes_17dec.png`.
- Keurder (17 dec): f7 alle fasen kandidaat (f00 zwakst, oog raakt masker), f8 f00 en f10 kandidaat (f01 oog wordt streep, f11 lekt). Geen reparatie.
- 17 dec: **af** = f7 fase oy0 ox0 (Jordi: "Kiskiddo 2e van linksboven"), in `icoon/af/`.
