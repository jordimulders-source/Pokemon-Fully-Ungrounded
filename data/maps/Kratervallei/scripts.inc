@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Kratervallei_MapScripts::
	.byte 0

Kratervallei_EventScript_Npc1::
	msgbox Kratervallei_Text_Npc1, MSGBOX_NPC
	end

Kratervallei_EventScript_Npc2::
	msgbox Kratervallei_Text_Npc2, MSGBOX_NPC
	end

Kratervallei_EventScript_Abel::
	trainerbattle_single TRAINER_SIELO_ABEL, Kratervallei_Text_AbelIntro, Kratervallei_Text_AbelDefeat
	msgbox Kratervallei_Text_AbelPost, MSGBOX_AUTOCLOSE
	end

Kratervallei_EventScript_Sign1::
	msgbox Kratervallei_Text_Sign1, MSGBOX_SIGN
	end

Kratervallei_Text_Npc1:
	.string "We point the big dish at the sky\n"
	.string "and listen.\p"
	.string "So far we have heard a taxi\n"
	.string "company.$"

Kratervallei_Text_Npc2:
	.string "I threw a stone into the crater.\n"
	.string "It is all crater, so it was not\l"
	.string "difficult.$"

Kratervallei_Text_AbelIntro:
	.string "I knew you would come! I also said\n"
	.string "that yesterday, to nobody!$"

Kratervallei_Text_AbelDefeat:
	.string "I did not see that one coming.$"

Kratervallei_Text_AbelPost:
	.string "The stone in the middle hums. If\n"
	.string "you hear words, go and drink some\l"
	.string "water.$"

Kratervallei_Text_Sign1:
	.string "KRATERVALLEI\n"
	.string "South: WOESTIJNDORP$"

