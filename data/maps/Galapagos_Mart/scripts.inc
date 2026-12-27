@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Galapagos_Mart_MapScripts::
	.byte 0

Galapagos_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart Galapagos_Mart_Pokemart
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Galapagos_Mart_Pokemart:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_MAX_POTION
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_MAX_REPEL
	pokemartlistend

Galapagos_Mart_EventScript_Npc::
	msgbox Galapagos_Mart_Text_Npc, MSGBOX_NPC
	end

Galapagos_Mart_Text_Npc:
	.string "Everything here came with the\n"
	.string "boat. Except the turtle. The\l"
	.string "turtle came with nobody.$"

