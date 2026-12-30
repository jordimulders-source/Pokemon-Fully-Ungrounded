@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Waterval_MapScripts::
	.byte 0

Waterval_EventScript_Npc1::
	msgbox Waterval_Text_Npc1, MSGBOX_NPC
	end

Waterval_EventScript_Npc2::
	msgbox Waterval_Text_Npc2, MSGBOX_NPC
	end

Waterval_EventScript_Npc3::
	msgbox Waterval_Text_Npc3, MSGBOX_NPC
	end

Waterval_EventScript_Gaspar::
	trainerbattle_single TRAINER_SIELO_GASPAR, Waterval_Text_GasparIntro, Waterval_Text_GasparDefeat
	msgbox Waterval_Text_GasparPost, MSGBOX_AUTOCLOSE
	end

Waterval_EventScript_Yolanda::
	trainerbattle_single TRAINER_SIELO_YOLANDA, Waterval_Text_YolandaIntro, Waterval_Text_YolandaDefeat
	msgbox Waterval_Text_YolandaPost, MSGBOX_AUTOCLOSE
	end

Waterval_EventScript_Sign1::
	msgbox Waterval_Text_Sign1, MSGBOX_SIGN
	end

Waterval_Text_Npc1:
	.string "I was young when I started up the\n"
	.string "first stairs. I was still young at\l"
	.string "the second. Then I stopped to\l"
	.string "look.$"

Waterval_Text_Npc2:
	.string "There is a rainbow every day at\n"
	.string "ten. At eleven the tourists come\l"
	.string "and it leaves.$"

Waterval_Text_Npc3:
	.string "There is an old rail tunnel up on\n"
	.string "the east side. The last train went\l"
	.string "in a long time ago. In.$"

Waterval_Text_GasparIntro:
	.string "I CANNOT HEAR A THING HERE! ARE WE\n"
	.string "FIGHTING?$"

Waterval_Text_GasparDefeat:
	.string "WHAT? OH. WELL DONE.$"

Waterval_Text_GasparPost:
	.string "IT IS QUIETER AT THE TOP. NOT\n"
	.string "MUCH.$"

Waterval_Text_YolandaIntro:
	.string "My camera got wet, my map got wet,\n"
	.string "and I am still smiling!$"

Waterval_Text_YolandaDefeat:
	.string "All right. Now I am not.$"

Waterval_Text_YolandaPost:
	.string "The best view is from the top. You\n"
	.string "have to walk past all the other\l"
	.string "best views.$"

Waterval_Text_Sign1:
	.string "Garganta Falls\n"
	.string "West: Aguarriba$"

