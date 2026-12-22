@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Jungleafdaling_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Jungleafdaling_OnTransition
	.byte 0

Jungleafdaling_OnTransition:
	setvar VAR_SIELO_JUNGLE, 1
	end

Jungleafdaling_EventScript_Npc1::
	msgbox Jungleafdaling_Text_Npc1, MSGBOX_NPC
	end

Jungleafdaling_EventScript_Npc2::
	msgbox Jungleafdaling_Text_Npc2, MSGBOX_NPC
	end

Jungleafdaling_EventScript_Npc3::
	msgbox Jungleafdaling_Text_Npc3, MSGBOX_NPC
	end

Jungleafdaling_EventScript_Hipolito::
	trainerbattle_single TRAINER_SIELO_HIPOLITO, Jungleafdaling_Text_HipolitoIntro, Jungleafdaling_Text_HipolitoDefeat
	msgbox Jungleafdaling_Text_HipolitoPost, MSGBOX_AUTOCLOSE
	end

Jungleafdaling_EventScript_Maximo::
	trainerbattle_single TRAINER_SIELO_MAXIMO, Jungleafdaling_Text_MaximoIntro, Jungleafdaling_Text_MaximoDefeat
	msgbox Jungleafdaling_Text_MaximoPost, MSGBOX_AUTOCLOSE
	end

Jungleafdaling_EventScript_Sign1::
	msgbox Jungleafdaling_Text_Sign1, MSGBOX_SIGN
	end

Jungleafdaling_EventScript_Sign2::
	msgbox Jungleafdaling_Text_Sign2, MSGBOX_SIGN
	end

Jungleafdaling_EventScript_Sign3::
	msgbox Jungleafdaling_Text_Sign3, MSGBOX_SIGN
	end

Jungleafdaling_EventScript_Sign4::
	msgbox Jungleafdaling_Text_Sign4, MSGBOX_SIGN
	end

Jungleafdaling_Text_Npc1:
	.string "Four roads meet here. I have been\n"
	.string "to all of them, looking for the\l"
	.string "fifth.$"

Jungleafdaling_Text_Npc2:
	.string "I walk up on Monday and down on\n"
	.string "Thursday. My doctor said to take\l"
	.string "the stairs.$"

Jungleafdaling_Text_Npc3:
	.string "PINSIR: Tsssk!$"

Jungleafdaling_Text_HipolitoIntro:
	.string "Snow at the top, jungle at the\n"
	.string "bottom! I packed for both and I am\l"
	.string "carrying all of it!$"

Jungleafdaling_Text_HipolitoDefeat:
	.string "At least my bag is lighter.\n"
	.string "Emotionally.$"

Jungleafdaling_Text_HipolitoPost:
	.string "Take a layer off at every\n"
	.string "staircase. By the bottom you will\l"
	.string "be ready for the beach.$"

Jungleafdaling_Text_MaximoIntro:
	.string "I came down the fast way! I fell!$"

Jungleafdaling_Text_MaximoDefeat:
	.string "Down again.$"

Jungleafdaling_Text_MaximoPost:
	.string "The long way is behind you, the\n"
	.string "short way is under you.$"

Jungleafdaling_Text_Sign1:
	.string "JUNGLE-AFDALING\n"
	.string "North: STARTSTAD$"

Jungleafdaling_Text_Sign2:
	.string "JUNGLE-AFDALING\n"
	.string "North: SNEEUWBERGEN$"

Jungleafdaling_Text_Sign3:
	.string "JUNGLE-AFDALING\n"
	.string "South: STRANDSTAD$"

Jungleafdaling_Text_Sign4:
	.string "JUNGLE-AFDALING\n"
	.string "East: DIEPE JUNGLE$"

