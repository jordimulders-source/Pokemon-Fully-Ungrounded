@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Ruinestad_Mart_MapScripts::
	.byte 0

Ruinestad_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart Ruinestad_Mart_Pokemart
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Ruinestad_Mart_Pokemart:
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_REPEL
	.2byte ITEM_SUPER_REPEL
	pokemartlistend

Ruinestad_Mart_EventScript_Npc::
	msgbox Ruinestad_Mart_Text_Npc, MSGBOX_NPC
	end

Ruinestad_Mart_Text_Npc:
	.string "I asked for something light. They\n"
	.string "have a feather. It is very good.$"

