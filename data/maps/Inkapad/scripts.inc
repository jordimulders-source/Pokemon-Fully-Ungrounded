@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Inkapad_MapScripts::
	.byte 0

Inkapad_EventScript_Npc1::
	msgbox Inkapad_Text_Npc1, MSGBOX_NPC
	end

Inkapad_EventScript_Npc2::
	msgbox Inkapad_Text_Npc2, MSGBOX_NPC
	end

Inkapad_EventScript_Prudencio::
	trainerbattle_single TRAINER_SIELO_PRUDENCIO, Inkapad_Text_PrudencioIntro, Inkapad_Text_PrudencioDefeat
	msgbox Inkapad_Text_PrudencioPost, MSGBOX_AUTOCLOSE
	end

Inkapad_EventScript_Sign1::
	msgbox Inkapad_Text_Sign1, MSGBOX_SIGN
	end

Inkapad_Text_Npc1:
	.string "Left foot, right foot. That is the\n"
	.string "whole secret, dear.$"

Inkapad_Text_Npc2:
	.string "Natu: ...$"

Inkapad_Text_PrudencioIntro:
	.string "Every stone here has a story! This\n"
	.string "one is about you losing!$"

Inkapad_Text_PrudencioDefeat:
	.string "I misread it.$"

Inkapad_Text_PrudencioPost:
	.string "The houses are empty. Somebody\n"
	.string "still sweeps them.$"

Inkapad_Text_Sign1:
	.string "Inti Trail\n"
	.string "West: Las Ruincas$"

