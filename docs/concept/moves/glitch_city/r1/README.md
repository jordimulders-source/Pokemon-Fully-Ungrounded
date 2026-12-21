# Glitch City – animatie ronde 1 (goedgekeurd, Jordi, 21 dec: "akkoord")

GIF's: `glitch_city_malhydra.gif` (Malhydra van de speler), `glitch_city_vijand_malhydra.gif` (Malhydra als tegenstander).
Code: `data/battle_anim_scripts_fu_glitch_city.s` (`gBattleAnimMove_GlitchCity`) + `src/battle_anim_fu_glitch_city.c`.
Beeld: `graphics/battle_anims/backgrounds/fu_glitch_city/` (de stad), `graphics/battle_anims/sprites/fu_glitch_types.png` (typeblokjes) en `fu_glitch_blocks.png` (pixelblokken).

Jordi: "bouw een animatie voor glitch city en ga goed los". Wat er gebeurt (3,8 s):
1. **Besmetting.** Malhydra flitst cyaan, magenta en geel; pixelblokken springen op een raster van hem weg. De echte achtergrond van het gevecht gaat vanaf Malhydra kolom voor kolom kapot: verkeerde tegels, verkeerd palet, scheuren.
2. **De stad.** Het beeldgeheugen wordt overschreven met een kapotte stad van echte kaarttegels (deuren, daken, het dak van het Pokémon Center, gymbord, bomen) in verticale stroken met zwarte gaten, zoals de Glitch City uit Red/Blue.
3. **De typetabel.** Twaalf typeblokjes uit de game verschijnen om de beurt en klappen samen met de stad op hun kop. Op het kantelpunt gaan stad en Pokémon in negatief. Dat is wat de move doet.
4. **Terug.** Harde knip met witte flits, de laatste scheuren doven uit.

**Blijvend:** zolang Glitch City duurt staan er kapotte blokken en resten van de stad in de achtergrond (ook na het tasmenu). Na vijf beurten is de achtergrond weer heel.
Met een terrein actief staan er alleen verwisselde tegels, geen resten van de stad (terreinachtergronden gebruiken alle tegels zelf).

Beide battlers blijven op hun plek. Getest in de emulator: speler, tegenstander, dubbelgevecht, tasmenu, einde na vijf beurten.
Geluid: PC aan, Tri Attack, foutpiep, Screech, balletjes (blokjes), Teleport (kantelen), klap, PC uit.
