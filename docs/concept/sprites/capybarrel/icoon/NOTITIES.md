# Capybarrel-icoon (route 2, batch B, 28 nov)

Af: `af/icon.png` (32×64, 2 frames, modus P, index 0 transparant), `af/icon_8x.png`, `af/icon_anim.gif`; config in `af/config.json` (`python3 docs/concept/sprites/icoon_proefrit/route2.py <config> icon`), rondes in `r*/`.
- **Palet: pal5** (`.iconPalIndex = 5`). Kleur: pal5; vacht 3→7, 4,5→6, 2→14, 1,8→15; ton 9→7, 10→13, 11→10; banden/snuit 6→1, 7,14→14; tanden 13→3.
- Factor: automatisch naar de doelhoogte; zelfde factor horizontaal en verticaal.
- Ogen/fixes: oog 1-op-1: [34,23,3,3]; tanden als oog-uitzondering 1-op-1: [44,12,2,1] (onmisbaar kenmerk, anders verdwenen); geen pixelfixes. Verder alleen automatische ingrepen van route2 (los weg, spikkel, omlijning dicht).
- Rondes: r1 auto, r2 pal5, r3 lichtere vacht (te bleek), r4 = r2 + tanden.
- Check: 13/17 OK (volledig in `check_af.txt`). NEE met reden: hoekig/rond: ton is recht (front idem).
- Eigen cijfer: 6.

## 17 dec: front als model (§0 nr. 28, 32–34)
- Route: front `capybarrel/af/capybarrel.png` (half_icoon + maak_varianten).
- Onmisbaar (SPEC): capibarakop met grijze snuit en tanden; blij zwart oog (Flareon-oog); liggende houten ton om het lijf met grijze banden; vier poten.
- Gezichtstabel: oog = zwart (32,20,28), vak [23,34,26,37] `donker`. Mond/tanden: geen vak (gewone reductie; tanden blijven in fase ox1).
- Palet pal5 (zoals Capykart). f1: vacht 7/6 + bruinlijn 14, ton 13/10, banden/snuit 1/14/15. f2: vacht midden → 7 (lichter).
- Keurder (17 dec): f1/f2 f00 en f01 kandidaat (f01: tanden 2 px), f10/f11 5,5 (tanden weg). Geen vlekken. Wacht op Jordi (vel `icoon_pijplijn/vel_gesprek7_alle_rondes_17dec.png`).
- 17 dec: **af** = f2 fase oy0 ox0 (Jordi: "Capybarrel 2 2e rij"), in `icoon/af/`.
