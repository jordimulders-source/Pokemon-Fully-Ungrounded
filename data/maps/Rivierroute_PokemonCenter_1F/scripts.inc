@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Rivierroute_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Rivierroute_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

Rivierroute_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_RIVIERROUTE
	end

Rivierroute_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, 1
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Rivierroute_PokemonCenter_1F_EventScript_Npc::
	msgbox Rivierroute_PokemonCenter_1F_Text_Npc, MSGBOX_NPC
	end

Rivierroute_PokemonCenter_1F_Text_Npc:
	.string "I am only here until my boots are\n"
	.string "dry. That was in February.$"

