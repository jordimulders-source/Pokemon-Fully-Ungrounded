# Full Steam – animatie ronde 1

GIF: `full_steam_hexpress.gif` (Hexpress gebruikt hem, tegenstander Slowpoke).
Code: `data/battle_anim_scripts_fu_i.s` (`gBattleAnimMove_FullSteam`) + `src/battle_anim_fu_i.c`.

Wat er gebeurt (±3,4 s; beide sprites blijven op hun plek, alleen het doelwit schudt kort):
1. Drie stoomstoten rond de gebruiker, steeds sneller na elkaar (tsjoek… tsjoek.. tsjoek).
2. Volle stoom: de high-speed-achtergrond, roetgrijs getint, raast voorbij; achter de gebruiker blijft een witte stoomsliert hangen.
3. Een stoomwolk dendert in een rechte lijn naar het doelwit.
4. Inslag: witte flits, zilvergrijze inslagster, het doelwit schudt, staalsplinters vliegen vooruit en omhoog weg, stoom puft alle kanten op, en een tweede metalen tik (Harden-geluid).

Kleuren: witte stoom (gray_smoke omgekleurd), staalgrijze splinters (torn_metal), zilveren inslag, donkergrijze achtergrond.
(Tijdens het maken eerst geprobeerd met de gewone, lichtblauwe high-speed-achtergrond: daarop viel de witte stoom weg, daarom roetgrijs.)
