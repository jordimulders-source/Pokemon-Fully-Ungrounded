# Icoon Hauntflare (route 2, batch C)

- **Status:** af (`af/icon.png`); eigen cijfer 6.
- **Palet:** pal0. Bol 6/7→10, 8/9→11, 5→6; ring 3→14, 4→1; vuur 13→5, 12→7, 15/11/10→6; wit 3. `.iconPalIndex = 0`.
- **Factor:** exacte 2x, dan schrappen met één factor in beide richtingen (doelhoogte uit de fronthoogte), fase [0.5, 0.5]. Frame 2: zweef.
- **Ogen:** ogen komen mee via de reductie.
- **Pixelfixes:** geen handmatige.
- **Check:** 14/17
- **Rondes:** r2 enkel schrappen (ring weg), r3 exacte 2x met ring (3,4) voorrang = af. Frame 2: zweven.
- Config: `config.json` (bouwen: `icoon_proefrit/batch_c_bouw.sh hauntflare/icoon <naam>`).

## Werkwijze (batch C, 28 nov)
Route 2: `icoon_proefrit/route2.py` + eigen naloop `icoon_proefrit/batch_c_naloop.py` (via `batch_c_bouw.sh <icoonmap> <naam>`): omlijning dicht ook voor donkere tinten (index 14) aan de buitenrand, frame 2 opnieuw, en optioneel een deel (kop) apart schrappen en als geheel plaatsen. Niets getekend; geen handmatige pixelfixes (alle ingrepen automatisch: los weg, spikkel, omlijning dicht, oog 1-op-1).
Check-NEE die bij alle route 2-iconen terugkomt: "omlijning boven donkerder dan onder" (overal index 15, zoals Shuppetto/Pincurchin), "frame 2 10-50% anders" (frame 2 = alleen schuiven, zoals de goedgekeurde voorbeelden), hoekig/rond (komt uit het schrappen, niets rond getekend).
