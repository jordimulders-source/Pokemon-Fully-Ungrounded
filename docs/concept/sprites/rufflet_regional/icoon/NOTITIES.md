# Icoon Rufflet (regional) (route 2, batch C)

- **Status:** af (`af/icon.png`); eigen cijfer 6.
- **Palet:** pal0. Wit 2→3, 3/4/6/7→2, 5/8→1, 9→14; kuif 13/14→6 rood; snavel/poten 10→5, 11→4, 12→14. `.iconPalIndex = 0`.
- **Factor:** exacte 2x, dan schrappen met één factor in beide richtingen (doelhoogte uit de fronthoogte), fase [0.5, 0.5]. Frame 2: omlaag.
- **Ogen:** oog 1-op-1 [30,27,2,2] (zwart met wit).
- **Pixelfixes:** geen handmatige.
- **Check:** 14/17 (breedte 15: de front is smal)
- **Rondes:** r2 schrappen (poten zwart), r3 vleugels lichter, r4 exacte 2x met geel/rood voorrang (snavel, kuif, poten terug), r5 oog = af.
- Config: `config.json` (bouwen: `icoon_proefrit/batch_c_bouw.sh rufflet_regional/icoon <naam>`).

## Werkwijze (batch C, 28 nov)
Route 2: `icoon_proefrit/route2.py` + eigen naloop `icoon_proefrit/batch_c_naloop.py` (via `batch_c_bouw.sh <icoonmap> <naam>`): omlijning dicht ook voor donkere tinten (index 14) aan de buitenrand, frame 2 opnieuw, en optioneel een deel (kop) apart schrappen en als geheel plaatsen. Niets getekend; geen handmatige pixelfixes (alle ingrepen automatisch: los weg, spikkel, omlijning dicht, oog 1-op-1).
Check-NEE die bij alle route 2-iconen terugkomt: "omlijning boven donkerder dan onder" (overal index 15, zoals Shuppetto/Pincurchin), "frame 2 10-50% anders" (frame 2 = alleen schuiven, zoals de goedgekeurde voorbeelden), hoekig/rond (komt uit het schrappen, niets rond getekend).

## 17 dec (gesprek 12): front als model (§0 nr. 28, 32–34), stap 1
- Soort: Rufflet (regional). Route: front `rufflet_regional/af/rufflet_regional_regional.png`.
- Onmisbaar (SPEC/front): wit harpijkuiken rechtop, rode kuifveer, grijze vleugels, gele snavel en poten.
- Gezichtstabel: oog `donker` [26,30,29,32] (zwart oog zonder glans); geen mond (snavel via de gewone reductie).
- Valt weg: —.
- Rondes:
  - f1 pal2 (zoals Rufflet): wit 3 > 2, vleugel 2 > 1 > 14, kuif 10, geel 9 > 8 > 6.
- Keurder 17 dec: f1 effen (lijf en vleugel één grijs vlak, e 0,20–0,22), oog klodder met snavellijn, 4,5–5. Reparatie keurder: f2 = vleugel eigen familie 204,208,220→12, 156,160,178→11 (zoals de blauwe delen van het officiële Rufflet-icoon).
- Herkeuring: kandidaat f2 f01 (6, oog leesbaar); f2 overige fasen 5,5 (oog zwak); lavendel rond het oog lijkt op het masker van het officiële Rufflet (advies).
