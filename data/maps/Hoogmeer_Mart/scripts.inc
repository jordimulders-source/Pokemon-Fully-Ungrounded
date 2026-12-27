@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Hoogmeer_Mart_MapScripts::
	.byte 0

Hoogmeer_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart Hoogmeer_Mart_Pokemart
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Hoogmeer_Mart_Pokemart:
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_REPEL
	.2byte ITEM_SUPER_REPEL
	pokemartlistend

Hoogmeer_Mart_EventScript_Npc::
	msgbox Hoogmeer_Mart_Text_Npc, MSGBOX_NPC
	end

Hoogmeer_Mart_Text_Npc:
	.string "The bread is from town. The fish\n"
	.string "is from the lake. The string is\l"
	.string "because of the fish.$"

