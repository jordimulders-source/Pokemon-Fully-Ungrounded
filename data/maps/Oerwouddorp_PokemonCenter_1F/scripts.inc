@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Oerwouddorp_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Oerwouddorp_PokemonCenter_1F_OnTransition
	.byte 0

Oerwouddorp_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_OERWOUDDORP
	end

Oerwouddorp_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, 1
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Oerwouddorp_PokemonCenter_1F_EventScript_Npc::
	msgbox Oerwouddorp_PokemonCenter_1F_Text_Npc, MSGBOX_NPC
	end

Oerwouddorp_PokemonCenter_1F_Text_Npc:
	.string "I climbed up here with six Pokémon\n"
	.string "and a net. The nurse asked if I\l"
	.string "had tried the stairs. There are\l"
	.string "stairs?$"

