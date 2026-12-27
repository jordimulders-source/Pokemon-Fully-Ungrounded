@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Vissersdorp_Mart_MapScripts::
	.byte 0

Vissersdorp_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart Vissersdorp_Mart_Pokemart
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Vissersdorp_Mart_Pokemart:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_MAX_REPEL
	pokemartlistend

Vissersdorp_Mart_EventScript_Npc::
	msgbox Vissersdorp_Mart_Text_Npc, MSGBOX_NPC
	end

Vissersdorp_Mart_Text_Npc:
	.string "We get new things in the shop when\n"
	.string "the boat comes. The boat came in\l"
	.string "March.$"

