@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Bergroute_MapScripts::
	.byte 0

Bergroute_EventScript_Npc1::
	msgbox Bergroute_Text_Npc1, MSGBOX_NPC
	end

Bergroute_EventScript_Npc2::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_WOOLOO, CRY_MODE_NORMAL
	msgbox Bergroute_Text_Npc2, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Bergroute_EventScript_Npc3::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_WOOLOO, CRY_MODE_NORMAL
	msgbox Bergroute_Text_Npc3, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Bergroute_EventScript_Npc4::
	msgbox Bergroute_Text_Npc4, MSGBOX_NPC
	end

Bergroute_EventScript_Nilo::
	trainerbattle_single TRAINER_SIELO_NILO, Bergroute_Text_NiloIntro, Bergroute_Text_NiloDefeat
	msgbox Bergroute_Text_NiloPost, MSGBOX_AUTOCLOSE
	end

Bergroute_EventScript_Tomas::
	trainerbattle_single TRAINER_SIELO_TOMAS, Bergroute_Text_TomasIntro, Bergroute_Text_TomasDefeat
	msgbox Bergroute_Text_TomasPost, MSGBOX_AUTOCLOSE
	end

Bergroute_EventScript_Alma::
	trainerbattle_single TRAINER_SIELO_ALMA, Bergroute_Text_AlmaIntro, Bergroute_Text_AlmaDefeat
	msgbox Bergroute_Text_AlmaPost, MSGBOX_AUTOCLOSE
	end

Bergroute_EventScript_Beto::
	trainerbattle_single TRAINER_SIELO_BETO, Bergroute_Text_BetoIntro, Bergroute_Text_BetoDefeat
	msgbox Bergroute_Text_BetoPost, MSGBOX_AUTOCLOSE
	end

Bergroute_EventScript_Paloma::
	trainerbattle_single TRAINER_SIELO_PALOMA, Bergroute_Text_PalomaIntro, Bergroute_Text_PalomaDefeat
	msgbox Bergroute_Text_PalomaPost, MSGBOX_AUTOCLOSE
	end

Bergroute_EventScript_Abundio::
	trainerbattle_single TRAINER_SIELO_ABUNDIO, Bergroute_Text_AbundioIntro, Bergroute_Text_AbundioDefeat
	msgbox Bergroute_Text_AbundioPost, MSGBOX_AUTOCLOSE
	end

Bergroute_EventScript_Sign1::
	msgbox Bergroute_Text_Sign1, MSGBOX_SIGN
	end

Bergroute_EventScript_Sign2::
	msgbox Bergroute_Text_Sign2, MSGBOX_SIGN
	end

Bergroute_Text_Npc1:
	.string "The wall is for the wind, not for\n"
	.string "the Wooloo. They could walk out\l"
	.string "any time. They never think of it.$"

Bergroute_Text_Npc2:
	.string "Wooloo: Meeeh.$"

Bergroute_Text_Npc3:
	.string "Wooloo: Meh.$"

Bergroute_Text_Npc4:
	.string "It breathes cold air, that cave.\n"
	.string "In summer half the city comes up\l"
	.string "here to stand in front of it.$"

Bergroute_Text_NiloIntro:
	.string "I'm guarding this bridge. Nobody\n"
	.string "asked me to.$"

Bergroute_Text_NiloDefeat:
	.string "The bridge is yours.$"

Bergroute_Text_NiloPost:
	.string "My brother guards the one\n"
	.string "upstream. He takes it less\l"
	.string "seriously, so he isn't there.$"

Bergroute_Text_TomasIntro:
	.string "Careful, it gets steep! Let me\n"
	.string "slow you down!$"

Bergroute_Text_TomasDefeat:
	.string "I slowed myself down.$"

Bergroute_Text_TomasPost:
	.string "Up the stairs, then up the other\n"
	.string "stairs. You will notice when it\l"
	.string "turns white.$"

Bergroute_Text_AlmaIntro:
	.string "Shh. If you listen, you can hear\n"
	.string "the waterfall.$"

Bergroute_Text_AlmaDefeat:
	.string "I heard that one land.$"

Bergroute_Text_AlmaPost:
	.string "There are places on this mountain\n"
	.string "you can only slide into. I sat on\l"
	.string "one for a whole afternoon.$"

Bergroute_Text_BetoIntro:
	.string "I'm racing my brother to the snow!\n"
	.string "You're not him!$"

Bergroute_Text_BetoDefeat:
	.string "He's going to win now.$"

Bergroute_Text_BetoPost:
	.string "He took the stairs. I took the\n"
	.string "grass. I think about that a lot.$"

Bergroute_Text_PalomaIntro:
	.string "Is it snow or is it wool? I keep\n"
	.string "picking up the wrong one!$"

Bergroute_Text_PalomaDefeat:
	.string "It was snow. My hands are\n"
	.string "freezing.$"

Bergroute_Text_PalomaPost:
	.string "The wool one walks away. That is\n"
	.string "how you tell.$"

Bergroute_Text_AbundioIntro:
	.string "You came all the way up for the\n"
	.string "view? So did I. Forty years ago.$"

Bergroute_Text_AbundioDefeat:
	.string "Still a good view.$"

Bergroute_Text_AbundioPost:
	.string "Everyone who gets here puts a\n"
	.string "stone on the pile. It was a small\l"
	.string "pile once.$"

Bergroute_Text_Sign1:
	.string "Uphill: Helado Heights\p"
	.string "Downhill: La Caltura\p"
	.string "Loose earth: down only$"

Bergroute_Text_Sign2:
	.string "Helado Heights, just ahead. Please\n"
	.string "stamp your feet before entering.$"

