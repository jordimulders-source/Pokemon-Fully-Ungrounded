@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Wolken_MapScripts::
	.byte 0

Wolken_EventScript_Npc1::
	msgbox Wolken_Text_Npc1, MSGBOX_NPC
	end

Wolken_EventScript_Npc2::
	msgbox Wolken_Text_Npc2, MSGBOX_NPC
	end

Wolken_EventScript_Celeste::
	trainerbattle_single TRAINER_SIELO_CELESTE, Wolken_Text_CelesteIntro, Wolken_Text_CelesteDefeat
	msgbox Wolken_Text_CelestePost, MSGBOX_AUTOCLOSE
	end

Wolken_EventScript_Sign1::
	msgbox Wolken_Text_Sign1, MSGBOX_SIGN
	end

Wolken_Text_Npc1:
	.string "The clouds up there are stacked\n"
	.string "five high. I asked who stacked\l"
	.string "them. Nobody. They just got tired.$"

Wolken_Text_Npc2:
	.string "I walked up here to see where the\n"
	.string "clouds come from. They come from\l"
	.string "here.$"

Wolken_Text_CelesteIntro:
	.string "Do not look down! I looked down in\n"
	.string "the beginning, and I am still\l"
	.string "here!$"

Wolken_Text_CelesteDefeat:
	.string "Now I have to look down.$"

Wolken_Text_CelestePost:
	.string "You get used to the floor being\n"
	.string "soft. You do not get used to the\l"
	.string "holes.$"

Wolken_Text_Sign1:
	.string "Cloud Concourse\n"
	.string "South: Painted Mountains$"

