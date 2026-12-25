@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Onderwater_MapScripts::
	map_script MAP_SCRIPT_ON_DIVE_WARP, Onderwater_OnDive
	.byte 0

Onderwater_OnDive:
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	goto_if_lt VAR_TEMP_0, 27, Onderwater_OnDive0
	goto_if_lt VAR_TEMP_0, 44, Onderwater_OnDive1
	goto_if_lt VAR_TEMP_0, 62, Onderwater_OnDive2
	goto Onderwater_OnDive3

Onderwater_OnDive0:
	setdivewarp MAP_ZEEROUTE, 26, 26
	end

Onderwater_OnDive1:
	setdivewarp MAP_ZEEROUTE, 48, 28
	end

Onderwater_OnDive2:
	setdivewarp MAP_ZEEROUTE, 66, 24
	end

Onderwater_OnDive3:
	setdivewarp MAP_ZEEROUTE, 92, 30
	end

Onderwater_EventScript_Npc1::
	msgbox Onderwater_Text_Npc1, MSGBOX_NPC
	end

Onderwater_EventScript_Npc2::
	msgbox Onderwater_Text_Npc2, MSGBOX_NPC
	end

Onderwater_Text_Npc1:
	.string "Corsola: Sola!$"

Onderwater_Text_Npc2:
	.string "Lanturn: Laaan...$"

