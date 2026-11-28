# Impyre-icoon (route 2, batch B, 28 nov)

Af: `af/icon.png` (32×64, 2 frames, modus P, index 0 transparant), `af/icon_8x.png`, `af/icon_anim.gif`; config in `af/config.json` (`python3 docs/concept/sprites/icoon_proefrit/route2.py <config> icon`), rondes in `r*/`.
- **Palet: pal5** (`.iconPalIndex = 5`). Kleur: pal5; zwart lijf 1,2,5,9→15, 3→14, 4,15→1; vuur 7→13, 8→9, 6,12,14→10; broek 10,11→6; oogwit 13→3.
- Factor: automatisch naar de doelhoogte; zelfde factor horizontaal en verticaal.
- Ogen/fixes: ogen 1-op-1: [32,16,2,3] en [32,24,2,5]; pixelfix (19,21)→15: staartlijn verbindt de losse staartvlam weer met de staart (1 px dunne staart viel weg). Verder alleen automatische ingrepen van route2 (los weg, spikkel, omlijning dicht).
- Rondes: r1 auto (pal3), r2 pal5, r3 2× (slechter: kop vol zwart), r4 = r2 + staartfix.
- Check: 15/17 OK (volledig in `check_af.txt`). NEE met reden: frame 2: route2-standaard.
- Eigen cijfer: 6.
