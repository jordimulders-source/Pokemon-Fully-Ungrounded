# Icoon Bibuilder (route 2, batch C)

- **Status:** af (`af/icon.png`); eigen cijfer 6.
- **Palet:** pal5. Vacht 3→14 schaduw, 4/5→6 bruin, 6/7/10→7 (licht + buik), mond/hamer 8→14 met rand 15, staart 11→oranje 13 en 12→rood 10, tanden/oogwit 3. `.iconPalIndex = 5`.
- **Factor:** schrappen met één factor in beide richtingen (doelhoogte uit de fronthoogte), fase [0.5, 0.5]. Frame 2: omlaag.
- **Ogen:** ogen 1-op-1: [16,22,2,2] en [16,30,2,3].
- **Pixelfixes:** geen handmatige.
- **Check:** 12/17
- **Rondes:** r2 3→14, r3 3→6 + buik wit (spikkelig), r4 buik tan, r5 mond 8→14 = af; r6 (3→6) vlak zonder schaduw, afgewezen.
- Config: `config.json` (bouwen: `icoon_proefrit/batch_c_bouw.sh bibarel_evo/icoon <naam>`).

## Werkwijze (batch C, 28 nov)
Route 2: `icoon_proefrit/route2.py` + eigen naloop `icoon_proefrit/batch_c_naloop.py` (via `batch_c_bouw.sh <icoonmap> <naam>`): omlijning dicht ook voor donkere tinten (index 14) aan de buitenrand, frame 2 opnieuw, en optioneel een deel (kop) apart schrappen en als geheel plaatsen. Niets getekend; geen handmatige pixelfixes (alle ingrepen automatisch: los weg, spikkel, omlijning dicht, oog 1-op-1).
Check-NEE die bij alle route 2-iconen terugkomt: "omlijning boven donkerder dan onder" (overal index 15, zoals Shuppetto/Pincurchin), "frame 2 10-50% anders" (frame 2 = alleen schuiven, zoals de goedgekeurde voorbeelden), hoekig/rond (komt uit het schrappen, niets rond getekend).
