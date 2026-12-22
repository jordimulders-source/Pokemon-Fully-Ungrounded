@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Cactuswoestijn_MapScripts::
	.byte 0

Cactuswoestijn_EventScript_Npc1::
	msgbox Cactuswoestijn_Text_Npc1, MSGBOX_NPC
	end

Cactuswoestijn_EventScript_Npc2::
	msgbox Cactuswoestijn_Text_Npc2, MSGBOX_NPC
	end

Cactuswoestijn_EventScript_Nestor::
	trainerbattle_single TRAINER_SIELO_NESTOR, Cactuswoestijn_Text_NestorIntro, Cactuswoestijn_Text_NestorDefeat
	msgbox Cactuswoestijn_Text_NestorPost, MSGBOX_AUTOCLOSE
	end

Cactuswoestijn_EventScript_Isidro::
	trainerbattle_single TRAINER_SIELO_ISIDRO, Cactuswoestijn_Text_IsidroIntro, Cactuswoestijn_Text_IsidroDefeat
	msgbox Cactuswoestijn_Text_IsidroPost, MSGBOX_AUTOCLOSE
	end

Cactuswoestijn_EventScript_Sign1::
	msgbox Cactuswoestijn_Text_Sign1, MSGBOX_SIGN
	end

Cactuswoestijn_EventScript_Sign2::
	msgbox Cactuswoestijn_Text_Sign2, MSGBOX_SIGN
	end

Cactuswoestijn_EventScript_Sign3::
	msgbox Cactuswoestijn_Text_Sign3, MSGBOX_SIGN
	end

Cactuswoestijn_Text_Npc1:
	.string "West of here it gets cold in about\n"
	.string "ten minutes. I am wearing shorts\l"
	.string "under my coat, and a coat over my\l"
	.string "shorts.$"

Cactuswoestijn_Text_Npc2:
	.string "MARACTUS: Mara! Tus!$"

Cactuswoestijn_Text_NestorIntro:
	.string "I set up my tent between two\n"
	.string "cacti! I turn over very carefully!$"

Cactuswoestijn_Text_NestorDefeat:
	.string "Ouch. That one was not the cactus.$"

Cactuswoestijn_Text_NestorPost:
	.string "Nobody steals from a tent like\n"
	.string "mine.$"

Cactuswoestijn_Text_IsidroIntro:
	.string "I dig for treasure! I have found\n"
	.string "sand! Stand still while I look\l"
	.string "under you!$"

Cactuswoestijn_Text_IsidroDefeat:
	.string "Nothing under you either.$"

Cactuswoestijn_Text_IsidroPost:
	.string "The old tower over there was\n"
	.string "somebody's grave. I dug next to\l"
	.string "it. Politely.$"

Cactuswoestijn_Text_Sign1:
	.string "CACTUSWOESTIJN\n"
	.string "North: WOESTIJNDORP$"

Cactuswoestijn_Text_Sign2:
	.string "CACTUSWOESTIJN\n"
	.string "South: KLOVEN$"

Cactuswoestijn_Text_Sign3:
	.string "CACTUSWOESTIJN\n"
	.string "West: SNEEUWTOPPEN$"

