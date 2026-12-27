@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Watervalstad_Mart_MapScripts::
	.byte 0

Watervalstad_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart Watervalstad_Mart_Pokemart
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Watervalstad_Mart_Pokemart:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_MAX_POTION
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_MAX_REPEL
	pokemartlistend

Watervalstad_Mart_EventScript_Npc::
	msgbox Watervalstad_Mart_Text_Npc, MSGBOX_NPC
	end

Watervalstad_Mart_Text_Npc:
	.string "Umbrellas are sold out. They were\n"
	.string "sold out when I was a boy.$"

