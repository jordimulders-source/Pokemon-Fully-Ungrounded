@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Zeeroute_MapScripts::
	map_script MAP_SCRIPT_ON_DIVE_WARP, Zeeroute_OnDive
	.byte 0

Zeeroute_OnDive:
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	goto_if_lt VAR_TEMP_0, 37, Zeeroute_OnDive0
	goto_if_lt VAR_TEMP_0, 57, Zeeroute_OnDive1
	goto_if_lt VAR_TEMP_0, 79, Zeeroute_OnDive2
	goto Zeeroute_OnDive3

Zeeroute_OnDive0:
	setdivewarp MAP_ONDERWATER, 18, 52
	end

Zeeroute_OnDive1:
	setdivewarp MAP_ONDERWATER, 37, 54
	end

Zeeroute_OnDive2:
	setdivewarp MAP_ONDERWATER, 50, 60
	end

Zeeroute_OnDive3:
	setdivewarp MAP_ONDERWATER, 74, 50
	end

Zeeroute_EventScript_Npc1::
	msgbox Zeeroute_Text_Npc1, MSGBOX_NPC
	end

Zeeroute_EventScript_Npc2::
	msgbox Zeeroute_Text_Npc2, MSGBOX_NPC
	end

Zeeroute_EventScript_Npc3::
	msgbox Zeeroute_Text_Npc3, MSGBOX_NPC
	end

Zeeroute_EventScript_Sign1::
	msgbox Zeeroute_Text_Sign1, MSGBOX_SIGN
	end

Zeeroute_EventScript_Sign2::
	msgbox Zeeroute_Text_Sign2, MSGBOX_SIGN
	end

Zeeroute_Text_Npc1:
	.string "The dark patches are deep. There\n"
	.string "is light down there. I do not ask\l"
	.string "from what.$"

Zeeroute_Text_Npc2:
	.string "I rowed here to be alone. Then a\n"
	.string "Wingull sat down.$"

Zeeroute_Text_Npc3:
	.string "Wingull: Pyuuu!$"

Zeeroute_Text_Sign1:
	.string "Azul Strait\n"
	.string "West: Malos Aires$"

Zeeroute_Text_Sign2:
	.string "Azul Strait\n"
	.string "East: Rio de Saudade$"

