@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Zwammenrijk_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Zwammenrijk_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, Zwammenrijk_OnLoad
	.byte 0

Zwammenrijk_OnTransition:
	special FuDungeon_Enter
	end

Zwammenrijk_OnLoad:
	special FuDungeon_Load
	end

Zwammenrijk_EventScript_Npc1::
	msgbox Zwammenrijk_Text_Npc1, MSGBOX_NPC
	end

Zwammenrijk_EventScript_Npc2::
	msgbox Zwammenrijk_Text_Npc2, MSGBOX_NPC
	end

Zwammenrijk_EventScript_Npc3::
	msgbox Zwammenrijk_Text_Npc3, MSGBOX_NPC
	end

Zwammenrijk_Text_Npc1:
	.string "Two spores in your pocket, dear.\n"
	.string "Put one in the soft soil and it\l"
	.string "grows you a bridge.\p"
	.string "Want it back? Pick the mushroom,\n"
	.string "but only from the side where you\l"
	.string "planted it.$"

Zwammenrijk_Text_Npc2:
	.string "They light up when something walks\n"
	.string "past. I have been standing still\l"
	.string "for an hour. They are lighting up.$"

Zwammenrijk_Text_Npc3:
	.string "Morelull: Mooo-re.$"

