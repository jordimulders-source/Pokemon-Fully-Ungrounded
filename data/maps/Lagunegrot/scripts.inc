@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Lagunegrot_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Lagunegrot_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, Lagunegrot_OnLoad
	.byte 0

Lagunegrot_OnTransition:
	special FuDungeon_Enter
	end

Lagunegrot_OnLoad:
	special FuDungeon_Load
	end

Lagunegrot_EventScript_Npc1::
	msgbox Lagunegrot_Text_Npc1, MSGBOX_NPC
	end

Lagunegrot_EventScript_Npc2::
	msgbox Lagunegrot_Text_Npc2, MSGBOX_NPC
	end

Lagunegrot_Text_Npc1:
	.string "Four big holes, one big pressure.\n"
	.string "Two down here, two upstairs, same\l"
	.string "steam. With all of them open you\l"
	.string "get a warm foot and nothing else.\p"
	.string "Put a lid on one, and the others\n"
	.string "start to throw. Put a lid on\l"
	.string "three, and the last one throws you\l"
	.string "across the room.$"

Lagunegrot_Text_Npc2:
	.string "I came in by the desert. The small\n"
	.string "holes only ever blow you back\l"
	.string "where you came from. One of them\l"
	.string "has my hat.$"

