@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Spooktunnel_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Spooktunnel_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, Spooktunnel_OnLoad
	.byte 0

Spooktunnel_OnTransition:
	special FuDungeon_Enter
	end

Spooktunnel_OnLoad:
	special FuDungeon_Load
	end

Spooktunnel_EventScript_Npc1::
	msgbox Spooktunnel_Text_Npc1, MSGBOX_NPC
	end

Spooktunnel_EventScript_Npc2::
	msgbox Spooktunnel_Text_Npc2, MSGBOX_NPC
	end

Spooktunnel_Text_Npc1:
	.string "This is where the last train went\n"
	.string "down. When the signal lamps burn,\l"
	.string "you see our planks.\p"
	.string "Turn a lamp to the other light and\n"
	.string "you see the train. I do not like\l"
	.string "that it holds my weight.$"

Spooktunnel_Text_Npc2:
	.string "One lamp turns all the lamps, on\n"
	.string "every floor. So whatever you\l"
	.string "walked in over may not be there\l"
	.string "when you look back.$"

