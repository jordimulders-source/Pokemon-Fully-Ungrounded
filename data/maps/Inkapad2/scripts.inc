@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Inkapad2_MapScripts::
	.byte 0

Inkapad2_EventScript_Npc1::
	msgbox Inkapad2_Text_Npc1, MSGBOX_NPC
	end

Inkapad2_EventScript_Leocadio::
	trainerbattle_single TRAINER_SIELO_LEOCADIO, Inkapad2_Text_LeocadioIntro, Inkapad2_Text_LeocadioDefeat
	msgbox Inkapad2_Text_LeocadioPost, MSGBOX_AUTOCLOSE
	end

Inkapad2_EventScript_Sign1::
	msgbox Inkapad2_Text_Sign1, MSGBOX_SIGN
	end

Inkapad2_Text_Npc1:
	.string "The path to the east goes to the\n"
	.string "ruins nobody lives in. The big\l"
	.string "temple there has a very inviting\l"
	.string "doorway.\p"
	.string "I did not go in. It smelled of\n"
	.string "breath.$"

Inkapad2_Text_LeocadioIntro:
	.string "This road was made for messengers!\n"
	.string "They ran for days! I got tired at\l"
	.string "the first stairs!$"

Inkapad2_Text_LeocadioDefeat:
	.string "Now I am tired and beaten.$"

Inkapad2_Text_LeocadioPost:
	.string "They carried news in knots. I\n"
	.string "tried it. I sent my mother a very\l"
	.string "rude rope.$"

Inkapad2_Text_Sign1:
	.string "Inti Trail\n"
	.string "East: Verlaten RuÏNES$"

