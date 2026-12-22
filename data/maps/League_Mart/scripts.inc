@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
League_Mart_MapScripts::
	.byte 0

League_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart League_Mart_Pokemart
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
League_Mart_Pokemart:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_MAX_REPEL
	pokemartlistend

League_Mart_EventScript_Npc::
	msgbox League_Mart_Text_Npc, MSGBOX_NPC
	end

League_Mart_Text_Npc:
	.string "I bought ninety-nine of\n"
	.string "everything. Now I cannot stand up.$"

