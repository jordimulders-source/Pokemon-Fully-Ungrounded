# Icoon Glyptot (17 dec, gesprek 10)
- Route: front als model (ICOON_WERKWIJZE §0 nr. 28, 32, 34). Model = de goedgekeurde frontsprite. Oudere pogingen in deze map (route 2, gemini) zijn naslag.
- Onmisbare kenmerken (front/SPEC): grijze glyptodont-welp: koepelschild met tan rand, donkergrijze kop en poten, geringde staart.
- Gezichtstabel: oog `glans` [12,48,14,50] (zwart oog met witte glans); geen mond in de front.
- Rondes (configs `m<n>.json`, alle rasterfasen in `m<n>/`):
  - m1 pal5: schild 2/1, lijf 1/14, rand tan 7, staartringen 6 (effen 0,28–0,31: schild effen)
  - m2: 144→1 (effener, 0,33)
  - m3: 98→14 (nauwelijks verschil)
  - m4: 85→14: schild 2/1/14, lijf los (effen 0,15)
- Keurder 17 dec: m1–m3 effen schild (4,5–5); kandidaat m4 f00 en m4 f11 (6).
- Jordi 17 dec: "Glyptot mist een goed oog" (§0 nr. 39). m5 = m4 met oog `gf` [11,47,15,51] (pupil 15 + glans 3 zoals Game Freak). Keurder: m5 beter dan m4; kandidaat m5 f10 (7); f00/f01 pupil boven de glans, zwak. Vel `icoon_pijplijn/vel_glyptot_oog_17dec.png`. Max 5 rondes bereikt.
- Jordi 17 dec: "Glyptot linksonder moet het witte oog omringd worden deels met zwart, dan is die goed" (§0 nr. 40) -> m6 = m5 f00 + fixes (7,24) en (6,25) in 15 -> af/.

## Eerder (naslag, route 2, vervallen)
## Glyptodon fase 1-icoon (route 2, batch B, 28 nov)

Af: `af/icon.png` (32×64, 2 frames, modus P, index 0 transparant), `af/icon_8x.png`, `af/icon_anim.gif`; config in `af/config.json` (`python3 docs/concept/sprites/icoon_proefrit/route2.py <config> icon`), rondes in `r*/`.
- **Palet: pal0** (`.iconPalIndex = 0`). Kleur: pal0; 1,12,5→15, 2,6→14, 3,8,7→1, 4,9,10,13→2, 11→3.
- Factor: automatisch naar de doelhoogte; zelfde factor horizontaal en verticaal.
- Ogen/fixes: oog 1-op-1: [48,12,2,2]; geen pixelfixes. Verder alleen automatische ingrepen van route2 (los weg, spikkel, omlijning dicht).
- Rondes: r1 auto, r2 grijsladder met licht bovenop het schild.
- Check: 12/17 OK (volledig in `check_af.txt`). NEE met reden: binnenlijnen hoog: schildrand en poten zijn lijnrijk (front idem).
- Eigen cijfer: 6.5.
