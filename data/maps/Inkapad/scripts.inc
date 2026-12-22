@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Inkapad_MapScripts::
	.byte 0

Inkapad_EventScript_Npc1::
	msgbox Inkapad_Text_Npc1, MSGBOX_NPC
	end

Inkapad_EventScript_Npc2::
	msgbox Inkapad_Text_Npc2, MSGBOX_NPC
	end

Inkapad_EventScript_Npc3::
	msgbox Inkapad_Text_Npc3, MSGBOX_NPC
	end

Inkapad_EventScript_Prudencio::
	trainerbattle_single TRAINER_SIELO_PRUDENCIO, Inkapad_Text_PrudencioIntro, Inkapad_Text_PrudencioDefeat
	msgbox Inkapad_Text_PrudencioPost, MSGBOX_AUTOCLOSE
	end

Inkapad_EventScript_Leocadio::
	trainerbattle_single TRAINER_SIELO_LEOCADIO, Inkapad_Text_LeocadioIntro, Inkapad_Text_LeocadioDefeat
	msgbox Inkapad_Text_LeocadioPost, MSGBOX_AUTOCLOSE
	end

Inkapad_EventScript_Wenceslao::
	trainerbattle_single TRAINER_SIELO_WENCESLAO, Inkapad_Text_WenceslaoIntro, Inkapad_Text_WenceslaoDefeat
	msgbox Inkapad_Text_WenceslaoPost, MSGBOX_AUTOCLOSE
	end

Inkapad_EventScript_Sign1::
	msgbox Inkapad_Text_Sign1, MSGBOX_SIGN
	end

Inkapad_EventScript_Sign2::
	msgbox Inkapad_Text_Sign2, MSGBOX_SIGN
	end

Inkapad_EventScript_Sign3::
	msgbox Inkapad_Text_Sign3, MSGBOX_SIGN
	end

Inkapad_Text_Npc1:
	.string "North are the ruins nobody lives\n"
	.string "in. The big temple there has a\l"
	.string "very inviting doorway.\p"
	.string "I did not go in. It smelled of\n"
	.string "breath.$"

Inkapad_Text_Npc2:
	.string "Left foot, right foot. That is the\n"
	.string "whole secret, dear.$"

Inkapad_Text_Npc3:
	.string "NATU: ...$"

Inkapad_Text_PrudencioIntro:
	.string "Every stone here has a story! This\n"
	.string "one is about you losing!$"

Inkapad_Text_PrudencioDefeat:
	.string "I misread it.$"

Inkapad_Text_PrudencioPost:
	.string "The houses are empty. Somebody\n"
	.string "still sweeps them.$"

Inkapad_Text_LeocadioIntro:
	.string "This road was made for messengers!\n"
	.string "They ran for days! I got tired at\l"
	.string "the first stairs!$"

Inkapad_Text_LeocadioDefeat:
	.string "Now I am tired and beaten.$"

Inkapad_Text_LeocadioPost:
	.string "They carried news in knots. I\n"
	.string "tried it. I sent my mother a very\l"
	.string "rude rope.$"

Inkapad_Text_WenceslaoIntro:
	.string "The League is at the end of this\n"
	.string "road. I have been at the end of\l"
	.string "this road for years. Show me!$"

Inkapad_Text_WenceslaoDefeat:
	.string "You may walk on.$"

Inkapad_Text_WenceslaoPost:
	.string "It is not the distance. It is what\n"
	.string "stands at the door.$"

Inkapad_Text_Sign1:
	.string "INKAPAD\n"
	.string "West: RUÏNESTAD$"

Inkapad_Text_Sign2:
	.string "INKAPAD\n"
	.string "East: LEAGUE$"

Inkapad_Text_Sign3:
	.string "INKAPAD\n"
	.string "North: VERLATEN RUÏNES$"

