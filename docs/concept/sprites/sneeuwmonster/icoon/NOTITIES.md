# Icoon Sloshie (gesprek 8, 17 dec)

- Route: front als model (ICOON_WERKWIJZE §0 nr. 28, 32, 34; wachtrij-route was kijkhoek). Model = de goedgekeurde frontsprite `sneeuwmonster/af/`.
- Onmisbare kenmerken (front/SPEC):
  - witte sneeuwpop met kuif-punt bovenop
  - twee ronde donkere knopen (stenen) op de buik
  - ronde donkere ogen met glans onder, geen mond
- Gezichtstabel: ogen `glans` [23,22,27,26] en [30,23,34,27] (rond donker oog 4×4, glans onderin); m2 `donker` (Snorunt: icon_gba zonder glans). Geen mond (SPEC: besloten).
- Rondes (configs `m<n>.json`, alle rasterfasen in `m<n>/`):
  - m1 pal3: sneeuw 3/6/5/4, lijn 15, knopen 1/14/15, ogen glans
  - m2 pal3, ogen donker
  - m3 pal3, 208,226,244 op 6 (meer schaduw)
- Opmerking: m3 haalt effen.py 0,25-0,34 (lichtblauw vlak); m1/m2 0,18-0,21.
- Keurder 17 dec (`KEURING_17dec.md`): top m1 f10 (6), m1 f01 (6), m3 f10 (6); f00/f11 van alle rondes: oog als '+'-kruisje; glans valt weg.
- Vel voor Jordi: `icoon_pijplijn/vel_jordi_gesprek8_17dec.png`, rondes `rondes_sloshie_17dec.png`. Wacht op Jordi.
- Jordi 17 dec: "bij de yeti lijn alles goed behalve ogen en gezicht, die zijn niet goed naar verhouding geschaald" (§0 nr. 39). Oorzaak: een oogvak dat scheef op het 2×2-raster valt werd 3×3 i.p.v. 2×2, en maak_varianten koos de fase met het grootste oog. Rondes m<n>g = m<n> met `"ogen_raster"` (half_icoon.py): elk gezichtsvak = ceil(maat/2) blokken met de meeste overlap, rest van het oog via oog_vrij. Gemeten: alle ogen nu op doelmaat in alle fasen.
- Keurder gezicht (`KEURING_gezicht_17dec.md`): g-ogen op maat; m1g/m3g glans kwam uit sneeuwhoek (23,22)/(30,23) → m1h/m3h met vakken [23,23,27,26] en [30,24,34,27]. Vel: `icoon_pijplijn/vel_jordi_sneeuwmonster_gezicht_17dec.png`.
- Jordi 17 dec: "Sloshie laatste 2e rij" -> m1g f11 in af/.
