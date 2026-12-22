@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Diepejungle_Mart_MapScripts::
	.byte 0

Diepejungle_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart Diepejungle_Mart_Pokemart
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Diepejungle_Mart_Pokemart:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_MAX_REPEL
	pokemartlistend

Diepejungle_Mart_EventScript_Npc::
	msgbox Diepejungle_Mart_Text_Npc, MSGBOX_NPC
	end

Diepejungle_Mart_Text_Npc:
	.string "They have one ice cream. It is not\n"
	.string "for sale. I look at it every day.$"

