@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Watervalstad_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Watervalstad_PokemonCenter_1F_OnTransition
	.byte 0

Watervalstad_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_WATERVALSTAD
	end

Watervalstad_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, 1
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Watervalstad_PokemonCenter_1F_EventScript_Npc::
	msgbox Watervalstad_PokemonCenter_1F_Text_Npc, MSGBOX_NPC
	end

Watervalstad_PokemonCenter_1F_Text_Npc:
	.string "The nurse and I have a whole\n"
	.string "conversation without hearing a\l"
	.string "word. It goes very well.$"

