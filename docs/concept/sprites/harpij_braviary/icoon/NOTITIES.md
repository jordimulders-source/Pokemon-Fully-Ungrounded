# Icoon Harpiary (route 2, batch C)

- **Status:** af (`af/icon.png`); eigen cijfer 6.
- **Palet:** pal0. Donker 2/3→14 met 15 als rand, 4/5/11→1, 6/12→2, borst 7/8→3, oog 15→oranje 7. `.iconPalIndex = 0`.
- **Factor:** schrappen met één factor in beide richtingen (doelhoogte uit de fronthoogte), fase [0.9, 0.9]. Frame 2: omlaag.
- **Ogen:** oog 1-op-1 [18,23,2,2] (wit + oranje).
- **Pixelfixes:** geen handmatige.
- **Check:** 10/17 (breedte 15, binnenlijnen 0,40 en kleurvlakken 6: donker lijf met 15-rand, zoals de front)
- **Rondes:** r2 schrappen (kuif weg), r3 2x (kuif 2 stompjes, kop plat), r4 fase 0,9/0,9 (kuifbulten terug), r5 oog = af.
- Config: `config.json` (bouwen: `icoon_proefrit/batch_c_bouw.sh harpij_braviary/icoon <naam>`).

## Werkwijze (batch C, 28 nov)
Route 2: `icoon_proefrit/route2.py` + eigen naloop `icoon_proefrit/batch_c_naloop.py` (via `batch_c_bouw.sh <icoonmap> <naam>`): omlijning dicht ook voor donkere tinten (index 14) aan de buitenrand, frame 2 opnieuw, en optioneel een deel (kop) apart schrappen en als geheel plaatsen. Niets getekend; geen handmatige pixelfixes (alle ingrepen automatisch: los weg, spikkel, omlijning dicht, oog 1-op-1).
Check-NEE die bij alle route 2-iconen terugkomt: "omlijning boven donkerder dan onder" (overal index 15, zoals Shuppetto/Pincurchin), "frame 2 10-50% anders" (frame 2 = alleen schuiven, zoals de goedgekeurde voorbeelden), hoekig/rond (komt uit het schrappen, niets rond getekend).

## 17 dec (gesprek 12): front als model (§0 nr. 28, 32–34), stap 1
- Soort: Harpiary. Route: front `harpij_braviary/af/harpiary.png`.
- Onmisbaar (SPEC/front): harpij-arend rechtop: donker leisteen lijf en vleugels, lichtgrijze kop met kuif van punten, witte borst, oranje oog, blauwgrijze poten.
- Gezichtstabel: oog `meest` [23,18,25,20] (oranje iris met witte glans: de oranje kleur blijft); geen mond (snavel via de gewone reductie).
- Valt weg: kuifpunten worden stompjes.
- Rondes:
  - f1 pal0 (zoals Braviary): kop 3 > 2 > 1, donker lijf 1 > 14 > 15, poten 12, oog 7.
  - f2 pal3: lijf 5 > 4 > 14 (blauw leisteen; in pal0 is het lijf bijna alleen 14/15), poten 6/5, oog 13.
- Keurder 17 dec: f1 5,5–6 en f2 6–6,5, maar borst effen (alleen 3); f1 lijf 14-aandeel 0,27–0,29 (ruis). Reparatie keurder: 224,224,236→2 (borstschaduw uit het model): f3 = f2 + dat, f4 = f1 + dat.
- Herkeuring: f1 6,5, f2 6,5, f3 7, f4 7; alle kandidaat. pal3 blauwer dan het model, pal0 olijfgrijs zoals Braviary (advies).
