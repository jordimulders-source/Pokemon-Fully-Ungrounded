@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Zoutvlakte_Mart_MapScripts::
	.byte 0

Zoutvlakte_Mart_EventScript_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart Zoutvlakte_Mart_Pokemart
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Zoutvlakte_Mart_Pokemart:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_REPEL
	pokemartlistend

Zoutvlakte_Mart_EventScript_Npc::
	msgbox Zoutvlakte_Mart_Text_Npc, MSGBOX_NPC
	end

Zoutvlakte_Mart_Text_Npc:
	.string "Everything here is priced as if it\n"
	.string "had to come by train. The train\l"
	.string "does not run.$"

