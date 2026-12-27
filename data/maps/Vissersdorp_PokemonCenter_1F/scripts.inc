@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Vissersdorp_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Vissersdorp_PokemonCenter_1F_OnTransition
	.byte 0

Vissersdorp_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_VISSERSDORP
	end

Vissersdorp_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, 1
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Vissersdorp_PokemonCenter_1F_EventScript_Npc::
	msgbox Vissersdorp_PokemonCenter_1F_Text_Npc, MSGBOX_NPC
	end

Vissersdorp_PokemonCenter_1F_Text_Npc:
	.string "I swam past the buoy, and past the\n"
	.string "next one, and then there was no\l"
	.string "next one. The nurse was very kind\l"
	.string "about it.$"

