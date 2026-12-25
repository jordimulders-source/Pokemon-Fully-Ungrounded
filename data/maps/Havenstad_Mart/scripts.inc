@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Havenstad_Mart_MapScripts::
	.byte 0

Havenstad_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart Havenstad_Mart_Pokemart
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Havenstad_Mart_Pokemart:
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_SUPER_REPEL
	.2byte ITEM_MAX_REPEL
	pokemartlistend

Havenstad_Mart_EventScript_Npc::
	msgbox Havenstad_Mart_Text_Npc, MSGBOX_NPC
	end

Havenstad_Mart_Text_Npc:
	.string "I asked for something fresh. They\n"
	.string "gave me a Repel.$"

