@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Wolken2_MapScripts::
	.byte 0

Wolken2_EventScript_Npc1::
	msgbox Wolken2_Text_Npc1, MSGBOX_NPC
	end

Wolken2_EventScript_Npc2::
	msgbox Wolken2_Text_Npc2, MSGBOX_NPC
	end

Wolken2_EventScript_Nublado::
	trainerbattle_single TRAINER_SIELO_NUBLADO, Wolken2_Text_NubladoIntro, Wolken2_Text_NubladoDefeat
	msgbox Wolken2_Text_NubladoPost, MSGBOX_AUTOCLOSE
	end

Wolken2_EventScript_Sign1::
	msgbox Wolken2_Text_Sign1, MSGBOX_SIGN
	end

Wolken2_EventScript_Sign2::
	msgbox Wolken2_Text_Sign2, MSGBOX_SIGN
	end

Wolken2_Text_Npc1:
	.string "The clouds back there are pink.\n"
	.string "These are grey. It is the same\l"
	.string "cloud. It is just having a day.$"

Wolken2_Text_Npc2:
	.string "I came to count the lightning. So\n"
	.string "far I hear it from over there, and\l"
	.string "I count from over here.$"

Wolken2_Text_NubladoIntro:
	.string "I climbed four mountains to get\n"
	.string "above the weather! This is the\l"
	.string "weather!$"

Wolken2_Text_NubladoDefeat:
	.string "It found me again.$"

Wolken2_Text_NubladoPost:
	.string "East of here it gets worse. Your\n"
	.string "hair will tell you when.$"

Wolken2_Text_Sign1:
	.string "CLOUD CONCOURSE\n"
	.string "West: CLOUD CONCOURSE$"

Wolken2_Text_Sign2:
	.string "CLOUD CONCOURSE\n"
	.string "East: CLOUD CONCOURSE$"

