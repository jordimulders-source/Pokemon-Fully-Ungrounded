# Icoon Dustly (route 2, batch C)

- **Status:** af (`af/icon.png`); eigen cijfer 6.
- **Palet:** pal0. Roze stofwolk 5/7→10, 6/8→11; kern 4→1, 3→14 (geen mauve in de paletten; donkergrijze kern zoals Gastly); oogwit 3. `.iconPalIndex = 0`.
- **Factor:** schrappen met één factor in beide richtingen (doelhoogte uit de fronthoogte), fase [0.5, 0.5]. Frame 2: zweef.
- **Ogen:** geen ogenblok (ogen komen mee).
- **Pixelfixes:** geen handmatige.
- **Check:** 12/17
- **Rondes:** r1 auto, r2 eigen ladder + donkere rand dicht = af. Frame 2: zweven (alles 1 px omlaag).
- Config: `config.json` (bouwen: `icoon_proefrit/batch_c_bouw.sh dustly/icoon <naam>`).

## Werkwijze (batch C, 28 nov)
Route 2: `icoon_proefrit/route2.py` + eigen naloop `icoon_proefrit/batch_c_naloop.py` (via `batch_c_bouw.sh <icoonmap> <naam>`): omlijning dicht ook voor donkere tinten (index 14) aan de buitenrand, frame 2 opnieuw, en optioneel een deel (kop) apart schrappen en als geheel plaatsen. Niets getekend; geen handmatige pixelfixes (alle ingrepen automatisch: los weg, spikkel, omlijning dicht, oog 1-op-1).
Check-NEE die bij alle route 2-iconen terugkomt: "omlijning boven donkerder dan onder" (overal index 15, zoals Shuppetto/Pincurchin), "frame 2 10-50% anders" (frame 2 = alleen schuiven, zoals de goedgekeurde voorbeelden), hoekig/rond (komt uit het schrappen, niets rond getekend).
