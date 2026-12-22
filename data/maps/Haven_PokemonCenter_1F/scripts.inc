@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Haven_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Haven_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

Haven_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_HAVEN
	end

Haven_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, 1
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Haven_PokemonCenter_1F_EventScript_Npc::
	msgbox Haven_PokemonCenter_1F_Text_Npc, MSGBOX_NPC
	end

Haven_PokemonCenter_1F_Text_Npc:
	.string "I fell off the pier. Twice. The\n"
	.string "second time was to show the nurse\l"
	.string "how.$"

