@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Koffiedorp_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Koffiedorp_PokemonCenter_1F_OnTransition
	.byte 0

Koffiedorp_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_KOFFIEDORP
	end

Koffiedorp_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, 1
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Koffiedorp_PokemonCenter_1F_EventScript_Npc::
	msgbox Koffiedorp_PokemonCenter_1F_Text_Npc, MSGBOX_NPC
	end

Koffiedorp_PokemonCenter_1F_Text_Npc:
	.string "The nurse makes the second best\n"
	.string "coffee in the village. Do not tell\l"
	.string "her about the word second.$"

