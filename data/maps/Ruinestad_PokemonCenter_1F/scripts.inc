@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Ruinestad_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Ruinestad_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

Ruinestad_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_RUINESTAD
	end

Ruinestad_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, 1
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Ruinestad_PokemonCenter_1F_EventScript_Npc::
	msgbox Ruinestad_PokemonCenter_1F_Text_Npc, MSGBOX_NPC
	end

Ruinestad_PokemonCenter_1F_Text_Npc:
	.string "I come here for the chairs. In my\n"
	.string "own house everything is stone.$"

