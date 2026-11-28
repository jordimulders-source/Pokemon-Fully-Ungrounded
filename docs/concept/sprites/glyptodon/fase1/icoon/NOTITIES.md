# Glyptodon fase 1-icoon (route 2, batch B, 28 nov)

Af: `af/icon.png` (32×64, 2 frames, modus P, index 0 transparant), `af/icon_8x.png`, `af/icon_anim.gif`; config in `af/config.json` (`python3 docs/concept/sprites/icoon_proefrit/route2.py <config> icon`), rondes in `r*/`.
- **Palet: pal0** (`.iconPalIndex = 0`). Kleur: pal0; 1,12,5→15, 2,6→14, 3,8,7→1, 4,9,10,13→2, 11→3.
- Factor: automatisch naar de doelhoogte; zelfde factor horizontaal en verticaal.
- Ogen/fixes: oog 1-op-1: [48,12,2,2]; geen pixelfixes. Verder alleen automatische ingrepen van route2 (los weg, spikkel, omlijning dicht).
- Rondes: r1 auto, r2 grijsladder met licht bovenop het schild.
- Check: 12/17 OK (volledig in `check_af.txt`). NEE met reden: binnenlijnen hoog: schildrand en poten zijn lijnrijk (front idem).
- Eigen cijfer: 6.5.
