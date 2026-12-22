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

Waterval_EventScript_Sign2::
	msgbox Waterval_Text_Sign2, MSGBOX_SIGN
	end

Waterval_Text_Npc1:
	.string "I was young when I crossed the\n"
	.string "first bridge. I was still young\l"
	.string "when I crossed the second. Then I\l"
	.string "stopped to look.$"

Waterval_Text_Npc2:
	.string "There is a rainbow every day at\n"
	.string "ten. At eleven the tourists come\l"
	.string "and it leaves.$"

Waterval_Text_Npc3:
	.string "There is an old rail tunnel on the\n"
	.string "west side. The last train went in\l"
	.string "a long time ago. In.$"

Waterval_Text_GasparIntro:
	.string "I CANNOT HEAR A THING HERE! ARE WE\n"
	.string "FIGHTING?$"

Waterval_Text_GasparDefeat:
	.string "WHAT? OH. WELL DONE.$"

Waterval_Text_GasparPost:
	.string "IT IS QUIETER ON THE THIRD BRIDGE.\n"
	.string "NOT MUCH.$"

Waterval_Text_YolandaIntro:
	.string "My camera got wet, my map got wet,\n"
	.string "and I am still smiling!$"

Waterval_Text_YolandaDefeat:
	.string "All right. Now I am not.$"

Waterval_Text_YolandaPost:
	.string "The best view is from the top\n"
	.string "bridge. You have to walk past all\l"
	.string "the other best views.$"

Waterval_Text_Sign1:
	.string "WATERVAL\n"
	.string "West: WATERVALROUTE$"

Waterval_Text_Sign2:
	.string "WATERVAL\n"
	.string "South: KRIMPWERELD$"

