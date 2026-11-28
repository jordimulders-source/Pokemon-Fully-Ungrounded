# Pitaling-icoon (route 2, batch B, 28 nov)

Af: `af/icon.png` (32×64, 2 frames, modus P, index 0 transparant), `af/icon_8x.png`, `af/icon_anim.gif`; config in `af/config.json` (`python3 docs/concept/sprites/icoon_proefrit/route2.py <config> icon`), rondes in `r*/`.
- **Palet: pal4** (`.iconPalIndex = 4`). Kleur: pal4; roze 4,5→7, 3,6→13 (schaduw), 2,1,8→15; groen 9,10→4, 11→5; oog amber 13→9, 12→13; 14→3.
- Factor: automatisch naar de doelhoogte; zelfde factor horizontaal en verticaal.
- Ogen/fixes: ogen 1-op-1: [24,19,2,3] en [24,31,2,3] (zwart met glans boven amber); geen pixelfixes. Verder alleen automatische ingrepen van route2 (los weg, spikkel, omlijning dicht).
- Rondes: r1 auto, r2 groen te licht/oog geel, r3 groen 9→14 (grijs: fout), r4 oog amber→9, groen 4/5.
- Check: 13/17 OK (volledig in `check_af.txt`). NEE met reden: breedte 14: smalle front (31 breed); omlijning boven=onder: index 15 rondom.
- Eigen cijfer: 6.
