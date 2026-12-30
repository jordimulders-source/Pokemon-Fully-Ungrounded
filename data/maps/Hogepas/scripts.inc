@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Hogepas_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Hogepas_OnTransition
	.byte 0

Hogepas_OnTransition:
	setvar VAR_SIELO_PAS, 1
	end

Hogepas_EventScript_Npc1::
	msgbox Hogepas_Text_Npc1, MSGBOX_NPC
	end

Hogepas_EventScript_Npc2::
	msgbox Hogepas_Text_Npc2, MSGBOX_NPC
	end

Hogepas_EventScript_Severo::
	trainerbattle_single TRAINER_SIELO_SEVERO, Hogepas_Text_SeveroIntro, Hogepas_Text_SeveroDefeat
	msgbox Hogepas_Text_SeveroPost, MSGBOX_AUTOCLOSE
	end

Hogepas_EventScript_Renata::
	trainerbattle_single TRAINER_SIELO_RENATA, Hogepas_Text_RenataIntro, Hogepas_Text_RenataDefeat
	msgbox Hogepas_Text_RenataPost, MSGBOX_AUTOCLOSE
	end

Hogepas_EventScript_Sign1::
	msgbox Hogepas_Text_Sign1, MSGBOX_SIGN
	end

Hogepas_EventScript_Sign2::
	msgbox Hogepas_Text_Sign2, MSGBOX_SIGN
	end

Hogepas_Text_Npc1:
	.string "Do you hear that? A thumping, up\n"
	.string "there behind the rock. Every\l"
	.string "night. People need to sleep, you\l"
	.string "know.$"

Hogepas_Text_Npc2:
	.string "Add a stone to the stack and ask\n"
	.string "for a safe trip. I asked for a\l"
	.string "chair once. Nothing yet.$"

Hogepas_Text_SeveroIntro:
	.string "This is the highest road in the\n"
	.string "region! And I am the tallest man\l"
	.string "on it!$"

Hogepas_Text_SeveroDefeat:
	.string "I feel shorter.$"

Hogepas_Text_SeveroPost:
	.string "From here it is downhill to the\n"
	.string "city. Your knees will hear about\l"
	.string "it.$"

Hogepas_Text_RenataIntro:
	.string "My birds do not like it up here. I\n"
	.string "do not like it either. Shall we?$"

Hogepas_Text_RenataDefeat:
	.string "Good. Now we can all go home.$"

Hogepas_Text_RenataPost:
	.string "The wind took my hat in spring. I\n"
	.string "still come and look.$"

Hogepas_Text_Sign1:
	.string "Poncho Pass\n"
	.string "West: San Picante$"

Hogepas_Text_Sign2:
	.string "Poncho Pass\n"
	.string "South: La Caltura$"

