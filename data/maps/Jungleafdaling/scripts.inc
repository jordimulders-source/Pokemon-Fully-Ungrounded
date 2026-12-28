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

Jungleafdaling_EventScript_Hipolito::
	trainerbattle_single TRAINER_SIELO_HIPOLITO, Jungleafdaling_Text_HipolitoIntro, Jungleafdaling_Text_HipolitoDefeat
	msgbox Jungleafdaling_Text_HipolitoPost, MSGBOX_AUTOCLOSE
	end

Jungleafdaling_EventScript_Sign1::
	msgbox Jungleafdaling_Text_Sign1, MSGBOX_SIGN
	end

Jungleafdaling_EventScript_Sign2::
	msgbox Jungleafdaling_Text_Sign2, MSGBOX_SIGN
	end

Jungleafdaling_Text_Npc1:
	.string "Four roads meet on this mountain.\n"
	.string "I have been to all of them,\l"
	.string "looking for the fifth.$"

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

Jungleafdaling_Text_Sign1:
	.string "Bajada Path\n"
	.string "North: Helado Heights$"

Jungleafdaling_Text_Sign2:
	.string "Bajada Path\n"
	.string "East: La Caltura$"

