@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Koffiedorp_MapScripts::
	.byte 0

Koffiedorp_EventScript_Npc1::
	msgbox Koffiedorp_Text_Npc1, MSGBOX_NPC
	end

Koffiedorp_EventScript_Npc2::
	msgbox Koffiedorp_Text_Npc2, MSGBOX_NPC
	end

Koffiedorp_EventScript_Npc3::
	msgbox Koffiedorp_Text_Npc3, MSGBOX_NPC
	end

Koffiedorp_EventScript_Npc4::
	msgbox Koffiedorp_Text_Npc4, MSGBOX_NPC
	end

Koffiedorp_EventScript_Npc5::
	msgbox Koffiedorp_Text_Npc5, MSGBOX_NPC
	end

Koffiedorp_EventScript_Geef::
	lock
	faceplayer
	goto_if_set FLAG_SIELO_KOFFIEDORP, Koffiedorp_EventScript_GeefKlaar
	msgbox Koffiedorp_Text_Geef, MSGBOX_DEFAULT
	giveitem ITEM_TM_VOLT_SWITCH
	giveitem ITEM_MIRACLE_SEED
	setflag FLAG_SIELO_KOFFIEDORP
Koffiedorp_EventScript_GeefKlaar:
	msgbox Koffiedorp_Text_GeefKlaar, MSGBOX_DEFAULT
	release
	end

Koffiedorp_EventScript_Sign1::
	msgbox Koffiedorp_Text_Sign1, MSGBOX_SIGN
	end

Koffiedorp_EventScript_Sign2::
	msgbox Koffiedorp_Text_Sign2, MSGBOX_SIGN
	end

Koffiedorp_Text_Npc1:
	.string "We painted the houses bright, so\n"
	.string "we could find them again. Mine is\l"
	.string "the yellow one. I think. It was\l"
	.string "this morning.$"

Koffiedorp_Text_Npc2:
	.string "Good coffee needs three things.\n"
	.string "Height, mist and patience. I bring\l"
	.string "the patience.$"

Koffiedorp_Text_Npc3:
	.string "I pick beans on the top field. You\n"
	.string "cannot see the bottom field from\l"
	.string "there. We send each other\l"
	.string "whistles.$"

Koffiedorp_Text_Npc4:
	.string "One cup keeps you awake for a day.\n"
	.string "I had four on Monday. What is it\l"
	.string "now?$"

Koffiedorp_Text_Npc5:
	.string "I am not allowed coffee until I am\n"
	.string "sixteen. I am allowed to smell it.\l"
	.string "I am standing here smelling it.$"

Koffiedorp_Text_Geef:
	.string "You look tired. Here, a cup.\n"
	.string "...Better?\p"
	.string "The dregs at the bottom are the\n"
	.string "strong part. I put those in this.\l"
	.string "Do not drink it. I had to write\l"
	.string "that on the box.$"

Koffiedorp_Text_GeefKlaar:
	.string "My grandfather drank six cups a\n"
	.string "day. He lived to ninety-four and\l"
	.string "did not sleep for most of it.$"

Koffiedorp_Text_Sign1:
	.string "Buenas Tazas\n"
	.string "West: Shady Woods$"

Koffiedorp_Text_Sign2:
	.string "Buenas Tazas\n"
	.string "East: Onweersmoeras$"

