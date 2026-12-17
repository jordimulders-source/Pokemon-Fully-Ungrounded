# Icoon Alphyena (route 2, batch C)

- **Status:** af (`af/icon.png`); eigen cijfer 6.
- **Palet:** pal2 (zoals Mightyena). Manen donker → 14 met 15 als rand (zoals het Mightyena-icoon), lijf 5→1 schaduw, 6/7→2; ogen geel 9 / rood 10; bek 12→rood 10, tanden wit. `.iconPalIndex = 2`.
- **Factor:** schrappen met één factor in beide richtingen (doelhoogte uit de fronthoogte), fase [0.5, 0.5]. Frame 2: omlaag.
- **Ogen:** ogen 1-op-1: ver oog [15,1,2,3], nabij oog [15,11,2,3].
- **Pixelfixes:** geen handmatige.
- **Check:** 12/17
- **Rondes:** r1 auto (pal2), r2 eigen ladder (ogen paars: indexfout), r3 ogen geel/rood, r4 donkere rand dicht = af.
- Config: `config.json` (bouwen: `icoon_proefrit/batch_c_bouw.sh mightyena_evo/icoon <naam>`).

## Werkwijze (batch C, 28 nov)
Route 2: `icoon_proefrit/route2.py` + eigen naloop `icoon_proefrit/batch_c_naloop.py` (via `batch_c_bouw.sh <icoonmap> <naam>`): omlijning dicht ook voor donkere tinten (index 14) aan de buitenrand, frame 2 opnieuw, en optioneel een deel (kop) apart schrappen en als geheel plaatsen. Niets getekend; geen handmatige pixelfixes (alle ingrepen automatisch: los weg, spikkel, omlijning dicht, oog 1-op-1).
Check-NEE die bij alle route 2-iconen terugkomt: "omlijning boven donkerder dan onder" (overal index 15, zoals Shuppetto/Pincurchin), "frame 2 10-50% anders" (frame 2 = alleen schuiven, zoals de goedgekeurde voorbeelden), hoekig/rond (komt uit het schrappen, niets rond getekend).
