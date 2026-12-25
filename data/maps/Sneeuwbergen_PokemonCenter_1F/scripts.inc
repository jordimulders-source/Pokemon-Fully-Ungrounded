@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Sneeuwbergen_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Sneeuwbergen_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

Sneeuwbergen_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_SNEEUWBERGEN
	end

Sneeuwbergen_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, 1
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Sneeuwbergen_PokemonCenter_1F_EventScript_Npc::
	msgbox Sneeuwbergen_PokemonCenter_1F_Text_Npc, MSGBOX_NPC
	end

Sneeuwbergen_PokemonCenter_1F_Text_Npc:
	.string "Everybody here says they came to\n"
	.string "heal their Pokémon. Everybody here\l"
	.string "is sitting next to the stove.$"

