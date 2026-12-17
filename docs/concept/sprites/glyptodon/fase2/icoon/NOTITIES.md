# Icoon Glyptitan (17 dec, gesprek 10)
- Route: front als model (ICOON_WERKWIJZE §0 nr. 28, 32, 34). Model = de goedgekeurde frontsprite. Oudere pogingen in deze map (route 2, gemini) zijn naslag.
- Onmisbare kenmerken (front/SPEC): bruin schild met lichte band en crème hoorn bovenop, donkergrijs lijf en poten, oranje oog, geringde staart.
- Gezichtstabel: oog `pupil` [12,41,16,43] (oranje oog met zwarte pupil); geen mond.
- Rondes (configs `m<n>.json`, alle rasterfasen in `m<n>/`):
  - m1 pal5: schild bruin 7/6, lijf grijs 2/1/14, hoorn 7/6, oog 13/10 (effen 0,27–0,30)
  - m2: donkerste schildbruin 90→14 als schaduw (zoals Torkoal; effen 0,18–0,22)
- Keurder 17 dec: m1 effen schild (5); kandidaat m2 f11 (6); m2 f10 oog neigt naar lekkend.
- Jordi 17 dec: "Glyptitan 1.2" -> m1 f01 in af/.

## Eerder (naslag, route 2, vervallen)
## Glyptodon fase 2-icoon (route 2, batch B, 28 nov)

Af: `af/icon.png` (32×64, 2 frames, modus P, index 0 transparant), `af/icon_8x.png`, `af/icon_anim.gif`; config in `af/config.json` (`python3 docs/concept/sprites/icoon_proefrit/route2.py <config> icon`), rondes in `r*/`.
- **Palet: pal5** (`.iconPalIndex = 5`). Kleur: pal5; schild 6,7→6, 8,9→7, 5→15; hoorn 2,3→7, 4→3; lijf 13,12→1, 11→14, 10→15; oog 14→10, 15→13.
- Factor: automatisch naar de doelhoogte; zelfde factor horizontaal en verticaal.
- Ogen/fixes: oog 1-op-1: [41,12,2,4] (oranje gloed); geen pixelfixes. Verder alleen automatische ingrepen van route2 (los weg, spikkel, omlijning dicht).
- Rondes: r1 auto, r2 schild 6→14 (grijs: fout), r3 bruin schild, poten 14 (blob), r4 poten 1.
- Check: 13/17 OK (volledig in `check_af.txt`). NEE met reden: binnenlijnen hoog: schildbanden.
- Eigen cijfer: 6.
