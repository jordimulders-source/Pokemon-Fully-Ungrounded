# Icoon Saunowman (gesprek 8, 17 dec)

- Route: front als model (ICOON_WERKWIJZE §0 nr. 28, 32, 34; wachtrij-route was kijkhoek). Model = de goedgekeurde frontsprite `sneeuwmonster_fase2/af/`.
- Onmisbare kenmerken (front/SPEC):
  - sneeuwman met houten saunaemmer op het hoofd (grijze band)
  - twee gloeiende stenen op de buik (oranje rand)
  - tevreden dichte ogen, golvende mond
- Gezichtstabel: ogen `donker` [21,19,25,24] en [30,20,35,25] (dicht oog: grijs met donkere lidlijn), mond `donker` [21,25,35,27] (golvende lijn, laatste vak). In pal3 blijft de mond donkerblauw 4: KEUZE zegt WEG (telt alleen 14/15), de lijn staat er wel.
- Rondes (configs `m<n>.json`, alle rasterfasen in `m<n>/`):
  - m1 pal3: sneeuw 3/6/5/4, emmer 9/8, band 14/2, stenen 13/10/15
  - m2 pal5: emmer 7/6, stenen rood 10 / oranje 13 / geel 9, sneeuw 3/2/1
  - m3 pal3, donker hout op 14 (m1: emmer werd rood)
  - m4 pal3 als m3, sneeuw een trede donkerder (m1-m3: 31-40 % wit in één vlak; m4 17-24 %)
- Opmerking: Emmerhout heeft in pal3 geen bruin (alleen tan 9), in pal5 wel maar daar is de sneeuw grijs i.p.v. blauw.
- m5 pal5 (keurder-reparatie): als m2 (houten emmer 7/6), sneeuw 208,226,244 op 2, 162,191,222 op 1.
- Keurder 17 dec (`sneeuwmonster/icoon/KEURING_17dec.md`): top m5 f01 (6,5), m4 f01 (6,5), m5 f11 (6); m1–m3 effen wit; stenen blijven zwak; te hoog (28–29).
- Vel voor Jordi: `icoon_pijplijn/vel_jordi_gesprek8_17dec.png`, rondes `rondes_saunowman_17dec.png`. Wacht op Jordi.
- Jordi 17 dec: "bij de yeti lijn alles goed behalve ogen en gezicht, die zijn niet goed naar verhouding geschaald" (§0 nr. 39). Oorzaak: een oogvak dat scheef op het 2×2-raster valt werd 3×3 i.p.v. 2×2, en maak_varianten koos de fase met het grootste oog. Rondes m<n>g = m<n> met `"ogen_raster"` (half_icoon.py): elk gezichtsvak = ceil(maat/2) blokken met de meeste overlap, rest van het oog via oog_vrij. Gemeten: alle ogen nu op doelmaat in alle fasen.
  Saunowman: `"ogen_raster": [0,1]` (alleen de ogen); de golvende mond over 2 rijen werd vastgezet op 1 blokrij 4–5 px i.p.v. 7.
- Keurder gezicht (`sneeuwmonster/icoon/KEURING_gezicht_17dec.md`): ogen op maat; beste m4g f10 / m5g f10 (enige fase met golvende mond), m4g f01. f01/f11 g = gelijk aan de oude ronde. Vel: `icoon_pijplijn/vel_jordi_sneeuwmonster_gezicht_17dec.png`.
- Jordi 17 dec: "Saunowman 2e in de 8e rij" -> m4g f01 in af/.
