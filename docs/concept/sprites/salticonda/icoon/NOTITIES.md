# Icoon Salticonda (route 2, batch C)

- **Status:** af (`af/icon.png`); eigen cijfer 6,5.
- **Palet:** pal3. Crème lijf kan niet (geel 11 maakte het vlekkerig, r2), dus grijsladder 8/7→3, 6/9/5→2, 4/10→1, 3/2→14; strepen 13/12→5, 14→4, 11→6; vonkje 15→geel 10. `.iconPalIndex = 3`.
- **Factor:** schrappen met één factor in beide richtingen (doelhoogte uit de fronthoogte), fase [0.5, 0.5]. Frame 2: omlaag.
- **Ogen:** geen ogenblok nodig (oogvlek komt mee).
- **Pixelfixes:** geen handmatige.
- **Check:** 12/17
- **Rondes:** r2 crèmetinten (te druk), r3 grijsladder = af. Staartje met turquoise punt valt weg bij het schrappen.
- Config: `config.json` (bouwen: `icoon_proefrit/batch_c_bouw.sh salticonda/icoon <naam>`).

## Werkwijze (batch C, 28 nov)
Route 2: `icoon_proefrit/route2.py` + eigen naloop `icoon_proefrit/batch_c_naloop.py` (via `batch_c_bouw.sh <icoonmap> <naam>`): omlijning dicht ook voor donkere tinten (index 14) aan de buitenrand, frame 2 opnieuw, en optioneel een deel (kop) apart schrappen en als geheel plaatsen. Niets getekend; geen handmatige pixelfixes (alle ingrepen automatisch: los weg, spikkel, omlijning dicht, oog 1-op-1).
Check-NEE die bij alle route 2-iconen terugkomt: "omlijning boven donkerder dan onder" (overal index 15, zoals Shuppetto/Pincurchin), "frame 2 10-50% anders" (frame 2 = alleen schuiven, zoals de goedgekeurde voorbeelden), hoekig/rond (komt uit het schrappen, niets rond getekend).
