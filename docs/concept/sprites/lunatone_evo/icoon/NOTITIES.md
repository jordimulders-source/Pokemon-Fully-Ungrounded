# Icoon Bloedmaan (Lunatone-evolutie) (route 2, batch C)

- **Status:** NIET af, beste poging in `kandidaat/` (onder de lat van 6); eigen cijfer 5.
- **Palet:** pal0. Lijf 4/5→6, licht 7→11, schaduw 3→14; oog 9→roze 10, 10→11, rand 8→15. `.iconPalIndex = 0`.
- **Factor:** schrappen met één factor in beide richtingen (doelhoogte uit de fronthoogte), fase [0.5, 0.5]. Frame 2: zweef.
- **Ogen:** oog 1-op-1 [26,31,4,6].
- **Pixelfixes:** geen handmatige.
- **Check:** 10/17. Niet af: geen palet heeft rood oog én rood lijf; roze iris wijkt af in kleurtoon (regel: oog houdt zijn kleurtoon), schaduwkant wordt grijs.
- **Rondes:** r2 pal5 (te grijs), r3 pal0, r4 oog [27,32,3,4] onleesbaar (iris = lijfkleur), r5 roze iris = kandidaat; r6 pal2 (bruin, geen bloedmaan) afgewezen.
- Config: `config.json` (bouwen: `icoon_proefrit/batch_c_bouw.sh lunatone_evo/icoon <naam>`).

## Werkwijze (batch C, 28 nov)
Route 2: `icoon_proefrit/route2.py` + eigen naloop `icoon_proefrit/batch_c_naloop.py` (via `batch_c_bouw.sh <icoonmap> <naam>`): omlijning dicht ook voor donkere tinten (index 14) aan de buitenrand, frame 2 opnieuw, en optioneel een deel (kop) apart schrappen en als geheel plaatsen. Niets getekend; geen handmatige pixelfixes (alle ingrepen automatisch: los weg, spikkel, omlijning dicht, oog 1-op-1).
Check-NEE die bij alle route 2-iconen terugkomt: "omlijning boven donkerder dan onder" (overal index 15, zoals Shuppetto/Pincurchin), "frame 2 10-50% anders" (frame 2 = alleen schuiven, zoals de goedgekeurde voorbeelden), hoekig/rond (komt uit het schrappen, niets rond getekend).
