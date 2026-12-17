# Icoon Yetitowel (gesprek 8, 17 dec)

- Route: front als model (ICOON_WERKWIJZE §0 nr. 28, 32, 34; wachtrij-route was kijkhoek). Model = de goedgekeurde frontsprite `sneeuwmonster_fase3/af/`.
- Onmisbare kenmerken (front/SPEC):
  - zittende, onderuitgezakte sneeuwyeti, breed
  - meegevormde houten emmer op het hoofd
  - gloeiende stenen op schouders, buik en knieën (grijsblauwe stenen met oranje gloed)
  - halfopen ogen
- Gezichtstabel: ogen `donker` [26,23,30,25] en [32,23,36,25] (lidlijn + pupil), neus `donker` [30,25,31,26], mondhaak `donker` [33,26,34,27] (laatste vak); m2 ogen `gf`.
- Rondes (configs `m<n>.json`, alle rasterfasen in `m<n>/`):
  - m1 pal3: sneeuw 3/6/5/4, grijze stenen 2/1/14 (apart van het blauw), emmer 9/8, gloed 13/10
  - m2 pal3, ogen gf
  - m3 pal3 als m1, donker hout op 14 (emmer werd oranjerood)
- Opmerking: Fijne gezichtslijnen (wenkbrauwen, kaak) vallen bij halveren grotendeels weg.
- m4 pal3 (keurder-reparatie): als m1, 96,140,156 op 5 (teal sneeuwschaduw, geen steen; gaf grijze spikkels).
- Keurder 17 dec (`sneeuwmonster/icoon/KEURING_17dec.md`): alles onder lat A (gezicht nauwelijks te zien); relatief m4 f10 (5, enige met zichtbare ogen), m4 f00, m4 f11. Stenen worden zwarte klompen (steenkern 52,50,58 op 15).
- Vel voor Jordi: `icoon_pijplijn/vel_jordi_gesprek8_17dec.png`, rondes `rondes_yetitowel_17dec.png`. Jordi beslist (§0 nr. 20).
- Jordi 17 dec: "bij de yeti lijn alles goed behalve ogen en gezicht, die zijn niet goed naar verhouding geschaald" (§0 nr. 39). Oorzaak: een oogvak dat scheef op het 2×2-raster valt werd 3×3 i.p.v. 2×2, en maak_varianten koos de fase met het grootste oog. Rondes m<n>g = m<n> met `"ogen_raster"` (half_icoon.py): elk gezichtsvak = ceil(maat/2) blokken met de meeste overlap, rest van het oog via oog_vrij. Gemeten: alle ogen nu op doelmaat in alle fasen.
- Keurder gezicht: in g f10/f11 viel het oogvak (lid + pupil, 2 rijen) op de lidrij → pupil weg. m1h/m3h/m4h: oogvak alleen de pupilrij [26,24,30,25] en [32,24,36,25]; lid via de gewone reductie. Grens: neus (30,25) en mondhaak (33,26) liggen 1 rij onder de pupillen; na halveren raken ze de pupil of staan ze op dezelfde rij (f10/f11: neus tussen de ogen). m2g = m2 (gf verschuift niet). Vel: `icoon_pijplijn/vel_jordi_sneeuwmonster_gezicht_17dec.png`.
- Jordi 17 dec: "Yetitowel 1e, 2e rij" -> m1g f00 in af/.
