@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Gletsjergrot_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Gletsjergrot_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, Gletsjergrot_OnLoad
	.byte 0

Gletsjergrot_OnTransition:
	special FuDungeon_Enter
	end

Gletsjergrot_OnLoad:
	special FuDungeon_Load
	end

Gletsjergrot_EventScript_Npc1::
	msgbox Gletsjergrot_Text_Npc1, MSGBOX_NPC
	end

Gletsjergrot_EventScript_Npc2::
	msgbox Gletsjergrot_Text_Npc2, MSGBOX_NPC
	end

Gletsjergrot_Text_Npc1:
	.string "Knock on a loose block and it\n"
	.string "falls into the stream. Small ones\l"
	.string "drift until they bump into\l"
	.string "something.\p"
	.string "The big ones do not fit through\n"
	.string "the narrow bits. They stick.\p"
	.string "The stream comes down from the top\n"
	.string "floor. So does the ice.$"

Gletsjergrot_Text_Npc2:
	.string "If it all jams, pull the lever.\n"
	.string "That opens the sluice and washes\l"
	.string "the ice away, all the way down. My\l"
	.string "sandwich too, last time.$"

