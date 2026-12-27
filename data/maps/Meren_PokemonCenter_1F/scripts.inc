@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Meren_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Meren_PokemonCenter_1F_OnTransition
	.byte 0

Meren_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_MEREN
	end

Meren_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, 1
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Meren_PokemonCenter_1F_EventScript_Npc::
	msgbox Meren_PokemonCenter_1F_Text_Npc, MSGBOX_NPC
	end

Meren_PokemonCenter_1F_Text_Npc:
	.string "The fire is always on in here. I\n"
	.string "am not ill. I just know the nurse\l"
	.string "by now.$"

