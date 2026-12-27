@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Meren_Mart_MapScripts::
	.byte 0

Meren_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart Meren_Mart_Pokemart
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Meren_Mart_Pokemart:
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_SUPER_REPEL
	.2byte ITEM_MAX_REPEL
	pokemartlistend

Meren_Mart_EventScript_Npc::
	msgbox Meren_Mart_Text_Npc, MSGBOX_NPC
	end

Meren_Mart_Text_Npc:
	.string "I sold them forty postcards of the\n"
	.string "lake. I now own one hundred\l"
	.string "postcards of the lake. I lost\l"
	.string "track.$"

