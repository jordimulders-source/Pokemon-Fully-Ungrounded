# Icoon Lombre (gaucho), batch C: overgeslagen

- 5 rondes (r1 auto, r2 eigen pal5-ladder, r3 exacte 2x, r4 schrappen met platte tinten, r5 kop + hoed apart op 1,25x). Geen enkele ronde haalt een 6: dunne armen/benen in vechtpose, de olijf/khaki poncho over een roodbruin lijf en de brede rand van de hoed vallen bij ±0,4 uiteen in vlekken (rood/groen/grijs door elkaar).
- Voor later: aparte aanpak (onderdelen-methode met hoed, kop, romp en ledematen als losse delen, of een driekwart-model op frontgrootte zoals route 3).

## Front als model
- Route: front als model (ICOON_WERKWIJZE §0 nr. 28 en 33). Model = de goedgekeurde frontsprite.
- Onmisbare kenmerken (front/SPEC): brede sombrero met khaki rand en bruine band, rood-bruin lijf in vechthouding, olijf poncho, gele snavel.
- Gezichtstabel: ogen `pupil` [21,25,23,27] en [30,26,35,29]; m3 `gf` (§0 nr. 30); snavel geen vak.
- Rondes (configs `m<n>.json`, alle rasterfasen in `m<n>/`):
  - m1 pal5: rood 13/10, hoedrand en poncho olijf 5/4
  - m2 pal5: kleurtabel, rand 7, poncho 6
  - m3 pal5: als m2, rood alleen 10, ogen gf (linkeroog viel weg als pupil)
- Keurder 17 dec: geen kandidaat; poncho/rand en lijf lopen in strepen door elkaar.
- 17 dec, na "effen vlakken zijn nooit goed": rondes met een ladder per deel (v2: donkere tinten als binnenlijn 14, lijn_L 30; v3: alleen echte lijnen 14, donkere tinten op de donkerste trede). Keurder v2: niet effen meer, maar 19-46% index 14 als ruis; configs en reden in m<n>.json. Alle versies op `icoon_pijplijn/vel_jordi_achteraan2_17dec_c/d/e.png`.
- Jordi 17 dec: "lombre en lotad weer geen pupillen. Wel midden aanhouden" (m5). m7 (andere oogmodus), m8 (pupil als donker vak 15 + wit als licht vak, oog_vrij), m9 (gf + ruime oog_vrij); op `vel_jordi_achteraan2_17dec_f.png`. Oorzaak: het oog is 1-2 px en ligt tussen binnenlijnen in 14.
- Jordi 17 dec: "Lombre m5 f01 ogen zijn goed, er moet alleen een pupil in". m10: rechteroogvak [31,26,35,29] (zonder de donkere rand), pupilkleur 20,16,18: pupil (32,26) valt nu midden in het wit. Het linkeroog is in het icoon 1 witte pixel met de pupil erboven; daar past geen pupil in zonder te tekenen. m11 = hetzelfde met gf (oogwit wordt minder). Vel `icoon_pijplijn/vel_jordi_lombre_pupil_17dec.png`.
- Jordi 17 dec: "Lombre goed" -> m10 f01 in af/.
