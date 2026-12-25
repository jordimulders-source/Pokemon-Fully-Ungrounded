@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
League_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, League_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

League_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_LEAGUE
	end

League_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, 1
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

League_PokemonCenter_1F_EventScript_Npc::
	msgbox League_PokemonCenter_1F_Text_Npc, MSGBOX_NPC
	end

League_PokemonCenter_1F_Text_Npc:
	.string "Last Center before the end. I have\n"
	.string "been resting for a month. I am\l"
	.string "very rested.$"

