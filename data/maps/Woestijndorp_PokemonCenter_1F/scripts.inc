@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Woestijndorp_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Woestijndorp_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

Woestijndorp_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_WOESTIJNDORP
	end

Woestijndorp_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, 1
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Woestijndorp_PokemonCenter_1F_EventScript_Npc::
	msgbox Woestijndorp_PokemonCenter_1F_Text_Npc, MSGBOX_NPC
	end

Woestijndorp_PokemonCenter_1F_Text_Npc:
	.string "I came in to cool down. The nurse\n"
	.string "healed me too. I did not have the\l"
	.string "heart to stop her.$"

