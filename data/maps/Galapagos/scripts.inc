@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Galapagos_MapScripts::
	.byte 0

Galapagos_EventScript_Npc1::
	msgbox Galapagos_Text_Npc1, MSGBOX_NPC
	end

Galapagos_EventScript_Npc2::
	msgbox Galapagos_Text_Npc2, MSGBOX_NPC
	end

Galapagos_EventScript_Npc3::
	msgbox Galapagos_Text_Npc3, MSGBOX_NPC
	end

Galapagos_EventScript_Npc4::
	msgbox Galapagos_Text_Npc4, MSGBOX_NPC
	end

Galapagos_EventScript_Ambrosio::
	trainerbattle_single TRAINER_SIELO_AMBROSIO, Galapagos_Text_AmbrosioIntro, Galapagos_Text_AmbrosioDefeat
	msgbox Galapagos_Text_AmbrosioPost, MSGBOX_AUTOCLOSE
	end

Galapagos_EventScript_Valerio::
	trainerbattle_single TRAINER_SIELO_VALERIO, Galapagos_Text_ValerioIntro, Galapagos_Text_ValerioDefeat
	msgbox Galapagos_Text_ValerioPost, MSGBOX_AUTOCLOSE
	end

Galapagos_Text_Npc1:
	.string "The same bird has a different beak\n"
	.string "on every island. I have written it\l"
	.string "all down. I feel this could be\l"
	.string "important.$"

Galapagos_Text_Npc2:
	.string "The turtle by the rock is two\n"
	.string "hundred years old! He told me! It\l"
	.string "took all day.$"

Galapagos_Text_Npc3:
	.string "The black ground is young. It was\n"
	.string "liquid when I was a girl. I may be\l"
	.string "exaggerating.$"

Galapagos_Text_Npc4:
	.string "Torkoal: ...Tooor.$"

Galapagos_Text_AmbrosioIntro:
	.string "I was shipwrecked here! There is a\n"
	.string "boat every hour! I am still\l"
	.string "shipwrecked!$"

Galapagos_Text_AmbrosioDefeat:
	.string "Rescued, against my will.$"

Galapagos_Text_AmbrosioPost:
	.string "I have a hut, a hammock and no\n"
	.string "letters. Do not tell anyone.$"

Galapagos_Text_ValerioIntro:
	.string "Everything on this island is one\n"
	.string "of a kind! Me too!$"

Galapagos_Text_ValerioDefeat:
	.string "One of many, then.$"

Galapagos_Text_ValerioPost:
	.string "I came to study the Pokémon. They\n"
	.string "came to study my lunch.$"

