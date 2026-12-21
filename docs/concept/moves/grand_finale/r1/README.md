# Grand Finale – animatie ronde 1

GIF: `grand_finale_pyrowyrm.gif` (Pyrowyrm gebruikt hem, tegenstander Slowpoke).
Code: `data/battle_anim_scripts_fu_j.s` (`gBattleAnimMove_GrandFinale`) + `src/battle_anim_fu_j.c`.
Vuurwerkframes: `graphics/battle_anims/sprites/fu_firework_big.png` (64×64, 8 frames), `fu_firework_small.png` (32×32, 8 frames), `fu_firework_spark.png` (8×8, vonken), gemaakt naar Jordi's referentie `docs/concept/sprites/vuurwerk/referentie_vuurwerk_pixelart.png`: losse, onderbroken stralen van ongelijke lengte, felle pixels langs en aan het eind, leeg midden, hangende sporen.

Wat er gebeurt (±4 s inclusief het in- en uitfaden van de achtergrond; beide sprites blijven op hun plek, alleen het doelwit schudt kort):
1. Het wordt nacht: sterrenhemel (BG_COSMIC, extra donkerblauw getint). Pyrowyrm gloeit kort oranje op.
2. Voorspel: drie vuurpijlen na elkaar schieten vanaf Pyrowyrm omhoog en remmen af boven/naast het doelwit, met een spoor van hangende vonkjes. Ze barsten open: goud (klein), rood (klein), roze (groot). Elke barst kleurt de hemel kort in zijn kleur.
3. Finale: drie grote pijlen tegelijk, drie grote barsten (goud, rood, roze) vlak na elkaar rond het doelwit, witte flits over hemel en doelwit, het doelwit schudt.
4. Een bui vonken in alle drie de kleuren regent op het doelwit neer; daarna komt de gewone achtergrond terug.

Barst (per kleur hetzelfde frame, kleur uit het palet): kernflits → stralen schieten uit → vol open met leeg midden → stralen zakken, alleen de koppen blijven met hangende sporen → uitdoven.

Kleuren: goud RGB(31,22,2)–wit, rood RGB(31,8,5)–wit, roze RGB(31,10,23)–wit (elk een ramp van 6 tinten), donkerblauwe nachthemel.
Geluid: Ember (opgloeien), Razor Wind (afschieten), Mega Kick (knal), Explosion (grote knal), Flame Wheel (finale-pijlen), Swift (vonkenregen).
Getest: enkel gevecht en dubbelgevecht (geen crash, geen verkeerde kleuren). Pyrowyrm als tegenstander (gespiegeld) niet opgenomen: `movegif.py` kan alleen de speler laten aanvallen; de posities worden uit de battler-coördinaten berekend en de x-richting gespiegeld.
