@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Rivierdorp_Mart_MapScripts::
	.byte 0

Rivierdorp_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart Rivierdorp_Mart_Pokemart
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Rivierdorp_Mart_Pokemart:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_MAX_REPEL
	pokemartlistend

Rivierdorp_Mart_EventScript_Npc::
	msgbox Rivierdorp_Mart_Text_Npc, MSGBOX_NPC
	end

Rivierdorp_Mart_Text_Npc:
	.string "I bought a paddle. I do not have a\n"
	.string "boat. One thing at a time.$"

