@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Oerwouddorp_Mart_MapScripts::
	.byte 0

Oerwouddorp_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart Oerwouddorp_Mart_Pokemart
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Oerwouddorp_Mart_Pokemart:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_MAX_POTION
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_MAX_REPEL
	pokemartlistend

Oerwouddorp_Mart_EventScript_Npc::
	msgbox Oerwouddorp_Mart_Text_Npc, MSGBOX_NPC
	end

Oerwouddorp_Mart_Text_Npc:
	.string "Everything comes up in a basket.\n"
	.string "If the basket is late, dinner is\l"
	.string "late.$"

