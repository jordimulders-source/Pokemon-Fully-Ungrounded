@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Ijsgrot_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Ijsgrot_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, Ijsgrot_OnLoad
	map_script MAP_SCRIPT_ON_RESUME, Ijsgrot_OnResume
	.byte 0

Ijsgrot_OnTransition:
	special FuDungeon_Enter
	end

Ijsgrot_OnLoad:
	special FuDungeon_Load
	end

Ijsgrot_OnResume:
	setstepcallback STEP_CB_FU_DUNGEON
	end

Ijsgrot_EventScript_Npc1::
	msgbox Ijsgrot_Text_Npc1, MSGBOX_NPC
	end

Ijsgrot_EventScript_Ramon::
	trainerbattle_single TRAINER_SIELO_RAMON, Ijsgrot_Text_RamonIntro, Ijsgrot_Text_RamonDefeat
	msgbox Ijsgrot_Text_RamonPost, MSGBOX_AUTOCLOSE
	end

Ijsgrot_Text_Npc1:
	.string "Your reflection in there has a\n"
	.string "mind of its own. Well, no. It has\l"
	.string "yours. It walks when you walk.\p"
	.string "But it bumps into its own rocks,\n"
	.string "not into yours. That is how you\l"
	.string "get it where you want it.\p"
	.string "If it goes wrong, just walk out\n"
	.string "and in again.$"

Ijsgrot_Text_RamonIntro:
	.string "I train in the cold because it\n"
	.string "hurts! Come and hurt with me!$"

Ijsgrot_Text_RamonDefeat:
	.string "That did hurt. Thank you.$"

Ijsgrot_Text_RamonPost:
	.string "Now I will go and stand in it some\n"
	.string "more.$"

