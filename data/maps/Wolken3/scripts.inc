@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Wolken3_MapScripts::
	.byte 0

Wolken3_EventScript_Npc1::
	msgbox Wolken3_Text_Npc1, MSGBOX_NPC
	end

Wolken3_EventScript_Tormenta::
	trainerbattle_single TRAINER_SIELO_TORMENTA, Wolken3_Text_TormentaIntro, Wolken3_Text_TormentaDefeat
	msgbox Wolken3_Text_TormentaPost, MSGBOX_AUTOCLOSE
	end

Wolken3_EventScript_Sign1::
	msgbox Wolken3_Text_Sign1, MSGBOX_SIGN
	end

Wolken3_Text_Npc1:
	.string "I put out a bucket to catch the\n"
	.string "rain. Up here it falls out of the\l"
	.string "bottom of the bucket and becomes\l"
	.string "rain again.$"

Wolken3_Text_TormentaIntro:
	.string "You felt that tingle? That was not\n"
	.string "me! That was the floor!$"

Wolken3_Text_TormentaDefeat:
	.string "Now I am grounded.$"

Wolken3_Text_TormentaPost:
	.string "Rubber shoes. I say it to\n"
	.string "everyone, and everyone says it\l"
	.string "afterwards.$"

Wolken3_Text_Sign1:
	.string "CLOUD CONCOURSE\n"
	.string "West: CLOUD CONCOURSE$"

