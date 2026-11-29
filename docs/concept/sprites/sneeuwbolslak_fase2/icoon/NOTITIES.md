# Clionice-icoon (route 2, batch B, 28 nov)

Af: `af/icon.png` (32×64, 2 frames, modus P, index 0 transparant), `af/icon_8x.png`, `af/icon_anim.gif`; config in `af/config.json` (`python3 docs/concept/sprites/icoon_proefrit/route2.py <config> icon`), rondes in `r*/`.
- **Palet: pal3** (`.iconPalIndex = 3`). Kleur: pal3; ijs 7,6→3, 5,4→6, 3→5, 2→4, 1→15; sjaal 8,9→8; 11→4, 12→5.
- Factor: automatisch naar de doelhoogte; zelfde factor horizontaal en verticaal.
- Ogen/fixes: oog 1-op-1: [45,11,3,3] (zwart met witte glans); geen pixelfixes. Verder alleen automatische ingrepen van route2 (los weg, spikkel, omlijning dicht).
- Rondes: r1 auto, r2 licht (gekozen: front is bleek ijs), r3 donkerder 6→6/4→5 (te blauw), r4 4→5 (te donker en vlekkerig).
- Check: 13/17 OK (volledig in `check_af.txt`). NEE met reden: rond/hoekig: de bevroren bol en vinnen worden trapjes; frame 2: route2-standaard.
- Eigen cijfer: 6.
