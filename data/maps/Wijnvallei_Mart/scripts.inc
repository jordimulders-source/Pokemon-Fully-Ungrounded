@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Wijnvallei_Mart_MapScripts::
	.byte 0

Wijnvallei_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart Wijnvallei_Mart_Pokemart
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Wijnvallei_Mart_Pokemart:
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_SUPER_REPEL
	.2byte ITEM_MAX_REPEL
	pokemartlistend

Wijnvallei_Mart_EventScript_Npc::
	msgbox Wijnvallei_Mart_Text_Npc, MSGBOX_NPC
	end

Wijnvallei_Mart_Text_Npc:
	.string "They do not sell wine here. They\n"
	.string "look at you as if you asked for\l"
	.string "sand in the desert.$"

