# Terreurvogel fase 1-icoon (route 2, batch B, 28 nov)

Af: `af/icon.png` (32×64, 2 frames, modus P, index 0 transparant), `af/icon_8x.png`, `af/icon_anim.gif`; config in `af/config.json` (`python3 docs/concept/sprites/icoon_proefrit/route2.py <config> icon`), rondes in `r*/`.
- **Palet: pal5** (`.iconPalIndex = 5`). Kleur: pal5; lijf 6,7,8→6, 5,2,4→14, 1,11→15; gezicht 14,9→7, buik 10→3; snavel 3→1; poten 12→10, 13→13; oog 15→9.
- Factor: automatisch naar de doelhoogte; zelfde factor horizontaal en verticaal.
- Ogen/fixes: oog 1-op-1: [26,29,3,3] (geel met zwarte pupil); geen pixelfixes. Verder alleen automatische ingrepen van route2 (los weg, spikkel, omlijning dicht).
- Rondes: r1 auto, r2 bruin (gekozen), r3 lijf 6→14 (grijs: fout), r4 gezicht grijs, r5 buik tan (geen contrast).
- Check: 12/17 OK (volledig in `check_af.txt`). NEE met reden: binnenlijnen hoog: veel donkere veerlijnen in de front.
- Eigen cijfer: 6.
