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
