@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Feewereld_MapScripts::
	.byte 0

Feewereld_EventScript_Npc1::
	msgbox Feewereld_Text_Npc1, MSGBOX_NPC
	end

Feewereld_EventScript_Npc2::
	msgbox Feewereld_Text_Npc2, MSGBOX_NPC
	end

Feewereld_EventScript_Aurora::
	trainerbattle_single TRAINER_SIELO_AURORA, Feewereld_Text_AuroraIntro, Feewereld_Text_AuroraDefeat
	msgbox Feewereld_Text_AuroraPost, MSGBOX_AUTOCLOSE
	end

Feewereld_EventScript_Sign1::
	msgbox Feewereld_Text_Sign1, MSGBOX_SIGN
	end

Feewereld_Text_Npc1:
	.string "I have been playing here since\n"
	.string "yesterday! Or since I was small.\l"
	.string "Is it dinner time?$"

Feewereld_Text_Npc2:
	.string "CLEFAIRY: Pippi!$"

Feewereld_Text_AuroraIntro:
	.string "Take your shoes off. Think of a\n"
	.string "colour. Now fight.$"

Feewereld_Text_AuroraDefeat:
	.string "You were thinking of green. Nobody\n"
	.string "ever does.$"

Feewereld_Text_AuroraPost:
	.string "Do not eat anything here. It is\n"
	.string "not dangerous. It is somebody's.$"

Feewereld_Text_Sign1:
	.string "FAIRY WERELD\n"
	.string "South: NEVELWOUD$"

