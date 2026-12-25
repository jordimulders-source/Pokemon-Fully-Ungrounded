@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Jungleafdaling3_MapScripts::
	.byte 0

Jungleafdaling3_EventScript_Npc1::
	msgbox Jungleafdaling3_Text_Npc1, MSGBOX_NPC
	end

Jungleafdaling3_EventScript_Maximo::
	trainerbattle_single TRAINER_SIELO_MAXIMO, Jungleafdaling3_Text_MaximoIntro, Jungleafdaling3_Text_MaximoDefeat
	msgbox Jungleafdaling3_Text_MaximoPost, MSGBOX_AUTOCLOSE
	end

Jungleafdaling3_Text_Npc1:
	.string "Pinsir: Tsssk!$"

Jungleafdaling3_Text_MaximoIntro:
	.string "I came down the fast way! I fell!$"

Jungleafdaling3_Text_MaximoDefeat:
	.string "Down again.$"

Jungleafdaling3_Text_MaximoPost:
	.string "The long way is behind you, the\n"
	.string "short way is under you.$"

