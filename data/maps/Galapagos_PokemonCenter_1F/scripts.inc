@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Galapagos_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Galapagos_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

Galapagos_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_GALAPAGOS
	end

Galapagos_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, 1
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Galapagos_PokemonCenter_1F_EventScript_Npc::
	msgbox Galapagos_PokemonCenter_1F_Text_Npc, MSGBOX_NPC
	end

Galapagos_PokemonCenter_1F_Text_Npc:
	.string "I swam here! ...From the boat. But\n"
	.string "I swam!$"

