@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Strandstad_Mart_MapScripts::
	.byte 0

Strandstad_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart Strandstad_Mart_Pokemart
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Strandstad_Mart_Pokemart:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_MAX_POTION
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_MAX_REPEL
	pokemartlistend

Strandstad_Mart_EventScript_Npc::
	msgbox Strandstad_Mart_Text_Npc, MSGBOX_NPC
	end

Strandstad_Mart_Text_Npc:
	.string "They sell sun cream by the litre.\n"
	.string "That is not a joke. Look at me.$"

