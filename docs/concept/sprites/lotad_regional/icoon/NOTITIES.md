# Icoon Lotad (gaucho) (route 2, batch C)

- **Status:** af (`af/icon.png`); eigen cijfer 6.
- **Palet:** pal5. Hoed 3/4→10, 5→6, 2→14 schaduw; poncho 8→6, 7→14; gezicht/snavel 9/11/13→7, 10→8. `.iconPalIndex = 5`.
- **Factor:** schrappen met één factor in beide richtingen (doelhoogte uit de fronthoogte), fase [0.5, 0.5]. Frame 2: omlaag.
- **Ogen:** ogen 1-op-1 [40,19,2,2] en [40,29,2,3].
- **Pixelfixes:** geen handmatige.
- **Check:** 13/17
- **Rondes:** Jordi: "de hoed is wel anders, doe maar route 2". r2 hoed rood/bruin door elkaar (vlekkerig), r3 hoed 10 met 14-schaduw, r4 ogen = af; r5 bruin/rood mengen opnieuw vlekkerig.
- Config: `config.json` (bouwen: `icoon_proefrit/batch_c_bouw.sh lotad_regional/icoon <naam>`).

## Werkwijze (batch C, 28 nov)
Route 2: `icoon_proefrit/route2.py` + eigen naloop `icoon_proefrit/batch_c_naloop.py` (via `batch_c_bouw.sh <icoonmap> <naam>`): omlijning dicht ook voor donkere tinten (index 14) aan de buitenrand, frame 2 opnieuw, en optioneel een deel (kop) apart schrappen en als geheel plaatsen. Niets getekend; geen handmatige pixelfixes (alle ingrepen automatisch: los weg, spikkel, omlijning dicht, oog 1-op-1).
Check-NEE die bij alle route 2-iconen terugkomt: "omlijning boven donkerder dan onder" (overal index 15, zoals Shuppetto/Pincurchin), "frame 2 10-50% anders" (frame 2 = alleen schuiven, zoals de goedgekeurde voorbeelden), hoekig/rond (komt uit het schrappen, niets rond getekend).

## Front als model
- Route: front als model (ICOON_WERKWIJZE §0 nr. 28 en 33). Model = de goedgekeurde frontsprite.
- Onmisbare kenmerken (front/SPEC): grote rode hoed die bijna het hele lijf bedekt, bruine poncho met franje, geel snavelgezicht onder de hoedrand.
- Gezichtstabel: ogen `pupil` [19,40,21,42] en [29,40,32,42]; m2 `gf`.
- Rondes (configs `m<n>.json`, alle rasterfasen in `m<n>/`):
  - m1 pal5: kleurtabel (hoed werd bruin 6), pupillen WEG
  - m2 pal5: hoed rood 10, poncho bruin 6, ogen gf
  - m3 pal5: m2 + donkerste hoedrood 108,52,34 -> 6 (keurder: rode spikkels in de poncho)
- Keurder 17 dec: kandidaat m3 f00 (A/B ja, 6/10).
- 17 dec, na "effen vlakken zijn nooit goed": rondes met een ladder per deel (v2: donkere tinten als binnenlijn 14, lijn_L 30; v3: alleen echte lijnen 14, donkere tinten op de donkerste trede). Keurder v2: niet effen meer, maar 19-46% index 14 als ruis; configs en reden in m<n>.json. Alle versies op `icoon_pijplijn/vel_jordi_achteraan2_17dec_c/d/e.png`.
- Jordi 17 dec: "lombre en lotad weer geen pupillen. Wel midden aanhouden" (m5). m7 (andere oogmodus), m8 (pupil als donker vak 15 + wit als licht vak, oog_vrij), m9 (gf + ruime oog_vrij); op `vel_jordi_achteraan2_17dec_f.png`. Oorzaak: het oog is 1-2 px en ligt tussen binnenlijnen in 14.
- Jordi 17 dec: "Lotad m8 f01" -> af/.
