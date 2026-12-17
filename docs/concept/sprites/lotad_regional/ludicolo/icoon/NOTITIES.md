# Icoon Ludicolo (gaucho) (route 2, batch C)

- **Status:** NIET af, beste poging in `kandidaat/` (onder de lat van 6); eigen cijfer 5.
- **Palet:** pal5. Lijf/hoed 4/5/6→10, 3/2→14, armen 11→4, hoedband 12→8, snavel 13→7. `.iconPalIndex = 5`.
- **Factor:** schrappen met één factor in beide richtingen (doelhoogte uit de fronthoogte), fase [0.5, 0.5]. Frame 2: omlaag.
- **Ogen:** geen ogenblok.
- **Pixelfixes:** geen handmatige.
- **Check:** 11/17. Niet af: hoed en lijf vloeien in één oranje vlak, gezicht te klein; vraagt een kop-apart-aanpak zoals bij Swablu.
- **Rondes:** r2 bruin/rood gemengd (vlekkerig), r3 2x (snavel weg), r4 = kandidaat; r5 bruin licht + rood schaduw weer vlekkerig.
- Config: `config.json` (bouwen: `icoon_proefrit/batch_c_bouw.sh lotad_regional/ludicolo/icoon <naam>`).

## Werkwijze (batch C, 28 nov)
Route 2: `icoon_proefrit/route2.py` + eigen naloop `icoon_proefrit/batch_c_naloop.py` (via `batch_c_bouw.sh <icoonmap> <naam>`): omlijning dicht ook voor donkere tinten (index 14) aan de buitenrand, frame 2 opnieuw, en optioneel een deel (kop) apart schrappen en als geheel plaatsen. Niets getekend; geen handmatige pixelfixes (alle ingrepen automatisch: los weg, spikkel, omlijning dicht, oog 1-op-1).
Check-NEE die bij alle route 2-iconen terugkomt: "omlijning boven donkerder dan onder" (overal index 15, zoals Shuppetto/Pincurchin), "frame 2 10-50% anders" (frame 2 = alleen schuiven, zoals de goedgekeurde voorbeelden), hoekig/rond (komt uit het schrappen, niets rond getekend).

## Front als model
- Route: front als model (ICOON_WERKWIJZE §0 nr. 28 en 33). Model = de goedgekeurde frontsprite.
- Onmisbare kenmerken (front/SPEC): gauchohoed met puntige kruin en olijf band, ton-lijf rood-bruin, olijf poncho/armen, geel snavelgezicht.
- Gezichtstabel: ogen `pupil` [20,25,23,28] en [27,25,31,29] (wit oog met zwarte pupil bovenaan); snavel geen vak.
- Rondes (configs `m<n>.json`, alle rasterfasen in `m<n>/`):
  - m1 pal5: rood 13 licht/10, poncho olijf 5/4
  - m2 pal5: kleurtabel, rood 13/10, poncho bruin 6
  - m3 pal5: rood alleen 10 (m1/m2 gaven oranje vlekken), poncho 5/4
- Keurder 17 dec: kandidaat m3 f00 (snavel valt weg).
- 17 dec, na "effen vlakken zijn nooit goed": rondes met een ladder per deel (v2: donkere tinten als binnenlijn 14, lijn_L 30; v3: alleen echte lijnen 14, donkere tinten op de donkerste trede). Keurder v2: niet effen meer, maar 19-46% index 14 als ruis; configs en reden in m<n>.json. Alle versies op `icoon_pijplijn/vel_jordi_achteraan2_17dec_c/d/e.png`.
- Jordi 17 dec: "Ludicrous midden links" -> m5 f00 in af/.
