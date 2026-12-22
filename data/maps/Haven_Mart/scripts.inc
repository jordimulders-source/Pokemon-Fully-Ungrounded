@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Haven_Mart_MapScripts::
	.byte 0

Haven_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart Haven_Mart_Pokemart
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Haven_Mart_Pokemart:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_MAX_POTION
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_MAX_REPEL
	pokemartlistend

Haven_Mart_EventScript_Npc::
	msgbox Haven_Mart_Text_Npc, MSGBOX_NPC
	end

Haven_Mart_Text_Npc:
	.string "I need rope, lamp oil and a\n"
	.string "birthday card. Two out of three.$"

