@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Meerroute_MapScripts::
	.byte 0

Meerroute_EventScript_Npc1::
	msgbox Meerroute_Text_Npc1, MSGBOX_NPC
	end

Meerroute_EventScript_Npc2::
	msgbox Meerroute_Text_Npc2, MSGBOX_NPC
	end

Meerroute_EventScript_Graciela::
	trainerbattle_single TRAINER_SIELO_GRACIELA, Meerroute_Text_GracielaIntro, Meerroute_Text_GracielaDefeat
	msgbox Meerroute_Text_GracielaPost, MSGBOX_AUTOCLOSE
	end

Meerroute_EventScript_Anselm::
	trainerbattle_single TRAINER_SIELO_ANSELM, Meerroute_Text_AnselmIntro, Meerroute_Text_AnselmDefeat
	msgbox Meerroute_Text_AnselmPost, MSGBOX_AUTOCLOSE
	end

Meerroute_EventScript_Sign1::
	msgbox Meerroute_Text_Sign1, MSGBOX_SIGN
	end

Meerroute_EventScript_Sign2::
	msgbox Meerroute_Text_Sign2, MSGBOX_SIGN
	end

Meerroute_Text_Npc1:
	.string "The stone towers are very old.\n"
	.string "People were smaller then, look at\l"
	.string "the doors. Or they liked crawling.$"

Meerroute_Text_Npc2:
	.string "Wooloo: Baaa.$"

Meerroute_Text_GracielaIntro:
	.string "I knitted this scarf from my own\n"
	.string "Pokémon! Come closer and feel it!\l"
	.string "Then fight!$"

Meerroute_Text_GracielaDefeat:
	.string "The scarf held up better than I\n"
	.string "did.$"

Meerroute_Text_GracielaPost:
	.string "It takes two Wooloo to make a\n"
	.string "coat. They are both fine. Only\l"
	.string "cold.$"

Meerroute_Text_AnselmIntro:
	.string "The lake is right over there! I\n"
	.string "have been saying that since\l"
	.string "yesterday!$"

Meerroute_Text_AnselmDefeat:
	.string "Lost in both senses.$"

Meerroute_Text_AnselmPost:
	.string "Keep the hill on your left. Or was\n"
	.string "it right? Keep the hill.$"

Meerroute_Text_Sign1:
	.string "Orilla Walk\n"
	.string "West: La Caltura$"

Meerroute_Text_Sign2:
	.string "Orilla Walk\n"
	.string "North: Hoog Meer$"

