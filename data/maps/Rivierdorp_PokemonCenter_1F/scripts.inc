@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Rivierdorp_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Rivierdorp_PokemonCenter_1F_OnTransition
	.byte 0

Rivierdorp_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_RIVIERDORP
	end

Rivierdorp_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, 1
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Rivierdorp_PokemonCenter_1F_EventScript_Npc::
	msgbox Rivierdorp_PokemonCenter_1F_Text_Npc, MSGBOX_NPC
	end

Rivierdorp_PokemonCenter_1F_Text_Npc:
	.string "This is the last Center before the\n"
	.string "drowned forest. I would not skip\l"
	.string "it. I skipped it.$"

