@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Kloofdorp_Mart_MapScripts::
	.byte 0

Kloofdorp_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart Kloofdorp_Mart_Pokemart
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Kloofdorp_Mart_Pokemart:
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_SUPER_REPEL
	.2byte ITEM_MAX_REPEL
	pokemartlistend

Kloofdorp_Mart_EventScript_Npc::
	msgbox Kloofdorp_Mart_Text_Npc, MSGBOX_NPC
	end

Kloofdorp_Mart_Text_Npc:
	.string "They sell rope here. By the metre.\n"
	.string "I bought one metre. I regret that.$"

