# Mamallpa-icoon (16 dec)
- Route: `front` (Jordi, 16 dec: "Frontsprites als model"; ICOON_WERKWIJZE §0 nr. 28). Model = de goedgekeurde frontsprite.
- Onmisbare kenmerken (front/SPEC): berg-moeder in mantel met witte sneeuwkap, stenen gezicht (neutraal masker) met twee ogen en een mondlijn; mantel in banden rood/oker/groen (Vinicunca); uitgestoken hand links.
- Gezichtstabel: ogen `donker` [23,18,26,20] en [29,18,32,20] (donker oog met witte rand eronder, strak om het zwart); mond = lijn `donker` [25,24,28,25].
- Rondes: m1 pal0, m2 pal5; m3/m4 = m1/m2 met mantelschaduw in de groene familie (grijze vlek weg) en gezichtslijnen 116,104,90 -> 14. Configs: `m<n>.json`; alle rasterfasen in `m<n>/varianten_8x.png`.
- 17 dec, Jordi koos m4 f00; "De ogen ontbreken telkens". m5 = m4 + gezichtsschaduw 116,104,90 -> 1, oogvakken alleen het zwart [23,18,26,19]/[29,18,32,19], `oog_vrij` [20,15,34,22].
- 17 dec, Jordi: "je vertaalt de ogen naar een icoon zoals dat bij andere sprites gebeurt". m7: ogen als `gf` (pupilpixel op de plek van het zwart in het model, witpixel aan de kant van het wit, rest van het vak de kopkleur), zoals de officiële iconen (studie: Poliwrath, Poliwhirl, Hitmonchan, Hitmonlee, Mr. Mime, Jynx). Pogingen m6 (pupil zoals Kunturay) e.d. op `icoon_pijplijn/vel_jordi_pupil_17dec.png`.

## 17 dec: ogen per soort (§0 nr 31)
- m8: zwart oog + wit eronder als twee pixels per oog; m9: alleen een zwarte pupilpixel (15). f00/f10: linkeroog valt weg (WEG). Op `vel_jordi_ogen_per_soort_17dec.png`.
- Jordi 17 dec: "Mamallpa 2e van links rechteroog goed maar linker niet" (= m8 f00). m10/m11/m12: alleen het linkeroogvak anders; in f00 blijft het linkeroog WEG (oog raakt de gezichtsrand). Op `vel_jordi_ogen_per_soort2_17dec.png`.
- m10/m11/m12 f00 gelijk aan m8 (niet getoond). Oorzaak: de lichte pixel onder het linkeroog lag op twee blokken, ook aan de buitenkant. m15: linkeroog gespiegeld aan het rechter (wit alleen binnen, x24-25; oog_vrij vanaf x24). m13: oog_vrij alleen rechts; m14: zonder oog_vrij.
- Jordi 17 dec: "Mamallpa m15 f01" -> af/.
