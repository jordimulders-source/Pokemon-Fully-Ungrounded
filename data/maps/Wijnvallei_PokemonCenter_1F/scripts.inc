@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Wijnvallei_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Wijnvallei_PokemonCenter_1F_OnTransition
	.byte 0

Wijnvallei_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_WIJNVALLEI
	end

Wijnvallei_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, 1
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Wijnvallei_PokemonCenter_1F_EventScript_Npc::
	msgbox Wijnvallei_PokemonCenter_1F_Text_Npc, MSGBOX_NPC
	end

Wijnvallei_PokemonCenter_1F_Text_Npc:
	.string "Everybody in here walked through a\n"
	.string "field to get here. Look at the\l"
	.string "floor. That is this year's\l"
	.string "harvest.$"

