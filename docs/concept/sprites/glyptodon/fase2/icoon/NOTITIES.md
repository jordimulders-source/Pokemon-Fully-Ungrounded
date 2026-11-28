# Glyptodon fase 2-icoon (route 2, batch B, 28 nov)

Af: `af/icon.png` (32×64, 2 frames, modus P, index 0 transparant), `af/icon_8x.png`, `af/icon_anim.gif`; config in `af/config.json` (`python3 docs/concept/sprites/icoon_proefrit/route2.py <config> icon`), rondes in `r*/`.
- **Palet: pal5** (`.iconPalIndex = 5`). Kleur: pal5; schild 6,7→6, 8,9→7, 5→15; hoorn 2,3→7, 4→3; lijf 13,12→1, 11→14, 10→15; oog 14→10, 15→13.
- Factor: automatisch naar de doelhoogte; zelfde factor horizontaal en verticaal.
- Ogen/fixes: oog 1-op-1: [41,12,2,4] (oranje gloed); geen pixelfixes. Verder alleen automatische ingrepen van route2 (los weg, spikkel, omlijning dicht).
- Rondes: r1 auto, r2 schild 6→14 (grijs: fout), r3 bruin schild, poten 14 (blob), r4 poten 1.
- Check: 13/17 OK (volledig in `check_af.txt`). NEE met reden: binnenlijnen hoog: schildbanden.
- Eigen cijfer: 6.
