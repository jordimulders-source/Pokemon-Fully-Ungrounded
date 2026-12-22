@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Diepejungle_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Diepejungle_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

Diepejungle_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_DIEPEJUNGLE
	end

Diepejungle_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, 1
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Diepejungle_PokemonCenter_1F_EventScript_Npc::
	msgbox Diepejungle_PokemonCenter_1F_Text_Npc, MSGBOX_NPC
	end

Diepejungle_PokemonCenter_1F_Text_Npc:
	.string "The nurse here heals anything. I\n"
	.string "came in with a broken telescope.$"

