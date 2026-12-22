@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Sneeuwbergen_Mart_MapScripts::
	.byte 0

Sneeuwbergen_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart Sneeuwbergen_Mart_Pokemart
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Sneeuwbergen_Mart_Pokemart:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ICE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_REPEL
	pokemartlistend

Sneeuwbergen_Mart_EventScript_Npc::
	msgbox Sneeuwbergen_Mart_Text_Npc, MSGBOX_NPC
	end

Sneeuwbergen_Mart_Text_Npc:
	.string "They sell ice here. I respect\n"
	.string "that.$"

