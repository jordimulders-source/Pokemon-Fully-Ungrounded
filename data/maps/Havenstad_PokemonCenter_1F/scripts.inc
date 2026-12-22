@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Havenstad_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Havenstad_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

Havenstad_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_HAVENSTAD
	end

Havenstad_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, 1
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Havenstad_PokemonCenter_1F_EventScript_Npc::
	msgbox Havenstad_PokemonCenter_1F_Text_Npc, MSGBOX_NPC
	end

Havenstad_PokemonCenter_1F_Text_Npc:
	.string "I get seasick on land. The nurse\n"
	.string "says there is no word for that.\l"
	.string "There should be.$"

