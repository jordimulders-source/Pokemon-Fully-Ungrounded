@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Smeltkroes_Mart_MapScripts::
	.byte 0

Smeltkroes_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart Smeltkroes_Mart_Pokemart
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Smeltkroes_Mart_Pokemart:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_MAX_REPEL
	pokemartlistend

Smeltkroes_Mart_EventScript_Npc::
	msgbox Smeltkroes_Mart_Text_Npc, MSGBOX_NPC
	end

Smeltkroes_Mart_Text_Npc:
	.string "I came for one BALL. They only\n"
	.string "count in local units. I now have a\l"
	.string "sack.$"

