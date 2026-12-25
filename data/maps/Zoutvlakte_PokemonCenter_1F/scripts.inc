@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Zoutvlakte_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Zoutvlakte_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

Zoutvlakte_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_ZOUTVLAKTE
	end

Zoutvlakte_PokemonCenter_1F_EventScript_Nurse::
	setvar VAR_0x800B, 1
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Zoutvlakte_PokemonCenter_1F_EventScript_Npc::
	msgbox Zoutvlakte_PokemonCenter_1F_Text_Npc, MSGBOX_NPC
	end

Zoutvlakte_PokemonCenter_1F_Text_Npc:
	.string "This Center used to be a dining\n"
	.string "car. The nurse says the healing\l"
	.string "machine is where the oven was.$"

