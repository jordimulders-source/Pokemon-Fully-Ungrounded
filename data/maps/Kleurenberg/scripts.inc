@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Kleurenberg_MapScripts::
	.byte 0

Kleurenberg_EventScript_Npc1::
	msgbox Kleurenberg_Text_Npc1, MSGBOX_NPC
	end

Kleurenberg_EventScript_Npc2::
	msgbox Kleurenberg_Text_Npc2, MSGBOX_NPC
	end

Kleurenberg_EventScript_Candido::
	trainerbattle_single TRAINER_SIELO_CANDIDO, Kleurenberg_Text_CandidoIntro, Kleurenberg_Text_CandidoDefeat
	msgbox Kleurenberg_Text_CandidoPost, MSGBOX_AUTOCLOSE
	end

Kleurenberg_EventScript_Joaquin::
	trainerbattle_single TRAINER_SIELO_JOAQUIN, Kleurenberg_Text_JoaquinIntro, Kleurenberg_Text_JoaquinDefeat
	msgbox Kleurenberg_Text_JoaquinPost, MSGBOX_AUTOCLOSE
	end

Kleurenberg_EventScript_Sign1::
	msgbox Kleurenberg_Text_Sign1, MSGBOX_SIGN
	end

Kleurenberg_EventScript_Sign2::
	msgbox Kleurenberg_Text_Sign2, MSGBOX_SIGN
	end

Kleurenberg_EventScript_Sign3::
	msgbox Kleurenberg_Text_Sign3, MSGBOX_SIGN
	end

Kleurenberg_Text_Npc1:
	.string "I am painting the mountain. It\n"
	.string "keeps changing colour when the sun\l"
	.string "moves, so I have forty paintings.$"

Kleurenberg_Text_Npc2:
	.string "Smeargle: Smea! Smea!$"

Kleurenberg_Text_CandidoIntro:
	.string "Pink, orange, blue, purple! I have\n"
	.string "climbed them all! You are in the\l"
	.string "orange!$"

Kleurenberg_Text_CandidoDefeat:
	.string "I am going to lie down in the\n"
	.string "blue.$"

Kleurenberg_Text_CandidoPost:
	.string "They ask me if somebody painted\n"
	.string "it. I say yes. It is easier.$"

Kleurenberg_Text_JoaquinIntro:
	.string "The path splits, the mountain does\n"
	.string "not care, and neither do I!$"

Kleurenberg_Text_JoaquinDefeat:
	.string "I care a little.$"

Kleurenberg_Text_JoaquinPost:
	.string "Straight up from here there is\n"
	.string "nothing but sky. The path goes on,\l"
	.string "though. Odd.$"

Kleurenberg_Text_Sign1:
	.string "Painted Mountains\n"
	.string "West: Helado Heights$"

Kleurenberg_Text_Sign2:
	.string "Painted Mountains\n"
	.string "East: Las Ruincas$"

Kleurenberg_Text_Sign3:
	.string "Painted Mountains\n"
	.string "North: Cloud Concourse$"

