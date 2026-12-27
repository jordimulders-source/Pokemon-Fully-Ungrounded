@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Kloofdorp_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Kloofdorp_PokemonCenter_1F_OnTransition
	.byte 0

Kloofdorp_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_KLOOFDORP
	end

Kloofdorp_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, 1
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Kloofdorp_PokemonCenter_1F_EventScript_Npc::
	msgbox Kloofdorp_PokemonCenter_1F_Text_Npc, MSGBOX_NPC
	end

Kloofdorp_PokemonCenter_1F_Text_Npc:
	.string "I counted the steps. Then a nurse\n"
	.string "asked me something and I had to\l"
	.string "start again.$"

