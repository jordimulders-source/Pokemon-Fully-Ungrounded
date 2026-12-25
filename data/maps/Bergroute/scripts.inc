@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Bergroute_MapScripts::
	.byte 0

Bergroute_EventScript_Tomas::
	trainerbattle_single TRAINER_SIELO_TOMAS, Bergroute_Text_TomasIntro, Bergroute_Text_TomasDefeat
	msgbox Bergroute_Text_TomasPost, MSGBOX_AUTOCLOSE
	end

Bergroute_EventScript_Paloma::
	trainerbattle_single TRAINER_SIELO_PALOMA, Bergroute_Text_PalomaIntro, Bergroute_Text_PalomaDefeat
	msgbox Bergroute_Text_PalomaPost, MSGBOX_AUTOCLOSE
	end

Bergroute_EventScript_Sign1::
	msgbox Bergroute_Text_Sign1, MSGBOX_SIGN
	end

Bergroute_EventScript_Sign2::
	msgbox Bergroute_Text_Sign2, MSGBOX_SIGN
	end

Bergroute_Text_TomasIntro:
	.string "Careful, it gets steep! Let me\n"
	.string "slow you down!$"

Bergroute_Text_TomasDefeat:
	.string "I slowed myself down.$"

Bergroute_Text_TomasPost:
	.string "Up the stairs, then up the other\n"
	.string "stairs. You will notice when it\l"
	.string "turns white.$"

Bergroute_Text_PalomaIntro:
	.string "Is it snow or is it wool? I keep\n"
	.string "picking up the wrong one!$"

Bergroute_Text_PalomaDefeat:
	.string "It was snow. My hands are\n"
	.string "freezing.$"

Bergroute_Text_PalomaPost:
	.string "The wool one walks away. That is\n"
	.string "how you tell.$"

Bergroute_Text_Sign1:
	.string "Uphill: Helado Heights\p"
	.string "Downhill: the city\p"
	.string "Sideways: not recommended$"

Bergroute_Text_Sign2:
	.string "Helado Heights, just ahead. Please\n"
	.string "stamp your feet before entering.$"

