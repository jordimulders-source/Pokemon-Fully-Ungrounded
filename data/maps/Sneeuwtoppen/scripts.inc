@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Sneeuwtoppen_MapScripts::
	.byte 0

Sneeuwtoppen_EventScript_Npc1::
	msgbox Sneeuwtoppen_Text_Npc1, MSGBOX_NPC
	end

Sneeuwtoppen_EventScript_Npc2::
	msgbox Sneeuwtoppen_Text_Npc2, MSGBOX_NPC
	end

Sneeuwtoppen_EventScript_Ignacio::
	trainerbattle_single TRAINER_SIELO_IGNACIO, Sneeuwtoppen_Text_IgnacioIntro, Sneeuwtoppen_Text_IgnacioDefeat
	msgbox Sneeuwtoppen_Text_IgnacioPost, MSGBOX_AUTOCLOSE
	end

Sneeuwtoppen_EventScript_Sign1::
	msgbox Sneeuwtoppen_Text_Sign1, MSGBOX_SIGN
	end

Sneeuwtoppen_EventScript_Sign2::
	msgbox Sneeuwtoppen_Text_Sign2, MSGBOX_SIGN
	end

Sneeuwtoppen_Text_Npc1:
	.string "On a clear day you can see the\n"
	.string "lakes to the south. I have been\l"
	.string "here for nine days.$"

Sneeuwtoppen_Text_Npc2:
	.string "Glaceon: Glaa...$"

Sneeuwtoppen_Text_IgnacioIntro:
	.string "I punched a snowman this morning!\n"
	.string "It deserved better, and so do you!$"

Sneeuwtoppen_Text_IgnacioDefeat:
	.string "Now I know how it felt.$"

Sneeuwtoppen_Text_IgnacioPost:
	.string "I rebuilt him. We are fine now.$"

Sneeuwtoppen_Text_Sign1:
	.string "Dientes Blancos\n"
	.string "East: Pincho Road$"

Sneeuwtoppen_Text_Sign2:
	.string "Dientes Blancos\n"
	.string "South: Chocolago$"

