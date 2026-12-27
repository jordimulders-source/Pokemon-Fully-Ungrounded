@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Kratergrot_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Kratergrot_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, Kratergrot_OnLoad
	.byte 0

Kratergrot_OnTransition:
	special FuDungeon_Enter
	end

Kratergrot_OnLoad:
	special FuDungeon_Load
	end

Kratergrot_EventScript_Npc1::
	msgbox Kratergrot_Text_Npc1, MSGBOX_NPC
	end

Kratergrot_EventScript_Npc2::
	msgbox Kratergrot_Text_Npc2, MSGBOX_NPC
	end

Kratergrot_Text_Npc1:
	.string "Stand on a star, look towards\n"
	.string "another one and press on.\p"
	.string "There is light for four lines, all\n"
	.string "floors together. Draw a fifth, and\l"
	.string "the oldest one goes out.$"

Kratergrot_Text_Npc2:
	.string "There is a picture on the gate up\n"
	.string "there. I think it wants to see the\l"
	.string "same picture on the floor.$"

