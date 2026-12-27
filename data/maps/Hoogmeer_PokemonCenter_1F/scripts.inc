@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Hoogmeer_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Hoogmeer_PokemonCenter_1F_OnTransition
	.byte 0

Hoogmeer_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_HOOGMEER
	end

Hoogmeer_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, 1
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Hoogmeer_PokemonCenter_1F_EventScript_Npc::
	msgbox Hoogmeer_PokemonCenter_1F_Text_Npc, MSGBOX_NPC
	end

Hoogmeer_PokemonCenter_1F_Text_Npc:
	.string "I get seasick on the islands, so I\n"
	.string "sleep here. My wife waves.\l"
	.string "Everything waves.$"

