# Globsnail-icoon (route 2, batch B, 28 nov)

Af: `af/icon.png` (32×64, 2 frames, modus P, index 0 transparant), `af/icon_8x.png`, `af/icon_anim.gif`; config in `af/config.json` (`python3 docs/concept/sprites/icoon_proefrit/route2.py <config> icon`), rondes in `r*/`.
- **Palet: pal3** (`.iconPalIndex = 3`). Kleur: pal3; lijf/bol 8,7,6→3, 14,4→6, 3→5, 2,5→4, 13→1; bolrand-band 9→8 (rood), 10→7 (roze, lichtkant links); huisje 11,12→9.
- Factor: automatisch naar de doelhoogte; zelfde factor horizontaal en verticaal.
- Ogen/fixes: ogen 1-op-1: [31,10,4,4] en [31,18,4,4] (steeloogjes met wit, pupil en bovenrand); geen pixelfixes. Verder alleen automatische ingrepen van route2 (los weg, spikkel, omlijning dicht).
- Rondes: r1 auto, r2 band 9→14/10→8 (grijs-oranje, te vlak), r3 band rood/roze, ogen als dambord; r4 ogen met bovenrand = af.
- Check: 12/17 OK (volledig in `check_af.txt`). NEE met reden: rond/hoekig: bol en slakkenhuis hebben rechte stukken na schrappen; omlijning boven = blauwe bolrand (front idem); binnenlijnen laag: glazen bol zonder lijnen (front idem).
- Eigen cijfer: 6.

## 17 dec: front als model (§0 nr. 28, 32–34)
- Route: front `sneeuwbolslak/af/sneeuwbolslak.png`.
- Onmisbaar (SPEC): sneeuwbol als huisje met een huisje en vlokken erin; rode sjaal/voet; slakkenlijf; ogen op steeltjes (Surskit-oog).
- Gezichtstabel: twee ogen op steeltjes (zwarte bal met wit). f1 `glans` [9,32,14,36]/[18,32,23,36]; f2 `pupil` [10,32,14,36]/[18,32,22,36]; f3 `gf`; f4 `licht`. Alle WEG volgens script: de ogen zitten op de omtrek (steeltjes); per §3 zo naar de keurder. Geen mond.
- Palet pal3. f1: kop 2 (grijze vlek), sjaal 7/8 (roze/rood); f2–f4: kop 3, sjaal 8.
- Keurder (17 dec): WEG in KEUZE.txt is vals alarm (steelogen = donker bolletje met witte glans). f1 vlekken (grijze kop, roze sjaal), 5. f2 alle fasen kandidaat (f00 7). f3 kandidaat (6–6,5). f4 = f2 in f00/f10/f11 (§0 nr. 36). Wacht op Jordi.
- 17 dec: **af** = f1 fase oy0 ox1 (Jordi: "globsnail 3 bovenste"), in `icoon/af/`.
