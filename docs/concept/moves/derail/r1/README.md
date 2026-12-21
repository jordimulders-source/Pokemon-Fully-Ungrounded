# Derail – animatie ronde 1

GIF's: `derail_hexpress.gif` (Hexpress gebruikt hem), `derail_wagogogon.gif` (Wagogogon, rugkant goed te zien). Tegenstander Slowpoke.
Code: `data/battle_anim_scripts_fu_i.s` (`gBattleAnimMove_Derail`) + `src/battle_anim_fu_i.c`.

Wat er gebeurt (±3,2 s; beide sprites blijven op hun plek, alleen korte schud bij inslag en terugslag):
1. De gebruiker licht spookgroen op en een paar groene spookvlammen schieten om hem heen op.
2. De achtergrond wordt de high-speed-achtergrond, groen getint, die voorbij raast; achter de gebruiker blijven groene spookvlammen en losgerammelde roestige schrootdelen achter (gerammel-geluid).
3. Een stroom groen spookvuur dendert in een rechte lijn naar het doelwit.
4. Inslag: witte flits, groene inslagster(ren), het doelwit schudt, roestig schroot vliegt vooruit en omhoog weg, spookvlammen spatten rond.
5. Terugslag: de gebruiker flitst roestrood (de groene gloed is weg), schudt kort en verliest zelf ook wat schroot.

Kleuren: spookgroen (paars vlammetje omgekleurd), roestbruin schroot (torn_metal omgekleurd), groene inslag.
