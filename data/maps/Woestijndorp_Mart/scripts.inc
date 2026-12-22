@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Woestijndorp_Mart_MapScripts::
	.byte 0

Woestijndorp_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart Woestijndorp_Mart_Pokemart
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Woestijndorp_Mart_Pokemart:
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_REPEL
	.2byte ITEM_SUPER_REPEL
	pokemartlistend

Woestijndorp_Mart_EventScript_Npc::
	msgbox Woestijndorp_Mart_Text_Npc, MSGBOX_NPC
	end

Woestijndorp_Mart_Text_Npc:
	.string "The cold drinks sold out at eight\n"
	.string "this morning. I bought them.$"

