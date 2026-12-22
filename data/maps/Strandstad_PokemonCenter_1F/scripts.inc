@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Strandstad_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Strandstad_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

Strandstad_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_STRANDSTAD
	end

Strandstad_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, 1
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Strandstad_PokemonCenter_1F_EventScript_Npc::
	msgbox Strandstad_PokemonCenter_1F_Text_Npc, MSGBOX_NPC
	end

Strandstad_PokemonCenter_1F_Text_Npc:
	.string "I got sunburn, my POKéMON got\n"
	.string "sunburn, and the nurse has\l"
	.string "sunburn. A fair city.$"

