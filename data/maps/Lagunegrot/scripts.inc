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
	.string "With all of them open you get a\l"
	.string "warm foot and nothing else.\p"
	.string "Put a lid on one, and the others\n"
	.string "start to throw. Put a lid on\l"
	.string "three, and the last one throws you\l"
	.string "across the room.$"

Lagunegrot_Text_Npc2:
	.string "I came in by the desert. The small\n"
	.string "hole over there blows you back to\l"
	.string "the start. It blew my hat back an\l"
	.string "hour ago.$"

