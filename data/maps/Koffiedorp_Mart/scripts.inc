@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Koffiedorp_Mart_MapScripts::
	.byte 0

Koffiedorp_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart Koffiedorp_Mart_Pokemart
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Koffiedorp_Mart_Pokemart:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_MAX_REPEL
	pokemartlistend

Koffiedorp_Mart_EventScript_Npc::
	msgbox Koffiedorp_Mart_Text_Npc, MSGBOX_NPC
	end

Koffiedorp_Mart_Text_Npc:
	.string "They sell tea here. Under the\n"
	.string "counter. You have to ask quietly.$"

