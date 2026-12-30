@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Strandroute_MapScripts::
	.byte 0

Strandroute_EventScript_Npc1::
	msgbox Strandroute_Text_Npc1, MSGBOX_NPC
	end

Strandroute_EventScript_Npc2::
	msgbox Strandroute_Text_Npc2, MSGBOX_NPC
	end

Strandroute_EventScript_Npc3::
	msgbox Strandroute_Text_Npc3, MSGBOX_NPC
	end

Strandroute_EventScript_Anibal::
	trainerbattle_single TRAINER_SIELO_ANIBAL, Strandroute_Text_AnibalIntro, Strandroute_Text_AnibalDefeat
	msgbox Strandroute_Text_AnibalPost, MSGBOX_AUTOCLOSE
	end

Strandroute_EventScript_Catalina::
	trainerbattle_single TRAINER_SIELO_CATALINA, Strandroute_Text_CatalinaIntro, Strandroute_Text_CatalinaDefeat
	msgbox Strandroute_Text_CatalinaPost, MSGBOX_AUTOCLOSE
	end

Strandroute_EventScript_Sign1::
	msgbox Strandroute_Text_Sign1, MSGBOX_SIGN
	end

Strandroute_EventScript_Sign2::
	msgbox Strandroute_Text_Sign2, MSGBOX_SIGN
	end

Strandroute_Text_Npc1:
	.string "My brother buried me in the sand\n"
	.string "and then forgot which hill.$"

Strandroute_Text_Npc2:
	.string "I float very well. It is my one\n"
	.string "sport.$"

Strandroute_Text_Npc3:
	.string "Pelipper: Peeeh.$"

Strandroute_Text_AnibalIntro:
	.string "That little island is mine! I\n"
	.string "found it! It was in the sea!$"

Strandroute_Text_AnibalDefeat:
	.string "Fine, you can have a corner of it.$"

Strandroute_Text_AnibalPost:
	.string "I also claimed that rock. The\n"
	.string "Pelipper disagrees.$"

Strandroute_Text_CatalinaIntro:
	.string "I am on holiday, so I am only\n"
	.string "going to try a little!$"

Strandroute_Text_CatalinaDefeat:
	.string "Imagine if I had tried.$"

Strandroute_Text_CatalinaPost:
	.string "I have three more days. I intend\n"
	.string "to do nothing with great care.$"

Strandroute_Text_Sign1:
	.string "Marea Coast\n"
	.string "West: Hormiga Fields$"

Strandroute_Text_Sign2:
	.string "Marea Coast\n"
	.string "East: Rio de Saudade$"

