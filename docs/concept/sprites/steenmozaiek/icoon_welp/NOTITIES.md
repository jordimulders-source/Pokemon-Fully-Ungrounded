# Steenjaguar-welp-icoon (route 2, batch B, 28 nov)

Af: `af/icon.png` (32×64, 2 frames, modus P, index 0 transparant), `af/icon_8x.png`, `af/icon_anim.gif`; config in `af/config.json` (`python3 docs/concept/sprites/icoon_proefrit/route2.py <config> icon`), rondes in `r*/`.
- **Palet: pal0** (`.iconPalIndex = 0`). Kleur: pal0 (grijs, greige bestaat niet in de paletten); 1→15, 2→14 (beitellijnen, anders werd het lijf zwart), 3→1, 4,5→2, 14→2; tong 12→10, 13→11, 15→6; oogwit 9,10→3.
- Factor: automatisch naar de doelhoogte; zelfde factor horizontaal en verticaal.
- Ogen/fixes: ogen 1-op-1: [27,11,2,2] en [27,18,2,4] (wit met zwarte pupil); geen pixelfixes. Verder alleen automatische ingrepen van route2 (los weg, spikkel, omlijning dicht).
- Rondes: r1 auto (2→15 = zwart lijf), r2/r3 te donker, r4 4→2 (licht steen), r5 2→15 (te zwart), r6 = r4 met 14→2 (minder losse witte spikkels).
- Check: 14/17 OK (volledig in `check_af.txt`). NEE met reden: omlijning boven: steenlijn is 14/15 door elkaar (front heeft bruingrijze lijn); spiraalreliëfs verdwijnen op deze maat.
- Eigen cijfer: 6.
