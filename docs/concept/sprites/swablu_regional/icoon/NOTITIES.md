# Icoon Swablu (regional) (route 2, batch C)

- **Status:** NIET af, beste poging in `kandidaat/` (onder de lat van 6); eigen cijfer 5,5.
- **Palet:** pal3. Wolk 5/6→2, 3/4→1, 2/7→14; kop 8→5, 9→6; bliksem 11→10, 10→9; snavel 3. `.iconPalIndex = 3`.
- **Factor:** schrappen met één factor in beide richtingen (doelhoogte uit de fronthoogte), fase [0.5, 0.5]. Frame 2: zweef.
- **Ogen:** kop als geheel apart geschrapt (factor 0,65 = 1,25× lijf 0,52; box rijen 16-37, kol 21-36) met oog 1-op-1 [27,27,3,3].
- **Pixelfixes:** geen handmatige.
- **Check:** 11/17. Niet af: kop leest nog als blok, linkerwolkbult valt onder de kop.
- **Rondes:** r2-r4 schrappen (kop valt weg in de wolk), r5 kop apart (blauw te fel), r6 kop 5/6 = kandidaat.
- Config: `config.json` (bouwen: `icoon_proefrit/batch_c_bouw.sh swablu_regional/icoon <naam>`).

## Werkwijze (batch C, 28 nov)
Route 2: `icoon_proefrit/route2.py` + eigen naloop `icoon_proefrit/batch_c_naloop.py` (via `batch_c_bouw.sh <icoonmap> <naam>`): omlijning dicht ook voor donkere tinten (index 14) aan de buitenrand, frame 2 opnieuw, en optioneel een deel (kop) apart schrappen en als geheel plaatsen. Niets getekend; geen handmatige pixelfixes (alle ingrepen automatisch: los weg, spikkel, omlijning dicht, oog 1-op-1).
Check-NEE die bij alle route 2-iconen terugkomt: "omlijning boven donkerder dan onder" (overal index 15, zoals Shuppetto/Pincurchin), "frame 2 10-50% anders" (frame 2 = alleen schuiven, zoals de goedgekeurde voorbeelden), hoekig/rond (komt uit het schrappen, niets rond getekend).

## Front als model
- Route: front als model (ICOON_WERKWIJZE §0 nr. 28 en 33). Model = de goedgekeurde frontsprite.
- Onmisbare kenmerken (front/SPEC): blauw vogeltje op een grijze wolk, gele bliksem op het hoofd.
- Gezichtstabel: oog `glans` [27,27,30,30].
- Rondes (configs `m<n>.json`, alle rasterfasen in `m<n>/`):
  - m1 pal3: wolk grijs 2/1/14, vogel 6/5/4, bliksem 10/9
- m2 (oogvak strak [28,27,30,30]) gaf 0-2 px verschil met m1: niet getoond.
- Keurder 17 dec: geen kandidaat; gele bliksem valt weg, oog leest als 2 witte pixels.
- 17 dec, na "effen vlakken zijn nooit goed": rondes met een ladder per deel (v2: donkere tinten als binnenlijn 14, lijn_L 30; v3: alleen echte lijnen 14, donkere tinten op de donkerste trede). Keurder v2: niet effen meer, maar 19-46% index 14 als ruis; configs en reden in m<n>.json. Alle versies op `icoon_pijplijn/vel_jordi_achteraan2_17dec_c/d/e.png`.
- Jordi 17 dec: "Swablu boven rechts" -> m3 f11 in af/.
