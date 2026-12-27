@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Rivierdorp_MapScripts::
	.byte 0

Rivierdorp_EventScript_Npc1::
	msgbox Rivierdorp_Text_Npc1, MSGBOX_NPC
	end

Rivierdorp_EventScript_Npc2::
	msgbox Rivierdorp_Text_Npc2, MSGBOX_NPC
	end

Rivierdorp_EventScript_Npc3::
	msgbox Rivierdorp_Text_Npc3, MSGBOX_NPC
	end

Rivierdorp_EventScript_Npc4::
	msgbox Rivierdorp_Text_Npc4, MSGBOX_NPC
	end

Rivierdorp_EventScript_Npc5::
	msgbox Rivierdorp_Text_Npc5, MSGBOX_NPC
	end

Rivierdorp_EventScript_Npc6::
	msgbox Rivierdorp_Text_Npc6, MSGBOX_NPC
	end

Rivierdorp_EventScript_Geef::
	lock
	faceplayer
	goto_if_set FLAG_SIELO_RIVIERDORP, Rivierdorp_EventScript_GeefKlaar
	msgbox Rivierdorp_Text_Geef, MSGBOX_DEFAULT
	giveitem ITEM_TM_SCALD
	giveitem ITEM_MAX_REVIVE
	setflag FLAG_SIELO_RIVIERDORP
Rivierdorp_EventScript_GeefKlaar:
	msgbox Rivierdorp_Text_GeefKlaar, MSGBOX_DEFAULT
	release
	end

Rivierdorp_Text_Npc1:
	.string "The market comes to us by boat. If\n"
	.string "you want fish, wait. If you want\l"
	.string "bread, shout.$"

Rivierdorp_Text_Npc2:
	.string "I row vegetables. You would be\n"
	.string "surprised how heavy a pumpkin gets\l"
	.string "around the third bend.$"

Rivierdorp_Text_Npc3:
	.string "I fell in twice today. It is not\n"
	.string "even lunch.$"

Rivierdorp_Text_Npc4:
	.string "West of here the forest stands\n"
	.string "under water. Past that it only\l"
	.string "gets deeper and greener. Buy\l"
	.string "something first.$"

Rivierdorp_Text_Npc5:
	.string "South is the coast. A fishing\n"
	.string "village, a lot of sand, and nobody\l"
	.string "in a hurry. I left because I was\l"
	.string "bored. I go back every weekend.$"

Rivierdorp_Text_Npc6:
	.string "Chewtle: Grr!$"

Rivierdorp_Text_Geef:
	.string "Sit, sit. Every traveller gets\n"
	.string "something from this house. It is\l"
	.string "an old rule, and I am the one who\l"
	.string "made it.$"

Rivierdorp_Text_GeefKlaar:
	.string "The water comes out hot. Do not\n"
	.string "ask me how. My tea is never cold,\l"
	.string "that is all I know.$"

