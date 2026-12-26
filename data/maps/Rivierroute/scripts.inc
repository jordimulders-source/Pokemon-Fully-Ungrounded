@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Rivierroute_MapScripts::
	.byte 0

Rivierroute_EventScript_Npc1::
	msgbox Rivierroute_Text_Npc1, MSGBOX_NPC
	end

Rivierroute_EventScript_Npc2::
	msgbox Rivierroute_Text_Npc2, MSGBOX_NPC
	end

Rivierroute_EventScript_Primitivo::
	trainerbattle_single TRAINER_SIELO_PRIMITIVO, Rivierroute_Text_PrimitivoIntro, Rivierroute_Text_PrimitivoDefeat
	msgbox Rivierroute_Text_PrimitivoPost, MSGBOX_AUTOCLOSE
	end

Rivierroute_EventScript_Santiago::
	trainerbattle_single TRAINER_SIELO_SANTIAGO, Rivierroute_Text_SantiagoIntro, Rivierroute_Text_SantiagoDefeat
	msgbox Rivierroute_Text_SantiagoPost, MSGBOX_AUTOCLOSE
	end

Rivierroute_EventScript_Sign1::
	msgbox Rivierroute_Text_Sign1, MSGBOX_SIGN
	end

Rivierroute_EventScript_Sign2::
	msgbox Rivierroute_Text_Sign2, MSGBOX_SIGN
	end

Rivierroute_Text_Npc1:
	.string "This is the last Center before the\n"
	.string "drowned forest. I would not skip\l"
	.string "it. I skipped it.$"

Rivierroute_Text_Npc2:
	.string "Chewtle: Grr. Grr!$"

Rivierroute_Text_PrimitivoIntro:
	.string "The river took my boat, my hat and\n"
	.string "my lunch! What do you want?$"

Rivierroute_Text_PrimitivoDefeat:
	.string "Take the win. Everything else is\n"
	.string "gone.$"

Rivierroute_Text_PrimitivoPost:
	.string "Downstream it is all under water.\n"
	.string "The trees do not mind.$"

Rivierroute_Text_SantiagoIntro:
	.string "I paddled here from the coast\n"
	.string "against the current! You are not\l"
	.string "the hardest thing today!$"

Rivierroute_Text_SantiagoDefeat:
	.string "Second hardest.$"

Rivierroute_Text_SantiagoPost:
	.string "Rest at the house by the river.\n"
	.string "The nurse there does not ask\l"
	.string "questions. She does sigh.$"

Rivierroute_Text_Sign1:
	.string "Corriente Walk\n"
	.string "North: Switi Moksi City$"

Rivierroute_Text_Sign2:
	.string "Corriente Walk\n"
	.string "West: Verdronken Woud$"

