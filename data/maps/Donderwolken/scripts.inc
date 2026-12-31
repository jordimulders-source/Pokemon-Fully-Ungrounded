@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Donderwolken_MapScripts::
	.byte 0

Donderwolken_EventScript_Npc1::
	msgbox Donderwolken_Text_Npc1, MSGBOX_NPC
	end

Donderwolken_EventScript_Tormenta::
	trainerbattle_single TRAINER_SIELO_TORMENTA, Donderwolken_Text_TormentaIntro, Donderwolken_Text_TormentaDefeat
	msgbox Donderwolken_Text_TormentaPost, MSGBOX_AUTOCLOSE
	end

Donderwolken_Text_Npc1:
	.string "I put out a bucket to catch the\n"
	.string "rain. Up here it falls out of the\l"
	.string "bottom of the bucket and becomes\l"
	.string "rain again.$"

Donderwolken_Text_TormentaIntro:
	.string "You felt that tingle? That was not\n"
	.string "me! That was the floor!$"

Donderwolken_Text_TormentaDefeat:
	.string "Now I am grounded.$"

Donderwolken_Text_TormentaPost:
	.string "Rubber shoes. I say it to\n"
	.string "everyone, and everyone says it\l"
	.string "afterwards.$"

