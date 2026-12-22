@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Smeltkroes_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Smeltkroes_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

Smeltkroes_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_SMELTKROES
	end

Smeltkroes_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, 1
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Smeltkroes_PokemonCenter_1F_EventScript_Npc::
	msgbox Smeltkroes_PokemonCenter_1F_Text_Npc, MSGBOX_NPC
	end

Smeltkroes_PokemonCenter_1F_Text_Npc:
	.string "The nurse speaks every language in\n"
	.string "town. She says the same thing in\l"
	.string "all of them: sit down.$"

