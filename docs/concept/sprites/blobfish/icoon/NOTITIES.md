# Gumfish-icoon (route 2, batch B, 28 nov)

Af: `af/icon.png` (32×64, 2 frames, modus P, index 0 transparant), `af/icon_8x.png`, `af/icon_anim.gif`; config in `af/config.json` (`python3 docs/concept/sprites/icoon_proefrit/route2.py <config> icon`), rondes in `r*/`.
- **Palet: pal1** (`.iconPalIndex = 1`). Kleur: pal1; rood 4,6→13, licht 9,10,11→7 (roze), wit 13→3, 1,2→15. Geen enkel icoonpalet heeft donkerrood: schaduw kan alleen grijs (r1: lelijke grijze vlekken) of niets. Daarom plat rood met roze licht linksboven (zoals Voltorb).
- Factor: 0.54; zelfde factor horizontaal en verticaal.
- Ogen/fixes: ogen 1-op-1: [41,9,2,2] en [45,19,2,2] (witte glans + zwarte pupil); factor 0,54 (i.p.v. 0,559) zodat de breedte 27 blijft. Verder alleen automatische ingrepen van route2 (los weg, spikkel, omlijning dicht).
- Rondes: r1 auto (grijs), r2 pal1, r3 pal0 (oranjer), r4 pal2 (magenta: fout), r5 = r2, r6 factor 0,54.
- Check: 11/17 OK (volledig in `check_af.txt`). NEE met reden: kleuren 4 en weinig binnenlijnen: paletbeperking (geen donkerrood); front is een gladde winegum.
- Eigen cijfer: 6.
- 29 nov: af-icoon gekopieerd uit graphics_proef/icoon_af/gumfish_icon.png (pal0, Jordi 27 nov: "ja ik vind gumfish prima zo"), zodat de wachtrij hem als af ziet.
